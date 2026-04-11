import enum

from fastapi_users_db_sqlalchemy import (
    SQLAlchemyBaseOAuthAccountTableUUID,
    SQLAlchemyBaseUserTableUUID,
)
from sqlalchemy import (
    ARRAY,
    VARCHAR,
    Enum,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Gender(enum.Enum):
    MALE = "Мужской"
    FEMALE = "Женский"


class Base(DeclarativeBase):
    pass


class OAuthAccount(SQLAlchemyBaseOAuthAccountTableUUID, Base):
    pass


class User(SQLAlchemyBaseUserTableUUID, Base):
    """
    Базовый класс пользователя, наследуется от таблицы пользователя
    из fastapi_users"""

    __tablename__ = "user"

    oauth_accounts: Mapped[list[OAuthAccount]] = relationship(
        "OAuthAccount", lazy="joined"
    )
    type: Mapped[str] = mapped_column()

    __mapper_args__ = {
        "polymorphic_on": "type",
        "polymorphic_identity": "user",
    }

    def __str__(self):
        return f"{self.__class__.__bases__[0].__name__}: {self.username}"


class Customer(User):
    """
    Класс клиента сервиса, наследуется от таблица пользователей"""

    __tablename__ = "customer"

    id: Mapped[int] = mapped_column(
        ForeignKey("user.id"), primary_key=True, index=True
    )
    avatar_url: Mapped[str] = mapped_column(String, nullable=True)
    gender: Mapped[enum.Enum] = mapped_column(Enum(Gender))
    age: Mapped[int] = mapped_column(Integer)
    foot_size: Mapped[int] = mapped_column(Integer, nullable=True)
    clothing_table: Mapped[int] = mapped_column(Integer, nullable=True)
    hair_color: Mapped[str] = mapped_column(VARCHAR(30), nullable=True)
    style_preferencse: Mapped[list[str]] = mapped_column(
        ARRAY(VARCHAR(30)), nullable=True
    )
    body_params: Mapped[dict] = mapped_column(JSONB, nullable=True)

    __mapper_args__ = {"polymorphic_identity": "customer"}

    def __str__(self):
        return f"{self.__class__.name}: {self.username}"


class Admin(User):
    """
    Класс админа сервиса, наследуется от таблица пользователей"""

    __tablename__ = "admin"

    id: Mapped[int] = mapped_column(
        ForeignKey("user.id"), primary_key=True, index=True
    )
    granted_access: Mapped[dict] = mapped_column(JSONB)

    __mapper_args__ = {"polymorphic_identity": "admin"}

    def __str__(self):
        return f"{self.__class__.name}: {self.username}"


# class GenderCaregory(enum.Enum):
#     MALE = "Мужской"
#     FEMALE = "Женский"
#     UNISEX = "Унисекс"


# class BodyPart(enum.Enum):
#     HEAD = "Голова"
#     TOP = "Вверх"
#     BOTTOM = "Низ"
#     SHOES = "Обувь"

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


# class Generation(Base):
#     __tablename__ = "generations"

#     generation_id: Mapped[uuid.UUID] = mapped_column(
#         "id",
#         UUID,
#         primary_key=True,
#         index=True,
#     )
#     customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id"))
#     result_image_url: Mapped[str] = mapped_column(String, nullable=True)
#     items: Mapped[json] = mapped_column(JSONB)
#     user_image_id: Mapped[uuid.UUID] = mapped_column(
#         ForeignKey("user_photos.id")
#     )
#     model_id: Mapped[int] = mapped_column(ForeignKey("generation_models.id"))
#     processing_item: Mapped[int] = mapped_column(Integer, nullable=True)
#     created_at: Mapped[datetime] = mapped_column(DateTime)

#     # TODO Додумать как отображать

#     def __str__(self):
#         return f"{self.__class__.name}: {self.age}"


# # TODO Дополнить __str__


# class GenerationModel(Base):
#     __tablename__ = "generation_models"

#     generation_model_id: Mapped[int] = mapped_column(
#         "id",
#         Integer,
#         primary_key=True,
#         index=True,
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(30))
#     version: Mapped[float] = mapped_column(Float, nullable=True)
#     is_active: Mapped[bool] = mapped_column(Boolean, default=True)
#     meta_data: Mapped[json] = mapped_column(JSONB, nullable=True)


# # TODO Дополнить __str__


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
