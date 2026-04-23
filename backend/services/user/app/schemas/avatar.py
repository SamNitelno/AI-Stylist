from uuid import UUID

from pydantic import BaseModel


class AvatarCreate(BaseModel):
    url: str
    image_id: UUID


class AvatarDelete(BaseModel):
    image_id: UUID
