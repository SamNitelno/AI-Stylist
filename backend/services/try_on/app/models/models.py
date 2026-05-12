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


class TryOn(Base):
    __tablename__ = "try_on"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID,
        primary_key=True,
        index=True,
        server_default=func.gen_random_uuid(),
    )
    original_id: Mapped[str] = mapped_column(String, nullable=True)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID)
    items: Mapped[list[dict]] = mapped_column(ARRAY(JSONB))

    completed_at: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id"),
        nullable=True,
    )
    model_id: Mapped[int] = mapped_column(
        ForeignKey("models.id"),
        nullable=True,
    )
    status: Mapped[str] = mapped_column(String)

    # __table_args__ = {"schema": "try_on"}

    def __str__(self):
        return f"{self.__class__.name}: {self.id=}"


class Model(Base):
    __tablename__ = "models"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(30))
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    # __table_args__ = ({"schema": "generation"},)

    def __str__(self):
        return f"{self.__class__.name}: {self.name=}"


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(30))
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    # __table_args__ = ({"schema": "generation"},)

    def __str__(self):
        return f"{self.__class__.name}: {self.name=}"
