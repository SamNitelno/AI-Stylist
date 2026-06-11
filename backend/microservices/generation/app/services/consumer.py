import json
from contextlib import asynccontextmanager
from uuid import UUID

from aiokafka import AIOKafkaConsumer
from aiokafka.errors import ConsumerStoppedError
from app.core.settings import settings
from app.schemas.generation import (
    KafkaRequest,
    KafkaResponse,
    GenerationResponse
)
from app.services.generation import request_status, start_generation
from app.services.producer import publish_result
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


async def report_failure(
    consumer: AIOKafkaConsumer, 
    id: UUID,
    status: str,
    message: str | None = None,
    exception: Exception | None = None,
    original_id: str | None = None,
):
    logger.error(
        f"Генерация {id=} {original_id=} завершилась с ошибкой {exception=}, {status=}: {message}"
    )
    response = KafkaResponse(
        id=id,
        original_id=original_id,
        status=status,
    )
    await publish_result(consumer, response.model_dump())


async def validate_request(message_value: dict) -> KafkaRequest | None:
    request: KafkaRequest | None = None

    try:
        request = KafkaRequest.model_validate(message_value)
    except ValidationError as e:
        logger.error(f"Ошибки при валидации сообщения: {e}")
        return None

    return request


async def generate_externally(request: KafkaRequest) -> GenerationResponse | Exception:
    # 1. Отправляем запрос во внешний сервис
    try:
        generation = await start_generation(request)
        logger.info(
            f"Генерация запущена: {generation.original_id=} {generation.status=}"
        )
    # 2. При ошибке ничего 
    except HTTPError as e:
        return e
    
    return generation


async def form_result(id: UUID, data: dict) -> None:
    try:
        result = KafkaResponse(
            id=id,
            original_id=data["id"],
            result_url=data["data"][0]["url"],
            status=data["status"],
        )
    except (KeyError, ValidationError) as e:
        logger.error(
            f"Ошибка при формировании результата: {e}"
        )
        raise
    
    return result.model_dump()


async def run_worker():
    async with kafka_lifespan() as consumer:
        logger.info(
            f"Воркер сервиса генерации инициализирован, слушает топик - {settings.TRY_ON_START_TOPIC}"
        )
        async for message in consumer:
            logger.info(
                f"Сервис генерации получил сообщение {message.topic}: {message.value}"
            )

            if message.topic == settings.TRY_ON_START_TOPIC:

                # 1. Валидируем сообщение полученное из Kafka (и делаем коммит в случае ошибки)   
                validated_request = await validate_request(message.value)

                if validated_request is None:
                    await consumer.commit()
                    raise ValidationError

                 # 2. Начинаем генерацию, в случае ошибки отправляем ответ со статусом failed (и делаем коммит)
                generation = await generate_externally(validated_request)
                
                if generation is None:
                    await report_failure(
                        consumer=consumer,
                        id=validated_request.id,
                        status="failed",
                        message="Ошибка сервиса генерации при попытке начать генерацию"
                    )
                    continue

                # 5. В ином случае ожидаем результат
                try:
                    async for data in request_status(generation.original_id):
                        status = data["status"]
                        
                        if status == "completed":
                            result = form_result(validated_request.id, data)
                            await publish_result(result)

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

                    await report_failure(
                        consumer=consumer,
                        exception=e,
                        id=validated_request.id,
                        status=status,
                        original_id=generation.original_id,
                    )

