# Expense Tracker (Week 2)

A small Python command-line expense tracker that reads and writes CSV data, cleans malformed rows, and exports category totals as JSON. It uses only the Python standard library.

## Run

From this folder, run:

```bash
python main.py
```

## Files

- `main.py` contains the interactive menu.
- `tracker.py` defines `Expense` and `ExpenseTracker`.
- `storage.py` loads and saves CSV rows and exports JSON.
- `data/expenses.csv` stores expenses with `date,category,description,amount` columns.
- `report.json` is created when you choose the export option.

Blank required fields, blank amounts, and non-numeric or negative amounts are skipped on load. Categories are trimmed and title-cased. New expenses are appended to the CSV and remain available after restarting.

## Menu

1. Show all expenses
2. Show totals by category
3. Show biggest expense
4. Add expense
5. Search descriptions (case-insensitive)
6. Export category totals to `report.json`
7. Quit
