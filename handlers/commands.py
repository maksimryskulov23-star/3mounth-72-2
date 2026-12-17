from aiogram import  Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
import random
from datetime import datetime
from config import bot
from handlers import buttons
from database import main_db_hw4, db


router_commands = Router()


@router_commands.message(Command(commands=["start"]))
async def start_handler(message: Message):
    #print(f"User отправил > {await message.text}")
    await message.answer("Привет. Что ты хочешь сделать?", reply_markup=main_buttons) 


@router_commands.message(F.text == "Привет")        
async def greet_handler(message: Message):
    await message.answer(f"Привет. Твой телеграмм ID: {message.from_user.id}?")

@router_commands.message(Command(commands=("mem")))
async def mem_handler(message: Message):
    photo = FSInputFile("media/image.png")
    await message.answer_photo(photo=photo, caption="Зырь")
    await bot.send_message(chat_id=653405287, text=f"Пользователь {message.from_user.id} нажал на мемчик в {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

@router_commands.message(Command(commands=["time"]))
async def time_handler(message: Message):
    now = datetime.now()
    current_time = now.strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {current_time}")


@router_commands.message(Command(commands=["random"]))
async def random_handler(message: Message):
    number = random.randint(1, 100)
    await message.answer(f"Твоё случайное число: {number}")


@router_commands.callback_query(F.data == "mem")
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile("media/image.png")
    await call.message.answer_photo(photo=photo, caption="Зырь")
    await bot.send_message(chat_id=653405287, text=f"Пользователь {call.from_user.id} нажал на мемчик в {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

@router_commands.message(Command("films"))
async def get_movies(message: Message):
    movies = await main_db_hw4.get_movies_db()

    for name, genre, rating, review, film_id in movies:
        await message.answer(
            f"Название - {name}\n"
            f"Жанр - {genre}\n"
            f"Оценка - {rating}\n"
            f"Отзыв - {review}\n"
            f"Артикул - {film_id}"
        )
@router_commands.message(Command('products'))
async def get_products(message: Message):
    staff = await db.get_staff_list_db()
    staff_ids = [user_id for user_id, full_name in staff]
    products = await db.get_products_db()

    for name, price, description, category, product_id, photo in products:
        if message.from_user.id in staff_ids:
            await message.answer_photo(photo=photo, 
                                    caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}", 
                                    reply_markup=buttons.product_actions(product_id=product_id))
        else: 
            await message.answer_photo(photo=photo, 
                                    caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}")


@router_commands.message(Command('staff_list'))
async def staff_list(message: Message):
    staff = await db.get_staff_list_db()
    staff_ids = [user_id for user_id, full_name in staff]

    if message.from_user.id in staff_ids:
        for user_id, full_name in staff:
            await message.answer(f'ФИО - {full_name} \nId - {user_id}')
    else: 
        await message.answer('У вас нет доступов!')