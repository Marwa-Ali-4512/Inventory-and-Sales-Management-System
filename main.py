
from database.database import Database
from database.schema import DatabaseSchema

from services.product_service import ProductService
from services.customer_service import CustomerService
from services.supplier_service import SupplierService
from services.order_service import OrderService
from services.payment_service import PaymentService


def main():

    # Initialize database
    database = Database()

    schema = DatabaseSchema(database)
    schema.create_tables()

    # Initialize services
    product_service = ProductService(database)
    customer_service = CustomerService(database)
    supplier_service = SupplierService(database)
    order_service = OrderService(database)
    payment_service = PaymentService(database)

    print("\n===================================")
    print(" INVENTORY AND SALES MANAGEMENT")
    print("===================================")

    while True:

        print("\nMAIN MENU")
        print("1. Product Management")
        print("2. Customer Management")
        print("3. Supplier Management")
        print("4. Order Management")
        print("5. Payment Management")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":
                print("\nProduct Management")
                print("1. Add Product")
                print("2. View Products")

                option = input("Enter option: ")

                if option == "1":
                    name = input("Product name: ")
                    price = float(input("Price: "))
                    quantity = int(input("Quantity: "))
                    reorder_level = int(input("Reorder level: "))

                    product_id = product_service.add_product(
                        name, price, quantity, reorder_level
                    )

                    print("Product added successfully. ID:", product_id)

                elif option == "2":
                    products = product_service.get_all_products()

                    for product in products:
                        print(dict(product))

                else:
                    print("Invalid option.")

            elif choice == "2":
                print("\nCustomer Management")
                print("1. Add Customer")
                print("2. View Customers")

                option = input("Enter option: ")

                if option == "1":
                    name = input("Customer name: ")
                    phone = input("Phone (optional): ") or None

                    customer_id = customer_service.add_customer(name, phone)

                    print("Customer added. ID:", customer_id)

                elif option == "2":
                    customers = customer_service.get_all_customers()

                    for customer in customers:
                        print(dict(customer))

                else:
                    print("Invalid option.")

            elif choice == "3":
                print("\nSupplier Management")
                print("1. Add Supplier")
                print("2. View Suppliers")

                option = input("Enter option: ")

                if option == "1":
                    name = input("Supplier name: ")
                    phone = input("Phone (optional): ") or None

                    supplier_id = supplier_service.add_supplier(name, phone)

                    print("Supplier added. ID:", supplier_id)

                elif option == "2":
                    suppliers = supplier_service.get_all_suppliers()

                    for supplier in suppliers:
                        print(dict(supplier))

                else:
                    print("Invalid option.")

            elif choice == "4":
                from datetime import date
                from models.order import Order

                print("\nCreate Order")

                customer_id = int(input("Customer ID: "))

                order = Order(customer_id, str(date.today()))

                while True:
                    product_id = int(input("Product ID (0 to finish): "))

                    if product_id == 0:
                        break

                    quantity = int(input("Quantity: "))
                    order.add_item(product_id, quantity)

                order_id = order_service.create_order(order)

                print("Order created successfully. ID:", order_id)

                order_details = order_service.get_order(order_id)
                print("Order details:", order_details)

            elif choice == "5":
                print("\nPayment Management")
                print("1. Add Payment")
                print("2. View Remaining Balance")

                option = input("Enter option: ")

                if option == "1":
                    order_id = int(input("Order ID: "))
                    amount = float(input("Payment amount: "))
                    method = input("Payment method: ")

                    payment_id = payment_service.add_payment(
                        order_id, amount, method
                    )

                    print("Payment added. ID:", payment_id)

                elif option == "2":
                    order_id = int(input("Order ID: "))

                    paid = payment_service.get_total_paid(order_id)
                    balance = payment_service.get_remaining_balance(order_id)

                    print("Total paid:", paid)
                    print("Remaining balance:", balance)

                else:
                    print("Invalid option.")

            elif choice == "6":
                print("\nThank you for using the system!")
                break

            else:
                print("Invalid choice. Try again.")

        except (ValueError, TypeError) as error:
            print("Error:", error)

        except Exception as error:
            print("Unexpected error:", error)


if __name__ == "__main__":
    main()
