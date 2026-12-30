from product import Product


class Order:
    def __init__(self, customer):
        self.customer = customer
        self._items = []

    def add_item(self, product: Product, quantity):
        product.sell(quantity)
        for item in self._items:
            if item['name'] == product.name and item['price'] == product.price:
                item['quantity'] += quantity
                return
        new_item = {'name': product.name, 'price': product.price, 'quantity': quantity}
        self._items.append(new_item)

    def total(self):
        total = 0
        for item in self._items:
            total += item['price'] * item['quantity']
        return total

    def receipt(self):
        return self._items
