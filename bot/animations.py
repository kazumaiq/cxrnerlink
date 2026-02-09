import asyncio


async def loading_dots(message, text, duration=2):
    """Animated dots while searching."""
    for i in range(4):
        dots = "." * i
        await message.edit_text(f"{text}{dots}")
        await asyncio.sleep(duration / 4)


async def progress_bar(message, steps=10, duration=2):
    """Progress bar animation."""
    bar_length = 10
    for i in range(steps + 1):
        filled = "█" * (i * bar_length // steps)
        empty = "░" * (bar_length - len(filled))
        progress = f"[{filled}{empty}] {i * 100 // steps}%"
        await message.edit_text(progress)
        await asyncio.sleep(duration / steps)


async def step(message, steps_list, duration=1):
    """Step-by-step animation."""
    for step_text in steps_list:
        await message.edit_text(step_text)
        await asyncio.sleep(duration)


async def generating_link_animation(message, duration=2):
    """Animation for link generation."""
    steps = [
        "Генерирую ссылку...",
        "Создаю превью...",
        "Формирую ссылку...",
        "Готово!",
    ]
    await step(message, steps, duration / len(steps))
