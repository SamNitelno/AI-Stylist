from typing import Annotated

from aiokafka import AIOKafkaProducer
from app.core.kafka import get_kafka_producer
from app.core.websocket import manager
from app.schemas.try_on import TryOnRequest, TryOnResponse
from app.schemas.user import User
from app.services.repository import TryOnRepository, get_try_on_repository
from app.services.security import get_current_active_user
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    WebSocket,
    WebSocketDisconnect,
)

try_on_router = APIRouter()

import asyncio
import logging

logger = logging.getLogger(__name__)


@try_on_router.post("/try-on", response_model=TryOnResponse)
async def try_on(
    request: TryOnRequest,
    user: Annotated[User, Depends(get_current_active_user)],
    repository: Annotated[TryOnRepository, Depends(get_try_on_repository)],
    producer: Annotated[AIOKafkaProducer, Depends(get_kafka_producer)],
):
    user_image_url = request.user_image_url
    items = request.items
    data = {
        "item_urls": [item.url for item in items],
        "user_url": str(user_image_url),
    }

    await producer.send("try-on.start", value=data)

    try_on_id = await repository.create(
        user_id=user.id,
        items=[item.model_dump(mode="json") for item in items],
    )

    return TryOnResponse(id=try_on_id)


@try_on_router.websocket("/ws/{user_id}")
async def get(
    websocket: WebSocket,
    user_id: int,
):
    await manager.connect(websocket, user_id)

    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)
