from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Database
    DATABASE_URL: str = "postgresql+psycopg://postgres:postgres@postgres:5432/teledrive"

    # Redis
    REDIS_URL: str = "redis://redis:6379/0"

    # JWT
    JWT_ISSUER: str = "teledrive"
    JWT_ACCESS_SECRET: str = "change-me-access"
    JWT_REFRESH_SECRET: str = "change-me-refresh"
    JWT_ACCESS_TTL_SECONDS: int = 15 * 60
    JWT_REFRESH_TTL_SECONDS: int = 30 * 24 * 60 * 60  # 30 days

    # OTP
    OTP_TTL_SECONDS: int = 5 * 60
    OTP_RATE_LIMIT_PER_MINUTE: int = 5

    # File metadata
    UPLOAD_MAX_FILE_SIZE_BYTES: int = 50 * 1024 * 1024  # 50MB


settings = Settings()
