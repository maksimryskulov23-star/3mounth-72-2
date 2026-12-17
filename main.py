
import asyncio
import logging
from handlers import commands, echo, fsm_add_products, hw3, fsm_edit_products, fsm_delete_products, fsm_registration_staff
from config import dp, bot
from database import db, main_db_hw4
from aiogram.types import BotCommand

async def set_commands():
    commands = [
        BotCommand(command='start', description='Старт бота'),
        BotCommand(command='mem', description='Отправка фото'),
        BotCommand(command='add_product', description='Заполнение товара'),
        BotCommand(command='products', description='Просмотр товара')
    ]
    await bot.set_my_commands(commands)

async def on_startup():
    await db.init_db()
    await set_commands()
    await main_db_hw4.create_table()
    await bot.send_message(chat_id=653405287, text="Бот запущен")
    


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=hw3.router_hw3)
dp.include_router(router=fsm_edit_products.router_fsm_edit)
dp.include_router(router=fsm_delete_products.router_fsm_delete)
dp.include_router(router=fsm_registration_staff.router_staff)
dp.include_router(router=echo.router_echo)


dp.startup.register(on_startup)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))