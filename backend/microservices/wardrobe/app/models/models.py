import enum
import uuid
from datetime import datetime

from app.common.enums import BodyPart, Gender
from sqlalchemy import (  # ,ForeignKey
    ARRAY,
    UUID,
    VARCHAR,
    DateTime,
    Enum,
    Integer,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    user_id: Mapped[uuid.UUID] = mapped_column(UUID)
    name: Mapped[str] = mapped_column(VARCHAR(100))
    description: Mapped[str] = mapped_column(String, nullable=True)
    # sizes: Mapped[dict] = mapped_column(JSONB)
    colors: Mapped[list[str]] = mapped_column(ARRAY(String))
    # brand_id: Mapped[int] = mapped_column(
    #     ForeignKey("brands.id"), nullable=True
    # )
    # category_id: Mapped[int] = mapped_column(
    #     ForeignKey("categories.id"), nullable=True
    # )
    gender: Mapped[enum.Enum] = mapped_column(Enum(Gender), nullable=True)
    body_part: Mapped[enum.Enum] = mapped_column(Enum(BodyPart), nullable=True)
    # manufacturing_country: Mapped[int] = mapped_column(
    #     ForeignKey("countries.id"), nullable=True
    # )
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    def __str__(self):
        return f"{self.__class__.__name__}: {self.name}"


class Outfit(Base):
    __tablename__ = "outfits"

    outfit_id: Mapped[int] = mapped_column(
        "id",
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(50))
    author_id: Mapped[uuid.UUID] = mapped_column(UUID)
    is_public: Mapped[bool] = mapped_column(default=False)
    items: Mapped[list[dict]] = mapped_column(ARRAY(JSONB))
    tags: Mapped[list[str]] = mapped_column(ARRAY(String), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # customers_liked: Mapped["Customer"] = relationship(
    #     # Название поля в таблице customers
    #     back_populates="liked_outfits",
    #     # Название промежуточной таблицы M:M
    #     secondary="liked_outfits",
    # )

    def __str__(self):
        return f"{self.__class__.name}: {self.name}"


# class LikedOutfits(Base):
#     """Промежуточная таблица M:M между outfits и customers"""

#     __tablename__ = "liked_outfits"

#     customer_id: Mapped[uuid.UUID] = mapped_column(
#         ForeignKey("customers.id"),
#         on_delete="CASCADE",
#         primary_key=True,
#     )
#     outfit_id: Mapped[uuid.UUID] = mapped_column(
#         ForeignKey("outfits.id"),
#         on_delete="CASCADE",
#         primary_key=True,
#     )
