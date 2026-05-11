import uuid
from datetime import datetime

from sqlalchemy import (
    ARRAY,
    UUID,
    DateTime,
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
    customer_id: Mapped[int] = mapped_column(Integer)
    generation_id: Mapped[uuid.UUID] = mapped_column(UUID)
    items: Mapped[list[dict]] = mapped_column(ARRAY(JSONB))
    user_image_url: Mapped[str] = mapped_column(String)
    result_image_url: Mapped[str] = mapped_column(String, nullable=True)

    processing_time: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    __table_args__ = {"schema": "try_on"}

    def __str__(self):
        return f"{self.__class__.name}: {self.id=}"
