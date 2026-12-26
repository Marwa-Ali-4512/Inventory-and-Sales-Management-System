
class Order:

    def __init__(self, customer_id, order_date):
        if customer_id <= 0:
            raise ValueError("Invalid customer ID.")

        if not order_date.strip():
            raise ValueError("Order date cannot be empty.")

        self.__customer_id = customer_id
        self.__order_date = order_date
        self.__items = []

    @property
    def customer_id(self):
        return self.__customer_id

    @property
    def order_date(self):
        return self.__order_date

    @property
    def items(self):
        return self.__items

    def add_item(self, product_id, quantity):
        if product_id <= 0:
            raise ValueError("Invalid product ID.")

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        self.__items.append({
            "product_id": product_id,
            "quantity": quantity
        })

    def display_info(self):
        print("Customer ID:", self.customer_id)
        print("Order Date:", self.order_date)
        print("Order Items:", self.items)


if __name__ == "__main__":

    order = Order(1, "2026-12-26")

    order.add_item(1, 2)
    order.add_item(2, 1)

    order.display_info()
