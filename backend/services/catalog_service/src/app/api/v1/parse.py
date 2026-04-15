from time import perf_counter
from typing import Annotated

from app.core.db import get_async_session
from app.models.models import BaseItem, Brand, Category, ItemVariant, Source
from app.parser.catalog import WBParseCatalog, WBProduct
from fastapi import APIRouter, Depends
from loguru import logger
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

parse_router = APIRouter()

# logger.remove()


async def get_or_create_brands_bulk(
    names: list[str], db: AsyncSession
) -> dict[str, int]:
    logger.info("Начинаю получение брендов")
    time_start = perf_counter()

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

    time_end = perf_counter()
    logger.info(f"Завершил получение брендов {time_end - time_start}s")

    return brands_map


async def get_or_create_categories_bulk(
    names: list[str], db: AsyncSession
) -> dict[str, int]:

    logger.info("Начинаю получение категорий")
    time_start = perf_counter()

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

    time_end = perf_counter()
    logger.info(f"Завершил получение категорий {time_end - time_start}s")

    return categories_map


async def create_source(name: str, db: AsyncSession):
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


async def get_existing_base_items(
    products: list[WBProduct], source_id: int, db: AsyncSession
):
    logger.info("Начали получение существующих карточек товаров")
    time_start = perf_counter()

    original_ids = [p.root_id for p in products]
    select_existing = select(BaseItem.id, BaseItem.original_id).where(
        BaseItem.original_id.in_(original_ids), BaseItem.source_id == source_id
    )
    existing_result = await db.execute(select_existing)

    ids_map = {
        original_id: base_item_id
        for base_item_id, original_id in existing_result.fetchall()
    }

    logger.info(f"Всего существующих: {len(ids_map)}")

    time_end = perf_counter()
    logger.info(
        f"Получение существующих карточек товаров завершено за {time_end - time_start}s"
    )

    return ids_map


async def add_base_items(
    new_products: list[WBProduct], source_id, db: AsyncSession
):

    logger.info("Начали сохранение карточек товаров")
    time_start = perf_counter()

    logger.info(f"Всего будет добавлено новых товары: {len(new_products)}")

    logger.info("Получаем бренды и категории присутствующие в карточках")
    brand_names = {p.brand for p in new_products if p.brand}
    category_names = {p.category for p in new_products if p.category}

    brands_map = await get_or_create_brands_bulk(list(brand_names), db)
    categories_map = await get_or_create_categories_bulk(
        list(category_names), db
    )

    stmt = (
        insert(BaseItem)
        .values(
            [
                {
                    "name": product.name,
                    "original_id": product.root_id,
                    "brand_id": brands_map.get(product.brand),
                    "category_id": categories_map.get(product.category),
                    "source_id": source_id,
                }
                for product in new_products
            ]
        )
        .on_conflict_do_nothing(index_elements=["original_id", "source_id"])
        .returning(BaseItem.id, BaseItem.original_id)
    )
    result = await db.execute(stmt)

    time_end = perf_counter()
    logger.info(
        f"Сохранение карточек товаров завершено за {time_end - time_start}s"
    )
    return result


async def add_or_update_variants(
    new_variants: list[WBProduct], ids_map, db: AsyncSession
):

    logger.info("Начали добавление вариантов товара")
    time_start = perf_counter()

    variants_values = []

    for variant in new_variants:
        base_item_id = ids_map.get(variant.root_id)
        if base_item_id:  # Должно всегда быть True
            variants_values.append(
                {
                    "base_item_id": base_item_id,
                    "sizes": {},
                    "article": variant.article,
                    "colors": variant.colors,
                    "price": variant.price,
                    "image_urls": variant.image_urls,
                    "is_available": variant.is_available,
                }
            )
        else:
            raise ValueError("base_item_id не должен быть None")

    if variants_values:
        stmt = insert(ItemVariant).values(variants_values)
        stmt = stmt.on_conflict_do_update(
            index_elements=["article", "base_item_id"],
            set_={
                "price": stmt.excluded.price,
                "is_available": stmt.excluded.is_available,
                "colors": stmt.excluded.colors,
                "image_urls": stmt.excluded.image_urls,
            },
        )
        await db.execute(stmt)

    time_end = perf_counter()
    logger.info(
        f"Сохранение вариантов товаров завершено за {time_end - time_start}s"
    )


async def save_wb_products_in_db(
    products: list[WBProduct], source_id: int, db: AsyncSession
):
    logger.info(f"Начинаю сохранение {len(products)} товаров")

    # Получаем словарь {original_id:base_item_id} существующих в БД товары
    ids_map = await get_existing_base_items(products, source_id, db)

    # Определяем каких товаров еще нет в БД
    existing_original_ids = set(ids_map.keys())
    new_products = [
        p for p in products if p.root_id not in existing_original_ids
    ]

    # Вставляем новые товары и получаем их ID
    if new_products:
        result = await add_base_items(
            new_products=new_products,
            source_id=source_id,
            db=db,
        )

        # Добавляем новые ID в маппинг
        for base_item_id, original_id in result.fetchall():
            ids_map[original_id] = base_item_id

    # Теперь все товары имеют ID в ids_map
    # Вставляем или обновляем варианты товаров для всех товаров
    await add_or_update_variants(
        new_variants=products,
        ids_map=ids_map,
        db=db,
    )

    await db.commit()


@parse_router.post("/wb")
async def parse(
    search_phrase: str,
    page_start: int,
    page_end: int,
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    source_id = await create_source("Wildberries", db)

    catalog = WBParseCatalog(search_phrase, price_descending=True)

    for products in catalog.parse(
        ranges=1, page_start=page_start, page_end=page_end
    ):
        await save_wb_products_in_db(products, source_id, db)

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
