from app.core.kafka import get_producer
from app.core.settings import settings


async def publish_generation(data: dict) -> None:
    producer = await get_producer()
    await producer.send(settings.TRY_ON_RESULT_TOPIC, value=data)
