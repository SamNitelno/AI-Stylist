import os
from pathlib import Path
from typing import BinaryIO, Protocol
from uuid import UUID

from app.core.settings import settings
from PIL import Image


class ImageStorage(Protocol):
    def save(self, image: Image.Image, image_id: UUID | None = None): ...

    def get(self, image_id: UUID): ...

    def delete(self, image_id: UUID): ...


# TODO Пока храним локально, в будущем будет исправлено
class LocalImageStorage:
    def save(self, image_file: BinaryIO, image_id: UUID | None = None) -> str:

        image = Image.open(image_file)

        if image.mode in ("P", "RGBA", "LA", "PA"):
            image = image.convert("RGB")

        image.save(settings.UPLOADS_PATH / f"{image_id}.jpg")
        return f"/avatars/{image_id}.jpg"

    def get(self, image_id: UUID) -> Path:
        image_path = settings.UPLOADS_PATH / f"{image_id}.jpg"

        if not image_path.exists():
            image_path = settings.UPLOADS_PATH / "default.jpg"

        return image_path

    def delete(self, image_id: UUID) -> None:

        image_path = settings.UPLOADS_PATH / f"{image_id}.jpg"

        if os.path.exists(image_path):
            os.remove(image_path)
