from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
import asyncio

# 🔑 Токен твоего бота
BOT_TOKEN = "8188239890:AAGi6Nq69BnnAeaqdt3I2DJ0zPbyF8fn8s8"

# 🌐 Адрес твоего мини-приложения (открывается ВНУТРИ Telegram)
MINI_APP_URL = "https://jane02.ct.ws/"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    # 🎮 Кнопка с WebApp (открывает mini app прямо в Telegram)
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🎮 Играть", web_app=WebAppInfo(url=MINI_APP_URL))]
        ]
    )

    # 💬 Красивое приветственное сообщение
    text = (
        "🛁 <b>Привет!</b>\n\n"
        "Добро пожаловать в <b>Баню 2</b> 🔥\n\n"
        "Нажми кнопку <b>«Играть»</b> ниже, чтобы начать греться, "
        "тапать баньку и получать удовольствие! 😎"
    )

    await message.answer(text, reply_markup=keyboard, parse_mode="HTML")

# 🚀 Запуск
async def main():
    print("✅ Бот 'Баня 2' запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
