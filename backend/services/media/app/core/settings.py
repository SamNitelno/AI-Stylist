from urllib.parse import quote_plus

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    # Database
    DB_USER: str = "admin"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "media"
    DB_HOST: str = "media-db"
    DB_PORT: int = 5432

    @property
    def DATABASE_URL(self) -> str:
        safe_password = quote_plus(self.DB_PASSWORD)

        return (
            f"postgresql+asyncpg://{self.DB_USER}:{safe_password}@"
            f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    # Yandex Object Storage (S3 совместимый)
    REGION_NAME: str = "ru-central1"
    YANDEX_S3_ENDPOINT: str = "https://storage.yandexcloud.net"
    YANDEX_S3_BUCKET: str = "ai-stylist-2"
    YANDEX_S3_ACCESS_KEY: str
    YANDEX_S3_SECRET_KEY: str

    # TODO заменить на CDN / Public URL, пока что дублирует YANDEX_S3_ENDPOINT
    CDN_BASE_URL: str = "https://storage.yandexcloud.net"

    # App
    APP_ENV: str = "development"

    JWT_SIGNING_ALGORITHM: str = "ES256"

    class Config:
        env_file = ".env"


settings = Settings()
