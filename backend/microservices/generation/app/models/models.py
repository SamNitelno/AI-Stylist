import uuid
from datetime import datetime

from sqlalchemy import (
    ARRAY,
    UUID,
    VARCHAR,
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


class Generation(Base):
    __tablename__ = "generations"

    id: Mapped[uuid.UUID] = mapped_column(UUID, primary_key=True, index=True)
    original_id: Mapped[str | None] = mapped_column(
        String, nullable=True, unique=True, index=True
    )

    item_image_urls: Mapped[list[str]] = mapped_column(ARRAY(String))
    user_image_url: Mapped[str] = mapped_column(String)

    status: Mapped[str] = mapped_column(String)

    service_id: Mapped[int | None] = mapped_column(
        ForeignKey("services.id"),
        nullable=True,
    )
    model_id: Mapped[int | None] = mapped_column(
        ForeignKey("models.id"),
        nullable=True,
    )
    result_url: Mapped[str | None] = mapped_column(String, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )
    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    def __str__(self):
        return f"{self.__class__.__name__}: {self.id=}"


class Model(Base):
    __tablename__ = "models"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(30))
    meta_data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    def __str__(self):
        return f"{self.__class__.__name__}: {self.id=} {self.name=}"


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(30))
    meta_data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    def __str__(self):
        return f"{self.__class__.__name__}: {self.id=} {self.name=}"
