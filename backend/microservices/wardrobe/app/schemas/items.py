from datetime import datetime
from typing import Any

from app.common.enums import BodyPart, Gender
from pydantic import BaseModel, model_validator


class Color(BaseModel):
    code: str
    name: str | None = None


def get_color_name(code: str) -> str:
    return "чёрный"


class Item(BaseModel):
    id: int
    name: str
    description: str | None = None
    image_urls: list[str] | None = None
    colors: list[Color]
    gender: Gender
    body_part: BodyPart
    created_at: datetime
    updated_at: datetime

    @model_validator(mode="before")
    @classmethod
    def enrich_data(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            hex_codes = getattr(data, "colors", None)

            data_dict = {
                key: value
                for key, value in data.__dict__.items()
                if not key.startswith("_")
            }

        else:
            data_dict = data
            hex_codes = data_dict.get("colors")

        if hex_codes:
            data_dict["colors"] = []

            for hex_code in hex_codes:
                color_name = get_color_name(hex_code)

                data_dict["colors"].append(
                    {"code": hex_code, "name": color_name}
                )

        return data_dict


class ItemPost(BaseModel):
    name: str
    description: str | None = None
    colors: list[str]
    gender: Gender
    body_part: BodyPart


class ItemPostResponse(BaseModel):
    id: int


class ItemGetResponse(BaseModel):
    items: list[Item]
    count: int
    has_more: bool = True
    last_id: int | None = None
