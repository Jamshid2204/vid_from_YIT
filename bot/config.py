"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from `.env` and environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    BOT_TOKEN: str = ""
    ADMIN_IDS: list[int] = Field(default_factory=list)

    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/video_downloader"
    SYNC_DATABASE_URL: str = ""

    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/1"

    DOWNLOAD_DIR: Path = Path("/tmp/downloads")
    MAX_TELEGRAM_FILE_SIZE_MB: int = 50
    CLEANUP_MAX_AGE_SECONDS: int = 3600

    SENTRY_DSN: str = ""
    REQUIRED_CHANNEL: str = ""
    FREE_DAILY_LIMIT: int = 10

    @field_validator("ADMIN_IDS", mode="before")
    @classmethod
    def parse_admin_ids(cls, value: object) -> list[int]:
        """Parse comma-separated admin IDs or integers into a list of ints."""
        if value is None or value == "":
            return []
        if isinstance(value, int):
            return [value]
        if isinstance(value, str):
            return [int(item.strip()) for item in value.split(",") if item.strip()]
        if isinstance(value, list):
            return [int(item) for item in value]
        raise ValueError("ADMIN_IDS must be a list of integers or comma-separated string")

    @property
    def max_telegram_file_size_bytes(self) -> int:
        """Return the maximum allowed Telegram file size in bytes."""
        return self.MAX_TELEGRAM_FILE_SIZE_MB * 1024 * 1024

    @property
    def async_database_url(self) -> str:
        """Return an async-capable SQLAlchemy URL derived from ``DATABASE_URL``."""
        return _normalize_async_db_url(self.DATABASE_URL)

    @property
    def sync_database_url(self) -> str:
        """Return a sync SQLAlchemy URL for Alembic and Celery workers."""
        raw = self.SYNC_DATABASE_URL.strip() or self.DATABASE_URL
        return _normalize_sync_db_url(raw)


def _normalize_async_db_url(url: str) -> str:
    cleaned = url.strip()
    if cleaned.startswith("postgres://"):
        return "postgresql+psycopg://" + cleaned.removeprefix("postgres://")
    if cleaned.startswith("postgresql://"):
        return "postgresql+psycopg://" + cleaned.removeprefix("postgresql://")
    return cleaned


def _normalize_sync_db_url(url: str) -> str:
    cleaned = url.strip()
    if cleaned.startswith("postgres://"):
        return "postgresql+psycopg://" + cleaned.removeprefix("postgres://")
    if cleaned.startswith("postgresql://"):
        return "postgresql+psycopg://" + cleaned.removeprefix("postgresql://")
    if cleaned.startswith("postgresql+asyncpg://"):
        return "postgresql+psycopg://" + cleaned.removeprefix("postgresql+asyncpg://")
    if cleaned.startswith("sqlite+aiosqlite://"):
        return "sqlite://" + cleaned.removeprefix("sqlite+aiosqlite://")
    return cleaned


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings instance."""
    return Settings()
