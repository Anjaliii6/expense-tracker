import json
import os
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

# File to store expense data
DATA_FILE = "expenses.json"

# Predefined categories
categories = ["Groceries", "Transportation", "Utilities", "Entertainment"]

# -----------------------------
# Load Expenses from File
# -----------------------------
def load_expenses():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Error reading expense file.")
            return []
    return []

# -----------------------------
# Save Expenses to File
# -----------------------------
def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

# -----------------------------
# Add Expense
# -----------------------------
def add_expense(expenses):
    try:
        amount = float(input("Enter amount spent: ₹"))
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    description = input("Enter expense description: ")

    print("\nExpense Categories:")
    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category}")

    print(f"{len(categories)+1}. Add New Category")

    try:
        choice = int(input("Choose category number: "))

        if choice == len(categories) + 1:
            new_category = input("Enter new category name: ")
            categories.append(new_category)
            category = new_category
        elif 1 <= choice <= len(categories):
            category = categories[choice - 1]
        else:
            print("Invalid category choice.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    expense = {
        "amount": amount,
        "description": description,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")

# -----------------------------
# View All Expenses
# -----------------------------
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n--- Expense Records ---")
    for expense in expenses:
        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Amount: ₹{expense['amount']} | "
            f"Description: {expense['description']}"
        )

# -----------------------------
# Expense Summary
# -----------------------------
def expense_summary(expenses):
    if not expenses:
        print("No expenses available.")
        return

    total = sum(expense["amount"] for expense in expenses)

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + expense["amount"]
        )

    print("\n--- Expense Summary ---")
    print(f"Total Spending: ₹{total:.2f}")

    print("\nSpending by Category:")
    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount:.2f}")

# -----------------------------
# Filter Expenses by Time Period
# -----------------------------
def filter_expenses(expenses):
    print("\n1. Daily")
    print("2. Weekly")
    print("3. Monthly")

    choice = input("Choose filter option: ")

    today = datetime.now()

    if choice == "1":
        filtered = [
            e for e in expenses
            if datetime.strptime(e["date"], "%Y-%m-%d").date() == today.date()
        ]

    elif choice == "2":
        week_ago = today - timedelta(days=7)

        filtered = [
            e for e in expenses
            if datetime.strptime(e["date"], "%Y-%m-%d") >= week_ago
        ]

    elif choice == "3":
        filtered = [
            e for e in expenses
            if datetime.strptime(e["date"], "%Y-%m-%d").month == today.month
        ]

    else:
        print("Invalid option.")
        return

    if not filtered:
        print("No expenses found for selected period.")
        return

    print("\nFiltered Expenses:")
    for expense in filtered:
        print(
            f"{expense['date']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']} | "
            f"{expense['description']}"
        )

# -----------------------------
# Visualize Expenses
# -----------------------------
def visualize_expenses(expenses):
    if not expenses:
        print("No expenses to visualize.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + expense["amount"]
        )

    labels = category_totals.keys()
    amounts = category_totals.values()

    plt.pie(amounts, labels=labels, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

# -----------------------------
# Main Menu
# -----------------------------
def main():
    expenses = load_expenses()

    while True:
        print("\n====== Expense Recording System ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Expense Summary")
        print("4. Filter Expenses")
        print("5. Visualize Expenses")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            expense_summary(expenses)

        elif choice == "4":
            filter_expenses(expenses)

        elif choice == "5":
            visualize_expenses(expenses)

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")

# Run Program
if __name__ == "__main__":
    main()