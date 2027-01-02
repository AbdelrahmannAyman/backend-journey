from datetime import datetime


class Transaction:
    def __init__(self, kind, amount):
        self.kind = kind
        self.amount = amount
        self.date = datetime.now()

    def __str__(self):
        return f"{self.date.strftime("%Y-%m-%d %H:%M")} | {self.kind} | {self.amount} EGP"
