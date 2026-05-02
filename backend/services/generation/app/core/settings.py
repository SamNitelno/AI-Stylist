from urllib.parse import quote_plus

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    DB_USER: str = "admin"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "generation"
    DB_HOST: str = "generation-db"
    DB_PORT: int = 5432
    JWT_SIGNING_ALGORITHM: str = "ES256"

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
