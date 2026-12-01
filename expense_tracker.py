
"""Record expenses with date, category, and amount, total by category, and save to CSV."""

import csv
from datetime import datetime
from pathlib import Path


def prompt_date(prompt: str = "Enter date (YYYY-MM-DD): ") -> str:
    """Prompt until a valid YYYY-MM-DD calendar date is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            parsed = datetime.strptime(raw, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format (for example, 2026-12-01).")


def prompt_category(prompt: str = "Enter category: ") -> str:
    """Prompt until a non-empty category name is entered."""
    while True:
        category = input(prompt).strip()
        if category:
            return category.title()
        print("Category cannot be empty.")


def prompt_amount(prompt: str = "Enter amount: ") -> float:
    """Prompt until a positive finite number is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            amount = float(raw)
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return round(amount, 2)
        except ValueError:
            print("Invalid amount. Please enter a numeric value (for example, 14.50).")


def create_expense_record(date_str: str, category: str, amount: float) -> dict:
    """Return a single expense row stored as a dictionary."""
    return {
        "date": date_str,
        "category": category,
        "amount": amount,
    }


def total_by_category(expenses: list[dict]) -> dict[str, float]:
    """Sum expense amounts per category."""
    totals: dict[str, float] = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = round(totals.get(cat, 0.0) + float(item["amount"]), 2)
    return totals


def save_expenses_to_csv(expenses: list[dict], filepath: Path) -> None:
    """Write expense dictionaries to a CSV file readable by spreadsheet software."""
    fieldnames = ["date", "category", "amount"]
    with filepath.open(mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)


def print_summary(expenses: list[dict], totals: dict[str, float], csv_path: Path) -> None:
    """Display recorded expenses, category totals, and saved CSV location."""
    print("\n--- Recorded Expenses ---")
    for row in expenses:
        print(f"{row['date']} | {row['category']} | {row['amount']:.2f}")

    print("\n--- Totals by Category ---")
    for cat, total in totals.items():
        print(f"{cat}: {total:.2f}")

    print(f"\nSaved to: {csv_path.resolve()}")


def main() -> None:
    """Run the interactive expense recorder."""
    expenses: list[dict] = []
    print("Record your expenses. Enter 'n' when asked to add another.\n")

    while True:
        date_str = prompt_date()
        category = prompt_category()
        amount = prompt_amount()
        expenses.append(create_expense_record(date_str, category, amount))

        again = input("\nAdd another expense? (y/n): ").strip().lower()
        if again != "y":
            break

    csv_path = Path("expenses.csv")
    totals = total_by_category(expenses)
    save_expenses_to_csv(expenses, csv_path)
    print_summary(expenses, totals, csv_path)


if __name__ == "__main__":
    main()
