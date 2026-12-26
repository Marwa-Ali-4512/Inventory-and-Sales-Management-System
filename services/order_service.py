
from models.order import Order


class OrderService:

    def __init__(self, database):
        self.database = database

    def create_order(self, order):
        if not isinstance(order, Order):
            raise TypeError("Expected an Order object.")

        if not order.items:
            raise ValueError("Order must contain at least one item.")

        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            # Check whether customer exists
            cursor.execute(
                "SELECT customer_id FROM customers WHERE customer_id = ?",
                (order.customer_id,)
            )

            if cursor.fetchone() is None:
                raise ValueError("Customer not found.")

            # Combine quantities for duplicate products
            quantities = {}

            for item in order.items:
                product_id = item["product_id"]
                quantity = item["quantity"]

                if product_id <= 0 or quantity <= 0:
                    raise ValueError("Invalid product or quantity.")

                quantities[product_id] = (
                    quantities.get(product_id, 0) + quantity
                )

            # Validate all products and stock before creating order
            products = {}

            for product_id, quantity in quantities.items():
                cursor.execute("""
                    SELECT price, quantity
                    FROM products
                    WHERE product_id = ?
                """, (product_id,))

                product = cursor.fetchone()

                if product is None:
                    raise ValueError("Product not found.")

                if product["quantity"] < quantity:
                    raise ValueError(
                        f"Insufficient stock for product ID {product_id}."
                    )

                products[product_id] = product

            # Calculate total amount
            total_amount = sum(
                products[product_id]["price"] * quantity
                for product_id, quantity in quantities.items()
            )

            # Insert order
            cursor.execute("""
                INSERT INTO orders (customer_id, total_amount, order_date)
                VALUES (?, ?, ?)
            """, (
                order.customer_id,
                total_amount,
                order.order_date
            ))

            order_id = cursor.lastrowid

            # Insert items and deduct stock
            for product_id, quantity in quantities.items():

                price = products[product_id]["price"]

                cursor.execute("""
                    INSERT INTO order_items
                    (order_id, product_id, quantity, unit_price)
                    VALUES (?, ?, ?, ?)
                """, (order_id, product_id, quantity, price))

                cursor.execute("""
                    UPDATE products
                    SET quantity = quantity - ?
                    WHERE product_id = ? AND quantity >= ?
                """, (quantity, product_id, quantity))

                if cursor.rowcount == 0:
                    raise ValueError("Insufficient stock.")

            connection.commit()
            return order_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_order(self, order_id):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM orders WHERE order_id = ?
            """, (order_id,))

            order = cursor.fetchone()

            if order is None:
                return None

            cursor.execute("""
                SELECT * FROM order_items WHERE order_id = ?
            """, (order_id,))

            items = cursor.fetchall()

            return {
                "order": dict(order),
                "items": [dict(item) for item in items]
            }

        finally:
            connection.close()

    def get_all_orders(self):
        connection = self.database.connect()

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM orders ORDER BY order_id")
            return cursor.fetchall()

        finally:
            connection.close()
