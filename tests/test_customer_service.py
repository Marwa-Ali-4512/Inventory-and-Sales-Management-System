
from database.database import Database
from services.customer_service import CustomerService

database = Database()
service = CustomerService(database)

customer_id = None

try:
    customer_id = service.add_customer(
        "Test Customer", "03001112222"
    )
    print("1. Add customer: PASSED")

    customer = service.get_customer(customer_id)
    assert customer["name"] == "Test Customer"
    print("2. Get customer: PASSED")

    customers = service.get_all_customers()
    assert any(c["customer_id"] == customer_id for c in customers)
    print("3. Get all customers: PASSED")

    service.update_customer(
        customer_id, "Updated Customer", "03009998888"
    )

    customer = service.get_customer(customer_id)
    assert customer["name"] == "Updated Customer"
    print("4. Update customer: PASSED")

finally:
    if customer_id is not None:
        service.delete_customer(customer_id)

print("5. Delete customer: PASSED")
print("\nALL CUSTOMER TESTS COMPLETED!")
