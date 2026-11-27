
import os
import requests
from dotenv import load_dotenv

load_dotenv()


def send_telegram_message(message):
    """
    Envia uma mensagem para o Telegram
    utilizando a Telegram Bot API.
    """

    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise ValueError(
            "Configure TELEGRAM_BOT_TOKEN e "
            "TELEGRAM_CHAT_ID no arquivo .env"
        )

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    response = requests.post(
        url,
        json=payload,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if not data.get("ok"):
        raise RuntimeError(
            "O Telegram não confirmou o envio."
        )

    return True
