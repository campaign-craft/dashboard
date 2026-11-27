FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 \
    DATA_DIR=/data MODEL_DIR=/models
WORKDIR /app

COPY backend/requirements.txt backend/requirements.txt
RUN pip install --no-cache-dir -r backend/requirements.txt

# Opsional: unduh model saat build. Contoh: --build-arg PRELOAD_MODEL=small
# Jika kosong, model diunduh otomatis saat job pertama dan disimpan di volume /models.
ARG PRELOAD_MODEL=""
RUN if [ -n "$PRELOAD_MODEL" ]; then \
      python -c "from faster_whisper import WhisperModel; WhisperModel('${PRELOAD_MODEL}', device='cpu', compute_type='int8', download_root='/models')"; \
    fi

COPY backend backend
COPY frontend frontend
WORKDIR /app/backend

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s CMD python -c "import urllib.request as u; u.urlopen('http://localhost:8000/api/config')"
# Harus 1 proses: antrean job & model hidup di memori proses ini.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
