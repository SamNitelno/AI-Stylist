from enum import Enum

from pydantic import BaseModel


class EntityType(str, Enum):
    USER_AVATAR = "user_avatar"
    USER_PHOTO = "user_photo"
    ITEM_IMAGE = "item_image"
    POST_IMAGE = "post_image"


# --- Схема загрузки медиа ---
class MediaUploadResponse(BaseModel):
    id: int
    url: str


# --- Схема ответа ---
class MediaOut(BaseModel):
    id: int
    url: str
    is_primary: bool
    sort_order: int
    mime_type: str | None = None

    # Для правильной работы ORM моделей
    class Config:
        from_attributes = True
