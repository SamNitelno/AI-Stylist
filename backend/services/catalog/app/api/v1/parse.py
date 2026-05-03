from typing import Annotated

from app.core.db import get_async_session
from app.parser.catalog import WBParseCatalog
from app.parser.repository import ProductRepository
from app.parser.utils import create_source
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

parse_router = APIRouter()


@parse_router.post("/wb")
async def parse(
    search_phrase: str,
    page_start: int,
    page_end: int,
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    source_id = await create_source("Wildberries", db)
    repository = ProductRepository(db, source_id)
    catalog = WBParseCatalog(search_phrase, price_descending=True)

    for products in catalog.parse(
        ranges=1, page_start=page_start, page_end=page_end
    ):
        await repository.save(products)

    return {"status": "Завершено"}
