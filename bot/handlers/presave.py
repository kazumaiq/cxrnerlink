import logging

from aiogram import types

from services.backend_client import request_json
from texts import PRESAVE_ERROR, PRESAVE_HELP, PRESAVE_SUCCESS

logger = logging.getLogger(__name__)


async def presave_handler(message: types.Message):
    text = message.text or ""
    if not text.startswith("/start presave_"):
        await message.reply(PRESAVE_HELP)
        return

    slug = text.split("presave_", 1)[1].strip()
    if not slug:
        await message.reply(PRESAVE_HELP)
        return

    user_id = message.from_user.id
    logger.info("Presave request for slug %s from user %s", slug, user_id)

    try:
        data = await request_json("POST", f"/releases/{slug}/presave", {"telegram_user_id": user_id})
        await message.reply(PRESAVE_SUCCESS.format(count=data.get("count", 0)))
    except Exception as exc:
        logger.error("Presave error: %s", exc)
        await message.reply(PRESAVE_ERROR)
