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

    oauth_accounts: Mapped[list[OAuthAccount]] = relationship("OAuthAccount", lazy="joined")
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

    __mapper_args__ = {
        "polymorphic_identity": "customer"
    }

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

    __mapper_args__ = {
        "polymorphic_identity": "admin"
    }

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

# class Brand(Base):
#     __tablename__ = "brands"

#     brand_id: Mapped[int] = mapped_column(
#         "id",
#         primary_key=True,
#         index=True,
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(50))
#     logo_url: Mapped[str] = mapped_column(String, nullable=True)
#     description: Mapped[str] = mapped_column(String, nullable=True)

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


# class Category(Base):
#     __tablename__ = "categories"

#     category_id: Mapped[int] = mapped_column(
#         "id", primary_key=True, index=True
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(50))
#     name_ru: Mapped[str] = mapped_column(VARCHAR(50))
#     image_url: Mapped[str] = mapped_column(String, nullable=True)

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


# class Country(Base):
#     __tablename__ = "countries"

#     country_id: Mapped[int] = mapped_column(
#         "id",
#         primary_key=True,
#         index=True,
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(70))
#     name_ru: Mapped[str] = mapped_column(VARCHAR(70))
#     flag_url: Mapped[str] = mapped_column(String, nullable=True)

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


# class ExternalSource(Base):
#     __tablename__ = "external_sources"

#     external_source_id: Mapped[int] = mapped_column(
#         "id", primary_key=True, index=True
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(70))
#     name_ru: Mapped[str] = mapped_column(VARCHAR(70))
#     source_image_url: Mapped[str] = mapped_column(String)
#     description: Mapped[str] = mapped_column(String, nullable=True)

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


# class BaseItem(Base):
#     __tablename__ = "base_items"

#     base_item_id: Mapped[int] = mapped_column(
#         "id",
#         Integer,
#         primary_key=True,
#         index=True,
#     )
#     name: Mapped[str] = mapped_column(VARCHAR(100))
#     description: Mapped[str] = mapped_column(String, nullable=True)
#     brand_id: Mapped[int] = mapped_column(
#         ForeignKey("brands.id"), nullable=True
#     )
#     category_id: Mapped[int] = mapped_column(
#         ForeignKey("categories.id"), nullable=True
#     )
#     gender: Mapped[enum.Enum] = mapped_column(
#         Enum(GenderCaregory), nullable=True
#     )
#     body_part: Mapped[enum.Enum] = mapped_column(Enum(BodyPart), nullable=True)
#     manufacturing_country: Mapped[int] = mapped_column(
#         ForeignKey("countries.id"), nullable=True
#     )
#     external_source_id: Mapped[int] = mapped_column(
#         ForeignKey("external_sources.id"), nullable=True
#     )
#     meta_data: Mapped[json] = mapped_column(JSONB, nullable=True)

#     user_item: Mapped["UserItem"] = relationship(back_populates="base_item")

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


# class UserItem(BaseItem):
#     __tablename__ = "user_items"

#     user_item_id: Mapped[int] = mapped_column(
#         "id",
#         Integer,
#         primary_key=True,
#         index=True,
#     )
#     base_item_id: Mapped[int] = mapped_column(
#         ForeignKey("base_items.id"), unique=True
#     )
#     customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
#     colors: Mapped[json] = mapped_column(JSONB)
#     image_urls: Mapped[list[str]] = mapped_column(ARRAY(String))
#     meta_data: Mapped[json] = mapped_column(JSONB)

#     __table_args__ = (
#         Index(
#             "idx_user_items_colors_gin",
#             colors,
#             postgresql_using="gin",
#             postgresql_ops={"colors": "jsonb_path_ops"},
#         ),
#     )

#     base_item: Mapped["BaseItem"] = relationship(back_populates="user_item")

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


# class MarketplaceItemVariant(BaseItem):
#     __tablename__ = "markerplace_item_variants"

#     markeplace_item_id: Mapped[int] = mapped_column(
#         "id",
#         Integer,
#         primary_key=True,
#         index=True,
#     )
#     item_variant_id: Mapped[int] = mapped_column(
#         ForeignKey("base_items.id"),
#         primary_key=True,
#         index=True,
#     )
#     colors: Mapped[json] = mapped_column(JSONB)
#     sizes: Mapped[json] = mapped_column(JSONB)
#     price: Mapped[float] = mapped_column(Float)
#     image_urls: Mapped[list[str]] = mapped_column(ARRAY(String))
#     article: Mapped[int] = mapped_column(Integer)
#     source_url: Mapped[str] = mapped_column(String)
#     is_available: Mapped[bool] = mapped_column(default=True)
#     meta_data: Mapped[json] = mapped_column(JSONB, nullable=True)

#     __table_args__ = (
#         Index(
#             "idx_marketplace_items_variants_colors_gin",
#             colors,
#             postgresql_using="gin",
#             postgresql_ops={"colors": "jsonb_path_ops"},
#         ),
#     )

#     def __str__(self):
#         return f"{self.__class__.name}: {self.name}"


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
