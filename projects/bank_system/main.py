from projects.bank_system.account import Account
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
    current = CurrentAccount(1, "Ali")
    current.deposit(500)
    print(current.balance)
    print(hasattr(current, "add_interest"))

    saving = SavingsAccount(2, "Sara", 10)
    saving.add_interest()
    print(saving.balance, len(saving.history))

    saving.deposit(1000)
    saving.add_interest()
    print(saving.balance)
    for t in saving.history:
        print(t)

    try:
        SavingsAccount(3, "Omar", -5)
    except ValueError as e:
        print("Error:", e)
