"""Tests for async database CRUD operations."""

from sqlalchemy.ext.asyncio import AsyncSession

from bot.db import crud
from bot.db.models import DownloadStatus


async def test_get_or_create_user_and_update_language(db_session: AsyncSession) -> None:
    """Users should be created once, retrieved idempotently, and support language updates."""
    user, created = await crud.get_or_create_user(
        db_session, telegram_id=1001, username="ali", language="uz"
    )
    assert created is True
    assert user.telegram_id == 1001
    assert user.language == "uz"

    same_user, created_again = await crud.get_or_create_user(
        db_session, telegram_id=1001, username="ali_new"
    )
    assert created_again is False
    assert same_user.id == user.id
    assert same_user.username == "ali_new"

    updated = await crud.update_user_language(db_session, telegram_id=1001, language="en")
    assert updated is not None
    assert updated.language == "en"


async def test_download_lifecycle_and_stats(db_session: AsyncSession) -> None:
    """Downloads should track status, size, daily counts, and global statistics."""
    user, _ = await crud.get_or_create_user(db_session, telegram_id=2002, username="vali")

    dl1 = await crud.create_download(
        db_session,
        user_id=user.id,
        url="https://youtu.be/abc123",
        platform="youtube",
    )
    dl2 = await crud.create_download(
        db_session,
        user_id=user.id,
        url="https://vm.tiktok.com/xyz/",
        platform="tiktok",
    )

    await crud.update_download_status(db_session, dl1.id, DownloadStatus.DONE, file_size=1_024_000)
    await crud.update_download_status(db_session, dl2.id, DownloadStatus.ERROR)

    today_count = await crud.count_user_downloads_today(db_session, user.id)
    assert today_count == 1  # Error downloads do not count against daily limit

    stats = await crud.get_bot_stats(db_session)
    assert stats.users_count == 1
    assert stats.total_downloads == 2
    assert stats.done_downloads == 1
    assert stats.error_downloads == 1
