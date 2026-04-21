from typing import Annotated

from pydantic import AfterValidator, BaseModel


def check_age(value):
    if value < 16:
        raise ValueError("Пользователь не может быть младше 16 лет")
    return value


def check_foot_size(value):
    if not (16 <= value <= 50):
        raise ValueError("Размер стопы не может быть меньше 16 и больше 50")
    return value


def check_clothing_size(value):
    if not (38 <= value <= 64):
        raise ValueError("Размер одежды не может быть меньше 38 и больше 64")
    return value


Age = Annotated[int, AfterValidator(check_age)]
FootSize = Annotated[int, AfterValidator(check_foot_size)]
ClothingSize = Annotated[int, AfterValidator(check_clothing_size)]


class Info(BaseModel):
    gender: bool | None = None
    age: Age | None = None
    foot_size: FootSize | None = None
    clothing_size: ClothingSize | None = None
    hair_color: str | None = None
    style_preferences: list[str] | None = None
