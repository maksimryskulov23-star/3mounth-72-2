import aiosqlite
from database import queries_hw4

path_db = "database/bot.db"

async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries_hw4.table_movies)
        await conn.commit()

async def add_movie_db(name, genre, rating):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries_hw4.insert_movie,(name, genre, rating))
        await conn.commit()