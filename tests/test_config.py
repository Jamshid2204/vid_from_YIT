"""Tests for application settings and database URL normalization."""

from bot.config import Settings


def test_database_url_normalization_from_plain_postgresql() -> None:
    """Plain postgresql:// and postgres:// URLs should normalize to psycopg for async and sync."""
    settings = Settings(
        _env_file=None,
        DATABASE_URL="postgresql://user:pass@ep-host.neon.tech/neondb?sslmode=require",
        SYNC_DATABASE_URL="",
    )
    assert (
        settings.async_database_url
        == "postgresql+psycopg://user:pass@ep-host.neon.tech/neondb?sslmode=require"
    )
    assert (
        settings.sync_database_url
        == "postgresql+psycopg://user:pass@ep-host.neon.tech/neondb?sslmode=require"
    )

    heroku_style = Settings(
        _env_file=None,
        DATABASE_URL="postgres://user:pass@localhost:5432/app",
        SYNC_DATABASE_URL="",
    )
    assert heroku_style.async_database_url == "postgresql+psycopg://user:pass@localhost:5432/app"
    assert heroku_style.sync_database_url == "postgresql+psycopg://user:pass@localhost:5432/app"


def test_sync_database_url_derived_from_asyncpg_and_explicit_override() -> None:
    """asyncpg URLs should derive a psycopg sync URL unless SYNC_DATABASE_URL is explicitly set."""
    derived = Settings(
        _env_file=None,
        DATABASE_URL="postgresql+asyncpg://user:pass@db:5432/video_downloader",
        SYNC_DATABASE_URL="",
    )
    assert derived.async_database_url == "postgresql+asyncpg://user:pass@db:5432/video_downloader"
    assert derived.sync_database_url == "postgresql+psycopg://user:pass@db:5432/video_downloader"

    explicit = Settings(
        _env_file=None,
        DATABASE_URL="postgresql+asyncpg://user:pass@db:5432/video_downloader",
        SYNC_DATABASE_URL="postgresql+psycopg://custom:pass@localhost:5432/custom",
    )
    assert explicit.sync_database_url == "postgresql+psycopg://custom:pass@localhost:5432/custom"
