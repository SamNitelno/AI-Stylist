from typing import Annotated

from app.core.websocket import manager
from app.schemas.try_on import TryOnRequest, TryOnResponse
from app.schemas.user import User
from app.services.producer import publish_generation
from app.services.repository import TryOnRepository, get_try_on_repository
from app.services.security import get_current_active_user
from fastapi import (
    APIRouter,
    Depends,
    WebSocket,
    WebSocketDisconnect,
)

try_on_router = APIRouter()


@try_on_router.post("/try-on", response_model=TryOnResponse)
async def try_on(
    request: TryOnRequest,
    user: Annotated[User, Depends(get_current_active_user)],
    try_on: Annotated[TryOnRepository, Depends(get_try_on_repository)],
):
    try_on_id = await try_on.create(
        user_id=user.id,
        items=[item.model_dump(mode="json") for item in request.items],
        user_image_url=str(request.user_image_url),
    )

    data = {
        "id": str(try_on_id),
        "item_image_urls": [str(item.url) for item in request.items],
        "user_image_url": str(request.user_image_url),
    }

    await publish_generation(data)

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
