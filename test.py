# test.py
try:
    from bot.config import BOT_TOKEN, BACKEND_URL
    print(f"BOT_TOKEN: {BOT_TOKEN[:10]}...")
    print(f"BACKEND_URL: {BACKEND_URL}")
    print("Config ok")
except Exception as e:
    print(f"Config error: {e}")

try:
    from aiogram import Bot, Dispatcher
    print("Aiogram ok")
except Exception as e:
    print(f"Aiogram error: {e}")

try:
    from bot.handlers.start import start_handler
    print("Handlers ok")
except Exception as e:
    print(f"Handlers error: {e}")