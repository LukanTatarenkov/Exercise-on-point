import asyncio
import logging
from os import getenv

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

load_dotenv()  # завантажуємо .env файл

# Беремо токен з .env або змінної оточення
TOKEN = getenv("8726397835:AAHTNImHUR4Gjff6ZuMGd0_gj0x1oypIHWQ")

# Якщо хочете бачити всі помилки під час розробки
logging.basicConfig(level=logging.INFO)

# Створюємо бот з HTML-розміткою за замовчуванням
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

# Dispatcher — основний роутер
dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """ Обробник команди /start """
    await message.answer(
        f"Привіт, {html.bold(message.from_user.full_name)}!\n"
        "Я просто повторюватиму все, що ти напишеш 😄"
    )


@dp.message()
async def echo_handler(message: Message) -> None:
    """ Повторюємо майже все, що надсилає користувач """
    try:
        # Відправляємо копію повідомлення назад
        await message.send_copy(chat_id=message.chat.id)
    except Exception as e:
        # Якщо щось не можна скопіювати (наприклад, стікер без емодзі)
        await message.reply("Не можу скопіювати це повідомлення 😔")


async def main() -> None:
    # Видаляємо вебхук (якщо був) і скидаємо накопичені оновлення
    await bot.delete_webhook(drop_pending_updates=True)

    # Запускаємо long polling
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == "__main__":
    asyncio.run(main())