from datetime import datetime
from uuid import UUID

from app.models.models import Outfit
from app.schemas.outfits import OutfitPost
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class OutfitsRepository:
    def __init__(self, db: AsyncSession):
        self.db: AsyncSession = db

    async def create(self, outfit: OutfitPost, user_id: UUID) -> Outfit:
        new_outfit = Outfit(
            author_id=user_id,
            name=outfit.name,
            is_public=outfit.is_public,
            items=[item.model_dump() for item in outfit.items],
            tags=outfit.tags,
        )
        self.db.add(new_outfit)
        await self.db.flush()
        await self.db.refresh(new_outfit)
        return new_outfit

    async def get_outfits(
        self,
        user_id: UUID,
        limit: int,
        datetime_limit: datetime | None = None,
    ) -> list[Outfit]:
        stmt = select(Outfit).where(Outfit.author_id == user_id)

        if datetime_limit:
            stmt = stmt.where(Outfit.updated_at < datetime_limit)

        outfits = (
            (
                await self.db.execute(
                    stmt.order_by(Outfit.updated_at).limit(limit)
                )
            )
            .scalars()
            .all()
        )
        return outfits

    async def get_outfit(self, outfit_id: int) -> Outfit | None:
        outfit = (
            await self.db.execute(select(Outfit).where(Outfit.id == outfit_id))
        ).scalar_one_or_none()
        return outfit

    async def delete(self, outfit: Outfit) -> None:
        await self.db.delete(outfit)
