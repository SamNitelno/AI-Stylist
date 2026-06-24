import enum
import uuid
from datetime import datetime
from typing import Optional

from fastapi_users_db_sqlalchemy import (
    SQLAlchemyBaseOAuthAccountTableUUID,
    SQLAlchemyBaseUserTableUUID,
)
from sqlalchemy import (
    ARRAY,
    VARCHAR,
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(AsyncAttrs, DeclarativeBase):
    pass


class OAuthAccount(SQLAlchemyBaseOAuthAccountTableUUID, Base):
    pass


class User(SQLAlchemyBaseUserTableUUID, Base):
    """Базовый пользователь для аутентификации"""

    __tablename__ = "user"

    oauth_accounts: Mapped[list[OAuthAccount]] = relationship(
        "OAuthAccount", lazy="joined"
    )
    role: Mapped[str] = mapped_column(String, default="customer")

    customer_profile: Mapped[Optional["CustomerProfile"]] = relationship(
        back_populates="user", uselist=False
    )
    admin_profile: Mapped[Optional["Admin"]] = relationship(
        back_populates="user", uselist=False
    )

    @property
    def is_customer(self) -> bool:
        return self.role == "customer"

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"


class CustomerProfile(Base):
    """Профиль клиента"""

    __tablename__ = "customer_profile"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("user.id"), primary_key=True, index=True
    )
    avatar_url: Mapped[str] = mapped_column(String, nullable=True)
    gender: Mapped[bool] = mapped_column(Boolean, nullable=True)
    age: Mapped[int] = mapped_column(Integer, nullable=True)
    foot_size: Mapped[int] = mapped_column(Integer, nullable=True)
    clothing_size: Mapped[int] = mapped_column(Integer, nullable=True)
    hair_color: Mapped[str] = mapped_column(VARCHAR(30), nullable=True)
    style_preferences: Mapped[list[str]] = mapped_column(
        ARRAY(VARCHAR(30)), nullable=True
    )

    # Связь с пользователем
    user: Mapped["User"] = relationship(back_populates="customer_profile")

    @property
    def is_completed(self) -> bool:
        return all(
            [
                self.gender is not None,
                self.age is not None,
                self.foot_size is not None,
                self.clothing_size is not None,
            ]
        )


class AdminProfile(Base):
    """Профиль администратора"""

    __tablename__ = "admin_profile"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("user.id"), primary_key=True, index=True
    )
    granted_access: Mapped[dict] = mapped_column(JSONB, nullable=True)

    user: Mapped["User"] = relationship(back_populates="admin_profile")


class EntityType(enum.Enum):
    USER_ITEM = "user_item"
    CATALOG_ITEM = "catalog_item"
    OUTFIT = "outfit"


class Favorites(Base):
    """Избранные вещи из каталога, гардероба, образы"""

    __tablename__ = "favorites"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("user.id"), primary_key=True, index=True
    )
    entity_type: Mapped[EntityType] = mapped_column(Enum(EntityType))
    entity_id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
