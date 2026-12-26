
from database.database import Database
from database.schema import DatabaseSchema
from services.customer_service import CustomerService
from services.product_service import ProductService
from services.order_service import OrderService
from services.payment_service import PaymentService
from models.order import Order


database = Database()
DatabaseSchema(database).create_tables()

customer_service = CustomerService(database)
product_service = ProductService(database)
order_service = OrderService(database)
payment_service = PaymentService(database)

customer_id = None
product_id = None
order_id = None

try:
    # Create customer
    customer_id = customer_service.add_customer(
        "Payment Test Customer"
    )

    # Create product
    product_id = product_service.add_product(
        "Payment Test Product", 1000, 10
    )

    # Create order
    order = Order(customer_id, "2026-12-26")
    order.add_item(product_id, 2)

    order_id = order_service.create_order(order)

    print("1. Test order created: PASSED")

    # Add partial payment
    payment_id = payment_service.add_payment(
        order_id, 1000, "Cash"
    )

    print("2. Add payment: PASSED")

    # Retrieve payment
    payment = payment_service.get_payment(payment_id)

    assert payment["amount"] == 1000

    print("3. Get payment: PASSED")

    # Get all payments for order
    payments = payment_service.get_order_payments(order_id)

    assert len(payments) == 1

    print("4. Get order payments: PASSED")

    # Check total paid
    assert payment_service.get_total_paid(order_id) == 1000

    print("5. Calculate total paid: PASSED")

    # Check remaining balance
    assert payment_service.get_remaining_balance(order_id) == 1000

    print("6. Calculate remaining balance: PASSED")

    # Complete payment
    payment_service.add_payment(order_id, 1000, "Card")

    assert payment_service.get_remaining_balance(order_id) == 0

    print("7. Complete payment: PASSED")

    # Test overpayment
    try:
        payment_service.add_payment(order_id, 500, "Cash")
        raise AssertionError("Overpayment was accepted.")

    except ValueError:
        print("8. Overpayment validation: PASSED")

finally:
    connection = database.connect()

    try:
        cursor = connection.cursor()

        if order_id is not None:
            cursor.execute(
                "DELETE FROM payments WHERE order_id = ?",
                (order_id,)
            )

            cursor.execute(
                "DELETE FROM order_items WHERE order_id = ?",
                (order_id,)
            )

            cursor.execute(
                "DELETE FROM orders WHERE order_id = ?",
                (order_id,)
            )

        connection.commit()

    finally:
        connection.close()

    if product_id is not None:
        product_service.delete_product(product_id)

    if customer_id is not None:
        customer_service.delete_customer(customer_id)

print("\nALL PAYMENT SERVICE TESTS COMPLETED!")
