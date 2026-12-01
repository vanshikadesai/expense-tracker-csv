# Expense Tracker (CSV)

A Python script that records expenses (`date`, `category`, `amount`) as dictionaries, validates inputs before saving, totals spending by category, and exports the data to `expenses.csv`.

## Requirements

- Python 3.8 or higher (standard library only)

## How to Run

1. Open a terminal in the project folder.
2. Run:

```bash
python expense_tracker.py
```

3. Follow the prompts to enter each expense (`YYYY-MM-DD`, category, and positive amount).
4. Open the generated `expenses.csv` file in Excel, Google Sheets, or any spreadsheet viewer.

## Decisions Made

- **Date format:** Enforced `YYYY-MM-DD` via `datetime.strptime` so dates are valid calendar dates and sort cleanly.
- **Amount validation:** Rejected zero, negative, or non-numeric values before saving.
- **Category normalization:** Stripped whitespace and applied `.title()` so minor capitalization differences (`food` vs `Food`) group together cleanly.
