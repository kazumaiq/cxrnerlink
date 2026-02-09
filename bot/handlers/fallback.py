from aiogram import types


async def fallback_handler(message: types.Message):
    text = message.text or ""
    if text.startswith("/start") or text.isdigit() or text == "Сгенерировать ссылку":
        return

    await message.reply("Отправь UPC-код (12–14 цифр) или нажми 'Сгенерировать ссылку'.")
