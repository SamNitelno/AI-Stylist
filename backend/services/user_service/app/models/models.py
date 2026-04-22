import uuid
from typing import Optional

from fastapi_users_db_sqlalchemy import (
    SQLAlchemyBaseOAuthAccountTableUUID,
    SQLAlchemyBaseUserTableUUID,
)
from sqlalchemy import (
    ARRAY,
    VARCHAR,
    Boolean,
    ForeignKey,
    Integer,
    String,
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

    customer_profile: Mapped[Optional["Customer"]] = relationship(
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


class Customer(Base):
    """Профиль клиента"""

    __tablename__ = "customer"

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


class Admin(Base):
    """Профиль администратора"""

    __tablename__ = "admin"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("user.id"), primary_key=True, index=True
    )
    granted_access: Mapped[dict] = mapped_column(JSONB, nullable=True)

    user: Mapped["User"] = relationship(back_populates="admin_profile")
