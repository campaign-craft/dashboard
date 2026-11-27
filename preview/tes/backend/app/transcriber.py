"""Pembungkus faster-whisper. Model dimuat lazy (saat job pertama) dan dipakai bersama."""
import threading
from typing import Callable

from .config import settings

_model = None
_lock = threading.Lock()


def get_model():
    global _model
    with _lock:
        if _model is None:
            try:
                from faster_whisper import WhisperModel
                _model = WhisperModel(
                    settings.model,
                    device=settings.device,
                    compute_type=settings.compute_type,
                    cpu_threads=settings.cpu_threads,
                    download_root=settings.model_dir,
                )
            except Exception as e:  # download gagal, RAM kurang, CUDA tidak ada, dll.
                raise RuntimeError(f"Gagal memuat model Whisper '{settings.model}': {e}") from e
        return _model


def transcribe(path: str, language: str, on_progress: Callable[[float], None]) -> dict:
    model = get_model()
    try:
        segments, info = model.transcribe(
            path,
            language=None if language == "auto" else language,
            beam_size=settings.beam_size,
            vad_filter=True,  # lewati bagian hening -> lebih cepat & mengurangi halusinasi
        )
        total = info.duration or 0
        out = []
        for s in segments:  # generator: decoding sebenarnya terjadi di sini
            out.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()})
            if total:
                on_progress(min(s.end / total, 0.99))
    except Exception as e:
        raise RuntimeError(f"File tidak dapat diproses (rusak atau tidak berisi audio): {e}") from e

    return {
        "segments": out,
        "text": "\n".join(s["text"] for s in out if s["text"]),
        "language": info.language,
        "duration": info.duration,
    }


def to_srt(segments: list[dict]) -> str:
    def ts(sec: float) -> str:
        ms = int(round(sec * 1000))
        h, ms = divmod(ms, 3_600_000)
        m, ms = divmod(ms, 60_000)
        s, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    blocks = [f"{i}\n{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}\n"
              for i, s in enumerate((s for s in segments if s["text"]), 1)]
    return "\n".join(blocks)
