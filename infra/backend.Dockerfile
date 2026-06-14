FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY ../backend/pyproject.toml /app/pyproject.toml

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir fastapi uvicorn[standard] \
    && pip install --no-cache-dir SQLAlchemy alembic psycopg[binary] redis \
    && pip install --no-cache-dir python-jose[cryptography] passlib pyotp \
    && pip install --no-cache-dir telethon httpx python-multipart

COPY ../backend /app

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host=0.0.0.0", "--port=8000"]

