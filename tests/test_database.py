import tempfile
import unittest
from pathlib import Path
import database

class ExpenseDatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.original = database.DB_PATH
        database.DB_PATH = Path(self.temp.name) / "test.db"
        database.init_db()

    def tearDown(self):
        database.DB_PATH = self.original
        self.temp.cleanup()

    def test_add_and_read_expense(self):
        database.add_expense(125.5, "Food", "2026-12-18", "Lunch")
        rows = database.get_expenses()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][2], "Food")
        self.assertAlmostEqual(rows[0][1], 125.5)

    def test_summary(self):
        database.add_expense(100, "Food", "2026-12-18")
        database.add_expense(200, "Transport", "2026-12-18")
        self.assertEqual(database.get_summary(), (300.0, 2, 150.0))

    def test_reject_non_positive_amount(self):
        with self.assertRaises(ValueError):
            database.add_expense(0, "Food", "2026-12-18")

    def test_delete_expense(self):
        database.add_expense(50, "Other", "2026-12-18")
        expense_id = database.get_expenses()[0][0]
        database.delete_expense(expense_id)
        self.assertEqual(database.get_expenses(), [])

if __name__ == "__main__":
    unittest.main()
