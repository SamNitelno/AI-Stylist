import os
import uuid
from pathlib import Path
from typing import Annotated

from app.core.db import User, get_user_db
from app.services.email.email import EmailSender
from app.services.email.templates import RestoreTemplate, VerifyTemplate
from dotenv import load_dotenv
from fastapi import Depends, Request
from fastapi_users import BaseUserManager, FastAPIUsers, UUIDIDMixin, models
from fastapi_users.authentication import (
    AuthenticationBackend,
    BearerTransport,
    JWTStrategy,
)
from fastapi_users_db_sqlalchemy import SQLAlchemyUserDatabase

load_dotenv()
RESET_PASSWORD_SECRET = os.getenv("RESET_PASSWORD_SECRET")
VERIFICATION_SECRET = os.getenv("VERIFICATION_SECRET")

current_dir = Path(__file__).parent

with open(current_dir / "private.pem", encoding="utf-8") as key:
    PRIVATE_KEY = key.read()

with open(current_dir / "public.pem", encoding="utf-8") as key:
    PUBLIC_KEY = key.read()


class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    reset_password_token_secret = RESET_PASSWORD_SECRET
    verification_token_secret = VERIFICATION_SECRET
    sender = EmailSender()

    async def on_after_register(
        self, user: User, request: Request | None = None
    ):
        await self.request_verify(user)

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


bearer_transport = BearerTransport(tokenUrl="/api/v1/auth/jwt/login")


def get_jwt_strategy() -> JWTStrategy[models.UP, models.ID]:
    return JWTStrategy(
        secret=PRIVATE_KEY,
        lifetime_seconds=3600,
        algorithm="RS256",
        public_key=PUBLIC_KEY,
    )


auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)

fastapi_users = FastAPIUsers[User, uuid.UUID](get_user_manager, [auth_backend])

current_active_user = fastapi_users.current_user(active=True)
