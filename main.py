import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import requests

# Load variables from the .env file
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")

dp = Dispatcher()

# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    text = "Salom, bu bot orqali ob-havo ma'lumotlarini bilib olishingiz mumkin. \nXohlagan shahar nomini yozing, biz javob beramiz!!!"
    await message.answer(text)

@dp.message(Command("help"))
async def command_help_handler(message: Message) -> None:
    await message.answer("Sizga qanday yordam kerak?")

@dp.message()
async def echo_all_handler(message: Message) -> None:
    city_name = message.text
    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&units=metric&APPID={API_KEY}")
    if response.status_code == 200:
        data = response.json()['main']['temp']
        await message.answer(f"Bugun {city_name.capitalize()}da {data}° ob-havo")
    else:
        await message.answer("Shahar nomi topilmadi!")

# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())