import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command

from config import BOT_TOKEN
from handlers.create_release import create_release_handler
from handlers.fallback import fallback_handler
from handlers.generate_link import generate_link_handler
from handlers.start import start_handler
from services.backend_client import close_client, init_client

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


async def on_startup():
    init_client()
    logger.info("Bot started")


async def on_shutdown():
    await close_client()
    logger.info("Bot stopped")


dp.startup.register(on_startup)
dp.shutdown.register(on_shutdown)

dp.message.register(start_handler, Command("start"))
dp.message.register(generate_link_handler, F.text == "Сгенерировать ссылку")
dp.message.register(create_release_handler, F.text.regexp(r"^\d{12,14}$"))
dp.message.register(fallback_handler, F.text)


async def main():
    try:
        await dp.start_polling(bot)
    except Exception as exc:
        logger.error("Polling error: %s", exc)


if __name__ == "__main__":
    asyncio.run(main())
