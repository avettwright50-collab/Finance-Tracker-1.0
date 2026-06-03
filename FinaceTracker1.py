import json
import os

DATA_FILE = "finance_data.json"


class FinanceTracker:
    def __init__(self):
        self.data = self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                return json.load(file)

        return {
            "transactions": [],
            "goals": []
        }

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.data, file, indent=4)

    # ---------------- TRANSACTIONS ----------------

    def add_transaction(self, transaction_type):
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount must be positive.")
                return
        except ValueError:
            print("Invalid number.")
            return

        category = input("Enter category: ")

        self.data["transactions"].append({
            "type": transaction_type,
            "amount": amount,
            "category": category
        })

        self.save_data()
        print("Transaction added successfully.")

    def view_transactions(self):
        transactions = self.data["transactions"]

        if not transactions:
            print("No transactions found.")
            return

        print("\n--- Transactions ---")
        for i, t in enumerate(transactions, start=1):
            print(f"{i}. {t['type']} | ${t['amount']:.2f} | {t['category']}")

    # ---------------- GOALS ----------------

    def add_goal(self):
        name = input("Goal name: ")

        try:
            target = float(input("Target amount: "))
        except ValueError:
            print("Invalid number.")
            return

        self.data["goals"].append({
            "name": name,
            "target": target,
            "saved": 0
        })

        self.save_data()
        print("Goal created.")

    def contribute_to_goal(self):
        goals = self.data["goals"]

        if not goals:
            print("No goals found.")
            return

        print("\n--- Goals ---")
        for i, g in enumerate(goals, start=1):
            print(f"{i}. {g['name']} (${g['saved']}/{g['target']})")

        try:
            choice = int(input("Select goal number: ")) - 1
            amount = float(input("Contribution amount: "))
        except ValueError:
            print("Invalid input.")
            return

        if choice < 0 or choice >= len(goals):
            print("Invalid goal selection.")
            return

        goals[choice]["saved"] += amount
        self.save_data()

        print("Contribution added.")

        if goals[choice]["saved"] >= goals[choice]["target"]:
            print(f"🎉 Goal '{goals[choice]['name']}' completed!")

    def view_goals(self):
        goals = self.data["goals"]

        if not goals:
            print("No goals found.")
            return

        print("\n--- Savings Goals ---")
        for g in goals:
            percent = (g["saved"] / g["target"]) * 100 if g["target"] > 0 else 0
            print(
                f"{g['name']} | "
                f"${g['saved']:.2f}/${g['target']:.2f} "
                f"({percent:.1f}%)"
            )

    # ---------------- REPORT ----------------

    def generate_report(self):
        transactions = self.data["transactions"]

        income = sum(t["amount"] for t in transactions if t["type"] == "income")
        expenses = sum(t["amount"] for t in transactions if t["type"] == "expense")
        balance = income - expenses

        category_totals = {}

        for t in transactions:
            if t["type"] == "expense":
                category_totals[t["category"]] = (
                    category_totals.get(t["category"], 0) + t["amount"]
                )

        print("\n===== FINANCIAL REPORT =====")
        print(f"Total Income  : ${income:.2f}")
        print(f"Total Expenses: ${expenses:.2f}")
        print(f"Balance       : ${balance:.2f}")

        print("\n--- Expense Breakdown ---")
        if not category_totals:
            print("No expenses recorded.")
        else:
            for cat, total in category_totals.items():
                print(f"{cat}: ${total:.2f}")


# ---------------- MAIN MENU ----------------

def main():
    tracker = FinanceTracker()

    while True:
        print("\n=== Personal Finance Tracker ===")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Create Savings Goal")
        print("5. Contribute to Goal")
        print("6. View Goals")
        print("7. Generate Report")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            tracker.add_transaction("income")

        elif choice == "2":
            tracker.add_transaction("expense")

        elif choice == "3":
            tracker.view_transactions()

        elif choice == "4":
            tracker.add_goal()

        elif choice == "5":
            tracker.contribute_to_goal()

        elif choice == "6":
            tracker.view_goals()

        elif choice == "7":
            tracker.generate_report()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()