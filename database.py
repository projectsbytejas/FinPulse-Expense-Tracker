import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("finpulse.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL CHECK(amount > 0),
                category TEXT NOT NULL,
                spent_on TEXT NOT NULL,
                note TEXT DEFAULT ''
            )
        """)

def add_expense(amount, category, spent_on, note=""):
    if float(amount) <= 0:
        raise ValueError("Amount must be greater than zero")
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO expenses(amount, category, spent_on, note) VALUES (?, ?, ?, ?)",
            (float(amount), category, spent_on, note)
        )

def get_expenses():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, amount, category, spent_on, note FROM expenses ORDER BY spent_on DESC, id DESC"
        ).fetchall()

def delete_expense(expense_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM expenses WHERE id = ?", (int(expense_id),))

def get_summary():
    with get_connection() as conn:
        row = conn.execute(
            "SELECT COALESCE(SUM(amount),0), COUNT(*), COALESCE(AVG(amount),0) FROM expenses"
        ).fetchone()
    return float(row[0]), int(row[1]), float(row[2])
