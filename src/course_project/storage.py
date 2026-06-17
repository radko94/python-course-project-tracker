"""JSON persistence for the personal finance tracker."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from course_project.tracker import ExpenseTracker


class JsonFinanceStorage:
    """Save and load tracker data from a UTF-8 JSON file."""

    def __init__(self, file_path: Path) -> None:
        self.file_path = Path(file_path)

    def load(self) -> ExpenseTracker:
        """Load tracker data or return an empty tracker when the file is missing."""
        if not self.file_path.exists():
            return ExpenseTracker()

        try:
            raw_data: Any = json.loads(self.file_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON file: {self.file_path}") from exc

        if not isinstance(raw_data, dict):
            raise ValueError("finance data must be a JSON object")

        return ExpenseTracker.from_dict(raw_data)

    def save(self, tracker: ExpenseTracker) -> Path:
        """Save tracker data and return the file path."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.file_path.write_text(
            json.dumps(tracker.to_dict(), indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return self.file_path
