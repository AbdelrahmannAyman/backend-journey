from order import Order
from product import Product

if __name__ == "__main__":
    # data = {"name": "shirt", "price": 300, "stock": 5}
    # p = Product.from_dict(data)
    #
    # print(p.name)
    # print(p.sell(2))
    # print(p.stock)
    # print(Product.is_valid_price(300))
    # print(Product.is_valid_price(0))
    shirt = Product("shirt", 300, 5)

    print([shirt])  # [Product('shirt', 300, 5)]
    print(shirt == Product("shirt", 300, 99))  # True
    print(shirt == Product("shirt", 250, 5))  # False
    print(shirt == "hello")  # False, no crash
