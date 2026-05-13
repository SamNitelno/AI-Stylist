from collections.abc import AsyncGenerator

from app.core.settings import settings
from app.models.models import Base

# from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

# async def create_schema():
#     async with engine.begin() as conn:
#         await conn.execute(text("CREATE SCHEMA IF NOT EXISTS generation"))


engine = create_async_engine(url=settings.DATABASE_URL)
session_factory = async_sessionmaker(engine, expire_on_commit=False)


async def create_db_and_tables() -> None:
    # await create_schema()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with session_factory() as session:
        yield session
