class Shop:
    def __init__(self, shop_name, store_type):
        self.shop_name = shop_name
        self.store_type = store_type
        self.number_of_units = 0
    def describe_shop(self):
        print(f"Назва магазину: {self.shop_name}")
        print(f"Тип магазину: {self.store_type}")
    def open_shop(self):
        print(f"Онлайн магазин відкритий!")
    def set_number_of_units(self, count):
        self.number_of_units = count
    def increment_number_of_units(self, increment):
        self.number_of_units += increment
class Discount(Shop):
    def __init__(self, shop_name, store_type, discount_products=None):
        super().__init__(shop_name, store_type)
        if discount_products is None:
            self.discount_products = []
        else:
            self.discount_products = discount_products
    def get_discount_products(self):
        print(f"Товари зі знижкою: {self.discount_products}")
