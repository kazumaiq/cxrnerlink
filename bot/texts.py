# texts.py

START_MESSAGE = "CXRNER LINK — отправь UPC для релиза"

DESCRIPTION = (
    "CXRNER LINK — сервис для генерации ссылок на музыкальные релизы.\n"
    "Отправь UPC-код, и я найду релиз, покажу превью и сгенерирую ссылку."
)

GENERATING_MESSAGE = "Генерирую ссылку..."
SEARCHING_UPC = "Ищу релиз..."
SUCCESS_MESSAGE = "Релиз найден!\n{title} — {artist} ({release_date})"
ERROR_MESSAGE = "Произошла ошибка. Попробуй еще раз."
NO_RELEASE_MESSAGE = "Релиз не найден."
PREVIEW_MESSAGE = "Превью: {title} — {artist} ({release_date})"
LINK_MESSAGE = "Ссылка сгенерирована:\n{link}"

PRESAVE_SUCCESS = "Ты в пресейве. В день релиза пришлю уведомление.\nВсего пресейвов: {count}"
PRESAVE_ERROR = "Ошибка пресейва."
PRESAVE_HELP = "Используй /start presave_{slug} для пресейва."
