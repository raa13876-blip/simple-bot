"""
Telegram бот-повторяшка (оптимизированная версия)
"""
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
import logging

# Минимальное логирование для экономии ресурсов
logging.basicConfig(
    level=logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Получаем токен из переменной окружения
BOT_TOKEN = os.getenv('BOT_TOKEN')

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден! Добавь его в .env файл")

# Инициализация бота
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    await message.answer(
        "Привет! 👋\n"
        "Я бот-повторяшка. Напиши мне что-нибудь, и я повторю!"
    )

@dp.message(Command("help"))
async def cmd_help(message: Message):
    """Обработчик команды /help"""
    await message.answer(
        "Доступные команды:\n"
        "/start - Начать работу с ботом\n"
        "/help - Показать это сообщение\n\n"
        "Просто напиши мне любое сообщение, и я его повторю!"
    )

@dp.message()
async def echo_message(message: Message):
    """Повторяет все сообщения пользователя"""
    try:
        await message.answer(message.text)
    except Exception as e:
        logger.error(f"Ошибка при отправке сообщения: {e}")

async def main():
    """Запуск бота"""
    logger.warning("Бот запускается...")
    
    try:
        # Запускаем polling с оптимизацией
        await dp.start_polling(
            bot,
            skip_updates=True,
            allowed_updates=["message"],  # Только сообщения
            timeout=30,
            relax=0.1  # Задержка между запросами
        )
    except Exception as e:
        logger.error(f"Ошибка при запуске бота: {e}")
        raise

if __name__ == "__main__":
    asyncio.run(main())
