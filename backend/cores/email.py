
from fastapi_mail import FastMail, ConnectionConfig, MessageSchema
from cores.Settings import Settings

settings: Settings = Settings()

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_STARTTLS=settings.MAIL_STARTTLS,
    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
    USE_CREDENTIALS=True,
)
class EmailService:

    def __init__(self):
        self.fastMail = FastMail(conf)

    async def sendVerificationEmail(self, email: str, link: str):
        message = MessageSchema(
            subject = "Verify Your Email",
            recipients = email,
            body = link
        )

        await self.fastMail.send_message(message)