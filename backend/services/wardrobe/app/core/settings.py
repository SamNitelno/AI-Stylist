from pathlib import Path
from urllib.parse import quote_plus

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_USER: str = "admin"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "wardrobe"
    DB_HOST: str = "wardrobe-db"
    DB_PORT: int = 5432
    UPLOADS_PATH: str = Path(__file__).parent.parent / "uploads"

    @property
    def DATABASE_URL(self) -> str:
        self.DB_PASSWORD = quote_plus(self.DB_PASSWORD)

        return (
            f"postgresql+asyncpg://{self.DB_USER}/{self.DB_PASSWORD}@"
            f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    class Config:
        env_file = ".env"


settings = Settings()
