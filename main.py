import os
import time
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
TIMEZONE = os.environ.get("TIMEZONE", "Europe/Moscow")

MESSAGE = "ОСАНКА\n\nВстань на 2 минуты: плечи вниз, шея длинная, 10 спокойных шагов."

def send_telegram_message(text: str) -> None:
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    response = requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": text,
        },
        timeout=20,
    )
    response.raise_for_status()

def should_send_now(now: datetime) -> bool:
    # Monday=0, Sunday=6
    is_workday = now.weekday() < 5
    is_working_hour = 9 <= now.hour <= 16
    is_exact_hour = now.minute == 0
    return is_workday and is_working_hour and is_exact_hour

def main() -> None:
    print("Posture reminder bot started", flush=True)
    last_sent_key = None

    while True:
        now = datetime.now(ZoneInfo(TIMEZONE))
        sent_key = now.strftime("%Y-%m-%d %H:%M")

        if should_send_now(now) and sent_key != last_sent_key:
            try:
                send_telegram_message(MESSAGE)
                last_sent_key = sent_key
                print(f"Sent reminder at {sent_key}", flush=True)
            except Exception as exc:
                print(f"Send failed: {exc}", flush=True)

        time.sleep(30)

if __name__ == "__main__":
    main()
