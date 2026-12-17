import aiosqlite
from database import quereies

path_db = "database/bot.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(quereies.table_products)
        await conn.execute(quereies.table_products_details)
        await conn.commit()
    print("База данных подключена")

async def add_product_db(name, price, description, photo, category, product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(quereies.insert_product, (name, price, photo, product_id))
        await conn.execute(quereies.insert_product_details, (category, description, product_id))
        await conn.commit()
    
async def get_products_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_products)
        products = await cursor.fetchall()
    return products
