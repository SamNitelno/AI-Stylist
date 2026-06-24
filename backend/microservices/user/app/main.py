from contextlib import asynccontextmanager

from app.api.v1.favorites import favorites_router
from app.api.v1.profile import info_router
from app.core.db import create_db_and_tables
from app.core.settings import settings
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.services.user.security import auth_backend, fastapi_users
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from httpx_oauth.clients.google import GoogleOAuth2


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

google_oauth_client = GoogleOAuth2(
    client_id=settings.GOOGLE_CLIENT_ID,
    client_secret=settings.GOOGLE_CLIENT_SECRET,
)

app.include_router(
    fastapi_users.get_auth_router(auth_backend, requires_verification=True),
    prefix="/api/v1/auth/jwt",
    tags=["auth"],
)
app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/api/v1/auth",
    tags=["auth"],
)
app.include_router(
    fastapi_users.get_reset_password_router(),
    prefix="/api/v1/auth",
    tags=["auth"],
)
app.include_router(
    fastapi_users.get_verify_router(UserRead),
    prefix="/api/v1/auth",
    tags=["auth"],
)
app.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/api/v1/users",
    tags=["users"],
)
app.include_router(
    fastapi_users.get_oauth_router(
        google_oauth_client, auth_backend, settings.GOOGLE_AUTH_SECRET
    ),
    prefix="/api/v1/auth/google",
    tags=["auth"],
)
app.include_router(
    info_router,
    prefix="/api/v1/customers",
    tags=["customers"],
)
app.include_router(
    favorites_router,
    prefix="/api/v1/favorites",
    tags=["favorites"],
)
