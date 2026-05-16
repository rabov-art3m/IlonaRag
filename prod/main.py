import os
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.methods import DeleteWebhook
from dotenv import load_dotenv

from app.database.models import db_main

from app.handlers.start import router_start
from app.handlers.request import router_request
from app.handlers.support import router_support


async def main():
    await db_main()
    
    load_dotenv()
    debug = os.getenv("DEBUG")

    if not debug:
        token = os.getenv("BOT_TOKEN")
        logging.disable(level=logging.INFO)
    else:
        token = os.getenv("BOT_TOKEN_TEST")
        logging.basicConfig(level=logging.INFO)
    
    bot = Bot(token=token)
    dp = Dispatcher()
    
    dp.include_routers(
        router_start,
        router_request,
        router_support
    )
    await bot(DeleteWebhook(drop_pending_updates=True))
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')
