import enum

from sqlalchemy import (
    ARRAY,
    VARCHAR,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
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
    ACCESSORY = "Аксессуар"
    OTHER = "Другое"


class Base(DeclarativeBase):
    pass


class BaseItem(Base):
    __tablename__ = "base_items"

    id: Mapped[int] = mapped_column(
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
    original_id: Mapped[int] = mapped_column(Integer, unique=True)
    source_id: Mapped[int] = mapped_column(
        ForeignKey("sources.id"),
    )
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    variants: Mapped[list["ItemVariant"]] = relationship(
        back_populates="base_item", cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint(
            "original_id",
            "source_id",
            name="uq_base_item_original_id_source",
        ),
    )

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


class ItemVariant(Base):
    __tablename__ = "item_variants"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    base_item_id: Mapped[int] = mapped_column(
        ForeignKey("base_items.id"),
        index=True,
    )
    # colors: Mapped[dict] = mapped_column(JSONB)
    colors: Mapped[list[str]] = mapped_column(ARRAY(String))
    sizes: Mapped[dict] = mapped_column(JSONB)
    price: Mapped[float] = mapped_column(Float)
    image_urls: Mapped[list[str]] = mapped_column(ARRAY(String))
    article: Mapped[int] = mapped_column(Integer)
    is_available: Mapped[bool] = mapped_column(default=True)
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    __table_args__ = (
        # Index(
        #     "idx_items_variants_colors_gin",
        #     colors,
        #     postgresql_using="gin",
        #     postgresql_ops={"colors": "jsonb_path_ops"},
        # ),
        UniqueConstraint(
            "article",
            "base_item_id",
            name="uq_variant_article_base_item_id",
        ),
    )

    base_item: Mapped["BaseItem"] = relationship(back_populates="variants")

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


class Brand(Base):
    __tablename__ = "brands"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(50), unique=True)
    logo_url: Mapped[str] = mapped_column(String, nullable=True)
    description: Mapped[str] = mapped_column(String, nullable=True)

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(VARCHAR(50))
    name_ru: Mapped[str] = mapped_column(VARCHAR(50), nullable=True)
    image_url: Mapped[str] = mapped_column(String, nullable=True)

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(70))
    name_ru: Mapped[str] = mapped_column(VARCHAR(70))
    flag_url: Mapped[str] = mapped_column(String, nullable=True)

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


class Source(Base):
    __tablename__ = "sources"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(VARCHAR(70))
    name_ru: Mapped[str] = mapped_column(VARCHAR(70), nullable=True)
    source_image_url: Mapped[str] = mapped_column(String, nullable=True)
    description: Mapped[str] = mapped_column(String, nullable=True)

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"
