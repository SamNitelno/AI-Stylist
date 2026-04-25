import uuid

from app.models.models import Media
from app.schemas.media import EntityType
from app.services.s3 import s3_service
from fastapi import UploadFile
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession


class MediaService:
    @staticmethod
    def _generate_s3_key(
        entity_type: str, entity_id: int | uuid.UUID, filename: str
    ):
        # TODO протестировать что приходит в filename
        ext = filename.split(".")[-1]
        unique_name = f"{uuid.uuid4().hex}.{ext}"
        return f"{entity_type}/{entity_id}/{unique_name}"

    async def upload_media(
        self,
        db: AsyncSession,
        file: UploadFile,
        entity_type: EntityType,
        entity_id: int,
        /,
        is_primary: bool = False,
    ):
        content = await file.read()

        s3_key = self._generate_s3_key(
            entity_type.value, entity_id, file.filename or "image"
        )

        full_s3_key = await s3_service.upload_file(
            content, s3_key, file.content_type
        )

        if is_primary:
            stmt = (
                update(Media)
                .where(
                    Media.entity_type == entity_type.value,
                    Media.entity_id == entity_id,
                    Media.is_primary == True,  # noqa: E712
                )
                .values(is_primary=False)
            )
            await db.execute(stmt)

        new_media = Media(
            entity_type=entity_type.value,
            entity_id=entity_id,
            s3_key=full_s3_key,
            mime_type=file.content_type,
            size_bytes=len(content),
            is_primary=is_primary,
        )

        db.add(new_media)
        await db.commit()
        await db.refresh(new_media)

        return new_media

    async def get_media_by_entity(
        self, db: AsyncSession, entity_type: EntityType, entity_id: int
    ):
        stmt = (
            select(Media)
            .where(
                Media.entity_type == entity_type,
                Media.entity_id == entity_id,
            )
            .order_by(Media.is_primary.desc(), Media.id)
        )

        result = await db.execute(stmt)

        return result.scalars().all()


media_service = MediaService()
