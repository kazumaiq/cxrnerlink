import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

BOT_TOKEN = os.getenv("BOT_TOKEN")
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000/api")
BACKEND_TIMEOUT = float(os.getenv("BACKEND_TIMEOUT", "8"))
WEB_APP_URL = os.getenv("WEB_APP_URL", "http://localhost:5173")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found in .env")
