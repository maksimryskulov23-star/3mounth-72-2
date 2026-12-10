table_products = """ CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    photo TEXT,
    product_id INTEGER NOT NULL
) """




insert_product = " INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?) "



table_products_details = """ 
CREATE TABLE IF NOT EXISTS products_details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT ,
    description TEXT ,
    product_id INTEGER NOT NULL
 
) """


insert_product_details = " INSERT INTO products_details (category, description, product_id) VALUES (?, ?, ?) "