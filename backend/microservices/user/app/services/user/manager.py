from typing import Annotated
from uuid import UUID

from app.core.db import async_session_maker, get_user_db
from app.core.settings import settings
from app.models.models import CustomerProfile, User
from app.services.email.email import EmailSender
from app.services.email.templates import RestoreTemplate, VerifyTemplate
from fastapi import Depends, Request
from fastapi_users import BaseUserManager, UUIDIDMixin
from fastapi_users_db_sqlalchemy import SQLAlchemyUserDatabase


class UserManager(UUIDIDMixin, BaseUserManager[User, UUID]):
    reset_password_token_secret = settings.RESET_PASSWORD_SECRET
    verification_token_secret = settings.VERIFICATION_SECRET
    sender = EmailSender()

    @staticmethod
    async def create_customer(user_id: UUID):
        async with async_session_maker() as db:
            db.add(CustomerProfile(user_id=user_id))
            await db.commit()

    async def on_after_register(
        self, user: User, request: Request | None = None
    ):
        await self.request_verify(user)
        await self.create_customer(user.id)

        print(f"User {user.id} has registered.")

    async def on_after_forgot_password(
        self, user: User, token: str, request: Request | None = None
    ):
        await self.sender.send_email_template(
            user.email, template=RestoreTemplate(token)
        )

        print(
            f"Пользователь {user.id} забыл свой пароль. Токен для сброса: {token}"
        )

    async def on_after_request_verify(
        self,
        user: User,
        token: str,
        request: Request | None = None,
    ):
        await self.sender.send_email_template(
            user.email, VerifyTemplate(token)
        )

        print(
            f"Запрошена верификация для {user.id}. Токен верификации: {token}"
        )


async def get_user_manager(
    user_db: Annotated[SQLAlchemyUserDatabase, Depends(get_user_db)],
):
    yield UserManager(user_db)
