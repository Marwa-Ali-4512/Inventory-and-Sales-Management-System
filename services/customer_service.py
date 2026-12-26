
from models.customer import Customer


class CustomerService:

    def __init__(self, database):
        self.database = database

    def add_customer(self, name, phone=None):
        customer = Customer(name, phone)

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO customers (name, phone)
                VALUES (?, ?)
            """, (customer.name, customer.phone))

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_all_customers(self):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM customers")
            return cursor.fetchall()

        finally:
            connection.close()

    def get_customer(self, customer_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM customers WHERE customer_id = ?",
                (customer_id,)
            )

            return cursor.fetchone()

        finally:
            connection.close()

    def update_customer(self, customer_id, name, phone=None):
        customer = Customer(name, phone)

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE customers
                SET name = ?, phone = ?
                WHERE customer_id = ?
            """, (customer.name, customer.phone, customer_id))

            if cursor.rowcount == 0:
                raise ValueError("Customer not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def delete_customer(self, customer_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM customers WHERE customer_id = ?",
                (customer_id,)
            )

            if cursor.rowcount == 0:
                raise ValueError("Customer not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
