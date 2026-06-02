from typing import Annotated
from uuid import UUID

from app.core.db import get_async_session
from app.core.repositories.items_repository import ItemsRepository
from app.core.repositories.outfits_repository import OutfitsRepository
from app.models.models import Item
from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession


async def get_items_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    repo = ItemsRepository(db)
    try:
        yield repo
        await db.commit()
    except Exception:
        await db.rollback()
        raise


async def get_outfits_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    repo = OutfitsRepository(db)
    try:
        yield repo
        await db.commit()
    except Exception:
        await db.rollback()
        raise


async def get_valid_item(
    repo: ItemsRepository, item_id: int, user_id: UUID
) -> Item:
    item = await repo.get_item(item_id)

    if item is None:
        raise HTTPException(status_code=404, detail="NOT_FOUND")

    if item.user_id != user_id:
        raise HTTPException(status_code=403, detail="FORBIDDEN")

    return item


async def get_valid_outfit(
    repo: OutfitsRepository, outfit_id: int, user_id: UUID
) -> Item:
    outfit = await repo.get_outfits(outfit_id)

    if outfit is None:
        raise HTTPException(status_code=404, detail="NOT_FOUND")

    if outfit.user_id != user_id:
        raise HTTPException(status_code=403, detail="FORBIDDEN")

    return outfit
