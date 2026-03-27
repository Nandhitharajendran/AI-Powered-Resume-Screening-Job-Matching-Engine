import aiosmtplib
from email.message import EmailMessage

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

EMAIL_ADDRESS = "nandhitharajendran28@gmail.com"
EMAIL_PASSWORD = "ikfk oawi fdmh rbup"


async def send_email(to_email: str, subject: str, content: str):

    message = EmailMessage()

    message["From"] = EMAIL_ADDRESS
    message["To"] = to_email
    message["Subject"] = subject

    message.set_content(content)

    await aiosmtplib.send(
        message,
        hostname=SMTP_HOST,
        port=SMTP_PORT,
        start_tls=True,
        username=EMAIL_ADDRESS,
        password=EMAIL_PASSWORD,
    )