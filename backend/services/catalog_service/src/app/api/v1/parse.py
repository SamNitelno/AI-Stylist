import asyncio
from typing import Annotated

from app.core.db import get_async_session
from app.models.models import BaseItem, ItemVariant
from app.parser.catalog import WBParseCatalog, WBProduct
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

parse_router = APIRouter()

# db: Annotated[AsyncSession, Depends(get_async_session)]


async def save_wb(products: list[WBProduct]):
    db = get_async_session()

    base_items: list[BaseItem] = []

    for product in products:
        base_items.append(
            BaseItem(
                name=product.name,
                source_id=product.root_id,
                #category_id=
                #brand_id=
            )
        )

    await db.add_all(base_items)


@parse_router.post("/wb")
async def parse(search_phrase: str):
    catalog = WBParseCatalog(search_phrase)
    for products in catalog.parse(ranges=1, page_start=1, page_end=5):
        asyncio.create_task(save_wb(products))
