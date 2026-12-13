"""Database CRUD operations for users, downloads, and statistics."""

from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.db.models import Download, DownloadStatus, User


@dataclass(frozen=True)
class BotStats:
    """Aggregated bot usage statistics."""

    users_count: int
    total_downloads: int
    done_downloads: int
    error_downloads: int


async def get_user_by_telegram_id(session: AsyncSession, telegram_id: int) -> User | None:
    """Fetch a user by their Telegram ID."""
    stmt = select(User).where(User.telegram_id == telegram_id)
    result = await session.execute(stmt)
    return result.scalar_one_or_none()


async def get_or_create_user(
    session: AsyncSession,
    telegram_id: int,
    username: str | None = None,
    language: str = "uz",
) -> tuple[User, bool]:
    """Fetch existing user or create a new one, returning ``(user, created)``."""
    user = await get_user_by_telegram_id(session, telegram_id)
    if user is not None:
        if username is not None and user.username != username:
            user.username = username
            await session.commit()
            await session.refresh(user)
        return user, False

    user = User(telegram_id=telegram_id, username=username, language=language)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user, True


async def update_user_language(
    session: AsyncSession,
    telegram_id: int,
    language: str,
) -> User | None:
    """Update preferred UI language for a user."""
    user = await get_user_by_telegram_id(session, telegram_id)
    if user is None:
        return None
    user.language = language
    await session.commit()
    await session.refresh(user)
    return user


async def create_download(
    session: AsyncSession,
    user_id: int,
    url: str,
    platform: str,
    status: str = DownloadStatus.PENDING,
) -> Download:
    """Insert a new download history row."""
    download = Download(
        user_id=user_id,
        url=url,
        platform=platform,
        status=status,
    )
    session.add(download)
    await session.commit()
    await session.refresh(download)
    return download


async def get_download_by_id(session: AsyncSession, download_id: int) -> Download | None:
    """Fetch a download record by primary key."""
    stmt = select(Download).where(Download.id == download_id)
    result = await session.execute(stmt)
    return result.scalar_one_or_none()


async def update_download_status(
    session: AsyncSession,
    download_id: int,
    status: str,
    file_size: int | None = None,
) -> Download | None:
    """Update status and optional file size on a download record."""
    download = await get_download_by_id(session, download_id)
    if download is None:
        return None
    download.status = status
    if file_size is not None:
        download.file_size = file_size
    await session.commit()
    await session.refresh(download)
    return download


async def count_user_downloads_today(session: AsyncSession, user_id: int) -> int:
    """Count non-error downloads created by a user since UTC midnight."""
    today_start = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
    stmt = select(func.count(Download.id)).where(
        Download.user_id == user_id,
        Download.created_at >= today_start,
        Download.status != DownloadStatus.ERROR,
    )
    result = await session.execute(stmt)
    return int(result.scalar_one() or 0)


async def get_bot_stats(session: AsyncSession) -> BotStats:
    """Compute summary counts for admin statistics."""
    users_count = int((await session.execute(select(func.count(User.id)))).scalar_one() or 0)
    total_downloads = int(
        (await session.execute(select(func.count(Download.id)))).scalar_one() or 0
    )
    done_downloads = int(
        (
            await session.execute(
                select(func.count(Download.id)).where(Download.status == DownloadStatus.DONE)
            )
        ).scalar_one()
        or 0
    )
    error_downloads = int(
        (
            await session.execute(
                select(func.count(Download.id)).where(Download.status == DownloadStatus.ERROR)
            )
        ).scalar_one()
        or 0
    )
    return BotStats(
        users_count=users_count,
        total_downloads=total_downloads,
        done_downloads=done_downloads,
        error_downloads=error_downloads,
    )
