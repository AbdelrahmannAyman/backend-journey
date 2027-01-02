Transaction                 one line of history
  data:    kind, amount, date

Account                     one customer's account
  data:    number, name, balance, history (many Transactions)
  actions: deposit, withdraw, see history

SavingsAccount (child of Account)
  data:    rate
  actions: add interest

CurrentAccount (child of Account)
  nothing extra

Bank                        all the accounts
  data:    accounts (many Accounts)
  actions: create account, find account, transfer