
from models.payment import Payment


class PaymentService:

    def __init__(self, database):
        self.database = database

    def add_payment(self, order_id, amount, payment_method):

        payment = Payment(order_id, amount, payment_method)

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            # Lock database for safe payment processing
            cursor.execute("BEGIN IMMEDIATE")

            # Check order exists
            cursor.execute(
                "SELECT total_amount FROM orders WHERE order_id = ?",
                (payment.order_id,)
            )

            order = cursor.fetchone()

            if order is None:
                raise ValueError("Order not found.")

            # Calculate previous payments
            cursor.execute("""
                SELECT COALESCE(SUM(amount), 0)
                FROM payments
                WHERE order_id = ?
            """, (payment.order_id,))

            paid_amount = cursor.fetchone()[0]

            balance = order["total_amount"] - paid_amount

            if payment.amount > balance:
                raise ValueError("Payment exceeds remaining balance.")

            # Save payment
            cursor.execute("""
                INSERT INTO payments
                (order_id, amount, payment_method)
                VALUES (?, ?, ?)
            """, (
                payment.order_id,
                payment.amount,
                payment.payment_method
            ))

            connection.commit()

            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_payment(self, payment_id):

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM payments WHERE payment_id = ?",
                (payment_id,)
            )

            return cursor.fetchone()

        finally:
            connection.close()

    def get_order_payments(self, order_id):

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM payments
                WHERE order_id = ?
            """, (order_id,))

            return cursor.fetchall()

        finally:
            connection.close()

    def get_total_paid(self, order_id):

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT COALESCE(SUM(amount), 0)
                FROM payments
                WHERE order_id = ?
            """, (order_id,))

            return cursor.fetchone()[0]

        finally:
            connection.close()

    def get_remaining_balance(self, order_id):

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT total_amount
                FROM orders
                WHERE order_id = ?
            """, (order_id,))

            order = cursor.fetchone()

            if order is None:
                raise ValueError("Order not found.")

            cursor.execute("""
                SELECT COALESCE(SUM(amount), 0)
                FROM payments
                WHERE order_id = ?
            """, (order_id,))

            paid = cursor.fetchone()[0]

            return order["total_amount"] - paid

        finally:
            connection.close()
