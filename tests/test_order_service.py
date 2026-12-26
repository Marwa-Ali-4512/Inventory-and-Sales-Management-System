
from database.database import Database
from database.schema import DatabaseSchema
from services.customer_service import CustomerService
from services.product_service import ProductService
from services.order_service import OrderService
from models.order import Order


database = Database()
DatabaseSchema(database).create_tables()

customer_service = CustomerService(database)
product_service = ProductService(database)
order_service = OrderService(database)

customer_id = None
product_ids = []
order_id = None

try:
    # Create test customer
    customer_id = customer_service.add_customer(
        "Order Test Customer"
    )

    # Create test products
    product1 = product_service.add_product(
        "Order Test Product 1", 100, 10
    )
    product2 = product_service.add_product(
        "Order Test Product 2", 250, 5
    )

    product_ids = [product1, product2]

    print("1. Test customer and products created: PASSED")

    # Create order
    order = Order(customer_id, "2026-12-26")
    order.add_item(product1, 2)
    order.add_item(product2, 1)

    order_id = order_service.create_order(order)

    print("2. Create order: PASSED")

    # Check order details
    saved_order = order_service.get_order(order_id)

    assert saved_order is not None
    assert saved_order["order"]["total_amount"] == 450
    assert len(saved_order["items"]) == 2

    print("3. Retrieve order details: PASSED")

    # Check stock deduction
    assert product_service.get_product(product1)["quantity"] == 8
    assert product_service.get_product(product2)["quantity"] == 4

    print("4. Stock deduction: PASSED")

    # Check all orders
    orders = order_service.get_all_orders()

    assert any(o["order_id"] == order_id for o in orders)

    print("5. Get all orders: PASSED")

    # Test insufficient stock
    failed_order = Order(customer_id, "2026-12-26")
    failed_order.add_item(product1, 100)

    try:
        order_service.create_order(failed_order)
        raise AssertionError("Insufficient stock was accepted.")

    except ValueError:
        print("6. Insufficient stock validation: PASSED")

    # Verify stock remains unchanged
    assert product_service.get_product(product1)["quantity"] == 8

    print("7. Failed order rollback: PASSED")

finally:
    # Clean up test records
    connection = database.connect()

    try:
        cursor = connection.cursor()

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

    for product_id in product_ids:
        product_service.delete_product(product_id)

    if customer_id is not None:
        customer_service.delete_customer(customer_id)

print("\nALL ORDER SERVICE TESTS COMPLETED!")
