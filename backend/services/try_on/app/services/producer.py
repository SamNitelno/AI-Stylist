from aiokafka import AIOKafkaProducer
from app.core.settings import settings


async def publish_generation(producer: AIOKafkaProducer, data: dict):
    await producer.send(settings.TRY_ON_START_TOPIC, value=data)
