from app.models.models import BodyPart, Gender
from pydantic import BaseModel


class ItemPost(BaseModel):
    name: str
    description: str | None = None
    colors: list[str]
    gender: Gender
    body_part: BodyPart
