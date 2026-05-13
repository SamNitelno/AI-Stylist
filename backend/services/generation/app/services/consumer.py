import json
from contextlib import asynccontextmanager
from uuid import UUID

from aiokafka import AIOKafkaConsumer
from aiokafka.errors import ConsumerStoppedError
from app.core.settings import settings
from app.schemas.generation import GenerationRequest, GenerationResponse
from app.services.generation import request_status, start_generation
from app.services.producer import publish_generation
from httpx import HTTPError
from loguru import logger
from pydantic import ValidationError


class GenerationFailedError(Exception):
    pass


@asynccontextmanager
async def kafka_lifespan():
    consumer = AIOKafkaConsumer(
        settings.TRY_ON_START_TOPIC,
        bootstrap_servers=settings.KAFKA_URL,
        group_id="generation-workers",
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
        max_poll_interval_ms=60_000,
    )
    await consumer.start()

    try:
        yield consumer
    finally:
        await consumer.stop()


async def respond_with_error(
    e: Exception,
    id: UUID,
    status: str,
    consumer: AIOKafkaConsumer,
    original_id: str | None = None,
):
    logger.error(
        f"Генерация {id=} {original_id=} завершилась с ошибкой {status=}"
    )
    response = GenerationResponse(
        id=id,
        original_id=original_id,
        status=status,
    )
    await publish_generation(response.model_dump())
    await consumer.commit()


async def run_worker():
    async with kafka_lifespan() as consumer:
        async for message in consumer:
            if message.topic == settings.TRY_ON_START_TOPIC:
                # 1. Валидируем сообщение полученное из Kafka (и делаем коммит в случае ошибки)
                try:
                    request = GenerationRequest.model_validate(message.value)
                except ValidationError as e:
                    respond_with_error(
                        e,
                        request.id,
                        status="error",
                        consumer=consumer,
                    )
                    raise

                # 2. Отправляем запрос во внешний сервис
                try:
                    generation = await start_generation(request)
                # 3. В случае ошибки отправляем ответ со статусом failed (и делаем коммит)
                except HTTPError as e:
                    respond_with_error(
                        e,
                        request.id,
                        status="failed",
                        consumer=consumer,
                    )
                    continue

                # 5. В ином случае ожидаем результат
                result: GenerationResponse | None = None
                try:
                    async for data in request_status(generation.original_id):
                        status = data.get("status")
                        if status == "completed":
                            try:
                                result = GenerationResponse(
                                    id=request.id,
                                    original_id=data["id"],
                                    result_url=data["data"][0]["url"],
                                    status=status,
                                )
                            except (KeyError, ValidationError):
                                status = "error"
                                raise
                            break
                        elif status in ("failed", "cancelled"):
                            raise GenerationFailedError
                except (
                    ConsumerStoppedError,
                    KeyError,
                    ValidationError,
                    GenerationFailedError,
                ) as e:
                    if isinstance(e, ConsumerStoppedError):
                        status = "timeout"

                    respond_with_error(
                        e,
                        request.id,
                        status=status,
                        consumer=consumer,
                        original_id=data["id"],
                    )

                # 6. Отправляем успешный ответ
                await publish_generation(result.model_dump())
                await consumer.commit()
