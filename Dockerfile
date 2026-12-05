# Self-hosted image. Nothing here reaches a paid service.
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv

COPY requirements.txt ./
# CPU-only torch keeps the image small; sentence-transformers pulls torch in and
# the GPU wheels are not needed for local playbook embeddings.
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch \
 && pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /srv/data /srv/data/inbox
VOLUME ["/srv/data"]

EXPOSE 8000

# API + dashboard. The scheduler starts inside the app when SCHEDULER_ENABLED=true.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
