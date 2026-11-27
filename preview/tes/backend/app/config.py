"""Semua konfigurasi dibaca dari environment variable."""
import os
from pathlib import Path


def _bool(name: str, default: bool) -> bool:
    return os.getenv(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


class Settings:
    data_dir = Path(os.getenv("DATA_DIR", "./data")).resolve()
    model_dir = os.getenv("MODEL_DIR", "./models")
    frontend_dir = Path(os.getenv("FRONTEND_DIR", Path(__file__).resolve().parents[2] / "frontend"))

    max_upload_mb = int(os.getenv("MAX_UPLOAD_MB", "100"))
    allowed_ext = tuple(os.getenv("ALLOWED_EXT", ".mp3,.mp4,.ogg").lower().split(","))
    delete_audio = _bool("DELETE_AUDIO_AFTER", True)

    model = os.getenv("WHISPER_MODEL", "small")        # tiny|base|small|medium|large-v3|...
    device = os.getenv("DEVICE", "auto")               # auto|cpu|cuda
    compute_type = os.getenv("COMPUTE_TYPE", "int8")   # int8 (CPU) | float16 (GPU)
    cpu_threads = int(os.getenv("CPU_THREADS", "0"))   # 0 = default CTranslate2
    beam_size = int(os.getenv("BEAM_SIZE", "5"))       # 1 = tercepat
    workers = int(os.getenv("WORKERS", "1"))           # jumlah job paralel

    @property
    def max_bytes(self) -> int:
        return self.max_upload_mb * 1024 * 1024

    @property
    def upload_dir(self) -> Path:
        return self.data_dir / "uploads"

    @property
    def db_path(self) -> Path:
        return self.data_dir / "jobs.db"


settings = Settings()
