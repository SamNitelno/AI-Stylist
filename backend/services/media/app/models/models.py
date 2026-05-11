from sqlalchemy import (
    Boolean,
    Index,
    Integer,
    String,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Media(Base):
    __tablename__ = "media"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    # 'user_avatar', 'post', 'item'
    entity_type: Mapped[str] = mapped_column(
        String(32), nullable=False, index=True
    )
    # ID пользователя/поста/товара
    entity_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    # Путь в S3
    s3_key: Mapped[str] = mapped_column(
        String(512), unique=True, nullable=False
    )
    # image/jpeg, image/png
    mime_type: Mapped[str] = mapped_column(String(64), nullable=True)
    size_bytes: Mapped[int] = mapped_column(Integer, nullable=True)

    # Метаданные
    is_primary: Mapped[bool] = mapped_column(
        Boolean, default=False
    )  # Главное фото
    owner_id: Mapped[int] = mapped_column(Integer, index=True, nullable=True)

    # Индекс для быстрого поиска всех картинок сущности
    __table_args__ = (Index("ix_media_entity", "entity_type", "entity_id"),)

    def __repr__(self):
        return f"<Media(id={self.id}, type={self.entity_type}, key={self.s3_key})>"
