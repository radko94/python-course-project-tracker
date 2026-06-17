from datetime import date

import pytest

from course_project.cli import (
    format_money,
    parse_date,
    parse_money,
    parse_transaction_kind,
    print_summary,
)
from course_project.models import EXPENSE, INCOME, Category, Transaction, normalize_category_name
from course_project.tracker import CategoryLimitStatus, ExpenseTracker, MonthlySummary


def test_normalize_category_name_strips_and_collapses_whitespace():
    assert normalize_category_name("  Food   and   drinks  ") == "Food and drinks"


def test_normalize_category_name_with_blank_name_raises_value_error():
    with pytest.raises(ValueError, match="category name"):
        normalize_category_name("   ")


def test_category_validates_limit_and_round_trips_to_dict():
    category = Category("  Groceries  ", monthly_limit=250)

    assert category.name == "Groceries"
    assert category.to_dict() == {"name": "Groceries", "monthly_limit": 250}
    assert Category.from_dict({"name": "Groceries", "monthly_limit": "125.50"}) == Category(
        "Groceries",
        125.50,
    )


def test_category_with_negative_limit_raises_value_error():
    with pytest.raises(ValueError, match="monthly limit"):
        Category("Food", monthly_limit=-1)


def test_transaction_normalizes_values_and_round_trips_to_dict():
    transaction = Transaction(
        transaction_id=1,
        kind=EXPENSE,
        amount=12.345,
        category="  Home   bills ",
        description="  electricity  ",
        transaction_date=date(2026, 6, 17),
    )

    assert transaction.amount == 12.35
    assert transaction.category == "Home bills"
    assert transaction.description == "electricity"
    assert transaction.to_dict() == {
        "transaction_id": 1,
        "kind": EXPENSE,
        "amount": 12.35,
        "category": "Home bills",
        "description": "electricity",
        "transaction_date": "2026-06-17",
    }
    assert Transaction.from_dict(transaction.to_dict()) == transaction


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"transaction_id": 0}, "transaction id"),
        ({"kind": "transfer"}, "transaction kind"),
        ({"amount": 0}, "transaction amount"),
    ],
)
def test_transaction_with_invalid_data_raises_value_error(kwargs: dict[str, object], message: str):
    data = {
        "transaction_id": 1,
        "kind": INCOME,
        "amount": 10,
        "category": "Salary",
        "description": "",
        "transaction_date": date(2026, 6, 17),
    }
    data.update(kwargs)

    with pytest.raises(ValueError, match=message):
        Transaction(**data)


def test_tracker_adds_categories_and_rejects_duplicate_normalized_names():
    tracker = ExpenseTracker()

    tracker.add_category("  Food  ")

    assert tracker.get_category("Food") == Category("Food")
    with pytest.raises(ValueError, match="category already exists"):
        tracker.add_category("Food")


def test_tracker_lists_categories_sorted_by_name():
    tracker = ExpenseTracker()
    tracker.add_category("Transport")
    tracker.add_category("Food")

    assert tracker.list_categories() == [Category("Food"), Category("Transport")]


def test_tracker_add_transaction_assigns_next_id_and_requires_known_category():
    tracker = ExpenseTracker(categories=[Category("Salary"), Category("Food")])

    income = tracker.add_transaction(INCOME, 1000, "Salary", date(2026, 6, 1), "June salary")
    expense = tracker.add_transaction(EXPENSE, 42.5, "Food", date(2026, 6, 2), "Lunch")

    assert income.transaction_id == 1
    assert expense.transaction_id == 2
    assert tracker.balance() == 957.5
    with pytest.raises(ValueError, match="unknown category"):
        tracker.add_transaction(EXPENSE, 10, "Books", date(2026, 6, 3))


def test_tracker_constructor_rejects_duplicate_transaction_ids():
    first = Transaction(1, INCOME, 100, "Salary", "", date(2026, 6, 1))
    second = Transaction(1, EXPENSE, 20, "Food", "", date(2026, 6, 2))

    with pytest.raises(ValueError, match="duplicate transaction id"):
        ExpenseTracker(transactions=[first, second])


def test_tracker_constructor_adds_missing_categories_from_transactions():
    transaction = Transaction(1, EXPENSE, 20, "Food", "", date(2026, 6, 2))

    tracker = ExpenseTracker(transactions=[transaction])

    assert tracker.list_categories() == [Category("Food")]
    assert tracker.list_transactions() == [transaction]


def test_tracker_lists_transactions_sorted_and_filtered_by_kind_and_category():
    tracker = ExpenseTracker(categories=[Category("Salary"), Category("Food"), Category("Books")])
    tracker.add_transaction(EXPENSE, 15, "Food", date(2026, 6, 3), "Dinner")
    tracker.add_transaction(INCOME, 1000, "Salary", date(2026, 6, 1), "Salary")
    tracker.add_transaction(EXPENSE, 30, "Books", date(2026, 6, 2), "Novel")

    assert [transaction.transaction_id for transaction in tracker.list_transactions()] == [2, 3, 1]
    assert [transaction.category for transaction in tracker.list_transactions(kind=EXPENSE)] == [
        "Books",
        "Food",
    ]
    assert tracker.list_transactions(category=" Food ")[0].description == "Dinner"


