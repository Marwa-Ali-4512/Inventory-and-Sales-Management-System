
from database.database import Database
from models.product import Product


class ProductService:

    def __init__(self, database):
        self.database = database

    def add_product(self, name, price, quantity=0, reorder_level=5):
        product = Product(name, price, quantity, reorder_level)

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO products (name, price, quantity, reorder_level)
                VALUES (?, ?, ?, ?)
            """, (
                product.name,
                product.price,
                product.quantity,
                product.reorder_level
            ))

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_all_products(self):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM products")
            return cursor.fetchall()

        finally:
            connection.close()

    def get_product(self, product_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM products WHERE product_id = ?",
                (product_id,)
            )

            return cursor.fetchone()

        finally:
            connection.close()

    def update_price(self, product_id, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative.")

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE products
                SET price = ?
                WHERE product_id = ?
            """, (new_price, product_id))

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def update_name(self, product_id, new_name):
        if not new_name.strip():
            raise ValueError("Product name cannot be empty.")

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE products
                SET name = ?
                WHERE product_id = ?
            """, (new_name, product_id))

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def add_stock(self, product_id, amount):
        if amount <= 0:
            raise ValueError("Stock amount must be positive.")

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE products
                SET quantity = quantity + ?
                WHERE product_id = ?
            """, (amount, product_id))

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def reduce_stock(self, product_id, amount):
        if amount <= 0:
            raise ValueError("Stock amount must be positive.")

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE products
                SET quantity = quantity - ?
                WHERE product_id = ? AND quantity >= ?
            """, (amount, product_id, amount))

            if cursor.rowcount == 0:
                raise ValueError("Product not found or insufficient stock.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def delete_product(self, product_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM products WHERE product_id = ?",
                (product_id,)
            )

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
