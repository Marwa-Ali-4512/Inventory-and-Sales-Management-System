from database.database import Database

class DatabaseSchema:

    def __init__(self, database):
        self.database = database

    def create_tables(self):
        connection = self.database.connect()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    role TEXT NOT NULL CHECK(role IN ('admin', 'staff'))
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL CHECK(price >= 0),
                    quantity INTEGER NOT NULL DEFAULT 0
                        CHECK(quantity >= 0),
                    reorder_level INTEGER NOT NULL DEFAULT 5
                        CHECK(reorder_level >= 0)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS customers (
                    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT UNIQUE
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS suppliers (
                    supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER,
                    total_amount REAL NOT NULL DEFAULT 0,
                    order_date TEXT NOT NULL,
                    FOREIGN KEY(customer_id)
                        REFERENCES customers(customer_id)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS order_items (
                    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL CHECK(quantity > 0),
                    unit_price REAL NOT NULL CHECK(unit_price >= 0),
                    FOREIGN KEY(order_id) REFERENCES orders(order_id),
                    FOREIGN KEY(product_id) REFERENCES products(product_id)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS payments (
                    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    amount REAL NOT NULL CHECK(amount >= 0),
                    payment_method TEXT NOT NULL,
                    FOREIGN KEY(order_id) REFERENCES orders(order_id)
                )
            """)

            connection.commit()
            print("All database tables created successfully!")

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()


if __name__ == "__main__":
    database = Database()
    schema = DatabaseSchema(database)
    schema.create_tables()