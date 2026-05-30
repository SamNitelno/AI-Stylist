import asyncio
from contextlib import asynccontextmanager

from app.api.v1.try_on import try_on_router
from app.core.db import create_db_and_tables
from app.core.kafka import close_kafka_producer, init_kafka_producer
from app.services.consumer import start_try_on_consumer
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()

    consumer_task = asyncio.create_task(start_try_on_consumer())
    app.state.kafka_producer = await init_kafka_producer()

    yield

    await close_kafka_producer(app.state.kafka_producer)
    consumer_task.cancel()

    try:
        await consumer_task
    except asyncio.CancelledError:
        pass


app = FastAPI(lifespan=lifespan)


app.include_router(try_on_router, prefix="/api/v1", tags=["try-on"])
