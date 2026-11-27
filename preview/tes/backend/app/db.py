"""Penyimpanan riwayat job (SQLite). Satu koneksi per operasi -> aman lintas thread."""
import json
import sqlite3
import time
from typing import Optional

from .config import settings

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id TEXT PRIMARY KEY,
    filename TEXT NOT NULL,
    size INTEGER NOT NULL,
    language TEXT NOT NULL,
    status TEXT NOT NULL,
    progress REAL NOT NULL DEFAULT 0,
    error TEXT,
    text TEXT,
    segments TEXT,
    detected_language TEXT,
    duration REAL,
    audio_path TEXT,
    created_at REAL NOT NULL,
    started_at REAL,
    finished_at REAL
);
CREATE INDEX IF NOT EXISTS idx_jobs_created ON jobs(created_at DESC);
"""

LIST_COLS = ("id, filename, size, language, status, progress, error, detected_language, "
             "duration, created_at, started_at, finished_at")
UPDATABLE = {"status", "progress", "error", "text", "segments", "detected_language",
             "duration", "started_at", "finished_at"}


def _conn() -> sqlite3.Connection:
    c = sqlite3.connect(settings.db_path, timeout=30)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA journal_mode=WAL")
    return c


def init() -> None:
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    with _conn() as c:
        c.executescript(SCHEMA)


def create_job(job_id: str, filename: str, size: int, language: str, audio_path: str) -> dict:
    with _conn() as c:
        c.execute(
            "INSERT INTO jobs (id, filename, size, language, status, progress, audio_path, created_at) "
            "VALUES (?, ?, ?, ?, 'queued', 0, ?, ?)",
            (job_id, filename, size, language, audio_path, time.time()),
        )
    return get_job(job_id)


def update_job(job_id: str, **fields) -> None:
    bad = set(fields) - UPDATABLE
    if bad:
        raise ValueError(f"Kolom tidak valid: {bad}")
    if "segments" in fields and not isinstance(fields["segments"], str):
        fields["segments"] = json.dumps(fields["segments"], ensure_ascii=False)
    cols = ", ".join(f"{k} = ?" for k in fields)
    with _conn() as c:
        c.execute(f"UPDATE jobs SET {cols} WHERE id = ?", (*fields.values(), job_id))


def get_job(job_id: str) -> Optional[dict]:
    with _conn() as c:
        row = c.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if not row:
        return None
    d = dict(row)
    d["segments"] = json.loads(d["segments"]) if d["segments"] else []
    return d


def list_jobs(limit: int = 200) -> list[dict]:
    with _conn() as c:
        rows = c.execute(f"SELECT {LIST_COLS} FROM jobs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
    return [dict(r) for r in rows]


def pending_jobs() -> list[dict]:
    with _conn() as c:
        rows = c.execute("SELECT id, audio_path FROM jobs WHERE status IN ('queued','processing') "
                         "ORDER BY created_at").fetchall()
    return [dict(r) for r in rows]


def delete_job(job_id: str) -> None:
    with _conn() as c:
        c.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
