import uuid
from contextlib import asynccontextmanager
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, File, Form, HTTPException, Query, UploadFile
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles

from . import db, worker
from .config import settings
from .transcriber import to_srt

LANGUAGES = {"auto", "id", "en"}


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init()
    worker.start()
    worker.recover()
    yield


app = FastAPI(title="Audio Transcriber", lifespan=lifespan)


def _public(job: dict) -> dict:
    job = dict(job)
    job.pop("audio_path", None)
    return job


@app.get("/api/config")
def get_config():
    return {"max_upload_mb": settings.max_upload_mb, "extensions": list(settings.allowed_ext),
            "model": settings.model, "languages": sorted(LANGUAGES)}


@app.post("/api/transcribe", status_code=202)
async def create_job(file: UploadFile = File(...), language: str = Form("auto")):
    if language not in LANGUAGES:
        raise HTTPException(400, f"Bahasa tidak didukung. Pilih: {', '.join(sorted(LANGUAGES))}.")
    name = Path(file.filename or "audio").name
    ext = Path(name).suffix.lower()
    if ext not in settings.allowed_ext:
        raise HTTPException(415, f"Format '{ext or '?'}' tidak didukung. Gunakan: {', '.join(settings.allowed_ext)}.")

    job_id = uuid.uuid4().hex
    dest = settings.upload_dir / f"{job_id}{ext}"
    size = 0
    try:
        with open(dest, "wb") as out:
            while chunk := await file.read(1024 * 1024):  # streaming: RAM tidak membengkak
                size += len(chunk)
                if size > settings.max_bytes:
                    raise HTTPException(413, f"Ukuran file melebihi batas {settings.max_upload_mb} MB.")
                out.write(chunk)
        if size == 0:
            raise HTTPException(400, "File kosong.")
    except HTTPException:
        dest.unlink(missing_ok=True)
        raise
    except Exception:
        dest.unlink(missing_ok=True)
        raise HTTPException(500, "Gagal menyimpan file di server.")

    job = db.create_job(job_id, name, size, language, str(dest))
    worker.enqueue(job_id)
    return _public(job)


@app.get("/api/jobs")
def list_jobs():
    return db.list_jobs()


@app.get("/api/jobs/{job_id}")
def get_job(job_id: str):
    job = db.get_job(job_id)
    if not job:
        raise HTTPException(404, "Job tidak ditemukan.")
    return _public(job)


@app.delete("/api/jobs/{job_id}", status_code=204)
def delete_job(job_id: str):
    job = db.get_job(job_id)
    if not job:
        raise HTTPException(404, "Job tidak ditemukan.")
    if job["audio_path"]:
        Path(job["audio_path"]).unlink(missing_ok=True)
    db.delete_job(job_id)


@app.get("/api/jobs/{job_id}/download")
def download(job_id: str, format: str = Query("txt", pattern="^(txt|srt)$")):
    job = db.get_job(job_id)
    if not job:
        raise HTTPException(404, "Job tidak ditemukan.")
    if job["status"] != "done":
        raise HTTPException(409, "Transkripsi belum selesai.")
    body = (job["text"] or "") if format == "txt" else to_srt(job["segments"])
    fname = quote(f"{Path(job['filename']).stem}.{format}")
    return Response(body, media_type="text/plain; charset=utf-8",
                    headers={"Content-Disposition": f"attachment; filename*=UTF-8''{fname}"})


# Frontend statis (harus paling akhir agar tidak menimpa /api)
app.mount("/", StaticFiles(directory=settings.frontend_dir, html=True), name="frontend")
