# Expense Entry

Module: `src/expenses.py`

## Functions

- `validate_expense(category, amount, expense_date)`: raises `ValueError` if the category is not in `DEFAULT_CATEGORIES`, the amount is not greater than 0, or the date is not `YYYY-MM-DD`.
- `add_expense(records, category, amount, expense_date)`: validates and returns a **new** list with the expense appended. The original list is unchanged.

## Example

```python
from src.expenses import add_expense

records = add_expense([], "Food", 250.5, "2026-12-01")
records = add_expense(records, "Transport", 80, "2026-12-02")
print(records)
# [{'category': 'Food', 'amount': 250.5, 'date': '2026-12-01'},
#  {'category': 'Transport', 'amount': 80.0, 'date': '2026-12-02'}]
```

## Errors

| Input | Result |
|---|---|
| Unknown category | `ValueError: Unknown category: Gaming` |
| Amount 0 or negative | `ValueError: Amount must be greater than zero` |
| Date like `01-12-2026` | `ValueError: Date must be in YYYY-MM-DD format` |
