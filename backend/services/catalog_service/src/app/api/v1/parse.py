from typing import Annotated

from app.core.db import get_async_session
from app.models.models import BaseItem, Brand, Category
from app.parser.catalog import WBParseCatalog, WBProduct
from fastapi import APIRouter, Depends
from loguru import logger
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

parse_router = APIRouter()


async def get_or_create_brands_bulk(
    names: list[str], db: AsyncSession
) -> dict[str, int]:
    if not names:
        return {}

    result = await db.execute(select(Brand).where(Brand.name.in_(names)))
    brands = result.scalars().all()
    brands_map = {brand.name: brand.id for brand in brands}

    missing_names = set(names) - set(brands_map.keys())

    if missing_names:
        new_brands = [Brand(name=name) for name in missing_names]
        db.add_all(new_brands)
        await db.flush()

        for brand in new_brands:
            brands_map[brand.name] = brand.id

    return brands_map


async def get_or_create_categories_bulk(
    names: list[str], db: AsyncSession
) -> dict[str, int]:
    if not names:
        return {}

    result = await db.execute(select(Category).where(Category.name.in_(names)))
    categories = result.scalars().all()
    categories_map = {category.name: category.id for category in categories}

    missing_names = set(names) - set(categories_map.keys())

    if missing_names:
        new_categories = [Category(name=name) for name in missing_names]
        db.add_all(new_categories)
        await db.flush()

        for category in new_categories:
            categories_map[category.name] = category.id

    return categories_map


async def save_wb_products_in_db(products: list[WBProduct], db: AsyncSession):
    brand_names = {p.brand for p in products if p.brand}
    category_names = {p.category for p in products if p.category}

    brands_map = await get_or_create_brands_bulk(list(brand_names), db)
    categories_map = await get_or_create_categories_bulk(
        list(category_names), db
    )

    base_items_to_add = []
    for product in products:
        new_item = BaseItem(
            name=product.name,
            original_id=product.root_id,
            brand_id=brands_map.get(product.brand),
            category_id=categories_map.get(product.category),
        )
        base_items_to_add.append(new_item)

    if base_items_to_add:
        stmt = insert(BaseItem).values(
            [
                {
                    "name": item.name,
                    "original_id": item.original_id,
                    "brand_id": item.brand_id,
                    "category_id": item.category_id,
                }
                for item in base_items_to_add
            ]
        )
        stmt = stmt.on_conflict_do_nothing(index_elements=["original_id"])
        await db.execute(stmt)
        await db.commit()


@parse_router.post("/wb")
async def parse(
    search_phrase: str,
    page_start: int,
    page_end: int,
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    catalog = WBParseCatalog(search_phrase)

    for products in catalog.parse(
        ranges=1, page_start=page_start, page_end=page_end
    ):
        await save_wb_products_in_db(products, db)

    return {"status": "Завершено"}


# async def get_or_create_brands_bulk(
#     names: list[str],
#     db: AsyncSession
# ) -> dict[str, int]:
#     if not names:
#         return {}

#     brands_map = {}

#     for name in names:
#         temp_brand = Brand(name=name)
#         merged_brand = await db.merge(temp_brand)
#         brands_map[name] = merged_brand.id

#     await db.flush()

#     for name, brand_id in brands_map.items():
#         if brand_id is None:
#             result = await db.execute(
#                 select(Brand).where(Brand.name == name)
#             )
#             brand = result.scalar_one_or_none()
#             if brand:
#                 brands_map[name] = brand.id

#     return brands_map


# async def get_or_create_categories_bulk(
#     names: list[str],
#     db: AsyncSession
# ) -> dict[str, int]:
#     if not names:
#         return {}

#     categories_map = {}

#     for name in names:
#         temp_category = Category(name=name)
#         merged_category = await db.merge(temp_category)
#         categories_map[name] = merged_category.id

#     await db.flush()

#     for name, category_id in categories_map.items():
#         if category_id is None:
#             result = await db.execute(
#                 select(Category).where(Category.name == name)
#             )
#             category = result.scalar_one_or_none()
#             if category:
#                 categories_map[name] = category.id

#     return categories_map


# async def save_wb_products_in_db(
#     products: list[WBProduct],
#     session_factory: async_sessionmaker
# ):
#     async with session_factory() as db:
#         try:
#             brand_names = {p.brand for p in products if p.brand}
#             category_names = {p.category for p in products if p.category}

#             brands_map = await get_or_create_brands_bulk(list(brand_names), db)
#             categories_map = await get_or_create_categories_bulk(list(category_names), db)

#             root_ids = [p.root_id for p in products]
#             result = await db.execute(
#                 select(BaseItem.original_id).where(BaseItem.original_id.in_(root_ids))
#             )
#             existing_ids = set(result.scalars().all())

#             base_items_to_add = []
#             for product in products:
#                 if product.root_id not in existing_ids:
#                     new_item = BaseItem(
#                         name=product.name,
#                         original_id=product.root_id,
#                         brand_id=brands_map.get(product.brand),
#                         category_id=categories_map.get(product.category),
#                     )
#                     base_items_to_add.append(new_item)

#             if base_items_to_add:
#                 db.add_all(base_items_to_add)
#                 await db.commit()
#             else:
#                 await db.commit()

#         except Exception as e:
#             await db.rollback()
#             raise e


# @parse_router.post("/wb")
# async def parse(search_phrase: str, page_start: int, page_end: int):
#     catalog = WBParseCatalog(search_phrase)

#     semaphore = asyncio.Semaphore(5)

#     async def process_products(products):
#         async with semaphore:
#             await save_wb_products_in_db(products, session_factory)

#     tasks = []
#     for products in catalog.parse(
#         ranges=1,
#         page_start=page_start,
#         page_end=page_end
#     ):
#         task = asyncio.create_task(process_products(products))
#         tasks.append(task)

#     results = await asyncio.gather(*tasks, return_exceptions=True)

#     error_count = 0
#     for i, result in enumerate(results):
#         if isinstance(result, Exception):
#             logger.error(f"Задача {i} провалилась: {result}")
#             error_count += 1

#     return {
#         "status": "Завершено",
#         "tasks_count": len(tasks),
#         "error_count": error_count,
#     }
