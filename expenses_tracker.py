
import json
import os

FILE_NAME = "expenses.json"

# Load previously saved expenses
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []


# Function to save expenses
def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


print("================================")
print("     PERSONAL EXPENSE TRACKER")
print("================================")

while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Search by Category")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        save_expenses()

        print("Expense added successfully!")

    elif choice == "2":

        print("\n------- ALL EXPENSES -------")

        if len(expenses) == 0:
            print("No expenses found.")

        else:
            for i, expense in enumerate(expenses, start=1):
                print("\nExpense Number:", i)
                print("Name:", expense["name"])
                print("Amount: Rs.", expense["amount"])
                print("Category:", expense["category"])

    elif choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("Total Expenses: Rs.", total)

    elif choice == "4":

        search_category = input("Enter category to search: ")

        found = False

        for expense in expenses:
            if expense["category"].lower() == search_category.lower():
                print("\nName:", expense["name"])
                print("Amount: Rs.", expense["amount"])
                print("Category:", expense["category"])
                found = True

        if not found:
            print("No expenses found in this category.")

    elif choice == "5":

        if len(expenses) == 0:
            print("No expenses available to delete.")

        else:
            for i, expense in enumerate(expenses, start=1):
                print(i, ".", expense["name"], "-", expense["amount"])

            number = int(input("Enter expense number to delete: "))

            if 1 <= number <= len(expenses):
                deleted = expenses.pop(number - 1)
                save_expenses()
                print(deleted["name"], "deleted successfully!")

            else:
                print("Invalid expense number!")

    elif choice == "6":

        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
