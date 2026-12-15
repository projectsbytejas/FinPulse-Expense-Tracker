import pytest

from src.expenses import add_expense, validate_expense


def test_add_expense_appends_record():
    result = add_expense([], "Food", 250.5, "2026-12-01")
    assert result == [{"category": "Food", "amount": 250.5, "date": "2026-12-01"}]


def test_add_expense_does_not_modify_original_list():
    original = []
    add_expense(original, "Food", 100, "2026-12-01")
    assert original == []


def test_rejects_zero_or_negative_amount():
    with pytest.raises(ValueError):
        add_expense([], "Food", 0, "2026-12-01")
    with pytest.raises(ValueError):
        add_expense([], "Food", -5, "2026-12-01")


def test_rejects_unknown_category():
    with pytest.raises(ValueError):
        validate_expense("Gaming", 100, "2026-12-01")


def test_rejects_bad_date_format():
    with pytest.raises(ValueError):
        validate_expense("Food", 100, "01-12-2026")
