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
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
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


# class FeedbackComment(Base):
#     __tablename__ = "feedback_comments"

#     feedback_comment_id: Mapped[int] = mapped_column(
#         "id",
#         Integer,
#         primary_key=True,
#         index=True,
#     )
#     user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
#     text: Mapped[str] = mapped_column(String)
#     parent_id: Mapped[int] = mapped_column(
#         ForeignKey("feedback_comments.id"), nullable=True
#     )

#     parent: Mapped[Optional["FeedbackComment"]] = relationship(
#         "FeedbackComment",
#         # Определяет базу для самореферентной связи
#         remote_side=[feedback_comment_id],
#         back_populates="children",
#     )

#     children: Mapped[list["FeedbackComment"]] = relationship(
#         "FeedbackComment", back_populates="parent"
#     )


# class Outfit(Base):
#     __tablename__ = "outfits"

#     outfit_id: Mapped[int] = mapped_column(
#         "id",
#         Integer,
#         primary_key=True,
#         index=True,
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(50))
#     author_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id"))
#     is_public: Mapped[bool] = mapped_column(default=False)
#     items: Mapped[json] = mapped_column(JSONB)
#     tags: Mapped[list[str]] = mapped_column(ARRAY(String), nullable=True)
#     created_at: Mapped[datetime] = mapped_column(DateTime)
#     updated_at: Mapped[datetime] = mapped_column(DateTime)

#     customers_liked: Mapped["Customer"] = relationship(
#         # Название поля в таблице customers
#         back_populates="liked_outfits",
#         # Название промежуточной таблицы M:M
#         secondary="liked_outfits",
#     )

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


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


# class UserPhoto(Base):
#     __tablename__ = "user_photos"

#     user_photo_id: Mapped[uuid.UUID] = mapped_column(
#         "id",
#         UUID,
#         primary_key=True,
#         index=True,
#     )
#     customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id"))
#     original_url: Mapped[str] = mapped_column(String)
#     processed_url: Mapped[str] = mapped_column(String, nullable=True)
#     created_at: Mapped[datetime] = mapped_column(DateTime)


# # TODO Добавить ограничения на поля
