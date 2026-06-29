import json
import os

def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent = 4)
def load_expenses():
    if os.path.exists("expenses.json"):
        with open("expenses.json", "r")as file:
            return json.load(file)
    return[]
expenses = load_expenses()

while True:
    print("\n==== Expense Tracker ====")
    print("1.  Add Expense")
    print("2.  View Expense")
    print("3.  Search Expense")
    print("4.  Delete Expense")
    print("5.  Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        expense = {}
        print("\n --- Add expense ---")
        amount = int(input("Enter Amount: "))
        category = input("Enter category: ")
        description = input("Enter description: ")
        date = input("Enter date: ")
        expense["Amount"] = amount
        expense["category"] = category
        expense["Description"] = description
        expense["Date"] = date
        expenses.append(expense)
        print(" \nExpense added successfully!")
    elif choice == "2":
        print("\n--- All Expenses ---")
        if not expenses:
            print("No expenses found!")
        else:
            for i, expense in enumerate(expenses, start = 1):
                print(f"\nExpense #{i}")
                for key,val in expense.items():
                    print(f"{key.capitalize()} : {val}")
    elif choice == "3":
        print("\n --- Search expenses ---")
        search = input("Enter category to search: ")
        found = False
        for expense in expenses:
            if expense["category"].lower() == search.lower():
                print()
                for key , val in expense.items():
                    print(f"{key.capitalize()}  : {val}")
                    found = True
        if not found:
            print("No expense found!")
    elif choice == "4":
        print("\n--- Delete expense ---")
        if not expenses:
            print("No expenses to delete!")
        else:
            for i , expense in enumerate(expenses, start = 1):
                print(f"{i}. {expense['category']} - {expense['Amount']}")
            delete = int(input("Enter expense number to delete: "))
            if 1 <= delete <= len(expenses):
                expenses.pop(delete -1)
                print("Expense deleted successfully!")
            else:
                print("Invalid expense number!")
    elif choice == "5":
        save_expenses()
        print("Thank you for using expense tracker!")

        break
    else:
        print("Invalid Choice. Please try again.")



    
