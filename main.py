import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE = "https://img.magnific.com/free-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"

STICKER = "CAACAgIAAxkBAAObayDdi5akx269x4tKcuZHbpf-2nUAAmBlAAI0j6BJg9zuciQ1KLI9BA"

@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum sizga nima yordam kerak!")


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Sizga nima yordam bera olaman!")


@dp.message(F.text)
async def get_text(message: Message):
    text = message.text.strip().lower()

    if text in {"hi", "salom"}:
        await message.reply("Hi 👋 nima gap")
    elif text == "nima gap":
        await message.reply("nima gap 😅")
    elif text == "сматри мне":
        await message.reply("чо тебе тупой кожаный 🤪")
    elif text == "шохжохона знаеш?":
        await message.reply("да я знаю он бот не мужык 🤣🤣😂😂😁")
    else:
        await message.reply("😮")


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE,caption="ha rasm yahshi")


@dp.message(F.sticker)
async def get_sticker(message: Message):
    await message.answer_sticker(STICKER,)


async def main():
    if not TOKEN:
        raise ValueError("Не найден BOT_TOKEN в .env или переменных окружения")
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())