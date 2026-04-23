from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import Source


async def create_source(name: str, db: AsyncSession) -> int:
    source = (
        await db.execute(select(Source).where(Source.name == name))
    ).scalar_one_or_none()
    if source:
        return source.id

    source = Source(name=name)
    db.add(source)
    await db.commit()
    await db.refresh(source)
    return source.id
