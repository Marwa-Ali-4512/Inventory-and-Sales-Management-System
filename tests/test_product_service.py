
from database.database import Database
from services.product_service import ProductService


database = Database()
service = ProductService(database)

product_id = None

try:
    # 1. Create product
    product_id = service.add_product(
        "Test Product", 1000, 10, 5
    )
    print("1. Add product: PASSED")

    # 2. Read product
    product = service.get_product(product_id)
    assert product["name"] == "Test Product"
    print("2. Get product: PASSED")

    # 3. Read all products
    products = service.get_all_products()
    assert any(p["product_id"] == product_id for p in products)
    print("3. Get all products: PASSED")

    # 4. Update price
    service.update_price(product_id, 1500)
    assert service.get_product(product_id)["price"] == 1500
    print("4. Update price: PASSED")

    # 5. Update name
    service.update_name(product_id, "Updated Product")
    assert service.get_product(product_id)["name"] == "Updated Product"
    print("5. Update name: PASSED")

    # 6. Add stock
    service.add_stock(product_id, 5)
    assert service.get_product(product_id)["quantity"] == 15
    print("6. Add stock: PASSED")

    # 7. Reduce stock
    service.reduce_stock(product_id, 3)
    assert service.get_product(product_id)["quantity"] == 12
    print("7. Reduce stock: PASSED")

    # 8. Test insufficient stock
    try:
        service.reduce_stock(product_id, 100)
        raise AssertionError("Insufficient stock was not rejected.")
    except ValueError:
        print("8. Insufficient stock validation: PASSED")

    # 9. Test invalid price
    try:
        service.update_price(product_id, -500)
        raise AssertionError("Negative price was not rejected.")
    except ValueError:
        print("9. Negative price validation: PASSED")

finally:
    if product_id is not None:
        service.delete_product(product_id)

print("10. Delete product: PASSED")
print("\nALL PRODUCT SERVICE TESTS COMPLETED!")
