# Problem: Store Staff (Interface Segregation Principle)
#
# The cashier only sells, but this account forces him to have
# methods he will never use.
#
# account Staff(ABC):
#     @abstractmethod
#     def sell(self): pass
#
#     @abstractmethod
#     def pack_order(self): pass
#
#
# account Cashier(Staff):
#     def sell(self):
#         return "selling"
#
#     def pack_order(self):
#         raise Exception("I don't pack orders")
#
# Split Staff into small abstract classes.
# - Cashier can only sell
# - Packer can only pack orders
# - Manager can sell and pack orders
# - sell returns "selling", pack_order returns "packing"
from abc import ABC, abstractmethod


# Write your classes here
class Sell(ABC):
    @abstractmethod
    def sell(self): pass


class Pack(ABC):
    @abstractmethod
    def pack_order(self): pass


class Cashier(Sell):
    def sell(self):
        return "selling"


class Packer(Pack):
    def pack_order(self):
        return "packing"


class Manager(Sell, Pack):

    def sell(self):
        return "selling"

    def pack_order(self):
        return "packing"


if __name__ == "__main__":
    print(Cashier().sell())  # selling
    print(Packer().pack_order())  # packing

    manager = Manager()
    print(manager.sell())  # selling
    print(manager.pack_order())  # packing

    print(hasattr(Cashier(), "pack_order"))  # False
    print(hasattr(Packer(), "sell"))  # False
