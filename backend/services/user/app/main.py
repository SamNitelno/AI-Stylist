import os
from contextlib import asynccontextmanager

from app.api.v1.avatar import avatar_router
from app.api.v1.info import info_router
from app.core.db import create_db_and_tables
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.services.user.user import auth_backend, fastapi_users
from dotenv import load_dotenv
from fastapi import FastAPI
from httpx_oauth.clients.google import GoogleOAuth2

load_dotenv()
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
GOOGLE_AUTH_SECRET = os.getenv("GOOGLE_AUTH_SECRET")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

google_oauth_client = GoogleOAuth2(
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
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
        google_oauth_client, auth_backend, GOOGLE_AUTH_SECRET
    ),
    prefix="/api/v1/auth/google",
    tags=["auth"],
)
app.include_router(
    avatar_router,
    prefix="/api/v1/customers",
    tags=["customers"],
)
app.include_router(
    info_router,
    prefix="/api/v1/customers",
    tags=["customers"],
)
