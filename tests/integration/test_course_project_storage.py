import json
from datetime import date

import pytest

from course_project.models import EXPENSE, INCOME, Category
from course_project.storage import JsonFinanceStorage
from course_project.tracker import ExpenseTracker


def test_json_storage_load_returns_empty_tracker_when_file_is_missing(tmp_path):
    storage = JsonFinanceStorage(tmp_path / "missing" / "finance.json")

    tracker = storage.load()

    assert tracker.list_categories() == []
    assert tracker.list_transactions() == []


def test_json_storage_save_creates_parent_folder_and_load_round_trips_data(tmp_path):
    data_path = tmp_path / "nested" / "finance.json"
    storage = JsonFinanceStorage(data_path)
    tracker = ExpenseTracker(categories=[Category("Заплата"), Category("Food", monthly_limit=250)])
    tracker.add_transaction(INCOME, 1200, "Заплата", date(2026, 6, 1), "June salary")
    tracker.add_transaction(EXPENSE, 35.5, "Food", date(2026, 6, 2), "Groceries")

    saved_path = storage.save(tracker)
    restored = storage.load()

    assert saved_path == data_path
    assert data_path.exists()
    assert restored.to_dict() == tracker.to_dict()
    raw_data = json.loads(data_path.read_text(encoding="utf-8"))
    assert raw_data["categories"][1] == {"name": "Заплата", "monthly_limit": None}
    assert raw_data["transactions"][0]["transaction_date"] == "2026-06-01"


def test_json_storage_load_with_invalid_json_raises_value_error(tmp_path):
    data_path = tmp_path / "finance.json"
    data_path.write_text("{invalid", encoding="utf-8")
    storage = JsonFinanceStorage(data_path)

    with pytest.raises(ValueError, match="invalid JSON file"):
        storage.load()


def test_json_storage_load_with_non_object_json_raises_value_error(tmp_path):
    data_path = tmp_path / "finance.json"
    data_path.write_text("[]", encoding="utf-8")
    storage = JsonFinanceStorage(data_path)

    with pytest.raises(ValueError, match="JSON object"):
        storage.load()
