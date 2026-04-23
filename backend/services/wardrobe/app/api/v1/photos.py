from typing import Annotated

from app.core.storage import LocalImageStorage
from app.schemas.users import User
from app.security.security import get_current_active_user
from fastapi import APIRouter, Depends, HTTPException, UploadFile

photos_router = APIRouter()

MAX_SIZE_MB = 5
ALLOWED_CONTENT_TYPES = ("image/jpeg", "image/png", "image/webp")

storage = LocalImageStorage()


def check_content_type(content_type: str | None) -> None | bool:
    if content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail={
                "code": "INVALID_CONTENT_TYPE",
                "allowed": ALLOWED_CONTENT_TYPES,
            },
        )
    return True


def check_upload_size(size: int | None) -> None | bool:
    if size / (1024 * 1024) > MAX_SIZE_MB:
        raise HTTPException(
            status_code=413,
            detail={
                "code": "IMAGE_TOO_LARGE",
                "max_size": str(MAX_SIZE_MB),
            },
        )
    return True


@photos_router.post("/customers/photos")
async def upload_photo(
    upload: UploadFile, user: Annotated[User, Depends(get_current_active_user)]
):
    if check_content_type(upload.content_type) and check_upload_size(
        upload.size
    ):
        image_url = storage.save(upload.file, image_id=user.id)
