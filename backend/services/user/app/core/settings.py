from urllib.parse import quote_plus

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    DB_USER: str = "admin"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "user"
    DB_HOST: str = "user-db"
    DB_PORT: int = 5432

    @property
    def DATABASE_URL(self) -> str:
        safe_password = quote_plus(self.DB_PASSWORD)

        return (
            f"postgresql+asyncpg://{self.DB_USER}:{safe_password}@"
            f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    FRONTEND_PORT: int = 3000
    FRONTEND_URL: str = f"http://localhost:{FRONTEND_PORT}"

    # Отправка писем (smtp)
    EMAIL_HOSTNAME: str = "smtp.gmail.com"
    EMAIL_USERNAME: str
    EMAIL_PASSWORD: str

    # Авторизация гугл
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    GOOGLE_AUTH_SECRET: str

    RESET_PASSWORD_SECRET: str
    VERIFICATION_SECRET: str

    JWT_SIGNING_ALGORITHM: str = "ES256"

    class Config:
        env_file = ".env"


settings = Settings()
