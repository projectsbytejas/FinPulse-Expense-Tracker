# Changelog

All notable changes to FinPulse are listed here.

## v1.2 - 2026-12-15
### Added
- Expense entry with validation (`src/expenses.py`)
- Monthly summary and top category (`src/summary.py`)
- Text bar chart and demo CLI (`src/charts.py`, `src/cli.py`)
- `requirements-dev.txt`, `pytest.ini` and a pull request template
- Full README with team, setup and run instructions

### Changed
- CI now installs dependencies from `requirements-dev.txt`

## v1.1
### Added
- Pre-commit quality and secret gate (`.githooks/pre-commit`)
- GitHub Actions CI running `pytest -v` on every push
- Syllabus command reference (`docs/syllabus-commands.md`)

## v1.0
### Added
- Core balance, budget status and CSV export (`src/app.py`)
- PIN authentication (`src/auth.py`)
- Category defaults and alert threshold (`src/categories.py`)
