import aiosqlite
from database import queries_hw4

path_db = "database/bot.db"


async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries_hw4.table_movies)
        await conn.execute(queries_hw4.table_reviews)
        await conn.commit()
    print("База данных подключена!")


async def add_movie_db(name, genre, film_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries_hw4.insert_movie, (name, genre, film_id))
        await conn.commit()


async def add_review_db(rating, review, film_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries_hw4.insert_review, (rating, review, film_id))
        await conn.commit()


async def get_movies_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries_hw4.select_movies)
        movies = await cursor.fetchall()
    return movies