from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def total(self, amount):
        pass


class CashPayment(PaymentMethod):
    def total(self, amount):
        return amount


class CardPayment(PaymentMethod):
    def total(self, amount):
        return (amount * 2 / 100) + amount


class WalletPayment(PaymentMethod):
    def total(self, amount):
        return 5 + amount


class InstaPayPayment(PaymentMethod):
    def total(self, amount):
        return (amount * 1 / 100) + amount


def checkout(method, amount):
    return method.total(amount)


if __name__ == "__main__":
    print(checkout(CashPayment(), 1000))  # 1000
    print(checkout(CardPayment(), 1000))  # 1020.0
    print(checkout(WalletPayment(), 1000))  # 1005
    print(checkout(InstaPayPayment(), 1000))  # 1010.0
