import logging
from aiogram import types

logger = logging.getLogger(__name__)


async def generate_link_handler(message: types.Message):
    logger.info("Generate link button pressed by user %s", message.from_user.id)
    await message.reply("Отправь UPC-код релиза для генерации ссылки.")
