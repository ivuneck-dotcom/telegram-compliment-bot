import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import random

TOKEN = "8258608216:AAFaZtrVW-keZSe0fzQMBDfky3l5dwC2ZtY"

compliments = [
    "Ты самая красивая!",
    "Твоя улыбка делает этот мир лучше!",
    "Ты заряжаешь позитивом!",
    "Ты выглядишь потрясающе!",
    "С тобой приятно общаться!",
    "Ты самая лучшая на свете!",
    "Улыбайся почаще!",
    "У тебя очень красивые глаза!",
    "Маникюр - огонь!",
    "Ты танцуешь лучше всех!",
]

keyboard = types.ReplyKeyboardMarkup(
    keyboard=[
        [types.KeyboardButton(text="Хочу комплимент!")]
    ],
    resize_keyboard=True
)

dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет, любимая! Нажимай кнопку и получай бесконечные комплименты!",
        reply_markup=keyboard
    )

@dp.message(lambda message: message.text == "Хочу комплимент!")
async def send_compliment(message: types.Message):
    compliment = random.choice(compliments)
    await message.answer(compliment)

async def main():
    print("Бот запущен ✅")

    # Создаем бота внутри функции (тут уже есть event loop)
    bot = Bot(token=TOKEN)

    # Удаляем старый вебхук
    await bot.delete_webhook(drop_pending_updates=True)

    # Запускаем поллинг
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
