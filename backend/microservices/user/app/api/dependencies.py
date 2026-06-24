from typing import Annotated

from app.core.db import get_async_session
from app.core.repositories.favorites import FavoritesRepository
from app.core.repositories.profile import ProfileRepository
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession


async def get_favorites_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    repo = FavoritesRepository(db)
    try:
        yield repo
        await db.commit()
    except Exception:
        await db.rollback()
        raise


async def get_profile_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    repo = ProfileRepository(db)
    try:
        yield repo
        await db.commit()
    except Exception:
        await db.rollback()
        raise
