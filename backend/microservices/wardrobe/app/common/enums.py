import enum


class Gender(enum.Enum):
    MALE = "male"
    FEMALE = "female"
    UNISEX = "unisex"


class BodyPart(enum.Enum):
    HEAD = "head"
    TOP = "top"
    BOTTOM = "bottom"
    SHOES = "shoes"
    ACCESSORY = "accessory"
    OTHER = "other"
