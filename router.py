import requests
import json
import re
import asyncio
import logging
import sys
import os
from aiogram import Dispatcher, Bot, F, Router
from aiogram.filters import CommandStart, Command, BaseFilter
from aiogram.types import Message, FSInputFile, URLInputFile, ReplyKeyboardMarkup, KeyboardButton,InlineKeyboardButton,CallbackQuery,InlineKeyboardMarkup,InputMediaPhoto
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.enums import ChatType
import json
import yt_dlp
import uuid
from dotenv import load_dotenv
load_dotenv()


from weather import weather_router
from media_d import router
from ch_guard import guard_router

BOT_TOKEN =  "7992658033:AAHQgc4SzfEzW2etKFShZqCEs63Lk3ZqhaY"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

async def main():
    logging.basicConfig(level=logging.INFO)
    dp.include_router(weather_router)
    dp.include_router(router)
    dp.include_router(guard_router)
    await dp.start_polling(bot)

asyncio.run(main())
