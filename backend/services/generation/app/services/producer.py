from app.core.kafka import producer
from app.core.settings import settings


async def publish_generation(data: dict):
    await producer.send(
        settings.TRY_ON_RESULT_TOPIC,
        value=data,
    )
