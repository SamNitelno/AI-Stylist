from asyncio import sleep as asyncio_sleep
from collections.abc import AsyncGenerator

from app.core.settings import settings
from app.schemas.generation import GenerationResponse, KafkaRequest
from httpx import AsyncClient, HTTPError
from loguru import logger

prompt = "Put the clothes from all the other photos on the person in the first photo"


async def start_generation(data: KafkaRequest):

    images = [
        {
            "type": "url",
            "data": data.user_image_url,
        }
    ]

    for image_url in data.item_image_urls:
        images.append(
            {
                "type": "url",
                "data": image_url,
            }
        )

    body = {
        "model": settings.GENERATION_MODEL,
        "input": {
            "prompt": prompt,
            "aspect_ratio": settings.GENERATION_ASPECT_RATIO,
            "quality": settings.GENERATION_QUALITY.value,
            "images": images,
        },
        "async": True,
    }

    headers = settings.POLZA_HEADERS.copy()
    headers.update({"Content-Type": "application/json"})

    async with AsyncClient(
        base_url=settings.POLZA_BASE_URL, headers=headers
    ) as client:
        response = await client.post(
            settings.POLZA_POST_MEDIA_URL,
            json=body,
        )

        body = response.json()
        status = body.get("status")
        original_id = body.get("id")

        if response.status_code != 200 or status in [
            "cancelled",
            "failed",
        ]:
            logger.error(
                f"Ошибка при генерации изображения: {status=} {response.status_code=} {body}"
            )
            raise HTTPError(f"Ошибка при генерации изображения {status=}")

    return GenerationResponse(original_id=original_id, status=status)


async def request_status(original_id: str) -> AsyncGenerator[None, None, dict]:
    try:
        async with AsyncClient(headers=settings.POLZA_HEADERS) as client:
            while True:
                data = (
                    await client.get(
                        f"{settings.POLZA_POST_MEDIA_URL}/{original_id}"
                    )
                ).json()

                logger.info(
                    f"Статус генерации: {original_id=} {data["status"]=}"
                )

                yield data
                await asyncio_sleep(settings.POLZA_POLLING_INTERVAL)
    except HTTPError as e:
        logger.error(f"Ошибка при запросе статуса от внешнего сервиса: {e}")
        raise
