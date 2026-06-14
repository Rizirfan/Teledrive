FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (for psycopg2 is not needed due to psycopg[binary])
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install deps
COPY pyproject.toml /app/pyproject.toml
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir 'fastapi' \
    && pip install --no-cache-dir 'uvicorn[standard]' \
    && pip install --no-cache-dir SQLAlchemy alembic psycopg[binary] redis python-jose[cryptography] passlib pyotp telethon httpx python-multipart

# Copy source
COPY . /app

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host=0.0.0.0", "--port=8000"]

