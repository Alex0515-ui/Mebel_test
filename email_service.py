import smtplib
from email.message import EmailMessage
from config import settings


def send_order_email(user_email: str, items: list[str], total: float):

    msg = EmailMessage()

    msg["Subject"] = "Ваш заказ создан"
    msg["From"] = settings.SMTP_EMAIL
    msg["To"] = user_email

    items_text = "\n".join(items)

    body = (
        f"Ваш заказ успешно создан\n\n"
        f"Товары:\n"
        f"{items_text}\n\n"
        f"Итого: {total}"
    )

    msg.set_content(body)

    with smtplib.SMTP(
        settings.SMTP_HOST,
        settings.SMTP_PORT
    ) as server:

        server.send_message(msg)