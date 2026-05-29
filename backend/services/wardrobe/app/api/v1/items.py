from typing import Annotated

from app.schemas.items import ItemPost
from app.schemas.users import User
from app.services.repository import ItemsRepository, get_items_repository
from app.services.security import get_current_active_user
from fastapi import APIRouter, Depends

items_router = APIRouter()


@items_router.post()
async def create_item(
    item: ItemPost,
    user: Annotated[User, Depends(get_current_active_user)],
    repo: Annotated[ItemsRepository, Depends(get_items_repository)],
):
    repo.create(user.id, item)
