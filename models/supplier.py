
class Supplier:

    def __init__(self, name, phone=None):
        if not name.strip():
            raise ValueError("Supplier name cannot be empty.")

        self.__name = name
        self.__phone = phone

    @property
    def name(self):
        return self.__name

    @property
    def phone(self):
        return self.__phone

    def update_phone(self, new_phone):
        self.__phone = new_phone

    def display_info(self):
        print("Supplier:", self.name)
        print("Phone:", self.phone)


if __name__ == "__main__":

    supplier = Supplier("Ahmed", "03001234567")
    supplier.display_info()
