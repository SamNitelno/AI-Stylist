import json

from aiokafka import AIOKafkaProducer
from app.core.settings import settings

kafka_producer: AIOKafkaProducer = AIOKafkaProducer(
    bootstrap_servers=settings.KAFKA_URL,
    value_serializer=lambda v: json.dumps(v, default=str).encode("utf-8"),
)


async def get_kafka_producer() -> AIOKafkaProducer:
    return kafka_producer
