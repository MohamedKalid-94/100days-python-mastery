# Day 56 - Personal Budget Planner
# Concept: Review Project - combining classes, dictionaries, and encapsulation
# (Day22-28) with practical budget math - a step beyond Day51's expense
# tracker, since this one tracks INCOME vs EXPENSES and budget LIMITS per category.

import json
import os

DATA_FILE = "budget.json"


class Budget:
    def __init__(self, monthly_income=0):
        self.monthly_income = monthly_income
        self.expenses = []                # list of {"category", "amount", "description"}
        self.category_limits = {}         # e.g. {"Food": 5000, "Transport": 2000}

    def set_income(self, amount):
        self.monthly_income = amount
        print(f"Monthly income set to ₹{amount:.2f}")

    def set_category_limit(self, category, limit):
        self.category_limits[category] = limit
        print(f"Limit for {category} set to ₹{limit:.2f}")

    def add_expense(self, category, amount, description=""):
        self.expenses.append({"category": category, "amount": amount, "description": description})

        # --- Checking against the budget limit immediately, if one is set ---
        if category in self.category_limits:
            spent_in_category = self.get_spent_in_category(category)
            limit = self.category_limits[category]

            if spent_in_category > limit:
                print(f"WARNING: You've exceeded your {category} budget! "
                      f"(₹{spent_in_category:.2f} / ₹{limit:.2f})")
            elif spent_in_category > limit * 0.8:
                print(f"Note: You're at {spent_in_category / limit * 100:.0f}% of your {category} budget.")

        print(f"Added expense: {description or category} - ₹{amount:.2f}")

    def get_spent_in_category(self, category):
        return sum(e["amount"] for e in self.expenses if e["category"] == category)

    def get_total_spent(self):
        return sum(e["amount"] for e in self.expenses)

    def get_remaining_balance(self):
        return self.monthly_income - self.get_total_spent()

    def get_spending_by_category(self):
        summary = {}
        for expense in self.expenses:
            category = expense["category"]
            summary[category] = summary.get(category, 0) + expense["amount"]
        return summary

    def show_summary(self):
        print("\n===== Budget Summary =====")
        print(f"Monthly income: ₹{self.monthly_income:.2f}")
        print(f"Total spent: ₹{self.get_total_spent():.2f}")

        remaining = self.get_remaining_balance()
        status = "within budget" if remaining >= 0 else "OVER BUDGET"
        print(f"Remaining balance: ₹{remaining:.2f} ({status})")

        if self.category_limits:
            print("\n--- Category Budgets ---")
            for category, limit in self.category_limits.items():
                spent = self.get_spent_in_category(category)
                percent = (spent / limit * 100) if limit > 0 else 0
                print(f"{category}: ₹{spent:.2f} / ₹{limit:.2f} ({percent:.0f}%)")

        spending = self.get_spending_by_category()
        if spending:
            print("\n--- All Spending by Category ---")
            for category, amount in sorted(spending.items(), key=lambda item: item[1], reverse=True):
                print(f"{category}: ₹{amount:.2f}")

    def to_dict(self):
        return {
            "monthly_income": self.monthly_income,
            "expenses": self.expenses,
            "category_limits": self.category_limits,
        }

    @classmethod
    def from_dict(cls, data):
        budget = cls(data["monthly_income"])
        budget.expenses = data["expenses"]
        budget.category_limits = data["category_limits"]
        return budget

    def save(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.to_dict(), file, indent=4)
        print("Budget saved.")

    @classmethod
    def load(cls):
        if not os.path.exists(DATA_FILE):
            return cls()
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
        return cls.from_dict(data)


# ============================================================
# Interactive menu
# ============================================================
def main():
    budget = Budget.load()

    while True:
        print("\n===== Personal Budget Planner =====")
        print("1. Set monthly income")
        print("2. Set a category budget limit")
        print("3. Add an expense")
        print("4. Show summary")
        print("5. Save")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                income = float(input("Enter monthly income: "))
                budget.set_income(income)
            except ValueError:
                print("Invalid amount.")

        elif choice == "2":
            category = input("Category name: ")
            try:
                limit = float(input("Budget limit for this category: "))
                budget.set_category_limit(category, limit)
            except ValueError:
                print("Invalid amount.")

        elif choice == "3":
            category = input("Category: ")
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount.")
                continue
            description = input("Description (optional): ")
            budget.add_expense(category, amount, description)

        elif choice == "4":
            budget.show_summary()

        elif choice == "5":
            budget.save()

        elif choice == "6":
            save_choice = input("Save before exiting? (y/n): ")
            if save_choice.lower() == "y":
                budget.save()
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()