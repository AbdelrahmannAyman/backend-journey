import json


class Invoice:
    def __init__(self, customer, amount):
        self.customer = customer
        self.amount = amount

    def total_with_tax(self):  # job 1: calculate
        return self.amount * 1.14

    # def print_invoice(self):  # job 2: print
    #     print(f"{self.customer}: {self.total_with_tax():.2f}")

    # def save(self, path):  # job 3: save
    #     with open(path, "w") as f:
    #         json.dump({"customer": self.customer, "amount": self.amount}, f)


class InvoicePrinter:
    @staticmethod
    def print_invoice(invoice: Invoice):
        print(f"{invoice.customer}: {invoice.total_with_tax():.2f}")


class InvoiceStorage:
    @staticmethod
    def save(invoice: Invoice, path):
        with open(path, "w") as f:
            json.dump({"customer": invoice.customer, "amount": invoice.amount}, f)


if __name__ == "__main__":
    invoice = Invoice("Ali", 1000)

    InvoicePrinter().print_invoice(invoice)
    InvoiceStorage().save(invoice, "invoice.json")

    with open("invoice.json") as f:
        print(f.read())
