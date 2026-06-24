from app.core.db import AsyncSession
from app.models.models import EntityType, Favorites, User
from sqlalchemy import delete, select


class FavoritesRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def add(
        self, user: User, entity_type: EntityType, entity_id: str
    ) -> None:
        self.db.add(
            Favorites(
                user_id=user.id,
                entity_type=entity_type.value,
                entity_id=entity_id,
            ),
        )

    async def get(self, user: User, entity_type: EntityType) -> list[str]:
        return (
            (
                await self.db.execute(
                    select(Favorites.entity_id).where(
                        Favorites.entity_type == entity_type.value
                        and Favorites.user_id == user.id
                    ),
                )
            )
            .scalars()
            .all()
        )

    async def delete(
        self, user: User, entity_type: EntityType, entity_id: str
    ) -> None:
        await self.db.execute(
            delete(Favorites).where(
                Favorites.user_id == user.id
                and Favorites.entity_type == entity_type
                and Favorites.entity_id == entity_id,
            )
        )
