from os import getenv
from typing import Annotated
from uuid import UUID

import jwt
from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

load_dotenv()
PUBLIC_KEY = getenv("PUBLIC_KEY")

security = HTTPBearer()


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
