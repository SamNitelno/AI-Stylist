from enum import Enum
from typing import Annotated, Literal
from uuid import UUID

from loguru import logger
from pydantic import AfterValidator, BaseModel, Field


def validate_url(value: str) -> str:
    if not (value.startswith("https://") or value.startswith("http://")):
        logger.error(f"Неправильная ссылка: {value}")
        raise ValueError('Ссылка должна начинаться с "https://" или "http://"')
    return value


URL = Annotated[str, AfterValidator(validate_url)]


class BodyPart(Enum):
    HEAD = "голова"
    TOP = "верх"
    BOTTOM = "низ"
    SHOES = "обувь"
    ACCESSORY = "аксессуар"
    OTHER = "другое"


class TryOnItem(BaseModel):
    id: UUID
    url: URL
    type: Literal["user", "system"]
    body_part: BodyPart | None = None
    # image_id: UUID | None = None


class TryOnRequest(BaseModel):
    items: list[TryOnItem] = Field(min_length=1)
    user_image_url: URL
    # user_image_id: UUID | None = None


class TryOnResponse(BaseModel):
    id: UUID
