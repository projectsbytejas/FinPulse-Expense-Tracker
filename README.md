# FinPulse: Personal Finance & Expense Tracker

![CI](https://github.com/projectsbytejas/FinPulse-Expense-Tracker/actions/workflows/ci.yml/badge.svg)

FinPulse records expenses, summarises spending by category and month, checks spending against a budget, and shows a simple text chart. It is a Python project built by a four-member team for **25BCSL307A: Project Management (with Git)**, B.E. CCE, Semester 3, KSIT.

## Team

| Name | USN | Role | Feature branch |
|------|-----|------|----------------|
| M TEJAS NAVADA | 1KS25CM010 | Team lead: CI, docs, releases | `feature/release-docs` |
| ROHAN M | 1KS25CM019 | Expense entry and validation | `feature/expense-entry` |
| AARUSH CU | 1KS25CM002 | Monthly summary | `feature/monthly-summary` |
| VEERESH YALIGAR | 1KS25CM031 | Text charts and demo CLI | `feature/charts-cli` |

## Features

- Balance calculation and budget status (`HEALTHY`, `WARNING`, `EXCEEDED`)
- Expense entry with validation of category, amount and date
- Category totals and monthly summary
- CSV export of category totals
- Text bar chart and a demo command-line report
- PIN-based user authentication

## Project structure

```text
src/        application code (app, auth, categories, expenses, summary, charts, cli)
tests/      pytest unit tests
docs/       feature documentation and the syllabus command reference
.githooks/  pre-commit quality and secret gate
.github/    CI workflow and pull request template
```

## Setup

Requires Python 3.10 or newer and Git.

```bash
git clone https://github.com/projectsbytejas/FinPulse-Expense-Tracker.git
cd FinPulse-Expense-Tracker

python -m venv .venv
source .venv/bin/activate        # Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements-dev.txt

git config core.hooksPath .githooks   # activates the pre-commit hook
```

## Run

```bash
python -m src.cli     # prints a demo report with a chart and budget status
pytest -v             # runs the unit tests
```

## Quality gates

- **Pre-commit hook** (`.githooks/pre-commit`) blocks a commit if staged changes contain trailing whitespace or something that looks like an API key or secret.
- **GitHub Actions** (`.github/workflows/ci.yml`) runs `pytest -v` on every push and on pull requests to `main`.

## Team workflow

1. Each member works on their own feature branch.
2. Changes are pushed and a Pull Request is opened against `main`.
3. Another team member reviews and comments; feedback is addressed.
4. Approved pull requests are merged into `main` once CI is green.

## Releases

Release tags: `v1.0`, `v1.1`, `v1.2`. See [CHANGELOG.md](CHANGELOG.md) and the repository's Releases page.

## Documentation

- [Expense entry](docs/expense-entry.md)
- [Monthly summary](docs/monthly-summary.md)
- [Charts and CLI](docs/charts-and-cli.md)
- [Syllabus command reference](docs/syllabus-commands.md)


:wq

