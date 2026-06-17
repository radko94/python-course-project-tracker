"""Business logic for the personal finance tracker."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Any

from course_project.models import EXPENSE, INCOME, Category, Transaction, TransactionKind


@dataclass(frozen=True)
class CategoryLimitStatus:
    """Monthly spending information for one category."""

    category: str
    spent: float
    monthly_limit: float
    remaining: float
    is_over_limit: bool


@dataclass(frozen=True)
class MonthlySummary:
    """Income, expense, and balance information for one month."""

    year: int
    month: int
    income: float
    expenses: float
    balance: float
    expenses_by_category: dict[str, float]


class ExpenseTracker:
    """Manage categories, transactions, and finance summaries."""

    def __init__(
        self,
        categories: list[Category] | None = None,
        transactions: list[Transaction] | None = None,
    ) -> None:
        self._categories: dict[str, Category] = {}
        self._transactions: list[Transaction] = []

        for category in categories or []:
            self.add_category(category.name, category.monthly_limit)

        transaction_ids: set[int] = set()
        for transaction in transactions or []:
            if transaction.transaction_id in transaction_ids:
                raise ValueError(f"duplicate transaction id: {transaction.transaction_id}")
            transaction_ids.add(transaction.transaction_id)

            if transaction.category not in self._categories:
                self.add_category(transaction.category)
            self._transactions.append(transaction)

    def add_category(self, name: str, monthly_limit: float | None = None) -> Category:
        """Add a category and return it."""
        category = Category(name=name, monthly_limit=monthly_limit)
        if category.name in self._categories:
            raise ValueError(f"category already exists: {category.name}")

        self._categories[category.name] = category
        return category

    def update_category_limit(self, name: str, monthly_limit: float | None) -> Category:
        """Change a category monthly limit and return the updated category."""
        category = self.get_category(name)
        updated = Category(name=category.name, monthly_limit=monthly_limit)
        self._categories[category.name] = updated
        return updated

    def get_category(self, name: str) -> Category:
        """Return one category by name."""
        category_name = Category(name).name
        try:
            return self._categories[category_name]
        except KeyError as exc:
            raise ValueError(f"unknown category: {category_name}") from exc

    def list_categories(self) -> list[Category]:
        """Return all categories sorted by name."""
        return [self._categories[name] for name in sorted(self._categories)]

    def add_transaction(
        self,
        kind: TransactionKind,
        amount: float,
        category: str,
        transaction_date: date,
        description: str = "",
    ) -> Transaction:
        """Add an income or expense transaction and return it."""
        category_name = self.get_category(category).name
        transaction = Transaction(
            transaction_id=self._next_transaction_id(),
            kind=kind,
            amount=amount,
            category=category_name,
            description=description,
            transaction_date=transaction_date,
        )
        self._transactions.append(transaction)
        return transaction

    def delete_transaction(self, transaction_id: int) -> Transaction:
        """Delete a transaction by id and return the deleted transaction."""
        for index, transaction in enumerate(self._transactions):
            if transaction.transaction_id == transaction_id:
                return self._transactions.pop(index)
        raise ValueError(f"unknown transaction id: {transaction_id}")

    def list_transactions(
        self,
        kind: TransactionKind | None = None,
        category: str | None = None,
    ) -> list[Transaction]:
        """Return transactions, optionally filtered by kind and category."""
        category_name = Category(category).name if category is not None else None
        transactions = self._transactions

        if kind is not None:
            transactions = [transaction for transaction in transactions if transaction.kind == kind]
        if category_name is not None:
            transactions = [
                transaction for transaction in transactions if transaction.category == category_name
            ]

        return sorted(transactions, key=lambda item: (item.transaction_date, item.transaction_id))

    def total_income(self) -> float:
        """Return all income totals."""
        return self._total_by_kind(INCOME)

    def total_expenses(self) -> float:
        """Return all expense totals."""
        return self._total_by_kind(EXPENSE)

    def balance(self) -> float:
        """Return total income minus total expenses."""
        return round(self.total_income() - self.total_expenses(), 2)

    def category_totals(self, kind: TransactionKind = EXPENSE) -> dict[str, float]:
        """Return totals by category for income or expenses."""
        totals: dict[str, float] = {}
        for transaction in self._transactions:
            if transaction.kind == kind:
                totals[transaction.category] = round(
                    totals.get(transaction.category, 0.0) + transaction.amount,
                    2,
                )
        return dict(sorted(totals.items()))

    def monthly_summary(self, year: int, month: int) -> MonthlySummary:
        """Return income, expense, and category totals for one month."""
        _validate_year_month(year, month)
        transactions = self.transactions_for_month(year, month)
        income = _sum_amounts(transactions, INCOME)
        expenses = _sum_amounts(transactions, EXPENSE)
        expenses_by_category: dict[str, float] = {}

        for transaction in transactions:
            if transaction.kind == EXPENSE:
                expenses_by_category[transaction.category] = round(
                    expenses_by_category.get(transaction.category, 0.0) + transaction.amount,
                    2,
                )

        return MonthlySummary(
            year=year,
            month=month,
            income=income,
            expenses=expenses,
            balance=round(income - expenses, 2),
            expenses_by_category=dict(sorted(expenses_by_category.items())),
        )

    def transactions_for_month(self, year: int, month: int) -> list[Transaction]:
        """Return transactions for a selected year and month."""
        _validate_year_month(year, month)
        return [
            transaction
            for transaction in self.list_transactions()
            if (
                transaction.transaction_date.year == year
                and transaction.transaction_date.month == month
            )
        ]

    def limit_status(self, year: int, month: int) -> list[CategoryLimitStatus]:
        """Return monthly spending limit status for categories that have limits."""
        summary = self.monthly_summary(year, month)
        statuses: list[CategoryLimitStatus] = []

        for category in self.list_categories():
            if category.monthly_limit is None:
                continue

            spent = summary.expenses_by_category.get(category.name, 0.0)
            remaining = round(category.monthly_limit - spent, 2)
            statuses.append(
                CategoryLimitStatus(
                    category=category.name,
                    spent=spent,
                    monthly_limit=category.monthly_limit,
                    remaining=remaining,
                    is_over_limit=spent > category.monthly_limit,
                ),
            )

        return statuses

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable representation of tracker data."""
        return {
            "categories": [category.to_dict() for category in self.list_categories()],
            "transactions": [transaction.to_dict() for transaction in self.list_transactions()],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExpenseTracker:
        """Create a tracker from JSON-like data."""
        categories = [
            Category.from_dict(category_data) for category_data in data.get("categories", [])
        ]
        transactions = [
            Transaction.from_dict(transaction_data)
            for transaction_data in data.get("transactions", [])
        ]
        return cls(categories=categories, transactions=transactions)

    def _next_transaction_id(self) -> int:
        if not self._transactions:
            return 1
        return max(transaction.transaction_id for transaction in self._transactions) + 1

    def _total_by_kind(self, kind: TransactionKind) -> float:
        return _sum_amounts(self._transactions, kind)


def _sum_amounts(transactions: list[Transaction], kind: TransactionKind) -> float:
    return round(
        sum(transaction.amount for transaction in transactions if transaction.kind == kind),
        2,
    )


def _validate_year_month(year: int, month: int) -> None:
    if year < 1:
        raise ValueError("year must be positive")
    if month < 1 or month > 12:
        raise ValueError("month must be between 1 and 12")
