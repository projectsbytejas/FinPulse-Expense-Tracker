from src.app import calculate_balance, summarize_expenses, check_budget_status, export_summary_csv

def test_calculate_balance():
    assert calculate_balance(50000.0, [1200.0, 3500.0]) == 45300.0

def test_summarize_expenses():
    data = [
        {"category": "Food", "amount": 250.5},
        {"category": "Food", "amount": 149.5},
        {"category": "Transport", "amount": 300.0},
    ]
    assert summarize_expenses(data) == {"Food": 400.0, "Transport": 300.0}

def test_check_budget_status():
    assert check_budget_status(5000, 10000) == "HEALTHY"
    assert check_budget_status(8500, 10000) == "WARNING"
    assert check_budget_status(12000, 10000) == "EXCEEDED"

def test_export_summary_csv():
    csv_out = export_summary_csv({"Food": 400.0, "Rent": 12000.0})
    assert csv_out == "Category,Amount\nFood,400.00\nRent,12000.00"
