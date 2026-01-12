import asyncio
import logging
import sys
import os
from aiogram import Dispatcher, Bot, F,Router
from aiogram.filters import CommandStart, Command, BaseFilter
from aiogram.types import Message, FSInputFile, URLInputFile, ReplyKeyboardMarkup, KeyboardButton,InlineKeyboardButton,CallbackQuery,InlineKeyboardMarkup,InputMediaPhoto
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.enums import ChatType
import json
import os
import uuid
import yt_dlp
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton
from states import GuardState
from dotenv import load_dotenv
load_dotenv()
GROUP_USERNAME = "@checker_bot111"
admins = ["2022827071"]
guard_router = Router()
TMP_DIR = "/tmp"

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text = "Ob-havo")],
        [KeyboardButton(text = "Video Yuklab olish")],
    ],
    resize_keyboard=True
)


button = InlineKeyboardBuilder()
button.row(InlineKeyboardButton(text="Obuna bo'lish", url=f"https://t.me/{GROUP_USERNAME.strip('@')}"))
button.row(InlineKeyboardButton(text="Obuna bo'lish", url="https://www.youtube.com/@fayztalim"))
button.row(InlineKeyboardButton(text="Obuna bo'lish", url="https://www.instagram.com/fayz_talim/"))
button.row(InlineKeyboardButton(text="Tekshirish☑️", callback_data="tekshirish"))


async def check_subscription(bot: Bot, user_id):
    member = await bot.get_chat_member(chat_id=GROUP_USERNAME, user_id=user_id)
    return member.status in ["member", "administrator", "creator"]


@guard_router.message(CommandStart())
async def bot_start(message: Message, bot: Bot):
    await message.answer(f"Salom, {message.from_user.full_name}!")

    user_id = message.from_user.id
    is_subscribed = await check_subscription(bot, user_id)

    if is_subscribed:
        await message.reply("Botdan foydalanishingiz mumkin!", reply_markup=main_menu)
    else:
        await message.reply(
            "Botdan foydalanish uchun avval kanalimizga obuna bo'ling:",
            reply_markup=button.as_markup()
        )


@guard_router.callback_query(F.data == "tekshirish")
async def check_subscription_callback(callback: CallbackQuery):
    user_id = callback.from_user.id
    is_subscribed = await check_subscription(callback.bot, user_id)

    if is_subscribed:
        await callback.answer("✅ Obuna tasdiqlandi! Endi botdan foydalanishingiz mumkin.",
                              show_alert=True)
    else:
        await callback.answer(
            "❌ Siz hali obuna bo'lmagansiz. Iltimos, obuna bo'ling va qayta tekshirishni bosing.",
            show_alert=True,
            reply_markup=button.as_markup()
        )


@guard_router.message(F.text == "Tekshirish☑️")
async def ask_city(message: Message, state: FSMContext):
    await state.set_state(GuardState.waiting_for_sub)
    await message.answer("Tekshirish")


@guard_router.message(GuardState.waiting_for_sub)
async def weather_handler(message: Message, state: FSMContext):
    await message.answer(check_subscription(message.text))
    await state.clear()


