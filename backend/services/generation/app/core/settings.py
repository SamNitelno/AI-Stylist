from enum import Enum
from typing import Literal
from urllib.parse import quote_plus

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Quality(Enum):
    BASIC = "basic"
    MEDIUM = "medium"
    HIGH = "high"


class Settings(BaseSettings):
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str = "generation_"
    DB_HOST: str = "generation-db"
    DB_PORT: int = 5432
    JWT_SIGNING_ALGORITHM: str = "ES256"

    GENERATION_QUALITY: Quality = Quality.MEDIUM
    GENERATION_ASPECT_RATIO: Literal[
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
    ] = "3:4"
    GENERATION_MODEL: Literal[
        "google/gemini-3.1-flash-image-preview",
        "openai/gpt-5-image",
        "google/gemini-3-pro-image-preview",
        "google/gemini-2.5-flash-image",
        "openai/gpt-5-image-mini",
    ] = "google/gemini-2.5-flash-image"

    POLZA_TOKEN: str
    POLZA_BASE_URL: str = "https://polza.ai/api/v1"
    POLZA_POLLING_INTERVAL: int = 3

    TRY_ON_START_TOPIC: str = "try-on.start"
    TRY_ON_RESULT_TOPIC: str = "try-on.completed"
    KAFKA_HOST: str = "kafka"
    KAFKA_PORT: int = 29092

    @property
    def KAFKA_URL(self) -> str:
        return f"{self.KAFKA_HOST}:{self.KAFKA_PORT}"

    @property
    def POLZA_POST_MEDIA_URL(self) -> str:
        return f"{self.POLZA_BASE_URL}/media"

    @property
    def POLZA_HEADERS(self) -> str:
        return {
            "Authorization": f"Bearer {self.POLZA_TOKEN}",
        }

    @property
    def DATABASE_URL(self) -> str:
        encoded_password = quote_plus(self.DB_PASSWORD)

        return (
            f"postgresql+asyncpg://{self.DB_USER}:{encoded_password}@"
            f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    class Config:
        env_file = ".env"


settings = Settings()
