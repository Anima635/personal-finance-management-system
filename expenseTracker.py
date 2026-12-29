from expenses import Expense

class ExpenseTracker(Expense):
    def __init__(self):
        self.expenses = []
        self.budget = 0

    # add expensed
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
            print("\nID\ttittle\tcategory\tamount\tdate")
            for expense in self.expenses:
                expense.display()

    #search by category
    def search_category(self):
        category = input("Enter category: ")

        found = False
        print("\nID\ttittle\tcategory\tamount\tdate")
        print("======================================")

        for expense in self.expenses:
            if expense.category.lower() == category.lower():
                expense.display()
                found = True


        if not found:
            print("No expenses found")

    #calculate total expenses
    def total_expense(self):
        total = sum(expense.amount for expense in self.expenses)
        print(f"Total expense is: {total}")

    #set budget
    def set_budget(self):
        self.budget = float(input("Enter your budget: "))
        print("Budget set successfully")

    def remainning_budget(self):
        total = sum(expense.amount for expense in self.expenses)
        remaining = self.budget - total

        print(f"Remaing budget: {remaining} BDT")

    #delete expenses
    def delete_expenses(self):
        id = int(input("Enter expense id: "))

        for expense in self.expenses:
            if expense.eid == id:
                self.expenses.remove()
                print(f"{self.expenses} removed successfully")
                return
        print("Expense not found")





