import enum

from sqlalchemy import (
    ARRAY,
    VARCHAR,
    Enum,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class GenderCaregory(enum.Enum):
    MALE = "Мужской"
    FEMALE = "Женский"
    UNISEX = "Унисекс"


class BodyPart(enum.Enum):
    HEAD = "Голова"
    TOP = "Вверх"
    BOTTOM = "Низ"
    SHOES = "Обувь"


class Base(DeclarativeBase):
    pass


class BaseItem(Base):
    __tablename__ = "base_items"

    base_item_id: Mapped[int] = mapped_column(
        "id",
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(100))
    description: Mapped[str] = mapped_column(String, nullable=True)
    brand_id: Mapped[int] = mapped_column(
        ForeignKey("brands.id"), nullable=True
    )
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"), nullable=True
    )
    gender: Mapped[enum.Enum] = mapped_column(
        Enum(GenderCaregory), nullable=True
    )
    body_part: Mapped[enum.Enum] = mapped_column(Enum(BodyPart), nullable=True)
    manufacturing_country: Mapped[int] = mapped_column(
        ForeignKey("countries.id"), nullable=True
    )
    source_id: Mapped[int] = mapped_column(
        ForeignKey("external_sources.id"),
    )
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    variants: Mapped[list["ItemVariant"]] = relationship(
        back_populates="base_item",
        cascade="all, delete-orphan"
    )

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


class ItemVariant(Base):
    __tablename__ = "marketplace_item_variants"

    variant_item_id: Mapped[int] = mapped_column(
        "id",
        Integer,
        primary_key=True,
        index=True,
    )
    item_variant_id: Mapped[int] = mapped_column(
        ForeignKey("base_items.id"),
        primary_key=True,
        index=True,
    )
    colors: Mapped[dict] = mapped_column(JSONB)
    sizes: Mapped[dict] = mapped_column(JSONB)
    price: Mapped[float] = mapped_column(Float)
    image_urls: Mapped[list[str]] = mapped_column(ARRAY(String))
    article: Mapped[int] = mapped_column(Integer)
    source_url: Mapped[str] = mapped_column(String)
    is_available: Mapped[bool] = mapped_column(default=True)
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    __table_args__ = (
        Index(
            "idx_items_variants_colors_gin",
            colors,
            postgresql_using="gin",
            postgresql_ops={"colors": "jsonb_path_ops"},
        ),
    )

    base_item: Mapped["BaseItem"] = relationship(
        back_populates="variants"
    )

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"
