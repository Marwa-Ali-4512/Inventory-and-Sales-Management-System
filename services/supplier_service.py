
from models.supplier import Supplier


class SupplierService:

    def __init__(self, database):
        self.database = database

    def add_supplier(self, name, phone=None):
        supplier = Supplier(name, phone)

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO suppliers (name, phone)
                VALUES (?, ?)
            """, (supplier.name, supplier.phone))

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_all_suppliers(self):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM suppliers")
            return cursor.fetchall()

        finally:
            connection.close()

    def get_supplier(self, supplier_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM suppliers WHERE supplier_id = ?",
                (supplier_id,)
            )

            return cursor.fetchone()

        finally:
            connection.close()

    def update_supplier(self, supplier_id, name, phone=None):
        supplier = Supplier(name, phone)

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE suppliers
                SET name = ?, phone = ?
                WHERE supplier_id = ?
            """, (supplier.name, supplier.phone, supplier_id))

            if cursor.rowcount == 0:
                raise ValueError("Supplier not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def delete_supplier(self, supplier_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM suppliers WHERE supplier_id = ?",
                (supplier_id,)
            )

            if cursor.rowcount == 0:
                raise ValueError("Supplier not found.")

            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
