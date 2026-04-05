import os
from typing import Annotated
from uuid import UUID

from app.core.config import avatars_path
from app.core.db import User
from app.schemas.customer import AvatarCreate
from app.services.users import current_active_user
from fastapi import APIRouter, Depends, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse
from PIL import Image

customer_router = APIRouter()

# TODO Пока храним локально, в будущем будет исправлено
class LocalImageStorage:
    def save(self, customer_id: UUID, image: Image, request: Request) -> str:
        image.save(avatars_path / f"{customer_id}.jpg")
        return f"/avatars/{customer_id}.jpg"

    def get(self, customer_id: UUID):
        image_path = avatars_path / f"{customer_id}.jpg"

        if not image_path.exists():
            image_path = avatars_path / "default.jpg"

        return image_path

    def delete(self, customer_id: UUID):

        image_path = avatars_path / f"{customer_id}.jpg"

        if os.path.exists(image_path):
            os.remove(image_path)


storage = LocalImageStorage()


# TODO Сделать асинхронным
@customer_router.post("/avatars", status_code=201)
async def upload_avatar(
    upload: UploadFile,
    user: Annotated[User, Depends(current_active_user)],
    request: Request,
):
    """Изменяет аватар текущего авторизованного пользователя"""

    if upload.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(status_code=400, detail="INVALID_IMAGE_FORMAT")

    image = Image.open(upload.file)

    if image.mode in ("P", "RGBA", "LA", "PA"):
        image = image.convert("RGB")

    image_url = storage.save(user.id, image, request)
    return AvatarCreate(url=image_url, id=user.id)


# # TODO Заменить на раздачу Nginx
@customer_router.get("/avatars/{customer_id}.jpg", status_code=200)
async def get_avatar(customer_id: UUID):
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
async def delete_avatar(user: Annotated[User, Depends(current_active_user)]):
    """Удаляет аватар текущего автортзованного пользователя"""

    storage.delete(user.id)
    return {"id": user.id}
