from typing import Annotated

from app.core.db import get_async_session
from app.core.settings import settings
from app.models.models import Generation
from app.schemas.generation import (
    GenerationRequest,
    GenerationResponse,
    StatusResponse,
)
from fastapi import APIRouter, Body, Depends, HTTPException
from httpx import AsyncClient
from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

generation_router = APIRouter()


prompt = (
    "Надень на человека на первой фотографии одежду с остальных фотографий"
)


async def send_generation_request(request: GenerationRequest) -> Generation:
    # images = [
    #     {
    #         "type": "url",
    #         "data": str(request.user_image_url),
    #     }
    # ]

    # for image_url in request.item_image_urls:
    #     images.append(
    #         {
    #             "type": "url",
    #             "data": str(image_url),
    #         }
    #     )

    # body = {
    #     "model": settings.GENERATION_MODEL,
    #     "input": {
    #         "prompt": prompt,
    #         "aspect_ratio": settings.GENERATION_ASPECT_RATIO,
    #         "quality": settings.GENERATION_QUALITY.value,
    #         "images": images,
    #     },
    #     "async": True,
    # }

    # headers = settings.POLZA_HEADERS.copy()
    # headers.update({"Content-Type": "application/json"})

    # async with AsyncClient(
    #     base_url=settings.POLZA_BASE_URL, headers=headers
    # ) as client:
    #     response = await client.post(
    #         settings.POLZA_POST_MEDIA_URL,
    #         json=body,
    #     )

    #     body = response.json()
    #     status = body.get("status")
    #     original_id = body.get("id")

    #     if response.status_code != 200 or status in [
    #         "cancelled",
    #         "failed",
    #     ]:
    #         logger.error(f"Ошибка при генерации изображения: {status=}")
    #         raise HTTPException(
    #             status_code=response.status_code,
    #             detail="GENERATION_SERVICE_ERROR",
    #             headers={
    #                 "status": status,
    #             },
    #         )

    generation = Generation(original_id="gen111", status="completed")

    return generation


async def save_generation(generation: Generation, db: AsyncSession) -> None:
    db.add(generation)
    await db.commit()
    await db.refresh(generation)
    return


@generation_router.post("/generate")
async def request_generation(
    request: Annotated[GenerationRequest, Body()],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    generation = await send_generation_request(request)

    await save_generation(generation, db)

    return GenerationResponse(id=generation.id, status=generation.status)


async def request_status(generation_id: str, db: AsyncSession) -> str:
    original_id = (
        await db.execute(
            select(Generation.original_id).where(
                Generation.id == generation_id
            )
        )
    ).scalar_one_or_none()

    if original_id is None:
        logger.error(
            f"По {generation_id=} не найдено оригинальное ID внешнего сервиса"
        )
        raise HTTPException(
            status_code=404, detail="NOT_FOUND_REQUESTED_GENERATION"
        )

    try:
        async with AsyncClient() as client:
            return (
                (
                    await client.get(
                        f"{settings.POLZA_POST_MEDIA_URL}/{original_id}"
                    )
                )
                .json()
                .get("status", "unknown")
            )
    except Exception as e:
        logger.error(f"Ошибка при запросе статуса от внешнего сервиса: {e}")
        raise HTTPException(
            status_code=500, detail="GENERATION_SERVICE_ERROR"
        ) from e


@generation_router.get("/status/{generation_id}")
async def request_generation_status(
    generation_id: str,
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    status = await request_status(generation_id, db)

    return StatusResponse(id=generation_id, status=status)
