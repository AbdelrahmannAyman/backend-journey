from projects.bank_system.account import Account
from projects.bank_system.exception import InsufficientFundsError
from projects.bank_system.transaction import Transaction

if __name__ == "__main__":
    # t = Transaction("deposit", 500)
    # print(t)
    # print(t.kind)
    # print(t.amount)
    acc = Account(1, "Ali")
    acc.deposit(1000)
    acc.withdraw(300)
    print(acc.balance)

    for t in acc.history:
        print(t)

    try:
        acc.withdraw(5000)
    except InsufficientFundsError as e:
        print("Error:", e)
