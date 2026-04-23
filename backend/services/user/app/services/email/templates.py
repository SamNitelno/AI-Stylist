import os
from dataclasses import dataclass
from typing import Protocol

from dotenv import load_dotenv

load_dotenv()
FRONTEND_URL = os.getenv("FRONTEND_URL", "https://localhost:3000")


class EmailTemplate(Protocol):
    subject: str
    plain_text: str
    html: str


@dataclass
class RestoreTemplate:
    token: str

    def __post_init__(self):
        self.subject = "Восстановление аккаунта AI-стилист"
        self.plain_text = f"Перейдите по ссылке ниже, чтобы восстановить аккаунт:\n{FRONTEND_URL}/restore?token={self.token}"
        self.html = None


@dataclass
class VerifyTemplate:
    token: str

    def __post_init__(self):
        self.subject = "Подтверждение регистрации AI-стилист"
        self.plain_text = f"Перейдите по ссылке ниже, чтобы подтвердить регистрацию:\n{FRONTEND_URL}/confirm?token={self.token}"
        self.html = None
