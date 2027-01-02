from projects.bank_system.account import Account
from projects.bank_system.bank import Bank
from projects.bank_system.currentAccount import CurrentAccount
from projects.bank_system.exception import InsufficientFundsError
from projects.bank_system.savingsAccount import SavingsAccount
from projects.bank_system.transaction import Transaction

if __name__ == "__main__":
    # t = Transaction("deposit", 500)
    # print(t)
    # print(t.kind)
    # print(t.amount)
    # acc = Account(1, "Ali")
    # acc.deposit(1000)
    # acc.withdraw(300)
    # print(acc.balance)
    #
    # for t in acc.history:
    #     print(t)
    #
    # try:
    #     acc.withdraw(5000)
    # except InsufficientFundsError as e:
    #     print("Error:", e)
    # current = CurrentAccount(1, "Ali")
    # current.deposit(500)
    # print(current.balance)
    # print(hasattr(current, "add_interest"))
    #
    # saving = SavingsAccount(2, "Sara", 10)
    # saving.add_interest()
    # print(saving.balance, len(saving.history))
    #
    # saving.deposit(1000)
    # saving.add_interest()
    # print(saving.balance)
    # for t in saving.history:
    #     print(t)
    #
    # try:
    #     SavingsAccount(3, "Omar", -5)
    # except ValueError as e:
    #     print("Error:", e)
    bank = Bank()
    ali = bank.create_current("Ali")
    sara = bank.create_savings("Sara", 10)
    print(ali.number, sara.number)

    ali.deposit(1000)
    bank.transfer(1, 2, 200)
    print(ali.balance, sara.balance)
    print(ali.history[-1].kind)
    print(sara.history[-1].kind)

    for args in [(1, 99, 50), (1, 1, 50), (1, 2, 5000), (1, 2, -5)]:
        try:
            bank.transfer(*args)
            print("No error")
        except Exception as e:
            print(type(e).__name__)

    print(ali.balance, sara.balance)
    print(len(ali.history), len(sara.history))