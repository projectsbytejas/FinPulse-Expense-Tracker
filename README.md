# FinPulse – Expense Tracker

A simple personal expense-tracking web application built with Python, Streamlit and SQLite.

## Features
- Add expenses with amount, category, date and description
- View transactions and filter by category
- Delete an incorrect transaction
- View total spending, transaction count and average expense
- Visualize category-wise and monthly spending
- Export transactions as CSV
- Store records locally using SQLite

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit (normally http://localhost:8501).

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
FinPulse_Expense_Tracker/
├── app.py
├── database.py
├── requirements.txt
├── tests/test_database.py
├── .github/workflows/tests.yml
├── .githooks/pre-commit
├── GIT_LAB_DEMO.md
└── REPORT_CONTENT.md
```

## GitHub
Create a public repository named `FinPulse-Expense-Tracker`, then connect this local project:
```bash
git remote add origin https://github.com/YOUR_USERNAME/FinPulse-Expense-Tracker.git
git push -u origin main
```
Replace `YOUR_USERNAME` with the GitHub account that will own the repository. The remote push, Pull Request review, GitHub Actions runs and team collaboration must be completed using your real GitHub accounts; this local starter repository cannot create those account-side events on your behalf.

## Team
- Aarush C U – 1KS25CM002
- M Tejas Navada – 1KS25CM010
- Rohan M – 1KS25CM019
- Veeresh Yaligar – 1KS25CM031

## Academic note
This is an educational mini project. Expense information is stored locally in `finpulse.db`; do not enter sensitive financial information.

### Demo
Use the sidebar form to add a sample transaction during the classroom demonstration.
