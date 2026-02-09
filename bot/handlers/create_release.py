import logging

import httpx
from aiogram import types

from animations import generating_link_animation, loading_dots
from config import WEB_APP_URL
from services.backend_client import request_json
from texts import (
    ERROR_MESSAGE,
    LINK_MESSAGE,
    NO_RELEASE_MESSAGE,
    PREVIEW_MESSAGE,
    SEARCHING_UPC,
)

logger = logging.getLogger(__name__)


async def create_release_handler(message: types.Message):
    upc = (message.text or "").strip()
    logger.info("UPC received: %s from user %s", upc, message.from_user.id)

    if not upc.isdigit() or len(upc) < 12:
        logger.warning("Invalid UPC: %s", upc)
        await message.reply(ERROR_MESSAGE)
        return

    search_msg = await message.reply(SEARCHING_UPC)
    await loading_dots(search_msg, SEARCHING_UPC)

    try:
        data = await request_json("POST", "/releases/from-upc", {"upc": upc})
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            await search_msg.edit_text(NO_RELEASE_MESSAGE)
        else:
            logger.error("Backend error for UPC %s: %s", upc, exc.response.status_code)
            await search_msg.edit_text(ERROR_MESSAGE)
        return
    except Exception as exc:
        logger.error("Backend request failed: %s", exc)
        await search_msg.edit_text(ERROR_MESSAGE)
        return

    release = data["release"]
    slug = data["slug"]

    title = release.get("title", "Unknown")
    artist = release.get("artist", "Unknown")
    release_date = release.get("release_date", "Unknown")

    preview_text = PREVIEW_MESSAGE.format(title=title, artist=artist, release_date=release_date)
    await search_msg.edit_text(preview_text)

    await generating_link_animation(search_msg)

    preview_url = f"{WEB_APP_URL.rstrip('/')}/release/{slug}"
    link_text = LINK_MESSAGE.format(link=preview_url)
    await search_msg.edit_text(link_text)

    logger.info("Link generated for UPC %s, slug %s", upc, slug)
