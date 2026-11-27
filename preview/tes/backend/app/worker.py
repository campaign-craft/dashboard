"""Job queue in-process: queue.Queue + N thread worker. Job disimpan di SQLite, jadi
job yang tertunda saat restart dapat dilanjutkan (recover)."""
import json
import logging
import queue
import threading
import time
from pathlib import Path

from . import db
from .config import settings
from .transcriber import transcribe

log = logging.getLogger("worker")
_q: "queue.Queue[str]" = queue.Queue()


def enqueue(job_id: str) -> None:
    _q.put(job_id)


def start() -> None:
    for i in range(settings.workers):
        threading.Thread(target=_loop, name=f"worker-{i}", daemon=True).start()


def recover() -> None:
    """Antrikan ulang job yang belum selesai saat server mati."""
    for j in db.pending_jobs():
        if j["audio_path"] and Path(j["audio_path"]).exists():
            db.update_job(j["id"], status="queued", progress=0)
            enqueue(j["id"])
        else:
            db.update_job(j["id"], status="failed", error="File audio hilang saat server restart.",
                          finished_at=time.time())


def _loop() -> None:
    while True:
        job_id = _q.get()
        try:
            _process(job_id)
        except Exception:
            log.exception("Worker error pada job %s", job_id)
        finally:
            _q.task_done()


def _process(job_id: str) -> None:
    job = db.get_job(job_id)
    if not job or job["status"] != "queued":  # sudah dihapus user
        return
    path = Path(job["audio_path"])
    db.update_job(job_id, status="processing", progress=0, started_at=time.time())
    try:
        if not path.exists():
            raise RuntimeError("File audio tidak ditemukan di server.")
        last = [-1.0]

        def on_progress(p: float) -> None:
            p = round(p, 2)
            if p != last[0]:
                last[0] = p
                db.update_job(job_id, progress=p)

        res = transcribe(str(path), job["language"], on_progress)
        db.update_job(job_id, status="done", progress=1.0, text=res["text"],
                      segments=json.dumps(res["segments"], ensure_ascii=False),
                      detected_language=res["language"], duration=res["duration"],
                      error=None, finished_at=time.time())
    except Exception as e:
        log.warning("Job %s gagal: %s", job_id, e)
        db.update_job(job_id, status="failed", error=str(e)[:500], finished_at=time.time())
    finally:
        if settings.delete_audio:
            path.unlink(missing_ok=True)
