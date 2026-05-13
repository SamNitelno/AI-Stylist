from typing import Literal
from uuid import UUID

from pydantic import BaseModel


class KafkaRequest(BaseModel):
    id: UUID
    item_image_urls: list[str]
    user_image_url: str


class GenerationResponse(BaseModel):
    original_id: str | None = None
    status: Literal[
        "failed",
        "cancelled",
        "pending",
        "processing",
        "completed",
        "error",
    ]


class KafkaResponse(BaseModel):
    id: UUID
    original_id: str | None = None
    result_url: str | None = None
    status: Literal[
        "failed",
        "cancelled",
        "pending",
        "processing",
        "completed",
        "error",
    ]
