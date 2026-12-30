class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self._stock = stock

    @property
    def stock(self):
        return self._stock

    def sell(self, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be more than 0")
        if self._stock < quantity:
            raise ValueError(f"{self.name} is out of stock")
        self._stock -= quantity
        return quantity * self.price

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be more than 0")
        self._stock += quantity

    @classmethod
    def from_dict(cls, data):
        return cls(data['name'], int(data['price']), int(data['stock']))

    @staticmethod
    def is_valid_price(price):
        return price > 0
