from abc import ABC

from projects.bank_system.exception import InsufficientFundsError
from projects.bank_system.transaction import Transaction


class Account(ABC):
    def __init__(self, number, name, balance=0):
        self.number = number
        self.name = name
        self._balance = balance
        self.history = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount, kind="Deposit"):
        if amount <= 0:
            raise ValueError("your amount must be more than 0")
        self._balance += amount
        self.history.append(Transaction(kind, amount))

    def withdraw(self, amount, kind="Withdraw"):
        if amount <= 0:
            raise ValueError("your amount must be more than 0")
        elif amount > self.balance:
            raise InsufficientFundsError("You can't withdraw more than your balance")
        self._balance -= amount
        self.history.append(Transaction(kind, amount))
