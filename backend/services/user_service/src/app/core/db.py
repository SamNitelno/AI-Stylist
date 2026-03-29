import os
from collections.abc import AsyncGenerator
from typing import Annotated

from app.models.models import Base, OAuthAccount, User
from dotenv import load_dotenv
from fastapi import Depends
from fastapi_users_db_sqlalchemy import (
    SQLAlchemyUserDatabase,
)
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError("Не указан адрес базы данных")

engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    # pool_size=5, max_overflow=10,
)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


async def create_db_and_tables() -> None:
    # Если не нужен автоматический commit - engine.connect()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

        """
        result = conn.execute(text("SQL запрос"))
        result.all(), result.first(), result.one()
        все методы возвращают кортеж """


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session


async def get_user_db(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> SQLAlchemyUserDatabase:  # type: ignore
    yield SQLAlchemyUserDatabase(session, User, OAuthAccount)
