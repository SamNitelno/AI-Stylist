from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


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
