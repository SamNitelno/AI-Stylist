from datetime import datetime
from uuid import UUID

from app.models.models import Item
from app.schemas.items import ItemPost
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class ItemsRepository:
    def __init__(self, db: AsyncSession):
        self.db: AsyncSession = db

    async def create(self, item: ItemPost, user_id: UUID) -> Item:
        new_item = Item(
            user_id=user_id,
            name=item.name,
            description=item.description,
            colors=item.colors,
            gender=item.gender.value.upper(),
            body_part=item.body_part.value.upper(),
        )
        self.db.add(new_item)
        await self.db.flush()
        await self.db.refresh(new_item)
        return new_item

    async def get_items(
        self,
        user_id: UUID,
        limit: int,
        datetime_limit: datetime | None = None,
    ) -> list[Item]:
        stmt = select(Item).where(Item.user_id == user_id)

        if datetime_limit:
            stmt = stmt.where(Item.updated_at < datetime_limit)

        items = (
            (
                await self.db.execute(
                    stmt.order_by(Item.updated_at).limit(limit)
                )
            )
            .scalars()
            .all()
        )
        return items

    async def get_item(self, item_id: int) -> Item | None:
        item = (
            await self.db.execute(select(Item).where(Item.id == item_id))
        ).scalar_one_or_none()
        return item

    async def delete(self, item: Item) -> None:
        await self.db.delete(item)
