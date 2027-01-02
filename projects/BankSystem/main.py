from projects.BankSystem.Transaction import Transaction



if __name__ == "__main__":
    t = Transaction("deposit", 500)
    print(t)
    print(t.kind)
    print(t.amount)
