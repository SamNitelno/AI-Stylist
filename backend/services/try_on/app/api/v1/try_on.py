from typing import Annotated

import httpx
from app.core.db import get_async_session
from app.core.security.security import get_current_active_user
from app.models.models import OutfitTryOn
from app.schemas.try_on import TryOnRequest, TryOnResponse
from app.schemas.user import User
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

try_on_router = APIRouter()


@try_on_router.post("/outfit/try-on", response_model=TryOnResponse)
async def try_on(
    try_on_request: TryOnRequest,
    user: Annotated[User, Depends(get_current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    user_image_url = try_on_request.user_image_url
    items = try_on_request.items

    await httpx.post()

    try_on = OutfitTryOn(
        customer_id=user.id,
        user_image_url=user_image_url,
        items=items,
    )
    db.add(try_on)
    await db.commit()
    await db.refresh()

    return TryOnResponse(id=try_on.id)
