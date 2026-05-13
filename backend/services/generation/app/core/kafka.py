import json

from aiokafka import AIOKafkaProducer
from app.core.settings import settings

_producer: AIOKafkaProducer | None = None


async def get_producer() -> AIOKafkaProducer:
    global _producer
    if _producer is None:
        _producer = AIOKafkaProducer(
            bootstrap_servers=settings.KAFKA_URL,
            value_serializer=lambda v: json.dumps(v, default=str).encode(
                "utf-8"
            ),
        )
        await _producer.start()
    return _producer


async def close_producer() -> None:
    global _producer
    if _producer:
        await _producer.stop()
        _producer = None
