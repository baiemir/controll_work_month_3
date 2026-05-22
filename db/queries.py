create_product_list_table = """
CREATE TABLE IF NOT EXISTS products (
id INTEGER PRIMARY KEY AUTOINCREMENT,
product TEXT NOT NULL,
completed BOOLEAN DEFAULT 0
)
"""

insert_product= """INSERT INTO products (product) VALUES(?)"""

select_product = """SELECT id, product, completed FROM products"""
select_product_com = """SELECT id, product, completed FROM products WHERE completed = 1"""
select_product_uncom = """SELECT id, product, completed FROM products WHERE completed = 0"""

update_product = """UPDATE products SET product = ? WHERE id = ?"""

delete_product = """DELETE FROM products WHERE id = ?"""