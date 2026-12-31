class Expense:
    def __init__(self, eid, tittle, category, amount, date):
        self.eid = eid
        self.tittle = tittle
        self.category = category
        self.amount = amount
        self.date = date

    def display(self):
        print("\nID\tTittle\tCategory\tAmount\tDate")
        print("==================================================================")
        for expense in self.expenses:
            print(f"\n{expense.eid}\t{expense.tittle}\t{expense.category}\t{expense.amount}\t{expense.date}")


