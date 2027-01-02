from projects.bank_system.account import Account
from projects.bank_system.transaction import Transaction


class SavingsAccount(Account):
    def __init__(self, number, name, rate, balance=0):
        super().__init__(number, name, balance)
        self.rate = rate

    @property
    def rate(self):
        return self._rate

    @rate.setter
    def rate(self, value):
        if value <= 0:
            raise ValueError("The rate must be more than 0")
        self._rate = value

    def add_interest(self):
        if self.balance == 0:
            return
        interest = self.balance * (self.rate / 100)
        self._balance = self.balance + interest
        self.history.append(Transaction("Interest", interest))
