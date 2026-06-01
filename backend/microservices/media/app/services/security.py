from pathlib import Path
from typing import Annotated
from uuid import UUID

import jwt
from app.core.settings import settings
from app.schemas.users import User
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

security = HTTPBearer()

# Load public key from services directory
public_key_path = Path(__file__).parent / "public.pem"

with open(public_key_path) as key:
    PUBLIC_KEY = key.read()


async def decode_jwt_token(token: str):
    try:
        payload = jwt.decode(
            token, PUBLIC_KEY, algorithms=[settings.JWT_SIGNING_ALGORITHM]
        )
        return payload
    except jwt.PyJWTError:
        return None


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
) -> User:
    token = credentials.credentials
    payload = await decode_jwt_token(token)

    if payload is None:
        return None

    user_id = payload.get("sub")

    if user_id is None:
        return None

    return User(id=user_id)


async def get_current_active_user(
    user: Annotated[UUID, Depends(get_current_user)],
) -> User:

    if user.id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не авторизован. Предоставьте валидный Bearer токен.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # if not user.is_active:
    #     raise HTTPException(
    #         status_code=status.HTTP_400_BAD_REQUEST,
    #         detail="Пользователь деактивирован",
    #     )

    return user
