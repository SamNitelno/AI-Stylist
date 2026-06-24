from typing import Annotated

from app.api.dependencies import get_profile_repository
from app.core.repositories.profile import (
    NotCompletedException,
    ProfileRepository,
)
from app.models.models import User
from app.schemas.profile import ProfileInfo
from app.services.user.security import (
    current_active_user,
)
from fastapi import APIRouter, Depends, HTTPException

info_router = APIRouter()


@info_router.put("/me")
async def put_info(
    profile_info: ProfileInfo,
    user: Annotated[User, Depends(current_active_user)],
    profile: Annotated[ProfileRepository, Depends(get_profile_repository)],
) -> None:

    await profile.save_info(user, profile_info)


@info_router.patch("/me")
async def patch_info(
    profile_info: ProfileInfo,
    user: Annotated[User, Depends(current_active_user)],
    profile: Annotated[ProfileRepository, Depends(get_profile_repository)],
) -> None:
    await profile.update_info(user, profile_info)


@info_router.get("/me")
async def get_info(
    user: Annotated[User, Depends(current_active_user)],
    profile: Annotated[ProfileRepository, Depends(get_profile_repository)],
) -> ProfileInfo:
    try:
        customer = await profile.get_customer_completed(user)
    except NotCompletedException as e:
        raise HTTPException(
            status_code=422,
            detail="CUSTOMER_INFO_NOT_COMPLETED",
        ) from e

    if customer is None:
        raise HTTPException(status_code=500, detail="CUSTOMER_DO_NOT_EXISTS")

    return customer
