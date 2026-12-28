"""Expense data model and in-memory tracking operations."""


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = str(date).strip()
        self.category = str(category).strip().title()
        self.description = str(description).strip()
        self.amount = float(amount)

    def __str__(self):
        return f"{self.date} | {self.category} | {self.description} | {self.amount:.2f}"


class ExpenseTracker:
    def __init__(self, expenses=None):
        self.expenses = list(expenses or [])
        self.skipped_rows = 0

    def add_expense(self, expense):
        self.expenses.append(expense)

    def total_spent(self):
        return sum(expense.amount for expense in self.expenses)

    def totals_by_category(self):
        totals = {}
        for expense in self.expenses:
            totals[expense.category] = totals.get(expense.category, 0.0) + expense.amount
        return totals

    def biggest_expense(self):
        return max(self.expenses, key=lambda expense: expense.amount, default=None)

    def search(self, keyword):
        keyword = keyword.strip().casefold()
        return [expense for expense in self.expenses if keyword in expense.description.casefold()]
