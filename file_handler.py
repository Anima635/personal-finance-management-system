from expenses import Expense
import csv
import os

headers = ["ID", "Tittle", "Category", "Amount", "Date"]
fn = "expense_recorder.csv"

class FileHandler:
    def __init__(self, fn):
        self.fn = fn

    def save_expense(self, expense):
        file_exists = os.path.isfile(self.fn) and os.path.getatime(self.fn) > 0

        with open(self.fn, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(headers)
            writer.writerow(expense.to_row())

    def save_all(self, expenses):
        with open(self.fn, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)

            for expense in expenses:
                writer.writerow(expense.to_row())

    def load_expenses(self):
        expenses = []

        if not os.path.isfile(self.fn):
            return expenses

        with open(self.fn, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)

            if header is None:
                return expenses

            for row in reader:
                if len(row) == 5:
                    try:
                        expenses.append(Expense.from_row(row))
                    except ValueError:
                        continue

        return expenses




