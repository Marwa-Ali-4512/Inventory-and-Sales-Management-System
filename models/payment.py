
class Payment:

    def __init__(self, order_id, amount, payment_method):

        if order_id <= 0:
            raise ValueError("Invalid order ID.")

        if amount <= 0:
            raise ValueError("Payment amount must be positive.")

        if not payment_method.strip():
            raise ValueError("Payment method cannot be empty.")

        self.__order_id = order_id
        self.__amount = amount
        self.__payment_method = payment_method.strip()

    @property
    def order_id(self):
        return self.__order_id

    @property
    def amount(self):
        return self.__amount

    @property
    def payment_method(self):
        return self.__payment_method

    def display_info(self):
        print("Order ID:", self.order_id)
        print("Amount:", self.amount)
        print("Payment Method:", self.payment_method)


if __name__ == "__main__":

    payment = Payment(1, 500, "Cash")
    payment.display_info()
