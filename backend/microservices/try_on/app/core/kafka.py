import json

from aiokafka import AIOKafkaProducer
from app.core.settings import settings


async def init_kafka_producer() -> AIOKafkaProducer:
    producer = AIOKafkaProducer(
        bootstrap_servers=settings.KAFKA_URL,
        value_serializer=lambda v: json.dumps(v, default=str).encode("utf-8"),
    )
    await producer.start()
    return producer


async def close_kafka_producer(producer: AIOKafkaProducer) -> None:
    await producer.stop()