def test_tracker_deletes_transaction_and_rejects_unknown_id():
    tracker = ExpenseTracker(categories=[Category("Food")])
    transaction = tracker.add_transaction(EXPENSE, 15, "Food", date(2026, 6, 3))

    deleted = tracker.delete_transaction(transaction.transaction_id)

    assert deleted == transaction
    assert tracker.list_transactions() == []
    with pytest.raises(ValueError, match="unknown transaction id"):
        tracker.delete_transaction(transaction.transaction_id)


def test_tracker_totals_category_totals_and_monthly_summary_are_rounded():
    tracker = ExpenseTracker(categories=[Category("Salary"), Category("Food"), Category("Rent")])
    tracker.add_transaction(INCOME, 1000.555, "Salary", date(2026, 6, 1))
    tracker.add_transaction(EXPENSE, 25.335, "Food", date(2026, 6, 2))
    tracker.add_transaction(EXPENSE, 300, "Rent", date(2026, 6, 3))
    tracker.add_transaction(EXPENSE, 40, "Food", date(2026, 7, 2))

    summary = tracker.monthly_summary(2026, 6)

    assert tracker.total_income() == 1000.55
    assert tracker.total_expenses() == 365.34
    assert tracker.balance() == 635.21
    assert tracker.category_totals() == {"Food": 65.34, "Rent": 300.0}
    assert summary == MonthlySummary(
        year=2026,
        month=6,
        income=1000.55,
        expenses=325.34,
        balance=675.21,
        expenses_by_category={"Food": 25.34, "Rent": 300.0},
    )


@pytest.mark.parametrize(("year", "month"), [(0, 1), (2026, 0), (2026, 13)])
def test_tracker_month_filters_validate_year_and_month(year: int, month: int):
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        tracker.monthly_summary(year, month)


def test_tracker_limit_status_reports_remaining_and_over_limit_categories_only():
    tracker = ExpenseTracker(
        categories=[
            Category("Food", monthly_limit=100),
            Category("Rent", monthly_limit=300),
            Category("Salary"),
        ],
    )
    tracker.add_transaction(EXPENSE, 125, "Food", date(2026, 6, 1))
    tracker.add_transaction(EXPENSE, 250, "Rent", date(2026, 6, 2))
    tracker.add_transaction(INCOME, 1000, "Salary", date(2026, 6, 3))

    assert tracker.limit_status(2026, 6) == [
        CategoryLimitStatus("Food", spent=125.0, monthly_limit=100, remaining=-25.0, is_over_limit=True),
        CategoryLimitStatus("Rent", spent=250.0, monthly_limit=300, remaining=50.0, is_over_limit=False),
    ]


def test_tracker_to_dict_and_from_dict_preserve_data():
    tracker = ExpenseTracker(categories=[Category("Salary"), Category("Food", monthly_limit=200)])
    tracker.add_transaction(INCOME, 1000, "Salary", date(2026, 6, 1), "Pay")
    tracker.add_transaction(EXPENSE, 20, "Food", date(2026, 6, 2), "Lunch")

    restored = ExpenseTracker.from_dict(tracker.to_dict())

    assert restored.to_dict() == tracker.to_dict()


@pytest.mark.parametrize(
    ("value", "expected"),
    [("income", INCOME), (" EXPENSE ", EXPENSE), ("Income", INCOME)],
)
def test_parse_transaction_kind_accepts_supported_values(value: str, expected: str):
    assert parse_transaction_kind(value) == expected


def test_parse_transaction_kind_with_invalid_value_raises_value_error():
    with pytest.raises(ValueError, match="income or expense"):
        parse_transaction_kind("transfer")


@pytest.mark.parametrize(
    ("value", "expected"),
    [("10", 10.0), ("12.345", 12.35), (" 0.1 ", 0.1)],
)
def test_parse_money_returns_positive_amount_rounded_to_two_digits(value: str, expected: float):
    assert parse_money(value) == expected


@pytest.mark.parametrize(("value", "message"), [("abc", "number"), ("0", "positive"), ("-1", "positive")])
def test_parse_money_with_invalid_value_raises_value_error(value: str, message: str):
    with pytest.raises(ValueError, match=message):
        parse_money(value)


def test_parse_date_returns_iso_date_or_today_for_blank_input(monkeypatch):
    class FixedDate(date):
        @classmethod
        def today(cls) -> date:
            return cls(2026, 6, 17)

    monkeypatch.setattr("course_project.cli.date", FixedDate)

    assert parse_date("2026-06-01") == date(2026, 6, 1)
    assert parse_date("   ") == date(2026, 6, 17)


def test_format_money_always_uses_two_decimal_places():
    assert format_money(12) == "12.00"
    assert format_money(12.345) == "12.35"


def test_print_summary_includes_totals_categories_and_limit_status(capsys):
    summary = MonthlySummary(
        year=2026,
        month=6,
        income=1000,
        expenses=125,
        balance=875,
        expenses_by_category={"Food": 125},
    )
    limits = [
        CategoryLimitStatus(
            category="Food",
            spent=125,
            monthly_limit=100,
            remaining=-25,
            is_over_limit=True,
        ),
    ]

    print_summary(summary, limits)

    captured = capsys.readouterr()
    assert captured.out == (
        "Summary for 2026-06\n"
        "Income: 1000.00\n"
        "Expenses: 125.00\n"
        "Balance: 875.00\n"
        "Expenses by category:\n"
        "- Food: 125.00\n"
        "Spending limits:\n"
        "- Food: spent 125.00 / 100.00 (over limit)\n"
    )
