from pathlib import Path
from uuid import UUID

from app.core.settings import settings
from app.models.models import User
from app.services.user.manager import get_user_manager
from fastapi_users import FastAPIUsers, models
from fastapi_users.authentication import (
    AuthenticationBackend,
    BearerTransport,
    JWTStrategy,
)

current_dir = Path(__file__).parent.parent

with open(current_dir / "private.pem", encoding="utf-8") as key:
    PRIVATE_KEY = key.read()

with open(current_dir / "public.pem", encoding="utf-8") as key:
    PUBLIC_KEY = key.read()


bearer_transport = BearerTransport(tokenUrl="/api/v1/auth/jwt/login")


def get_jwt_strategy() -> JWTStrategy[models.UP, models.ID]:
    return JWTStrategy(
        secret=PRIVATE_KEY,
        lifetime_seconds=3600,
        algorithm=settings.JWT_SIGNING_ALGORITHM,
        public_key=PUBLIC_KEY,
    )


auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)

fastapi_users = FastAPIUsers[User, UUID](get_user_manager, [auth_backend])

current_active_user = fastapi_users.current_user(active=True)
