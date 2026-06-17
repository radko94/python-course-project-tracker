"""Data models for the personal finance tracker."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Any, Literal

TransactionKind = Literal["income", "expense"]

INCOME: TransactionKind = "income"
EXPENSE: TransactionKind = "expense"
TRANSACTION_KINDS = {INCOME, EXPENSE}


def normalize_category_name(name: str) -> str:
    """Return a clean category name suitable for comparisons and storage."""
    normalized = " ".join(name.strip().split())
    if not normalized:
        raise ValueError("category name cannot be empty")
    return normalized


@dataclass(frozen=True)
class Category:
    """A spending or income category.

    monthly_limit is optional. A value of None means that the category has no
    planned monthly spending limit.
    """

    name: str
    monthly_limit: float | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "name", normalize_category_name(self.name))
        if self.monthly_limit is not None and self.monthly_limit < 0:
            raise ValueError("monthly limit cannot be negative")

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable representation of the category."""
        return {
            "name": self.name,
            "monthly_limit": self.monthly_limit,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Category:
        """Create a category from data loaded from JSON."""
        return cls(
            name=str(data["name"]),
            monthly_limit=_optional_float(data.get("monthly_limit")),
        )


@dataclass(frozen=True)
class Transaction:
    """A single income or expense transaction."""

    transaction_id: int
    kind: TransactionKind
    amount: float
    category: str
    description: str
    transaction_date: date

    def __post_init__(self) -> None:
        if self.transaction_id < 1:
            raise ValueError("transaction id must be positive")
        if self.kind not in TRANSACTION_KINDS:
            raise ValueError("transaction kind must be 'income' or 'expense'")
        if self.amount <= 0:
            raise ValueError("transaction amount must be positive")

        object.__setattr__(self, "amount", round(float(self.amount), 2))
        object.__setattr__(self, "category", normalize_category_name(self.category))
        object.__setattr__(self, "description", self.description.strip())

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable representation of the transaction."""
        return {
            "transaction_id": self.transaction_id,
            "kind": self.kind,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "transaction_date": self.transaction_date.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Transaction:
        """Create a transaction from data loaded from JSON."""
        return cls(
            transaction_id=int(data["transaction_id"]),
            kind=_parse_transaction_kind(str(data["kind"])),
            amount=float(data["amount"]),
            category=str(data["category"]),
            description=str(data.get("description", "")),
            transaction_date=date.fromisoformat(str(data["transaction_date"])),
        )


def _optional_float(value: Any) -> float | None:
    if value is None:
        return None
    return float(value)


def _parse_transaction_kind(value: str) -> TransactionKind:
    if value == INCOME:
        return INCOME
    if value == EXPENSE:
        return EXPENSE
    raise ValueError("transaction kind must be 'income' or 'expense'")
