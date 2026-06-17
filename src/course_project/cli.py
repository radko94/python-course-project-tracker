"""Console interface for the personal finance tracker."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from course_project.models import EXPENSE, INCOME, TransactionKind
from course_project.storage import JsonFinanceStorage
from course_project.tracker import CategoryLimitStatus, ExpenseTracker, MonthlySummary

DEFAULT_DATA_FILE = Path("finance_data.json")


def main() -> None:
    """Run the finance tracker using the default JSON data file."""
    run_console_app(DEFAULT_DATA_FILE)


def run_console_app(data_path: Path) -> None:
    """Run the menu-driven console application."""
    storage = JsonFinanceStorage(data_path)
    tracker = storage.load()

    while True:
        print_menu()
        choice = input("Choose option: ").strip()

        try:
            if choice == "1":
                show_categories(tracker)
            elif choice == "2":
                add_category_from_input(tracker)
            elif choice == "3":
                add_transaction_from_input(tracker)
            elif choice == "4":
                show_transactions(tracker)
            elif choice == "5":
                show_monthly_summary(tracker)
            elif choice == "6":
                storage.save(tracker)
                print(f"Saved to {data_path}")
            elif choice == "0":
                storage.save(tracker)
                print(f"Saved to {data_path}")
                print("Goodbye.")
                break
            else:
                print("Unknown option.")
        except ValueError as exc:
            print(f"Error: {exc}")


def print_menu() -> None:
    """Print the main menu."""
    print()
    print("Personal Finance Tracker")
    print("1. List categories")
    print("2. Add category")
    print("3. Add transaction")
    print("4. List transactions")
    print("5. Monthly summary")
    print("6. Save")
    print("0. Save and exit")


def show_categories(tracker: ExpenseTracker) -> None:
    """Print all categories."""
    categories = tracker.list_categories()
    if not categories:
        print("No categories yet.")
        return

    for category in categories:
        limit = "no limit"
        if category.monthly_limit is not None:
            limit = format_money(category.monthly_limit)
        print(f"- {category.name} ({limit})")


def add_category_from_input(tracker: ExpenseTracker) -> None:
    """Read category data from the console and add it to the tracker."""
    name = input("Category name: ")
    limit_text = input("Monthly limit (empty for no limit): ").strip()
    monthly_limit = None if limit_text == "" else parse_money(limit_text)
    category = tracker.add_category(name, monthly_limit)
    print(f"Added category: {category.name}")


def add_transaction_from_input(tracker: ExpenseTracker) -> None:
    """Read transaction data from the console and add it to the tracker."""
    kind = parse_transaction_kind(input("Type (income/expense): "))
    amount = parse_money(input("Amount: "))
    category = input("Category: ")
    description = input("Description: ")
    transaction_date = parse_date(input("Date (YYYY-MM-DD, empty for today): "))

    transaction = tracker.add_transaction(
        kind=kind,
        amount=amount,
        category=category,
        transaction_date=transaction_date,
        description=description,
    )
    print(f"Added transaction #{transaction.transaction_id}.")


def show_transactions(tracker: ExpenseTracker) -> None:
    """Print all transactions."""
    transactions = tracker.list_transactions()
    if not transactions:
        print("No transactions yet.")
        return

    for transaction in transactions:
        print(
            f"#{transaction.transaction_id} "
            f"{transaction.transaction_date.isoformat()} "
            f"{transaction.kind} "
            f"{format_money(transaction.amount)} "
            f"{transaction.category} "
            f"{transaction.description}"
        )


def show_monthly_summary(tracker: ExpenseTracker) -> None:
    """Read a month from the console and print its summary."""
    year = int(input("Year: "))
    month = int(input("Month: "))
    summary = tracker.monthly_summary(year, month)
    print_summary(summary, tracker.limit_status(year, month))


def print_summary(summary: MonthlySummary, limits: list[CategoryLimitStatus]) -> None:
    """Print one monthly summary."""
    print(f"Summary for {summary.year}-{summary.month:02d}")
    print(f"Income: {format_money(summary.income)}")
    print(f"Expenses: {format_money(summary.expenses)}")
    print(f"Balance: {format_money(summary.balance)}")

    if summary.expenses_by_category:
        print("Expenses by category:")
        for category, total in summary.expenses_by_category.items():
            print(f"- {category}: {format_money(total)}")

    if limits:
        print("Spending limits:")
        for status in limits:
            marker = "over limit" if status.is_over_limit else "ok"
            print(
                f"- {status.category}: spent {format_money(status.spent)} / "
                f"{format_money(status.monthly_limit)} ({marker})"
            )


def parse_transaction_kind(value: str) -> TransactionKind:
    """Parse a transaction kind from console input."""
    normalized = value.strip().lower()
    if normalized == INCOME:
        return INCOME
    if normalized == EXPENSE:
        return EXPENSE
    raise ValueError("type must be income or expense")


def parse_money(value: str) -> float:
    """Parse a positive money amount."""
    try:
        amount = float(value)
    except ValueError as exc:
        raise ValueError("amount must be a number") from exc

    if amount <= 0:
        raise ValueError("amount must be positive")
    return round(amount, 2)


def parse_date(value: str) -> date:
    """Parse an ISO date or return today's date for empty input."""
    cleaned = value.strip()
    if not cleaned:
        return date.today()
    return date.fromisoformat(cleaned)


def format_money(amount: float) -> str:
    """Format money with two digits after the decimal point."""
    return f"{amount:.2f}"
