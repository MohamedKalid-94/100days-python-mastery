# Day 51 - Expense Tracker
# Concept: Review Project - a console-based expense tracker with JSON
# persistence, combining skills from Day07 (lists), Day18 (JSON files),
# Day13 (list comprehensions), and Day20 (dates) into one CLI tool.
# (This is a different version from Day35's GUI expense tracker.)

import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


# --- Load existing expenses from the JSON file, or start fresh ---
def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    description = input("Description: ")

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount. Expense not added.")
        return

    category = input("Category (Food/Transport/Bills/Other): ") or "Other"
    date_today = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "description": description,
        "amount": amount,
        "category": category,
        "date": date_today,
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added: {description} - ₹{amount:.2f} ({category})")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['date']} | {expense['description']} | "
              f"₹{expense['amount']:.2f} | {expense['category']}")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return

    try:
        choice = int(input("\nEnter the number of the expense to delete: "))
        removed = expenses.pop(choice - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['description']}")
    except (ValueError, IndexError):
        print("Invalid selection.")


def show_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal spent: ₹{total:.2f}")


def show_summary_by_category(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    summary = {}
    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\n--- Spending by Category ---")
    for category, amount in summary.items():
        print(f"{category}: ₹{amount:.2f}")


def filter_by_category(expenses):
    category = input("Enter category to filter by: ")
    filtered = [e for e in expenses if e["category"].lower() == category.lower()]

    if not filtered:
        print(f"No expenses found in category '{category}'.")
        return

    print(f"\n--- Expenses in '{category}' ---")
    for expense in filtered:
        print(f"{expense['date']} | {expense['description']} | ₹{expense['amount']:.2f}")


# ============================================================
# Main menu loop
# ============================================================
def main():
    expenses = load_expenses()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Delete an expense")
        print("4. Show total spent")
        print("5. Show summary by category")
        print("6. Filter by category")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            show_total(expenses)
        elif choice == "5":
            show_summary_by_category(expenses)
        elif choice == "6":
            filter_by_category(expenses)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()