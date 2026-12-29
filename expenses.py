class Expense:
    def __init__(self, eid, tittle, category, amount, date):
        self.eid = eid
        self.tittle = tittle
        self.category = category
        self.amount = amount
        self.date = date

    def display(self):
        print(f"\n{self.eid}\t{self.tittle}\t{self.category}\t{self.amount}\t{self.date}")


