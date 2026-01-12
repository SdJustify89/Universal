import os
import uuid
import yt_dlp

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton

from states import VideoState

router = Router()
TMP_DIR = "/tmp"

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ob-havo")],
        [KeyboardButton(text="Video Yuklab olish")],
    ],
    resize_keyboard=True
)

video_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Instagram")],
        [KeyboardButton(text="Youtube")],
        [KeyboardButton(text="back")],
    ],
    resize_keyboard=True
)


def download_video(url):
    filename = os.path.join(TMP_DIR, f"{uuid.uuid4()}.mp4")
    ydl_opts = {
        "format": "bv*+ba/b",
        "merge_output_format": "mp4",
        "outtmpl": filename,
        "quiet": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return filename


@router.message(F.text == "Video Yuklab olish")
async def video_menu_handler(message: Message):
    await message.answer("Platformani tanlang:", reply_markup=video_menu)


@router.message(F.text == "back")
async def video_menu_handler(message: Message):
    await message.answer("Platformani tanlang:", reply_markup=main_menu)


@router.message(F.text.in_(["Instagram", "Youtube"]))
async def platform_handler(message: Message, state: FSMContext):
    await state.set_state(VideoState.waiting_for_link)
    await message.answer("🔗 Video linkini yuboring")


@router.message(VideoState.waiting_for_link)
async def video_download_handler(message: Message, state: FSMContext):
    msg = await message.answer("⏳ Yuklanmoqda...")

    try:
        file_path = download_video(message.text)
        await message.answer_video(FSInputFile(file_path))
        os.remove(file_path)
    except:
        await msg.edit_text("❌ Yuklab bo‘lmadi")

    await state.clear()
