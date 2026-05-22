import sqlite3
from config import path_db
from db import queries

a = ()

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_product_list_table)
    print("Подключение прошла успешно")
    conn.commit()
    conn.close()

def add_product(product):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_product, (product, ))
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    return product_id

def update_product(product_id, new_product=None, completed=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    if new_product is not None:
        cursor.execute(queries.update_product, (new_product, product_id))
    elif completed is not None:
        cursor.execute("UPDATE products SET completed = ? WHERE id = ?", (completed, product_id))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = sqlite3.connect("db/buying_table.db")
    cursor = conn.cursor()
    cursor.execute(queries.delete_product, (product_id, ))
    conn.commit()
    conn.close()

def delete_completed():
    with sqlite3.connect(path_db) as conn:
        conn.execute("DELETE FROM products WHERE completed = 1")
        conn.commit()

def get_products(filter_type=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    if filter_type == "all":
        cursor.execute(queries.select_product)
    elif filter_type == "uncompleted":
        cursor.execute(queries.select_product_uncom)
    elif filter_type == "completed":
        cursor.execute(queries.select_product_com)
    products = cursor.fetchall()
    conn.close()
    return products

