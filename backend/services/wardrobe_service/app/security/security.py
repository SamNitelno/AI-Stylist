from pathlib import Path
from typing import Annotated
from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

security = HTTPBearer()

current_dir = Path(__file__).parent

with open(current_dir / "public.pem") as key:
    PUBLIC_KEY = key.read()


async def decode_jwt_token(token: str):
    try:
        payload = jwt.decode(token, PUBLIC_KEY, algorithms=["RS256"])
        return payload
    except jwt.PyJWTError:
        return None


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
) -> UUID:
    token = credentials.credentials
    payload = await decode_jwt_token(token)

    if payload is None:
        return None

    user_id = payload.get("sub")

    if user_id is None:
        return None

    return user_id


async def get_current_active_user(
    user_id: Annotated[UUID, Depends(get_current_user)],
) -> UUID:

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не авторизован. Предоставьте валидный Bearer токен.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user_id


# from fastapi import  status
# async def get_current_active_user(
#     user_id: Annotated[UUID, Depends(get_current_user)],
# ) -> UserModel:

#     if user is None:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Не авторизован. Предоставьте валидный Bearer токен.",
#             headers={"WWW-Authenticate": "Bearer"},
#         )
#     if not user.is_active:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Пользователь деактивирован",
#         )
#     return user
