from urllib.parse import quote_plus

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    DB_USER: str = "admin"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "media"
    DB_HOST: str = "media-db"
    DB_PORT: int = 5432

    @property
    def DATABASE_URL(self) -> str:
        self.DB_PASSWORD = quote_plus(self.DB_PASSWORD)

        return (
            f"postgresql+asyncpg://{self.DB_USER}/{self.DB_PASSWORD}@"
            f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    # Yandex Object Storage (S3 совместимый)
    YANDEX_S3_ENDPOINT: str = "https://storage.yandexcloud.net"
    YANDEX_S3_ACCESS_KEY: str = ""
    YANDEX_S3_SECRET_KEY: str = ""
    YANDEX_S3_BUCKET: str = "my-media-bucket"

    # CDN / Public URL
    CDN_BASE_URL: str = "https://cdn.example.com"

    # App
    APP_ENV: str = "development"

    class Config:
        env_file = ".env"


settings = Settings()
