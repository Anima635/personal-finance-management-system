from expenses import Expense

class ExpenseTracker(Expense):
    def __init__(self):
        self.expenses = []
        self.budget = 0
        self.remainning = 0

    # add expenses
    def add_expenses(self):
        eid = int(input("Enter expense ID: "))
        tittle = str(input("Enter tittle: "))
        category = str(input("Enter category: "))
        amount = float(input("Enter amount: "))
        date = str(input("Enter date: "))

        expense = Expense(eid, tittle, category, amount, date)
        self.expenses.append(expense)

        print("Expense Added Succesfully")

    #view expenses
    def view_expenses(self):
        if not self.expenses:
            print("\nNo expense record found\n")
        else:
            self.display()

    #search by category
    def search_category(self):
        category = input("Enter category: ")

        found = False

        for expense in self.expenses:
            if expense.category.lower() == category.lower():
                print(f"\nID: {expense.eid}\t Tittle: {expense.tittle}\t Category: {expense.category}\t Amount: {expense.amount}\t Date{expense.date}")
                found = True


        if not found:
            print("\nNo expenses found")

    #calculate total expenses
    def total_expense(self):
        total = sum(expense.amount for expense in self.expenses)
        print(f"\nTotal expense is: {total}")

    #set budget
    def set_budget(self):
        self.budget = float(input("Enter your budget: "))
        print("Budget set successfully")

    def remainning_budget(self):
        total = sum(expense.amount for expense in self.expenses)
        remainning = self.budget - total
        print(f"Remaing budget: {remainning} BDT")

    #delete expenses
    def delete_expenses(self):
        id = int(input("Enter expense id: "))

        for expense in self.expenses:
            if expense.eid == id:
                self.expenses.remove(expense)
                print(f"\n{expense.tittle} removed successfully")
                return
        print("Expense not found")

    #	Update Expense
    def update_expense(self):
        eid = int(input("Enter expense id that you want to update: "))

        for expense in self.expenses:
            if expense.eid == eid:
                expense.tittle = str(input("Enter tittle: "))
                expense.category = str(input("Enter category: "))
                expense.amount = str(input("Enter amount: "))
                expense.date = str(input("Enter Date: "))
                print("Expense Updated Succesfully")
                return
        print("Expense not found")







