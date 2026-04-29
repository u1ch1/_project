import asyncio
from aiogram import Bot, Dispatcher
from database.db import init_db

# Импортируем наши роутеры из папки handlers
from handlers.start import router as start_router
from handlers.menu import router as menu_router
from handlers.add_service import router as add_service_router  # Наш новый роутер


async def main():
    await init_db()

    bot = Bot(token="8432255281:AAGBXPse-DG_5aNwgY_-BUOuAGaG7S6VKCI")
    dp = Dispatcher()



    # "Внедряем зависимости" в диспетчер
    dp.include_router(start_router)
    dp.include_router(menu_router)
    dp.include_router(add_service_router)  # Подключаем сюда!

    print("Бот запущен и готов к работе!")
    # При запуске polling можно указать время ожидания
    await dp.start_polling(bot, request_timeout=60)


if __name__ == "__main__":
    asyncio.run(main())