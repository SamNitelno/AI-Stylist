from contextlib import asynccontextmanager

from app.api.v1.items import items_router
from app.api.v1.outfits import outfits_router
from app.core.db import create_db_and_tables
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


app.include_router(items_router, prefix="/api/v1", tags=["items"])
app.include_router(outfits_router, prefix="/api/v1", tags=["outfits"])