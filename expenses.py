class Expense:
    def __init__(self, eid, tittle, category, amount, date):
        self.eid = int(eid)
        self.tittle = str(tittle)
        self.category = str(category)
        self.amount = float(amount)
        self.date = str(date)

    def to_row(self):
        return [self.eid, self.tittle, self.category, self.amount, self.date]

    @classmethod
    def from_row(cls, row):
        return cls(row[0], row[1], row[2], row[3], row[4])
    
    