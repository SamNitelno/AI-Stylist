from datetime import datetime
from typing import Annotated

from app.api.dependencies import get_items_repository, get_valid_item
from app.core.repositories.items_repository import ItemsRepository
from app.models.models import Item
from app.schemas.items import ItemGetResponse, ItemPost, ItemPostResponse
from app.schemas.users import User
from app.services.security_service import get_current_active_user
from fastapi import APIRouter, Depends

items_router = APIRouter()


@items_router.post("/items")
async def create_item(
    item: ItemPost,
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[ItemsRepository, Depends(get_items_repository)],
):
    new_item = await repo.create(item, user.id)
    return ItemPostResponse(id=new_item.id)


@items_router.get("/items")
async def get_items(
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[ItemsRepository, Depends(get_items_repository)],
    limit: int = 10,
    last_id: int | None = None,
):
    last_item_updated_at: datetime | None = None
    if last_id:
        last_item_updated_at = (
            await get_valid_item(repo, last_id, user.id)
        ).updated_at

    items: list[Item] = await repo.get_items(
        user_id=user.id,
        limit=limit + 1,
        last_item_updated_at=last_item_updated_at,
    )

    has_more = len(items) > limit

    items = items[:limit]

    print(items)

    return ItemGetResponse(
        items=items,
        count=len(items),
        has_more=has_more,
        last_id=items[-1].id if items else None,
    )


@items_router.delete("/items")
async def delete_item(
    item_id: int,
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[ItemsRepository, Depends(get_items_repository)],
):
    item = await get_valid_item(repo, item_id, user.id)

    await repo.delete(item)
