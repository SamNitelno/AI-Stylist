import uuid
from datetime import datetime

from sqlalchemy import (
    ARRAY,
    UUID,
    VARCHAR,
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class OutfitTryOn(Base):
    __tablename__ = "outfit_try_on"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID,
        primary_key=True,
        index=True,
    )
    customer_id: Mapped[uuid.UUID] = mapped_column(UUID)
    result_image_url: Mapped[str] = mapped_column(String, nullable=True)
    items: Mapped[list[dict]] = mapped_column(ARRAY(JSONB))
    user_image_url: Mapped[str] = mapped_column(String)
    # TODO убрать nullable
    model_id: Mapped[int] = mapped_column(
        ForeignKey("generation_models.id"), nullable=True
    )
    processing_time: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, DateTime(timezone=True), server_default=func.now()
    )

    def __str__(self):
        return f"{self.__class__.name}: {self.id=}"


class GenerationModel(Base):
    __tablename__ = "generation_models"

    generation_model_id: Mapped[int] = mapped_column(
        "id",
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(30))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    def __str__(self):
        return f"{self.__class__.name}: {self.name=}, {self.is_active=}"
