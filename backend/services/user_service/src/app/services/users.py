import asyncio
import os
import uuid
from typing import Annotated

from app.core.db import User, get_user_db
from app.services.email import sender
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
JWT_SECRET = os.getenv("JWT_SECRET")
RESET_PASSWORD_SECRET = os.getenv("RESET_PASSWORD_SECRET")
VERIFICATION_SECRET = os.getenv("VERIFICATION_SECRET")
FRONTEND_URL = os.getenv("FRONTEND_URL", "https://localhost:3000")
CONFIRM_URL = FRONTEND_URL + "/confrim?token="


class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    reset_password_token_secret = RESET_PASSWORD_SECRET
    verification_token_secret = VERIFICATION_SECRET

    async def on_after_register(
        self, user: User, request: Request | None = None
    ):
        print(f"User {user.id} has registered.")

    async def on_after_forgot_password(
        self, user: User, token: str, request: Request | None = None
    ):
        asyncio.create_task(
            sender.send_email(
                user.email,
                subject="Восстановление аккаунта AI-стилист",
                plain_text=f"Перейдите по ссылке ниже, чтобы восстановить аккаунт:\n{CONFIRM_URL}{token}",
            )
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
        asyncio.create_task(
            sender.send_email(
                user.email,
                subject="Подтверждение регистрации AI-стилист",
                plain_text=f"Перейдите по ссылке ниже, чтобы подтвердить регистрацию:\n{CONFIRM_URL}{token}",
            )
        )

        print(
            f"Запрошена верификация для {user.id}. Токен верификации: {token}"
        )


async def get_user_manager(
    user_db: Annotated[SQLAlchemyUserDatabase, Depends(get_user_db)],
):
    yield UserManager(user_db)


bearer_transport = BearerTransport(tokenUrl="auth/jwt/login")


def get_jwt_strategy() -> JWTStrategy[models.UP, models.ID]:
    return JWTStrategy(secret=JWT_SECRET, lifetime_seconds=3600)


auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)

fastapi_users = FastAPIUsers[User, uuid.UUID](get_user_manager, [auth_backend])

current_active_user = fastapi_users.current_user(active=True)
