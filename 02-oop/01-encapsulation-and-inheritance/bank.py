class InsufficientFundsError(Exception): pass


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("The amount must be more than 0")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("The amount must be more than 0")

        if self._balance < amount:
            raise InsufficientFundsError("You don't have enough money")
        self._balance -= amount

    @property
    def balance(self):
        return self._balance


class SavingsAccount(BankAccount):
    def __init__(self, owner, rate, balance=0):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        if self.balance == 0:
            return
        interest = self.balance * self.rate / 100
        self.deposit(interest)


def try_withdraw(account, amount):
    try:
        account.withdraw(amount)
        return "Done"
    except InsufficientFundsError as m:
        return str(m)
    except ValueError as m:
        return str(m)


if __name__ == "__main__":
    acc = BankAccount("Ali")
    acc.deposit(1000)
    acc.withdraw(300)
    print(acc.balance)  # 700

    savings = SavingsAccount("Ali", 10)
    savings.deposit(1000)
    savings.add_interest()
    print(savings.balance)  # 1100.0

    new_account = SavingsAccount("Sara", 10)
    new_account.add_interest()
    print(new_account.balance)  # 0

    acc = BankAccount("Ali")
    acc.deposit(100)

    print(try_withdraw(acc, 30))
    print(try_withdraw(acc, 500))
    print(try_withdraw(acc, -5))
    print(acc.balance)
