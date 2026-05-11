import uuid

from sqlalchemy import (
    UUID,
    VARCHAR,
    ForeignKey,
    Index,
    Integer,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Generation(Base):
    __tablename__ = "generations"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID, primary_key=True, server_default=func.gen_random_uuid()
    )
    original_id: Mapped[str] = mapped_column(String, nullable=True)
    service_id: Mapped[int] = mapped_column(
        ForeignKey("generation.services.id"),
        nullable=True,
    )
    model_id: Mapped[int] = mapped_column(
        ForeignKey("generation.models.id"),
        nullable=True,
    )
    status: Mapped[str] = mapped_column(String, default="")

    __table_args__ = (
        Index("idx_id_original_id", "id", "original_id", unique=True),
        {"schema": "generation"},
    )

    def __str__(self):
        return f"{self.__class__.name}: {self.id=} {self.original_id=} "


class Model(Base):
    __tablename__ = "models"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(VARCHAR(30))
    meta_data: Mapped[dict] = mapped_column(JSONB, nullable=True)

    __table_args__ = ({"schema": "generation"},)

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

    __table_args__ = ({"schema": "generation"},)

    def __str__(self):
        return f"{self.__class__.name}: {self.name=}"
