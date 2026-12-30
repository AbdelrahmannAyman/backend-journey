# Problem: Discounts (Open/Closed Principle)
#
# This function breaks the principle: every new discount means editing it.
#
# def final_price(price, discount_type):
#     if discount_type == "none":
#         return price
#     elif discount_type == "student":
#         return price * 0.8
#     elif discount_type == "fixed":
#         return price - 50
#
# Rewrite it with classes.
# - No "if" for the discount type
# - The final price can't be negative
# - BlackFridayDiscount gives 50% off
from abc import ABC, abstractmethod


# Write your classes here
class Discount(ABC):
    @abstractmethod
    def off(self, price):
        pass


class NoDiscount(Discount):
    def off(self, price):
        return price


class StudentDiscount(Discount):
    def off(self, price):
        return price - (price * .2)


class FixedDiscount(Discount):
    def __init__(self, amount):
        self.amount = amount

    def off(self, price):
        # if price < self.amount:
        #     return 0
        return price - self.amount


class BlackFridayDiscount(Discount):
    def off(self, price):
        return price - (price * .5)


def final_price(price, discount):
    # return discount.off(price)
    return max(0, discount.off(price))


if __name__ == "__main__":
    print(final_price(1000, NoDiscount()))  # 1000
    print(final_price(1000, StudentDiscount()))  # 800.0
    print(final_price(1000, FixedDiscount(50)))  # 950
    print(final_price(30, FixedDiscount(50)))  # 0
    print(final_price(1000, BlackFridayDiscount()))  # 500.0
