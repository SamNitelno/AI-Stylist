from collections.abc import AsyncGenerator
from typing import Annotated

from app.core.settings import settings
from app.models.models import Base, OAuthAccount, User
from fastapi import Depends
from fastapi_users_db_sqlalchemy import (
    SQLAlchemyUserDatabase,
)
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

engine = create_async_engine(
    settings.DATABASE_URL,
    # echo=True,
    # pool_size=5, max_overflow=10,
)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


async def create_db_and_tables() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session


async def get_user_db(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> SQLAlchemyUserDatabase:  # type: ignore
    yield SQLAlchemyUserDatabase(session, User, OAuthAccount)
