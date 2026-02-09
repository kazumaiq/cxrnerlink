from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

start_keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Сгенерировать ссылку")]],
    resize_keyboard=True,
)
