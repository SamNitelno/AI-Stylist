from app.core.kafka import get_producer
from app.core.settings import settings
from loguru import logger


async def publish_generation(data: dict) -> None:
    producer = await get_producer()
    await producer.send(settings.TRY_ON_RESULT_TOPIC, value=data)
    logger.info(
        f"Сервис генерации отправил сообщение в топик - {settings.TRY_ON_RESULT_TOPIC}: {data}"
    )
