from typing import Annotated
from uuid import UUID

from app.core.db import get_async_session
from app.models.models import Customer, User
from app.schemas.info import Info
from app.services.user.user import current_active_user
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

info_router = APIRouter()


async def save_info(user_id: UUID, info: dict, db: AsyncSession) -> None:
    customer = await get_customer(user_id, db)
    for attr, value in info.items():
        setattr(customer, attr, value)
    await db.commit()


async def get_customer(user_id: UUID, db: AsyncSession) -> Customer:
    result = (
        await db.execute(select(Customer).where(Customer.id == user_id))
    ).scalar_one_or_none()

    if result is None:
        raise HTTPException(status_code=500, detail="Customer не был создан")

    return result


@info_router.put("/me")
async def post_info(
    info: Info,
    user: Annotated[User, Depends(current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    await save_info(user.id, info.model_dump(), db)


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


@info_router.get("/me")
async def get_info(
    user: Annotated[User, Depends(current_active_user)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
):
    customer = await get_customer(user.id, db)

    return Info(
        gender=customer.gender,
        age=customer.age,
        foot_size=customer.foot_size,
        clothing_size=customer.clothing_size,
        hair_color=customer.hair_color,
        style_preferences=customer.style_preferences,
    )
