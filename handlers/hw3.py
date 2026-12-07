from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import main_db_hw4


router_hw3 = Router()


class AddMovie(StatesGroup):
    name = State()
    genre = State()
    rating = State()


@router_hw3.message(Command("film"))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите название фильма:")
    await state.set_state(AddMovie.name)


@router_hw3.message(AddMovie.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введите жанр фильма:")
    await state.set_state(AddMovie.genre)


@router_hw3.message(AddMovie.genre)
async def add_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await message.answer("Введите оценку фильма от 1 до 10:")
    await state.set_state(AddMovie.rating)


@router_hw3.message(AddMovie.rating)
async def add_rating(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите оценку числом!")
        return
    rating = int(message.text)
    if rating < 1 or rating > 10:
        await message.answer("Оценка должна быть от 1 до 10!")
        return

    await state.update_data(rating=rating)

    data = await state.get_data()


    await main_db_hw4.add_movie_db(name=data['name'], genre=data['genre'], rating=data['rating'])

    await message.answer(
        f"Фильм добавлен!\n"
        f"Названиефильма:  {data['name']}\n"
        f"Жанр: {data['genre']}\n"
        f"Оценка: {data['rating']}/10"
    )
    await state.clear()