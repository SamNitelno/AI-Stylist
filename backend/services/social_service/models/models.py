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
