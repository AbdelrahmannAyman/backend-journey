from projects.bank_system.currentAccount import CurrentAccount
from projects.bank_system.exception import AccountNotFoundError, InsufficientFundsError
from projects.bank_system.savingsAccount import SavingsAccount
from projects.bank_system.transaction import Transaction


class Bank:

    def __init__(self):
        self._numbers = 0
        self.accounts = {}

    def create_current(self, name):
        self._numbers = self._numbers + 1
        current = CurrentAccount(self._numbers, name)
        self.accounts[current.number] = current
        return current

    def create_savings(self, name, rate):
        self._numbers = self._numbers + 1
        saving = SavingsAccount(self._numbers, name, rate)
        self.accounts[saving.number] = saving
        return saving

    def find_account(self, number):
        if number in self.accounts:
            return self.accounts[number]
        raise AccountNotFoundError("This account is not found")

    def transfer(self, from_number, to_number, amount):
        if from_number == to_number:
            raise ValueError("You cannot send money to yourself")
        sender = self.find_account(from_number)
        receiver = self.find_account(to_number)
        sender.withdraw(amount, f"Transfer To {to_number}")
        receiver.deposit(amount, f"Transfer from {from_number}")
