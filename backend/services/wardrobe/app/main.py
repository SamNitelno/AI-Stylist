from contextlib import asynccontextmanager

from app.api.v1.photos import photos_router
from app.core.db import create_db_and_tables
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(photos_router, "/api/v1", ["photos"])
