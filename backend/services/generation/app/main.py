from contextlib import asynccontextmanager
from pathlib import Path

from app.api.v1.generation import (
    generation_router,
)
from app.core.db import create_db_and_tables
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

origins = ["http://localhost:5500"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generation_router, prefix="/api/v1", tags=["generation"])


@app.get("/main")
def main_page():
    with open(
        Path(__file__).parent / "example/index.html", encoding="utf-8"
    ) as file:
        return HTMLResponse(file.read())
