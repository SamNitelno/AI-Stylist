from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict


class OutfitItem(BaseModel):
    id: int
    type: Literal["user", "external"]


class OutfitPost(BaseModel):
    name: str
    is_public: bool
    items: list[OutfitItem]
    tags: list[str]


class OutfitPostResponse(BaseModel):
    id: int


class Outfit(BaseModel):
    outfit_id: int
    name: str
    is_public: bool
    items: list[OutfitItem]
    tags: list[str]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OutfitGetResponse(BaseModel):
    outfits: list[Outfit]
    count: int
    has_more: bool = True
    last_id: int | None = None
