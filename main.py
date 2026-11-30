from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
import asyncio
import logging
from decouple import config
import random
from datetime import datetime

token_bot = config("TOKEN")
bot = Bot(token=token_bot)

router = Router()


@router.message(Command(commands=["start"]))
async def start_handler(message: Message):
    #print(f"User отправил > {await message.text}")
    await message.answer("Привет. Что ты хочешь сделать?") 


@router.message(F.text == "Привет")
async def greet_handler(message: Message):
    await message.answer(f"Привет. Твой телеграмм ID: {message.from_user.id}?")

@router.message(Command(commands=("mem")))
async def mem_handler(message: Message):
    photo = FSInputFile("media/image.png")
    await message.answer_photo(photo=photo, caption="Зырь")
    await bot.send_message(chat_id=653405287, text=f"Пользователь {message.from_user.id} нажал на мемчик в {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

@router.message(Command(commands=["time"]))
async def time_handler(message: Message):
    now = datetime.now()
    current_time = now.strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {current_time}")


@router.message(Command(commands=["random"]))
async def random_handler(message: Message):
    number = random.randint(1, 100)
    await message.answer(f"Твоё случайное число: {number}")




async def main():
    dp = Dispatcher()
    dp.include_router(router=router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())