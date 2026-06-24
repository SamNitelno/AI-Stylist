from typing import Annotated
from uuid import UUID

from app.api.dependencies import get_favorites_repository
from app.core.repositories.favorites import FavoritesRepository
from app.models.models import EntityType, User
from app.services.user.security import current_active_user
from fastapi import APIRouter, Depends

favorites_router = APIRouter()


@favorites_router.get("/{entity_type}")
async def get_favorites(
    entity_type: EntityType,
    user: Annotated[User, Depends(current_active_user)],
    favorites: Annotated[
        FavoritesRepository, Depends(get_favorites_repository)
    ],
) -> list[str]:
    return await favorites.get(
        user=user,
        entity_type=entity_type,
    )


@favorites_router.post("/{entity_type}/{entity_id}")
async def add_to_favorites(
    entity_type: EntityType,
    entity_id: int | UUID,
    user: Annotated[User, Depends(current_active_user)],
    favorites: Annotated[
        FavoritesRepository, Depends(get_favorites_repository)
    ],
) -> None:
    await favorites.add(
        user=user,
        entity_type=entity_type,
        entity_id=str(entity_id),
    )


@favorites_router.delete("/{entity_type}/{entity_id}")
async def delete_from_favorites(
    entity_type: EntityType,
    entity_id: int | UUID,
    user: Annotated[User, Depends(current_active_user)],
    favorites: Annotated[
        FavoritesRepository, Depends(get_favorites_repository)
    ],
) -> None:
    await favorites.delete(
        user=user,
        entity_type=entity_type,
        entity_id=str(entity_id),
    )
