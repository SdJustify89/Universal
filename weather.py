import requests
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from states import WeatherState

weather_router = Router()


def get_weather(city):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo = requests.get(geo_url).json()
    if not geo.get("results"):
        return "❌ Shahar topilmadi"

    lat = geo["results"][0]["latitude"]
    lon = geo["results"][0]["longitude"]
    name = geo["results"][0]["name"]

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    w = requests.get(weather_url).json()["current_weather"]

    return (
        f"📍 {name}\n"
        f"🌡 {w['temperature']}°C\n"
        f"💨 {w['windspeed']} km/soat"
    )


@weather_router.message(F.text == "Ob-havo")
async def ask_city(message: Message, state: FSMContext):
    await state.set_state(WeatherState.waiting_for_city)
    await message.answer("🏙 Shahar nomini kiriting")


@weather_router.message(WeatherState.waiting_for_city)
async def weather_handler(message: Message, state: FSMContext):
    await message.answer(get_weather(message.text))
    await state.clear()
