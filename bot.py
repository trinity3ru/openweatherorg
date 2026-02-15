import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
import config
import random
import openweatherorg


bot = Bot(token=config.TOKEN)

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Hello, world")

@dp.message(Command("help"))
async def help(message: Message):
    await message.answer("This is a help message. I know commands: /start, /help, /weather")

@dp.message(Command("weather"))
async def weather(message: Message):
    try:
        # Получаем данные о погоде
        weather_data = openweatherorg.get_data()
        # Форматируем данные в Markdown
        weather_message = openweatherorg.format_weather_data(weather_data)
        # Отправляем сообщение в Telegram
        await message.answer(weather_message, parse_mode="Markdown")
    except Exception as e:
        await message.answer(f"Ошибка при получении данных о погоде: {e}")

@dp.message(F.text == "Хогвардс")
async def hogwarts(message: Message):
    await message.answer("Welcome to Hogwarts")

@dp.message(F.photo)
async def react_photo(message: Message):
    list = ["Суперфото!", "ОТстой", "Где то я ее видел..."]
    rand_answer = random.choice(list)
    await message.answer(rand_answer) 

@dp.message(F.text.startswith("/"))
async def unknown(message: Message):
    await message.answer("Unknown command")

@dp.message()
async def echo(message: Message):
    await message.answer(message.text)          

async def main():
    await dp.start_polling(bot)

@dp.message(Command('photo'))
async def photo(message: Message):
    list=["photo1.jpg", "photo2.jpg", "photo3.jpg"]
    rand_photo = random.choice(list)
    await message.answer_photo(photo=rand_photo, caption="Опять отстой")
  

if __name__ == "__main__":
    asyncio.run(main())