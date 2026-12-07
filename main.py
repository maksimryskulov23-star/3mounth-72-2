
import asyncio
import logging
from handlers import commands, echo, fsm_add_products, hw3
from config import dp, bot
from database import db, main_db_hw4

async def on_startup():
    await db.init_db()
    await main_db_hw4.create_table()
    await bot.send_message(chat_id=653405287, text="Бот запущен")
    


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=hw3.router_hw3)


dp.include_router(router=echo.router_echo)


dp.startup.register(on_startup)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))