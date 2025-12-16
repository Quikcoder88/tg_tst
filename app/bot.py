import asyncio
from aiogram import Bot, Dispatcher
from router import router
from db.models import async_main


async def main():
    await async_main()  # подготовка базы
    bot = Bot(token="7476760160:AAF4M7OMkCQbg4qGSP7HnaPIDpzBejp0kzY")
    dp = Dispatcher()
    dp.include_router(router)
    print("Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")  # это не отрабатывает, по крайней мере на линухе
