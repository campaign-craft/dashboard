# Transkrip Audio (faster-whisper + FastAPI)

Web app untuk mentranskripsi MP3/MP4/OGG secara batch. Upload → antre → proses di background → lihat/unduh `.txt` & `.srt`. Riwayat tersimpan di SQLite.

## Arsitektur

```
Browser (vanilla JS) ──HTTP──> FastAPI ──> SQLite (riwayat + hasil)
                                  │
                                  └─> queue.Queue ──> N worker thread ──> faster-whisper (lokal)
```
- **FastAPI**: async, streaming upload, validasi sederhana, otomatis menyajikan frontend statis → satu container.
- **Worker**: thread pool in-process. Job tersimpan di SQLite sehingga job tertunda diantrekan ulang saat restart.
- **Frontend**: satu file HTML (tanpa build step).
- **Video MP4**: dibaca langsung oleh PyAV bawaan faster-whisper, tidak perlu ffmpeg terpisah.

### Trade-off job queue
| Opsi | Kelebihan | Kekurangan |
|---|---|---|
| **Thread + queue (dipakai)** | Nol dependensi, 1 container, cukup untuk MVP | Hanya 1 mesin; scaling horizontal tidak bisa |
| FastAPI BackgroundTasks | Paling sederhana | Tanpa antrean/pembatasan konkurensi → server bisa hang; job hilang saat restart |
| Celery + Redis | Scalable, retry, banyak worker/mesin | Tambah Redis + proses worker, lebih kompleks |

`WORKERS=1` default karena satu job Whisper sudah memakai semua core CPU. Banyak file → mengantre, bukan membebani server.

## Menjalankan

### Docker (disarankan)
```bash
cp .env.example .env          # opsional
docker compose up --build -d
# buka http://localhost:8000
```
Model diunduh saat job pertama (disimpan di volume `models`). Untuk mengunduh saat build: `PRELOAD_MODEL=small docker compose build`.

### Lokal tanpa Docker
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
cd backend && uvicorn app.main:app --port 8000
```

## Rekomendasi model
| Hardware | Model | Compute | Catatan |
|---|---|---|---|
| CPU 2–4 core, RAM 4 GB | `base` / `small` | `int8` | `small` cukup akurat untuk Indonesia/Inggris; ±1–2x durasi audio |
| CPU 8+ core, RAM 8 GB+ | `small` / `medium` | `int8` | `medium` lebih akurat, lebih lambat |
| GPU ≥ 6 GB VRAM | `large-v3-turbo` | `float16` | Sangat cepat |
| GPU ≥ 10 GB VRAM | `large-v3` | `float16` | Akurasi tertinggi |

`tiny`/`base` kurang akurat untuk bahasa Indonesia. Set `BEAM_SIZE=1` untuk percepatan.

### Mode GPU
Ganti base image di `Dockerfile` ke `nvidia/cuda:12.x-cudnn-runtime-ubuntu22.04` (lalu install Python), jalankan dengan NVIDIA Container Toolkit (`deploy.resources.reservations.devices` di compose), dan set `DEVICE=cuda`, `COMPUTE_TYPE=float16`.

## Konfigurasi (env)
`WHISPER_MODEL`, `DEVICE`, `COMPUTE_TYPE`, `BEAM_SIZE`, `CPU_THREADS`, `WORKERS`, `MAX_UPLOAD_MB`, `ALLOWED_EXT`, `DELETE_AUDIO_AFTER`.

## API
| Method | Endpoint | Fungsi |
|---|---|---|
| POST | `/api/transcribe` | multipart `file` + `language` (`auto`/`id`/`en`) → 202 + job |
| GET | `/api/jobs` | daftar riwayat |
| GET | `/api/jobs/{id}` | status, progress, teks, segmen |
| GET | `/api/jobs/{id}/download?format=txt\|srt` | unduh hasil |
| DELETE | `/api/jobs/{id}` | hapus job + file |

## Penanganan error
Format/ukuran ditolak (415/413/400), file korup atau tanpa audio → job `failed` dengan pesan jelas, model gagal dimuat (unduh/RAM/CUDA) → job `failed` dan dicoba lagi pada job berikutnya, server restart → job tertunda diantrekan ulang.

## Limitasi & pengembangan lanjutan
- Satu instance saja (antrean di memori). Untuk scale-out: Celery/RQ + Redis atau Postgres.
- Belum ada autentikasi/multi-user; riwayat dibagi untuk semua pengunjung. Tambahkan auth sebelum dipublikasikan.
- Tidak ada tombol retry/cancel untuk job yang sedang diproses.
- Validasi tipe hanya berdasarkan ekstensi; kegagalan decode ditangkap saat proses.
- Ide: speaker diarization (pyannote), word-level timestamps, format `.vtt`/`.docx`, ringkasan via LLM, auto-hapus riwayat lama, notifikasi webhook, SSE/WebSocket sebagai ganti polling.
