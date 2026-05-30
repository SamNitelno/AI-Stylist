import logging
from pathlib import Path
from typing import Annotated

import jwt
from app.core.settings import settings
from app.schemas.user import User
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import (
    DecodeError,
    ExpiredSignatureError,
    InvalidAudienceError,
    InvalidIssuerError,
    InvalidSignatureError,
    PyJWTError,
)


def read_public_key(path: str):
    with open(path) as key:
        return key.read()


logger = logging.getLogger(__name__)
security = HTTPBearer()
PUBLIC_KEY = read_public_key(Path(__file__).parent / "public.pem")


async def decode_jwt_token(token: str):
    try:
        payload = jwt.decode(
            token,
            PUBLIC_KEY,
            algorithms=[settings.JWT_SIGNING_ALGORITHM],
            audience="fastapi-users:auth",
        )
        return payload
    except ExpiredSignatureError:
        logger.warning("JWT expired")
        return None
    except InvalidSignatureError:
        logger.error("JWT signature invalid. Check key/algorithm match.")
        return None
    except (DecodeError, InvalidAudienceError, InvalidIssuerError) as e:
        logger.error(f"JWT validation failed: {e}")
        return None
    except PyJWTError as e:
        logger.exception(f"Unexpected JWT error: {e}")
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
    user: Annotated[User, Depends(get_current_user)],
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
