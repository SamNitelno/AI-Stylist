from app.models.models import Media
from app.schemas.media import EntityType
from fastapi import HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

MAX_SIZE_MB = 5
ALLOWED_CONTENT_TYPES = ("image/jpeg", "image/png", "image/webp")


def validate_image(file: UploadFile) -> UploadFile:
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail={
                "code": "INVALID_CONTENT_TYPE",
                "allowed": ALLOWED_CONTENT_TYPES,
            },
        )

    if file.size / (1024 * 1024) > MAX_SIZE_MB:
        raise HTTPException(
            status_code=413,
            detail={
                "code": "IMAGE_TOO_LARGE",
                "max_size": str(MAX_SIZE_MB),
            },
        )

    return file


async def verify_user(
    user_id: int,
    db: AsyncSession,
    entity_type: EntityType,
    entity_id: int,
):

    owner_id = (
        (
            await db.execute(
                select(Media.owner_id).where(
                    Media.entity_type == entity_type,
                    Media.entity_id == entity_id,
                )
            )
        )
        .scalars()
        .one()
    )

    if not owner_id == user_id:
        raise HTTPException(status_code=403, detail="FORBIDDEN")
