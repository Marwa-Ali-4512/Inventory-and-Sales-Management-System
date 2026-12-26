import sqlite3
from pathlib import Path


class Database:
    def __init__(self, database_name="inventory.db"):
        self.database_path = Path(__file__).resolve().parent / database_name

    def connect(self):
        try:
            connection = sqlite3.connect(self.database_path)
            connection.row_factory = sqlite3.Row
            return connection

        except sqlite3.Error as error:
            print("Database connection failed:", error)
            raise


if __name__ == "__main__":
    database = Database()
    connection = database.connect()

    print("Database connected successfully!")

    connection.close()