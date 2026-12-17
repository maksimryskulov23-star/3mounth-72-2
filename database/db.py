import aiosqlite
from database import quereies

path_db = "database/bot.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(quereies.table_products)
        await conn.execute(quereies.table_products_details)
        await conn.execute(quereies.table_staff)
        await conn.commit()
    print("База данных подключена")

async def add_product_db(name, price, description, photo, category, product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(quereies.insert_product, (name, price, photo, product_id))
        await conn.execute(quereies.insert_product_details, (category, description, product_id))
        await conn.commit()
    
async def get_products_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(quereies.get_products)
        products = await cursor.fetchall()
    return products



async def update_product_db(field, value, product_id):
    if field in ['name', 'price']:
        table = 'products'
    elif field in ['description', 'category']:
       table = 'products_details'
    else:
        # print('Нет таблицы для вашего поля ' + field)
        print(f'Нет таблицы для вашего поля {field}')
        return

    query = quereies.update_product.format(table=table, field=field)

    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(query, (value, product_id))
        await conn.commit()

async def delete_product_db(product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(quereies.delete_product_details, (product_id,))
        await conn.execute(quereies.delete_product, (product_id,))
        await conn.commit()


async def add_staff_db(user_id, full_name):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(quereies.insert_staff, (user_id, full_name))
        await conn.commit()


async def is_staff_db(user_id):
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(quereies.check_staff, (user_id, ))
        row = await cursor.fetchone()
    return row is not None  


async def get_staff_list_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(quereies.get_staff_list)
        staff_list = await cursor.fetchall()
        return staff_list