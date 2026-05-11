from typing import Literal
from uuid import UUID

from pydantic import BaseModel


class GenerationRequest(BaseModel):
    item_image_urls: list[str]
    user_image_url: str


class GenerationResponse(BaseModel):
    id: UUID
    status: Literal["pending", "processing", "completed"]


class StatusResponse(BaseModel):
    id: UUID
    status: Literal["pending", "processing", "completed"]
    url: str | None = None
