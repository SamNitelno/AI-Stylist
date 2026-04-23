from enum import Enum
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, BaseModel, Field


def validate_url(value: str) -> str:
    if not (value.startswith("https://") or value.startswith("http://")):
        raise ValueError('Ссылка должна начинаться с "https://" или "http://"')
    return value


URL = Annotated[str, AfterValidator(validate_url)]


class BodyPart(Enum):
    HEAD = "Голова"
    TOP = "Вверх"
    BOTTOM = "Низ"
    SHOES = "Обувь"
    ACCESSORY = "Аксессуар"
    OTHER = "Другое"


class TryOnItem(BaseModel):
    id: UUID
    url: URL
    type: Literal["user", "external"]
    body_part: BodyPart


class TryOnRequest(BaseModel):
    items: list[TryOnItem] = Field(min_length=1)
    user_image_url: URL


class TryOnResponse(BaseModel):
    id: UUID
