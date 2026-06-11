from app.core.kafka import get_producer
from app.core.settings import settings
from loguru import logger
from aiokafka import AIOKafkaConsumer


async def publish_result(consumer: AIOKafkaConsumer, data: dict) -> None:
    producer = await get_producer()
    await producer.send(settings.TRY_ON_RESULT_TOPIC, value=data)
    await consumer.commit()
    logger.info(
        f"Сервис генерации отправил сообщение в топик - {settings.TRY_ON_RESULT_TOPIC}: {data}"
    )
