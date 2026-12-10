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
    review = State()
    film_id = State()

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
    await message.answer("Введите оценку фильма:")
    await state.set_state(AddMovie.rating)

@router_hw3.message(AddMovie.rating)
async def add_rating(message: Message, state: FSMContext):
    if not message.text or not message.text.isdecimal():
        await message.answer("Введите число:")
        return

    if not 1 <= int(message.text) <= 10:
        await message.answer("Введите оценку от 1 до 10:")
        return

    await state.update_data(rating=int(message.text))
    await message.answer("Введите отзыв о фильме:")
    await state.set_state(AddMovie.review)

@router_hw3.message(AddMovie.review)
async def add_review(message: Message, state: FSMContext):
    await state.update_data(review=message.text)
    await message.answer("Создайте артикул фильма:")
    await state.set_state(AddMovie.film_id)

@router_hw3.message(AddMovie.film_id)
async def add_film_id(message: Message, state: FSMContext):
    if not message.text or not message.text.isdecimal():
        await message.answer("Артикул должен быть числом:")
        return

    await state.update_data(film_id=int(message.text))
    data = await state.get_data()

    await main_db_hw4.add_movie_db(name=data["name"],genre=data["genre"],film_id=data["film_id"]
    )

    await main_db_hw4.add_review_db(rating=data["rating"],review=data["review"],film_id=data["film_id"]
    )

    await message.answer(f"Название - {data['name']}\n"f"Жанр - {data['genre']}\n"f"Оценка - {data['rating']}\n"f"Отзыв - {data['review']}\n"f"Артикул - {data['film_id']}"
    )

    await state.clear()
