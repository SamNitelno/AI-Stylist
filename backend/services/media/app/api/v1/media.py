from typing import Annotated

from app.api.dependencies import validate_image
from app.core.config import settings
from app.core.db import get_async_session

# from app.core.security import get_current_active_user
from app.schemas.media import EntityType, MediaUploadResponse

# from app.schemas.users import User
from app.services.media import media_service
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

media_router = APIRouter()


# TODO когда будет API Gateway необходимо добавить проверку принадлежности
@media_router.post("/upload/{entity_type}/{entity_id}")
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
            id=media.id, url=f"{settings.CDN_BASE_URL}/{media.s3_key}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e
