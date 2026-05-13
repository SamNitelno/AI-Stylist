from datetime import datetime
from typing import Annotated, Any
from uuid import UUID

from app.core.db import get_async_session, session_factory
from app.models.models import TryOn
from fastapi import Depends
from loguru import logger
from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession


async def get_try_on_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    return TryOnRepository(db)


class TryOnRepository:
    def __init__(self, db: AsyncSession):
        self.db: AsyncSession = db

    async def create(self, user_id: UUID, items: list[Any]):
        try:
            try_on = TryOn(user_id=user_id, items=items, status="pending")
            self.db.add(try_on)
            await self.db.commit()
            await self.db.refresh(try_on)
            return try_on.id
        except Exception as e:
            await self.db.rollback()
            logger.error(f"Ошибка при попытке создать новую примерку: {e}")
            raise

    async def complete(self, id: UUID, result_url: str) -> None:
        try:
            stmt = (
                update(TryOn)
                .where(TryOn.id == id)
                .values(
                    result_url=result_url,
                    status="completed",
                    updated_at=datetime.now(),
                )
            )
            await self.db.execute(stmt)
            await self.db.commit()
        except Exception as e:
            await self.db.rollback()
            logger.error(f"Ошибка при попытке обновить статус: {e}")
            raise


async def complete(data: dict):
    async with session_factory() as session:
        repository = TryOnRepository(session)
        try:
            repository.complete(
                id=data["id"],
                result_url=data["result_url"],
            )
        except KeyError:
            logger.error(f"Получен неполный набор данных: {data}")
