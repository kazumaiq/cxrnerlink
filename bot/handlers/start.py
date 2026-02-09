import logging

from aiogram import types
from aiogram.filters import Command

from handlers.presave import presave_handler
from keyboards import start_keyboard
from texts import DESCRIPTION

logger = logging.getLogger(__name__)


async def start_handler(message: types.Message):
    text = message.text or ""
    if text.startswith("/start presave_"):
        await presave_handler(message)
        return

    logger.info("Start command from user %s", message.from_user.id)
    await message.reply(DESCRIPTION, reply_markup=start_keyboard)
