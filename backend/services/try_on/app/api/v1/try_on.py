from asyncio import sleep
from collections.abc import AsyncGenerator
from typing import Annotated, Any

import httpx
from app.core.db import get_async_session
from app.core.security.security import get_current_active_user
from app.core.settings import settings
from app.models.models import TryOn
from app.schemas.try_on import TryOnRequest, TryOnResponse
from app.schemas.user import User
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    WebSocket,
    WebSocketDisconnect,
)
from loguru import logger
from sqlalchemy.ext.asyncio import AsyncSession

try_on_router = APIRouter()


@try_on_router.post("/try-on", response_model=TryOnResponse)
async def try_on(
    try_on_request: TryOnRequest,
    # user: Annotated[User, Depends(get_current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    user_image_url = str(try_on_request.user_image_url)
    items = try_on_request.items

    generation_request = {
        "item_image_urls": [item.url for item in items],
        "user_image_url": user_image_url,
    }

    try:
        response = await httpx.AsyncClient().post(
            f"{settings.GENERATION_SERVICE_URL}{settings.GENERATION_ENDPOINT}",
            json=generation_request,
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=500, detail="GENERATION_SERVICE_ERROR"
            )
    except httpx.ConnectError as e:
        logger.error(
            f"Проверьте работоспособность сервиса генерации и его логи: {e}, {settings.GENERATION_SERVICE_URL=}"
        )
        raise
    except HTTPException as e:
        logger.error(f"Ошибка при попытке генерации: {e}")
        raise

    body = response.json()

    try_on = TryOn(
        customer_id=0,  # user.id,
        generation_id=body.get("id"),
        user_image_url=user_image_url,
        items=[item.model_dump_json() for item in items],
    )
    db.add(try_on)
    await db.commit()
    await db.refresh(try_on)

    return TryOnResponse(generation_id=body.get("id"))


async def request_generation_status(
    generation_id: str, db: AsyncSession
) -> AsyncGenerator[Any]:
    async with httpx.AsyncClient() as client:
        while True:
            yield (
                await client.get(
                    f"{settings.GENERATION_SERVICE_URL}"
                    f"{settings.GENERATION_STATUS_ENDPOINT}/{generation_id}"
                )
            ).json()


@try_on_router.websocket("/status/{generation_id}")
async def get(
    websocket: WebSocket,
    generation_id: str,
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    await websocket.accept()

    try:
        async for response in request_generation_status(generation_id, db):
            await websocket.send_json(response)
            if response.get("status") == "completed":
                break
            await sleep(settings.GENERATION_POLLING_INTERVAL)
    except WebSocketDisconnect:
        logger.info(f"Веб-сокет разорвал соединение, gen_id: {generation_id}")
