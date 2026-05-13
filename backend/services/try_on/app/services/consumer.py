import json
from uuid import UUID

from aiokafka import AIOKafkaConsumer
from app.core.db import session_factory
from app.core.settings import settings
from app.core.websocket import manager
from app.services.repository import TryOnRepository
from loguru import logger


async def start_try_on_consumer() -> None:
    consumer = AIOKafkaConsumer(
        settings.TRY_ON_RESULT_TOPIC,
        bootstrap_servers=settings.KAFKA_URL,
        group_id="try-on-services",
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    )
    await consumer.start()
    logger.info(
        f"Консьюмер Try-on сервиса запущен, слушает топик - {settings.TRY_ON_RESULT_TOPIC}"
    )

    try:
        async for message in consumer:
            data = message.value
            logger.info(f"Сервис Try-on получил ответ: {data}")

            try_on_id = UUID(data["id"])
            original_id = data.get("original_id", None)
            result_url = data.get("result_url", None)
            status = data["status"]

            async with TryOnRepository.create_with_session(
                session_factory
            ) as try_on:
                await try_on.complete(
                    try_on_id,
                    status=status,
                    result_url=result_url,
                    original_id=original_id,
                )
                user_id = UUID(await try_on.get_user_id(try_on_id))

            await manager.send_to_user(user_id, data)
    finally:
        await consumer.stop()
