from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated, Any
from uuid import UUID

from app.core.db import get_async_session
from app.models.models import TryOn
from fastapi import Depends
from loguru import logger
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession


async def get_try_on_repository(
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    repo = TryOnRepository(db)
    try:
        yield repo
    except Exception:
        await db.rollback()
        raise


class TryOnRepository:
    def __init__(self, db: AsyncSession):
        self.db: AsyncSession = db

    @classmethod
    @asynccontextmanager
    async def create_with_session(
        cls, session_factory
    ) -> AsyncIterator["TryOnRepository"]:
        """Альтернативный конструктор для использования вне FastAPI"""
        async with session_factory() as session:
            repo = cls(session)
            try:
                yield repo
                await session.commit()
            except Exception:
                await session.rollback()
                raise

    async def create(
        self, user_id: UUID, items: list[Any], user_image_url: str
    ):
        try:
            try_on = TryOn(
                user_id=user_id,
                items=items,
                status="pending",
                user_image_url=user_image_url,
            )
            self.db.add(try_on)
            await self.db.commit()
            await self.db.refresh(try_on)
            return try_on.id

        except IntegrityError as e:
            logger.error(
                f"Предоставлен неполный набор данных, проверьте значения nullable у полей: {e}"
            )
            raise

    async def complete(
        self,
        try_on_id: UUID,
        /,
        status: str,
        result_url: str | None = None,
        original_id: str | None = None,
    ) -> None:
        try:
            stmt = (
                update(TryOn)
                .where(TryOn.id == try_on_id)
                .values(
                    status=status,
                    result_url=result_url,
                    # original_id=original_id,
                )
            )
            await self.db.execute(stmt)
            await self.db.commit()

        except Exception as e:
            logger.error(f"Ошибка при попытке обновить статус: {e}")
            raise

    async def get_user_id(self, try_on_id: UUID) -> UUID:
        try:
            stmt = select(TryOn.user_id).where(TryOn.id == try_on_id)
            user_id = (await self.db.execute(stmt)).scalar_one_or_none()
        except Exception as e:
            logger.error(
                f"Ошибка при попытке получить пользователя по ID примерки: {e}"
            )

        if user_id is None:
            logger.error(
                f"Не удалось получить пользователя начавшего примерку: {try_on_id=}"
            )
            raise ValueError

        return UUID(str(user_id))

    async def get_history(
        self, user_id: UUID, limit: int, last_id: UUID
    ) -> list[TryOn]:
        try:
            stmt = select(TryOn).where(TryOn.user_id == user_id)

            if last_id:
                last_id_updated_at = (
                    await self.db.execute(
                        select(TryOn.updated_at).where(TryOn.id == last_id)
                    )
                ).scalar()

                stmt.where(TryOn.updated_at < last_id_updated_at)

            try_on_list = (
                (await self.db.execute(stmt.limit(limit))).scalars().all()
            )

            return try_on_list if try_on_list else []
        except Exception as e:
            logger.error(f"Ошибка при попытке получить историю примерок: {e}")
