from projects.bank_system.bank import Bank
from projects.bank_system.menu import Menu

if __name__ == "__main__":
    bank = Bank()
    Menu(bank).run()
