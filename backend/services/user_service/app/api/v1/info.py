from typing import Annotated

from app.core.db import get_async_session
from app.models.models import User
from app.schemas.info import Info
from app.services.customer import (
    get_customer_completed,
    save_info,
)
from app.services.user.user import current_active_user
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

info_router = APIRouter()


@info_router.put("/me")
async def put_info(
    info: Info,
    user: Annotated[User, Depends(current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    await save_info(user.id, info.model_dump(), db)

    return {"detail": "SUCCESS"}


@info_router.patch("/me")
async def patch_info(
    info: Info,
    user: Annotated[User, Depends(current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    updated_info = {
        k: v for k, v in info.model_dump().items() if v is not None
    }

    await save_info(user.id, updated_info, db)

    return {"detail": "SUCCESS"}


@info_router.get("/me")
async def get_info(
    user: Annotated[User, Depends(current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    customer = await get_customer_completed(user.id, db)

    return Info(
        gender=customer.gender,
        age=customer.age,
        foot_size=customer.foot_size,
        clothing_size=customer.clothing_size,
        hair_color=customer.hair_color,
        style_preferences=customer.style_preferences,
    )
