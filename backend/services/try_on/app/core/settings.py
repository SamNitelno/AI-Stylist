from urllib.parse import quote_plus

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str = "try_on"
    DB_HOST: str = "try-on-db"
    DB_PORT: int = 5432
    JWT_SIGNING_ALGORITHM: str = "ES256"
    GENERATION_HOST: str = "http://generation-service"
    GENERATION_PORT: int = 8000
    GENERATION_ENDPOINT: str = "/api/v1/generate"
    GENERATION_STATUS_ENDPOINT: str = "/api/v1/status"
    GENERATION_POLLING_INTERVAL: int = 3

    @property
    def GENERATION_SERVICE_URL(self) -> str:
        return f"{self.GENERATION_HOST}:{self.GENERATION_PORT}"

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
