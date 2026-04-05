from uuid import UUID

from pydantic import BaseModel


class AvatarCreate(BaseModel):
    url: str
    id: UUID
