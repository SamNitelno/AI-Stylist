from typing import Annotated

from app.api.dependencies import validate_image, verify_user
from app.core.db import get_async_session
from app.core.security.security import get_current_active_user
from app.core.settings import settings
from app.schemas.media import EntityType, MediaOut, MediaUploadResponse
from app.schemas.users import User
from app.services.media import media_service
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

media_router = APIRouter()


# TODO когда будет API Gateway необходимо добавить проверку принадлежности
@media_router.post("/media/{entity_type}/{entity_id}")
async def upload(
    entity_type: EntityType,
    entity_id: int,
    file: Annotated[UploadFile, Depends(validate_image)],
    db: Annotated[AsyncSession, Depends(get_async_session)],
    # user: Annotated[User, Depends(get_current_active_user)],
    is_primary: bool = Query(False),
):

    try:
        media = await media_service.upload_media(
            db, file, entity_type, entity_id, is_primary=is_primary
        )

        return MediaUploadResponse(
            id=media.id,
            url=f"{settings.CDN_BASE_URL}/{media.s3_key}",
            mime_type=media.mime_type,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e


@media_router.get("/media/{entity_type}/{entity_id}")
async def list_images(
    entity_type: EntityType,
    entity_id: int,
    db: Annotated[AsyncSession, Depends(get_async_session)],
    user: Annotated[User, Depends(get_current_active_user)],
):
    if entity_type in [EntityType.USER_PHOTO, EntityType.ITEM_IMAGE]:
        await verify_user(user.id, db, entity_type, entity_id)

    images = await media_service.get_media_by_entity(
        db, entity_type, entity_id
    )

    result = []
    for img in images:
        result.append(
            MediaOut(
                id=img.id,
                url=f"{settings.CDN_BASE_URL}/{img.s3_key}",
                is_primary=img.is_primary,
                mime_type=img.mime_type,
            )
        )
    return result
