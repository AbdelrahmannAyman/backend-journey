# Problem: Accounts (Liskov Substitution Principle)
#
# A fixed deposit account keeps your money for one year.
# You can deposit, but you can't withdraw.
# This code breaks the principle: pay_rent works with Account,
# but crashes with its child.
#
# account Account:
#     def __init__(self, balance):
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#
#     def withdraw(self, amount):
#         self.balance -= amount
#
#
# account FixedDepositAccount(Account):
#     def withdraw(self, amount):
#         raise Exception("You can't withdraw")
#
# Rewrite the classes.
# - FixedDepositAccount must not have a withdraw method at all
# - CurrentAccount can deposit and withdraw
# - Don't write deposit twice
# - Don't change pay_rent
from abc import ABC


# Write your classes here
class Account(ABC):
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount


class WithdrawableAccount(Account):

    def withdraw(self, amount):
        self.balance -= amount


class FixedDepositAccount(Account):
    pass


class CurrentAccount(WithdrawableAccount):
    pass


def pay_rent(account, rent):
    account.withdraw(rent)
    return account.balance


if __name__ == "__main__":
    current = CurrentAccount(5000)
    current.deposit(1000)
    print(pay_rent(current, 2000))  # 4000

    fixed = FixedDepositAccount(5000)
    fixed.deposit(1000)
    print(fixed.balance)  # 6000

    print(hasattr(current, "withdraw"))  # True
    print(hasattr(fixed, "withdraw"))  # False
