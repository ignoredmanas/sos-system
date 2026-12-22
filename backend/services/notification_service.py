import re
from urllib.parse import quote

import requests
from flask import current_app


def whatsapp_link(phone, message):
    digits = re.sub(r"\D", "", phone).lstrip("0")
    if len(digits) == 10:  # Indian number without country code
        digits = "91" + digits
    return f"https://wa.me/{digits}?text={quote(message)}"


def send_telegram(chat_ids, message):
    token = current_app.config.get("TELEGRAM_BOT_TOKEN")
    if not token:
        return {"status": "not configured", "sent": 0}
    if not chat_ids:
        return {"status": "no telegram contacts", "sent": 0}

    sent = 0
    for chat_id in chat_ids:
        try:
            response = requests.post(
                f"https://api.telegram.org/bot{token}/sendMessage",
                json={"chat_id": chat_id, "text": message},
                timeout=5,
            )
            sent += response.ok
        except requests.RequestException:
            current_app.logger.warning("Telegram send failed")
    return {"status": "sent" if sent else "failed", "sent": sent}


def notify_contacts(contacts, message):
    return {
        "whatsapp_links": [
            {"contact": c.to_dict(), "link": whatsapp_link(c.phone, message)}
            for c in contacts
        ],
        "telegram": send_telegram(
            [c.telegram_chat_id for c in contacts if c.telegram_chat_id], message
        ),
    }
