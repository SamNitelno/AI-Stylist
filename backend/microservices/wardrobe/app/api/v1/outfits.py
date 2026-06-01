from datetime import datetime
from typing import Annotated

from app.api.dependencies import (
    get_outfits_repository,
    get_valid_outfit,
)
from app.core.repositories.outfits_repository import OutfitsRepository
from app.models.models import Outfit
from app.schemas.outfits import Outfit as OutfitModel
from app.schemas.outfits import (
    OutfitGetResponse,
    OutfitPost,
    OutfitPostResponse,
)
from app.schemas.users import User
from app.services.security_service import get_current_active_user
from fastapi import APIRouter, Depends

outfits_router = APIRouter()


@outfits_router.post("/outfits")
async def create_outfit(
    outfit: OutfitPost,
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[OutfitsRepository, Depends(get_outfits_repository)],
):
    new_outfit = await repo.create(outfit, user.id)
    return OutfitPostResponse(id=new_outfit.id)


@outfits_router.get("/outfits")
async def get_outfits(
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[OutfitsRepository, Depends(get_outfits_repository)],
    limit: int = 10,
    last_id: int | None = None,
):
    last_outfit_updated_at: datetime | None = None
    if last_id:
        last_outfit_updated_at = (
            await get_valid_outfit(repo, last_id, user.id)
        ).updated_at

    outfits: list[Outfit] = await repo.get_outfits(
        user_id=user.id,
        limit=limit + 1,
        last_outfit_updated_at=last_outfit_updated_at,
    )

    has_more = len(outfits) > limit

    outfits = outfits[:limit]

    return OutfitGetResponse(
        outfits=[OutfitModel.model_validate(outfit) for outfit in outfits],
        count=len(outfits),
        has_more=has_more,
        last_id=outfits[-1].id if outfits else None,
    )


@outfits_router.delete("/outfits/{outfit_id}")
async def delete_outfit(
    outfit_id: int,
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[OutfitsRepository, Depends(get_outfits_repository)],
):
    outfit = await get_valid_outfit(repo, outfit_id, user.id)

    await repo.delete(outfit)
