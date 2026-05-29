from typing import Annotated
from uuid import UUID

from app.core.db import get_async_session
from app.models.models import Item
from app.schemas.items import ItemPost
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession


async def get_items_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    repo = ItemsRepository(db)
    try:
        yield repo
    except Exception:
        await db.rollback()
        raise


class ItemsRepository:
    def __init__(self, db: AsyncSession):
        self.db: AsyncSession = db

    def create(self, user_id: UUID, item: ItemPost):
        new_item = Item(
            user_id=user_id,
            name=item.name,
            description=item.description,
            colors=item.colors,
            gender=item.gender.value,
            body_part=item.body_part.value,
        )
        self.db.add(new_item)
