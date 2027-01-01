class Expense:
    def __init__(self, eid, tittle, category, amount, date):
        self.eid = int(eid)
        self.tittle = str(tittle)
        self.category = str(category)
        self.amount = float(amount)
        self.date = str(date)

    def display(self):
        print("\nID\tTittle\tCategory\tAmount\tDate")
        print("==================================================================")
        for expense in self.expenses:
            print(f"\n{expense.eid}\t{expense.tittle}\t{expense.category}\t{expense.amount}\t{expense.date}")


