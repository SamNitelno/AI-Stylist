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

    TRY_ON_START_TOPIC: str = "try-on.start"
    TRY_ON_RESULT_TOPIC: str = "try-on.completed"
    KAFKA_HOST: str = "kafka"
    KAFKA_PORT: int = 29092

    JWT_SIGNING_ALGORITHM: str = "ES256"

    @property
    def KAFKA_URL(self) -> str:
        return f"{self.KAFKA_HOST}:{self.KAFKA_PORT}"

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
