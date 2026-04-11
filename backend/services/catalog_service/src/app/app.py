from contextlib import asynccontextmanager

from app.api.v1.parse import parse_router
from app.core.db import create_db_and_tables
from fastapi import FastAPI

app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(parse_router, prefix="/parse", tags=["parse"])