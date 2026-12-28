"""Command-line menu for the expense tracker."""

from datetime import date
from pathlib import Path

from storage import append_expense, export_report, load_expenses
from tracker import Expense


BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "data" / "expenses.csv"
REPORT_PATH = BASE_DIR / "report.json"


def show_expenses(expenses):
    if not expenses:
        print("No expenses to show.")
        return
    print(f"{'DATE':<12} {'CATEGORY':<16} {'DESCRIPTION':<30} {'AMOUNT':>10}")
    print("-" * 72)
    for item in expenses:
        print(f"{item.date:<12} {item.category:<16} {item.description[:30]:<30} {item.amount:>10.2f}")


def show_totals(tracker):
    totals = tracker.totals_by_category()
    if not totals:
        print("No category totals available.")
        return
    for category, amount in sorted(totals.items()):
        print(f"{category:<18} {amount:>10.2f}")
    print(f"{'OVERALL':<18} {tracker.total_spent():>10.2f}")


def add_expense(tracker):
    expense_date = input(f"Date [{date.today().isoformat()}]: ").strip() or date.today().isoformat()
    category = input("Category: ").strip()
    description = input("Description: ").strip()
    if not category or not description or not expense_date:
        print("Date, category, and description cannot be blank.")
        return
    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount < 0:
                raise ValueError
            break
        except ValueError:
            print("Enter a valid amount of 0 or more.")
    expense = Expense(expense_date, category, description, amount)
    append_expense(CSV_PATH, expense)
    tracker.add_expense(expense)
    print("Expense saved.")


def main():
    tracker = load_expenses(CSV_PATH)
    print(f"Loaded {len(tracker.expenses)} expense(s); skipped {tracker.skipped_rows} invalid row(s).")
    while True:
        print("\n====== EXPENSE TRACKER ======")
        print("1) Show all expenses")
        print("2) Show totals by category")
        print("3) Show biggest expense")
        print("4) Add expense")
        print("5) Search descriptions")
        print("6) Export category report to JSON")
        print("7) Quit")
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            show_expenses(tracker.expenses)
        elif choice == "2":
            show_totals(tracker)
        elif choice == "3":
            biggest = tracker.biggest_expense()
            print(f"Biggest expense: {biggest}" if biggest else "No expenses available.")
        elif choice == "4":
            add_expense(tracker)
        elif choice == "5":
            matches = tracker.search(input("Search keyword: "))
            show_expenses(matches)
        elif choice == "6":
            export_report(REPORT_PATH, tracker)
            print(f"Report exported to {REPORT_PATH.name}.")
        elif choice == "7":
            print("Goodbye! Keep tracking your spending.")
            return
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
