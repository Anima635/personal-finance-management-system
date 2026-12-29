from expenses import Expense
from expenseTracker import ExpenseTracker

system = ExpenseTracker()

while True:
    print("\n ======== Expense Tracker ======== ")
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Search by category")
    print("4. Total Expenses")
    print("5. Set budget")
    print("6. Remaining budget")
    print("7. Delete Expenses")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        system.add_expenses()
    elif choice == 2:
        system.view_expenses()
    elif choice == 3:
        system.search_category()
    elif choice == 4:
        system.total_expense()
    elif choice == 5:
        system.set_budget()
    elif choice == 6:
        system.remainning_budget()
    elif choice == 7:
        system.delete_expenses()
    elif choice == 8:
        print("System closed")
        break
    else:
        print("Invalid choice") 

