from expenses import Expense

class ExpenseTracker(Expense):
    def __init__(self):
        self.expenses = []
        self.budget = 0
        self.remainning = 0

    # add expenses
    def add_expenses(self):
        try:
            eid = int(input("Enter expense ID: "))
            for expense in self.expenses:
                if expense.eid == eid:
                    print("This ID already exists. Use a unique ID")
                    return
            
            tittle = input("Enter tittle: ").strip()
            category = input("Enter category: ").strip()
            amount = float(input("Enter amount: "))
            date = input("Enter date: ").strip()
        except ValueError:
            print("Invalid input. ID must be an integer and amount must be a number.")
            return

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
        category = input("Enter category: ").strip()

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
        print(f"\nTotal expense is: {total:.2f} BDT")

    #set budget
    def set_budget(self):
        try:
            self.budget = float(input("Enter your budget: "))
            print("Budget set successfully")
        except ValueError:
            print("Invalid budget amount.")        

    def remainning_budget(self):
        total = sum(expense.amount for expense in self.expenses)
        remainning = self.budget - total
        print(f"Remaining budget: {remainning:.2f} BDT")

    #delete expenses
    def delete_expenses(self):
        try:
            id = int(input("Enter expense id: "))
        except:
            print("Invalid ID.")
            return
        
        for expense in self.expenses:
            if expense.eid == id:
                self.expenses.remove(expense)
                print(f"\n{expense.tittle} removed successfully")
                return
        print("Expense not found")

    #	Update Expense
    def update_expense(self):
        try:
            eid = int(input("Enter expense id that you want to update: "))
        except ValueError:
            print("Invalid ID.")
            return

        for expense in self.expenses:
            if expense.eid == eid:
                try:
                    expense.tittle = input("Enter tittle: ").strip()
                    expense.category = input("Enter category: ").strip()
                    expense.amount = float(input("Enter amount: "))
                    expense.date = input("Enter Date: ").strip()
                except ValueError:
                    print("Invalid amount. Update cancelled.")
                    return
                
                print("Expense Updated Succesfully")
                return
            
        print("Expense not found")







