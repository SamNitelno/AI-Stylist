from asyncio import sleep
from enum import Enum
from os import getenv
from typing import Annotated, Literal

import httpx
from dotenv import load_dotenv
from fastapi import (
    APIRouter,
    Body,
    WebSocket,
    WebSocketDisconnect,
)
from loguru import logger
from pydantic import BaseModel, Field

generation_router = APIRouter()

POLZA_BASE_URL = "https://polza.ai/api"
POLZA_POST_MEDIA_URL = "/v1/media"
POLZA_POLLING_INTERVAL = 4

load_dotenv()
POLZA_TOKEN = getenv("POLZA_TOKEN")
POLZA_HEADERS = {
    "Authorization": f"Bearer {POLZA_TOKEN}",
}


class GenerationRequest(BaseModel):
    prompt: str
    image_urls: list[str] = []
    model: str = Field(
        description="Модель используемая в генерации изображения"
    )
    aspect_ratio: Literal[
        "1:1",
        "2:3",
        "3:2",
        "3:4",
        "4:3",
        "4:5",
        "5:4",
        "9:16",
        "16:9",
        "21:9",
        "auto",
    ] = Field(description="Соотношение сторон выхода", default="3:4")


class PolzaQuality(Enum):
    BASIC = "basic"
    MEDIUM = "medium"
    HIGH = "high"


polza_models = [
    "google/gemini-3.1-flash-image-preview",
    "openai/gpt-5-image",
    "google/gemini-3-pro-image-preview",
    "google/gemini-2.5-flash-image",
    "openai/gpt-5-image-mini",
]


class PolzaGenerationRequest(BaseModel):
    prompt: str
    image_urls: list[str] = []
    aspect_ratio: Literal[
        "1:1",
        "2:3",
        "3:2",
        "3:4",
        "4:3",
        "4:5",
        "5:4",
        "9:16",
        "16:9",
        "21:9",
        "auto",
    ] = Field(description="Соотношение сторон выхода", default="3:4")
    quality: PolzaQuality = Field(
        description="Качество изображения", default=PolzaQuality.MEDIUM
    )
    model: str = Field(
        description="Модель используемая в генерации изображения",
        default="google/gemini-2.5-flash-image",
        examples=polza_models,
    )


@generation_router.post("/polza/generate")
async def start_generation(
    request: Annotated[PolzaGenerationRequest, Body()],
):
    images = []

    for image_url in request.image_urls:
        images.append(
            {
                "type": "url",
                "data": image_url,
            }
        )

    body = {
        "model": request.model,
        "input": {
            "prompt": request.prompt,
            "aspect_ratio": request.aspect_ratio,
            "quality": request.quality.value,
            "images": images,
        },
        "async": True,
    }

    headers = POLZA_HEADERS.copy()
    headers.update({"Content-Type": "application/json"})

    async with httpx.AsyncClient(
        base_url=POLZA_BASE_URL, headers=headers
    ) as client:
        response = await client.post(POLZA_POST_MEDIA_URL, json=body)

        if response.status_code == 200:
            return response.json()
        return {"message": "Error", "code": response.status_code}


async def polza_request_status(gen_id: str) -> dict:
    async with httpx.AsyncClient(base_url=POLZA_BASE_URL) as client:
        response = await client.get(f"{POLZA_POST_MEDIA_URL}/{gen_id}")
        return response.json()


@generation_router.websocket("/polza/status/{gen_id}")
async def get(websocket: WebSocket, gen_id: str):
    await websocket.accept()

    try:
        while True:
            response = await polza_request_status(gen_id)
            await websocket.send_json(response)
            await sleep(POLZA_POLLING_INTERVAL)
    except WebSocketDisconnect:
        logger.info(f"Веб-сокет разорвал соединение, gen_id: {gen_id}")
