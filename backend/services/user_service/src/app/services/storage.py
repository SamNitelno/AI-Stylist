import os
from typing import TYPE_CHECKING, Protocol
from uuid import UUID

from app.core.config import avatars_path
from PIL import Image


if TYPE_CHECKING:
    from pathlib import Path


class ImageStorage(Protocol):
    def save(self, image: Image.Image, image_id: UUID | None = None):
        ...

    def get(self, image_id: UUID):
        ...

    def delete(self, image_id: UUID):
        ...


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
