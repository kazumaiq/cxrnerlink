import os

import httpx


token = os.getenv("BOT_TOKEN")
if not token:
    raise SystemExit("BOT_TOKEN is not set")

url = f"https://api.telegram.org/bot{token}/getMe"

with httpx.Client(timeout=10) as client:
    response = client.get(url)
    response.raise_for_status()
    print(response.json())
