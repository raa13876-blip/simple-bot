"""
Telegram бот-повторяшка
"""
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
import logging
from aiohttp import web

# Настройка логирования
logging.basicConfig(level=logging.INFO)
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
    await message.answer(message.text)

# Health check для Bothost
async def health_check(request):
    """Эндпоинт для проверки работы бота"""
    return web.Response(text="OK", status=200)

async def start_web_server():
    """Запуск веб-сервера для health check"""
    app = web.Application()
    app.router.add_get('/health', health_check)
    app.router.add_get('/', health_check)
    
    runner = web.AppRunner(app)
    await runner.setup()
    
    port = int(os.getenv('PORT', 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    logger.info(f"Health check сервер запущен на порту {port}")

async def main():
    """Запуск бота"""
    logger.info("Запуск бота...")
    
    # Запускаем health check сервер
    await start_web_server()
    
    # Запускаем polling
    logger.info("Бот готов к работе!")
    await dp.start_polling(bot, skip_updates=True)

if __name__ == "__main__":
    asyncio.run(main())
