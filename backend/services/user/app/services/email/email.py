import asyncio
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import aiosmtplib
from app.core.settings import settings
from app.services.email.templates import EmailTemplate
from app.utils.decorators import Retry


class EmailSender:
    def __init__(self):

        self.EMAIL_HOSTNAME = settings.EMAIL_HOSTNAME
        self.EMAIL_USERNAME = settings.EMAIL_USERNAME
        self.EMAIL_PASSWORD = settings.EMAIL_PASSWORD

        missing = []

        if not self.EMAIL_HOSTNAME:
            missing.append("EMAIL_HOSTNAME")
        if not self.EMAIL_USERNAME:
            missing.append("EMAIL_USERNAME")
        if not self.EMAIL_PASSWORD:
            missing.append("EMAIL_PASSWORD")

        if missing:
            raise ValueError(
                f"В .env отсутствуют переменные окружения необходимые для отправки писем: {', '.join(missing)}"
            )

    async def send_email_template(self, email: str, template: EmailTemplate):
        await self.send_email(
            email,
            subject=template.subject,
            plain_text=template.plain_text,
            html=template.html,
        )

    @Retry(repeat=3, wait_time=3, exceptions=(ConnectionError, TimeoutError))
    async def send_email(
        self,
        user_email: str,
        /,
        subject: str,
        plain_text: str | None = None,
        html: str | None = None,
    ) -> None:

        if plain_text is None and html is None:
            raise ValueError(
                "Не передан хотя бы один из аргументов: plain_text или html"
            )

        message = MIMEMultipart("alternative")
        message["From"] = self.EMAIL_USERNAME
        message["To"] = user_email
        message["Subject"] = subject

        plain_text_message = MIMEText(plain_text, "plain", "utf-8")
        message.attach(plain_text_message)

        if html is not None:
            html_message = MIMEText(html, "html", "utf-8")
            message.attach(html_message)

        asyncio.create_task(
            aiosmtplib.send(
                message,
                hostname=self.EMAIL_HOSTNAME,
                username=self.EMAIL_USERNAME,
                password=self.EMAIL_PASSWORD,
                port=587,
                start_tls=True,
            )
        )


sender = EmailSender()
