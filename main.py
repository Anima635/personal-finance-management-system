from expenses import Expense
from expenseTracker import ExpenseTracker

system = ExpenseTracker()

while True:
    print("\n ============= Expense Tracker ============= ")
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Search by category")
    print("4. Total Expenses")
    print("5. Set budget")
    print("6. Remaining budget")
    print("7. Delete Expenses")
    print("8. Update Expense")
    print("99. Exit")
    print("===============================================")

    choice = input("Select your Option from Home Screen: ")

    match choice:
        case "1" :
            system.add_expenses()
        case "2":
            system.view_expenses()
        case "3":
            system.search_category()
        case "4":
            system.total_expense()
        case "5":
            system.set_budget()
        case "6":
            system.remainning_budget()
        case "7":
            system.delete_expenses()
        case "8":
            system.update_expense()
        case "99":
            print("System closed")
            break
        case _:   #default case
            print("Invalid choice. Try again")


