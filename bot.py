import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, FSInputFile
from pathlib import Path

logging.basicConfig(level=logging.INFO)

API_TOKEN = '8509967956:AAE2vZ1zaulnbOH743nB6kibDn-YTEqEU40'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

user_progress = {}

def make_keyboard(options):
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=opt)] for opt in options],
        resize_keyboard=True
    )

quiz = [
    {"question": "Какая это кошка?", "image": "media/cat1.jpg", "options": ["Британская", "Сиамская", "Мейн-кун"], "answer": "Сиамская"},
    {"question": "Какой это музыкальный инструмент?", "image": "media/guitar.jpg", "options": ["Гитара", "Пианино", "Скрипка"], "answer": "Гитара"},
    {"question": "Какая страна на карте?", "image": "media/france.jpg", "options": ["Франция", "Италия", "Испания"], "answer": "Франция"},
    {"question": "Какой это фрукт?", "image": "media/apple.jpg", "options": ["Яблоко", "Апельсин", "Груша"], "answer": "Яблоко"},
    {"question": "Какое это животное?", "image": "media/dog.jpg", "options": ["Пес", "Волк", "Лиса"], "answer": "Пес"},
    {"question": "Какая планета на изображении?", "image": "media/mars.jpg", "options": ["Марс", "Юпитер", "Венера"], "answer": "Марс"},
    {"question": "Какой цвет на флаге?", "image": "media/flag_ger.jpg", "options": ["Желтый", "Черный", "Красный"], "answer": "Черный"},
    {"question": "Какой это транспорт?", "image": "media/car.jpg", "options": ["Машина", "Велосипед", "Самолет"], "answer": "Машина"},
    {"question": "Какой это напиток?", "image": "media/coffee.jpg", "options": ["Кофе", "Чай", "Сок"], "answer": "Кофе"},
    {"question": "Какое это животное?", "image": "media/elephant.jpg", "options": ["Слон", "Носорог", "Бегемот"], "answer": "Слон"}
]

@dp.message(Command("start"))
async def start(message: types.Message):
    user_progress[message.from_user.id] = 0
    await message.answer("Привет! Начнем викторину 🎉")
    await send_question(message.from_user.id)

async def send_question(user_id):
    idx = user_progress[user_id]
    if idx >= len(quiz):
        await bot.send_message(user_id, "Поздравляем! Вы прошли викторину 🎉")
        return

    q = quiz[idx]
    img_path = Path(q["image"])
    if not img_path.exists():
        await bot.send_message(user_id, f"Файл {q['image']} не найден")
        return

    keyboard = make_keyboard(q["options"])
    await bot.send_photo(user_id, FSInputFile(img_path), caption=q["question"], reply_markup=keyboard)

@dp.message()
async def answer(message: types.Message):
    user_id = message.from_user.id
    idx = user_progress.get(user_id, 0)
    if idx >= len(quiz):
        await message.answer("Викторина уже завершена. Введите /start для новой игры.")
        return

    correct_answer = quiz[idx]["answer"]
    if message.text == correct_answer:
        await message.answer("Правильно!")
    else:
        await message.answer(f"Неправильно! Правильный ответ: {correct_answer}")

    user_progress[user_id] += 1
    await send_question(user_id)

async def main():
    logging.info("Бот запускается...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
