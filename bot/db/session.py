"""Database engine and session factories for async bot and sync worker."""

from collections.abc import AsyncGenerator
from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import Session, sessionmaker

from bot.config import get_settings


@lru_cache
def get_async_engine() -> AsyncEngine:
    """Return cached async SQLAlchemy engine."""
    settings = get_settings()
    return create_async_engine(settings.async_database_url, pool_pre_ping=True)


@lru_cache
def get_async_session_factory() -> async_sessionmaker[AsyncSession]:
    """Return cached async session maker."""
    return async_sessionmaker(get_async_engine(), expire_on_commit=False)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield an async database session."""
    session_factory = get_async_session_factory()
    async with session_factory() as session:
        yield session


@lru_cache
def get_sync_engine() -> Engine:
    """Return cached synchronous SQLAlchemy engine for Celery workers."""
    settings = get_settings()
    return create_engine(settings.sync_database_url, pool_pre_ping=True)


@lru_cache
def get_sync_session_factory() -> sessionmaker[Session]:
    """Return cached sync session maker for Celery workers."""
    return sessionmaker(get_sync_engine(), expire_on_commit=False)
