from typing import Annotated
from uuid import UUID

from app.core.db import User
from app.schemas.avatar import AvatarCreate, AvatarDelete
from app.services.storage import ImageStorage, LocalImageStorage
from app.services.user.user import current_active_user
from fastapi import APIRouter, Depends, HTTPException, UploadFile
from fastapi.responses import FileResponse
from PIL import Image

avatar_router = APIRouter()
storage: ImageStorage = LocalImageStorage()


# TODO Сделать асинхронным
@avatar_router.post("/avatar", status_code=201)
async def upload_avatar(
    upload: UploadFile, user: Annotated[User, Depends(current_active_user)]
) -> AvatarCreate:
    """Изменяет аватар текущего авторизованного пользователя"""

    if upload.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(status_code=400, detail="INVALID_IMAGE_FORMAT")

    if upload.size / (1024 * 1024) > 1:
        raise HTTPException(status_code=413, detail="IMAGE_LARGER_THAN_1MB")

    image: Image.Image = Image.open(upload.file)

    if image.mode in ("P", "RGBA", "LA", "PA"):
        image = image.convert("RGB")

    image_url = storage.save(image, image_id=user.id)

    return AvatarCreate(url=image_url, image_id=user.id)


# # TODO Заменить на раздачу Nginx
@avatar_router.get("/avatar/{customer_id}", status_code=200)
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


@avatar_router.delete("/avatar")
async def delete_avatar(
    user: Annotated[User, Depends(current_active_user)],
) -> AvatarDelete:
    """Удаляет аватар текущего авторизованного пользователя"""

    storage.delete(user.id)
    return AvatarDelete(image_id=user.id)
