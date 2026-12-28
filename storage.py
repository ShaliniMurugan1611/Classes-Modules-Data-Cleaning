"""CSV and JSON persistence for the expense tracker."""

import csv
import json

from tracker import Expense, ExpenseTracker


FIELDS = ("date", "category", "description", "amount")


def load_expenses(path):
    tracker = ExpenseTracker()
    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, skipinitialspace=True)
            columns = {name.strip().lower() for name in (reader.fieldnames or [])}
            if not set(FIELDS).issubset(columns):
                raise ValueError("CSV must contain date, category, description, and amount columns")
            for row in reader:
                try:
                    normalized = {(key or "").strip().lower(): value for key, value in row.items() if key}
                    date = (normalized.get("date") or "").strip()
                    category = (normalized.get("category") or "").strip()
                    description = (normalized.get("description") or "").strip()
                    amount_text = (normalized.get("amount") or "").strip()
                    if not date or not category or not description:
                        raise ValueError("missing required field")
                    amount = float(amount_text)
                    if amount < 0:
                        raise ValueError("amount cannot be negative")
                    tracker.add_expense(Expense(date, category, description, amount))
                except (TypeError, ValueError):
                    tracker.skipped_rows += 1
    except FileNotFoundError:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()
    return tracker


def append_expense(path, expense):
    path.parent.mkdir(parents=True, exist_ok=True)
    needs_header = not path.exists() or path.stat().st_size == 0
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow({"date": expense.date, "category": expense.category,
                         "description": expense.description, "amount": f"{expense.amount:.2f}"})


def export_report(path, tracker):
    report = {category: round(total, 2) for category, total in sorted(tracker.totals_by_category().items())}
    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
        file.write("\n")
