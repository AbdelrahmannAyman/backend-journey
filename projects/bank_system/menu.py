from projects.bank_system.bank import Bank
from projects.bank_system.exception import AccountNotFoundError, InsufficientFundsError
from projects.bank_system.savingsAccount import SavingsAccount


class Menu:
    def __init__(self, bank: Bank):
        self.bank = bank
        # number: (text, method)
        self.actions = {
            "1": ("Create account", self.create_account),
            "2": ("Deposit", self.deposit),
            "3": ("Withdraw", self.withdraw),
            "4": ("Transfer", self.transfer),
            "5": ("Add interest", self.add_interest),
            "6": ("History", self.show_history),
        }

    def run(self):
        while True:
            self.show_actions()
            choice = input("Choose: ").strip()
            if choice == "7":
                print("Bye")
                break
            if choice not in self.actions:
                print("Error: choose a number from 1 to 7")
                continue
            text, action = self.actions[choice]
            try:
                action()
            except (ValueError, AccountNotFoundError, InsufficientFundsError) as e:
                print("Error:", e)

    def show_actions(self):
        print("\n=== My Bank ===")
        for number, (text, action) in self.actions.items():
            print(f"{number}) {text}")
        print("7) Exit")

    @staticmethod
    def ask_number(question, number_type=float):
        try:
            return number_type(input(question))
        except ValueError:
            raise ValueError("please write a number")

    def ask_account(self, question="Account number: "):
        number = self.ask_number(question, int)
        return self.bank.find_account(number)

    def create_account(self):
        name = input("Customer name: ").strip()
        if not name:
            raise ValueError("the name is empty")
        kind = input("Type (current/savings): ").strip().lower()
        if kind == "current":
            account = self.bank.create_current(name)
        elif kind == "savings":
            rate = self.ask_number("Rate: ")
            account = self.bank.create_savings(name, rate)
        else:
            raise ValueError("the type must be current or savings")
        print(f"Account {account.number} created for {account.name}")

    def deposit(self):
        account = self.ask_account()
        amount = self.ask_number("Amount: ")
        account.deposit(amount)
        print("Done. Balance:", account.balance)

    def withdraw(self):
        account = self.ask_account()
        amount = self.ask_number("Amount: ")
        account.withdraw(amount)
        print("Done. Balance:", account.balance)

    def transfer(self):
        sender = self.ask_account("From account: ")
        receiver = self.ask_account("To account: ")
        amount = self.ask_number("Amount: ")
        self.bank.transfer(sender.number, receiver.number, amount)
        print("Done. Balance:", sender.balance)

    def add_interest(self):
        account = self.ask_account()
        if not isinstance(account, SavingsAccount):
            raise ValueError("only savings accounts get interest")
        account.add_interest()
        print("Done. Balance:", account.balance)

    def show_history(self):
        account = self.ask_account()
        if not account.history:
            print("No operations yet")
        for transaction in account.history:
            print(transaction)
