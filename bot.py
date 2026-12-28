# -*- coding: utf-8 -*-
"""KURO DATE — бот-запускалка Telegram Mini App «рандомайзер свиданий»."""
import asyncio
import logging
import os

from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import (
    BotCommand,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    MenuButtonWebApp,
    Message,
    WebAppInfo,
)

load_dotenv()

BOT_TOKEN = (os.getenv("BOT_TOKEN") or "").strip()
MINIAPP_URL = (os.getenv("MINIAPP_URL") or "https://ta4erok.github.io/kuro-date-twa/").strip()

GREETING = (
    "🎲 <b>KURO DATE</b> — рандомайзер свиданий\n\n"
    "180 идей на любой вкус: уютные вечера, поездки, еда, культура, спорт.\n"
    "Крути рулетку, фильтруй по настроению и бюджету, сохраняй в избранное, "
    "добавляй свои идеи.\n\n"
    "Жми кнопку ниже 👇"
)

dp = Dispatcher()


def app_kb() -> InlineKeyboardMarkup:
    """Кнопка запуска Mini App."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🎲 Открыть KURO DATE", web_app=WebAppInfo(url=MINIAPP_URL))]
        ]
    )


@dp.message(Command("start", "help"))
async def cmd_start(message: Message) -> None:
    """Приветствие + кнопка запуска Mini App."""
    await message.answer(GREETING, reply_markup=app_kb())


@dp.message()
async def fallback(message: Message) -> None:
    """Ответ на любой текст."""
    await message.answer("Я на связи. Жми /start — покажу кнопку запуска 🎲", reply_markup=app_kb())


async def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN не задан")
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    # Постоянная кнопка меню «Открыть KURO DATE» слева от поля ввода
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="🎲 KURO DATE", web_app=WebAppInfo(url=MINIAPP_URL))
    )
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Открыть KURO DATE"),
            BotCommand(command="help", description="Что умеет бот"),
        ]
    )
    me = await bot.get_me()
    logging.info("Бот запущен: @%s", me.username)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
