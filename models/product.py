
class Product:

    def __init__(self, name, price, quantity=0, reorder_level=5):
        self.__name = name
        self.__price = price
        self.__quantity = quantity
        self.__reorder_level = reorder_level

        if not name.strip():
            raise ValueError("Product name cannot be empty.")

        if price < 0:
            raise ValueError("Price cannot be negative.")

        if quantity < 0 or reorder_level < 0:
            raise ValueError("Quantity and reorder level cannot be negative.")

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @property
    def quantity(self):
        return self.__quantity

    @property
    def reorder_level(self):
        return self.__reorder_level

    def update_price(self, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative.")

        self.__price = new_price

    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Stock amount must be positive.")

        self.__quantity += amount

    def reduce_stock(self, amount):
        if amount <= 0:
            raise ValueError("Stock amount must be positive.")

        if amount > self.__quantity:
            raise ValueError("Insufficient stock.")

        self.__quantity -= amount

    def is_low_stock(self):
        return self.__quantity <= self.__reorder_level

    def display_info(self):
        print("Product:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Low Stock:", self.is_low_stock())


if __name__ == "__main__":

    product = Product("Laptop", 85000, 10)

    product.display_info()

    product.add_stock(5)
    print("\nAfter adding stock:")
    product.display_info()

    product.reduce_stock(12)
    print("\nAfter selling stock:")
    product.display_info()
