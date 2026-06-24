from typing import Annotated

from pydantic import AfterValidator, BaseModel, BeforeValidator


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


def to_lower(value: str | list[str]):
    if isinstance(value, list):
        for i, v in enumerate(value):
            value[i] = v.strip().lower()
        return value
    return value.strip().lower()


LowerString = Annotated[str, BeforeValidator(to_lower)]
LowerStringList = Annotated[list[str], BeforeValidator(to_lower)]
Age = Annotated[int, AfterValidator(check_age)]
FootSize = Annotated[int, AfterValidator(check_foot_size)]
ClothingSize = Annotated[int, AfterValidator(check_clothing_size)]


class ProfileInfo(BaseModel):
    gender: bool | None
    age: Age | None = None
    foot_size: FootSize | None = None
    clothing_size: ClothingSize | None = None
    hair_color: LowerString | None = None
    style_preferences: LowerStringList | None = None
