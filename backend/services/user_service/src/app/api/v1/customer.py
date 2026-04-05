import os
from typing import Annotated, TYPE_CHECKING
from uuid import UUID

from app.core.config import avatars_path
from app.core.db import User
from app.schemas.customer import AvatarCreate, AvatarDelete
from app.services.users import current_active_user
from fastapi import APIRouter, Depends, HTTPException, UploadFile
from fastapi.responses import FileResponse
from PIL import Image

customer_router = APIRouter()



if TYPE_CHECKING:
    from pathlib import Path
    from PIL import ImageFile


# TODO Пока храним локально, в будущем будет исправлено
class LocalImageStorage:
    def save(self, image: Image.Image, image_id: UUID | None = None) -> str:
        image.save(avatars_path / f"{image_id}.jpg")
        return f"/avatars/{image_id}.jpg"

    def get(self, image_id: UUID) -> Path:
        image_path = avatars_path / f"{image_id}.jpg"

        if not image_path.exists():
            image_path = avatars_path / "default.jpg"

        return image_path

    def delete(self, image_id: UUID) -> None:

        image_path = avatars_path / f"{image_id}.jpg"

        if os.path.exists(image_path):
            os.remove(image_path)


storage = LocalImageStorage()


# TODO Сделать асинхронным
@customer_router.post("/avatars", status_code=201)
async def upload_avatar(
    upload: UploadFile,
    user: Annotated[User, Depends(current_active_user)]
) -> AvatarCreate:
    """Изменяет аватар текущего авторизованного пользователя"""

    if upload.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(status_code=400, detail="INVALID_IMAGE_FORMAT")

    image: Image.Image = Image.open(upload.file)

    if image.mode in ("P", "RGBA", "LA", "PA"):
        image = image.convert("RGB")

    image_url = storage.save(image, image_id=user.id)

    return AvatarCreate(url=image_url, image_id=user.id)


# # TODO Заменить на раздачу Nginx
@customer_router.get("/avatars/{customer_id}.jpg", status_code=200)
async def get_avatar(customer_id: UUID) -> FileResponse:
    """Возвращает аватар пользователя по его ID
    Если аватар не загружен, вернет аватар по умолчанию"""

    image_path = storage.get(customer_id)

    return FileResponse(
        path=image_path,
        media_type="image/jpeg",
        filename=f"{customer_id}.jpg",
        headers={"Content-Disposition": "inline"},
    )


@customer_router.delete("/avatars")
async def delete_avatar(
    user: Annotated[User, Depends(current_active_user)],
) -> AvatarDelete:
    """Удаляет аватар текущего авторизованного пользователя"""

    storage.delete(user.id)
    return AvatarDelete(image_id=user.id)
