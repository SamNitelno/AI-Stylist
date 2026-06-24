from typing import Annotated
from uuid import UUID

from app.core.websocket import manager
from app.schemas.try_on import (
    TryOnGetResponse,
    TryOnPostRequest,
    TryOnPostResponse,
)
from app.schemas.user import User
from app.services.producer import publish_generation
from app.services.repository import TryOnRepository, get_try_on_repository
from app.services.security import get_current_active_user
from fastapi import APIRouter, Depends, Request, WebSocket, WebSocketDisconnect

try_on_router = APIRouter()


@try_on_router.post("/try-on", response_model=TryOnPostResponse)
async def start_try_on(
    request: Request,
    try_on: TryOnPostRequest,
    user: Annotated[User, Depends(get_current_active_user)],
    try_on_repository: Annotated[
        TryOnRepository, Depends(get_try_on_repository)
    ],
):
    try_on_id = await try_on_repository.create(
        user_id=user.id,
        items=[item.model_dump(mode="json") for item in try_on.items],
        user_image_url=str(try_on.user_image_url),
    )

    data = {
        "id": str(try_on_id),
        "item_image_urls": [str(item.url) for item in try_on.items],
        "user_image_url": str(try_on.user_image_url),
    }

    await publish_generation(
        request.app.state.kafka_producer,
        data,
    )

    return TryOnPostResponse(id=try_on_id)


@try_on_router.get("/try-on/{try_on_id}", response_model=TryOnGetResponse)
async def get_try_on_history(
    user: Annotated[User, Depends(get_current_active_user)],
    try_on_repository: Annotated[
        TryOnRepository, Depends(get_try_on_repository)
    ],
    limit: int = 10,
    last_id: UUID | None = None,
):

    try_on_repository.get_history(user.id, limit, last_id)


@try_on_router.websocket("/ws/{user_id}")
async def get(
    websocket: WebSocket,
    user_id: UUID,
):
    await manager.connect(websocket, user_id)

    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)
