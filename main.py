
import asyncio
import logging
from handlers import commands, echo, fsm_add_products, hw3
from config import dp, bot


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=hw3.router_hw3)


dp.include_router(router=echo.router_echo)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))