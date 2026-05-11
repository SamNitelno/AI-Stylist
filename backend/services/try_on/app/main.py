from contextlib import asynccontextmanager

from app.api.v1.try_on import try_on_router
from app.core.db import create_db_and_tables
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


app.include_router(try_on_router, prefix="/api/v1", tags=["try-on"])
