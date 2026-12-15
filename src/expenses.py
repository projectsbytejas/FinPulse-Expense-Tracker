from datetime import datetime

from src.categories import DEFAULT_CATEGORIES


def validate_expense(category: str, amount: float, expense_date: str) -> None:
    """Raise ValueError if the expense is invalid."""
    if category not in DEFAULT_CATEGORIES:
        raise ValueError(f"Unknown category: {category}")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format")


def add_expense(records: list[dict], category: str, amount: float, expense_date: str) -> list[dict]:
    """Return a new list with the validated expense appended."""
    validate_expense(category, amount, expense_date)
    new_record = {"category": category, "amount": round(float(amount), 2), "date": expense_date}
    return records + [new_record]
