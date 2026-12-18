# FinPulse – Expense Tracker
## Mini Project Report | Project Management with Git (25BCSL307A)

**Submitted by**
- Aarush C U – 1KS25CM002
- M Tejas Navada – 1KS25CM010
- Rohan M – 1KS25CM019
- Veeresh Yaligar – 1KS25CM031

**Department of Computer and Communication Engineering**  
**K. S. Institute of Technology, Bengaluru**

## Abstract
FinPulse is a lightweight personal expense-tracking application developed to demonstrate practical software development and collaborative version control using Git and GitHub. The application allows a user to record expenses with an amount, category, date and description. It provides transaction filtering, summary metrics, category-wise and monthly visualizations, deletion of incorrect entries and CSV export. Expense records are stored locally in an SQLite database.

The project is also used as a practical Git laboratory exercise. Its repository demonstrates initialization, staging, commits, branching, merging, conflict resolution, stashing, revert, cherry-pick, reflog, remote synchronization, rebase, Pull Requests, history inspection, tags, pre-commit checks and GitHub Actions. The objective is to show how version control supports traceability, teamwork, controlled integration and automated testing in a small application.

## 1. Introduction
Managing everyday spending can be difficult when expenses are recorded in scattered notes or not recorded consistently. FinPulse provides a single interface to enter and review expense records. The project is intentionally kept small enough to understand during a classroom demonstration while including practical application features and a structured Git workflow.

## 2. Problem Statement
To design and implement a simple expense tracker that records personal expenses, organizes them by category and date, summarizes spending, and demonstrates collaborative software development using the Git operations prescribed in the Project Management with Git laboratory manual.

## 3. Objectives
- Develop a simple and understandable expense-tracking interface.
- Store expense records persistently using SQLite.
- Display total spending, transaction count and average expense.
- Filter transactions and visualize spending patterns.
- Export expense records in CSV format.
- Demonstrate Git branching, merging, recovery, remote collaboration and release management.
- Apply automated tests and a GitHub Actions workflow.

## 4. Existing and Proposed System
**Existing approach:** Expenses may be noted manually in notebooks or separate spreadsheets. This can make categorization, summary calculation and review time-consuming.

**Proposed system:** FinPulse offers a single Streamlit interface for entering, viewing, filtering and summarizing expenses. SQLite provides local persistence, while charts and CSV export help users review their records.

## 5. System Requirements
**Hardware:** Laptop/desktop computer, 4 GB RAM or above recommended, internet connection for GitHub operations.

**Software:** Windows/macOS/Linux, Python 3.10 or later, Git, Git Bash or terminal, web browser, Streamlit, Pandas, Plotly and SQLite (included with Python).

## 6. System Design and Modules
1. **Expense Entry Module:** Accepts amount, category, date and description.
2. **Database Module:** Creates the SQLite table and performs insert, read and delete operations.
3. **Dashboard Module:** Calculates total expense, number of transactions and average amount.
4. **Visualization Module:** Displays category-wise and month-wise spending charts.
5. **Export Module:** Downloads the displayed expense records as CSV.
6. **Testing and Version Control Module:** Uses unit tests, Git hooks and GitHub Actions to support quality and collaboration.

**Data flow:** User enters an expense → Streamlit validates input → database module stores it in SQLite → dashboard reads records → metrics and charts are displayed → user may filter, delete or export records.

## 7. Implementation
The front end is implemented using Streamlit. The `database.py` module contains database initialization and CRUD functions. `app.py` builds the user interface and charts. `tests/test_database.py` verifies insertion, summary calculation, validation and deletion. Dependencies are listed in `requirements.txt`.

## 8. Git and GitHub Operations
The repository is structured to demonstrate the ten experiments in the supplied lab manual:
1. Repository setup, Git basics and documentation.
2. Branch creation, parallel development and basic merge.
3. Merge conflict resolution and work interruption using stash.
4. Safe recovery and selective integration using revert, cherry-pick and reflog.
5. Remote repository setup, synchronization and rebase.
6. Pull Requests and collaborative review.
7. Repository history audit using log, show and blame.
8. Release management using lightweight and annotated tags.
9. Pre-commit quality gates and security checks.
10. CI automation using GitHub Actions.

The local project includes the application, tests, hook and workflow. Online actions such as pushing to GitHub, opening a Pull Request, obtaining peer approval and viewing hosted Actions runs must be performed with the team's actual GitHub accounts.

## 9. Testing
The included unit tests cover:
- Adding and retrieving an expense.
- Calculating total, count and average.
- Rejecting a non-positive amount.
- Deleting an expense.

Run with `python -m unittest discover -s tests -v`. The GitHub Actions workflow runs the same test suite on pushes and Pull Requests.

## 10. Results and Discussion
The application provides an interactive interface for recording and reviewing expenses. Summary cards, category charts, monthly charts, filters and CSV export support the basic use cases. The test suite provides repeatable checks for the database functions. Git history and collaboration activities provide evidence of the software engineering workflow.

**Evidence to add after your live demonstration:** screenshots of the running app, sample expense table, charts, `git log --oneline --graph --all`, branch list, Pull Request, Actions run and tag list. Do not present unperformed GitHub operations as completed.

## 11. Advantages
- Simple interface and minimal setup.
- Local persistent storage.
- Quick summaries and visual representation.
- CSV export for further analysis.
- Clear Git history and reproducible tests.
- Supports team collaboration and review workflow.

## 12. Limitations and Future Enhancements
The current version stores data locally and is intended for a classroom demonstration. It does not include user authentication, cloud synchronization, bank integration, recurring transactions, budgets or multi-user access. Future versions may add monthly budgets, recurring expense reminders, authentication, cloud database support and richer reports.

## 13. Conclusion
FinPulse demonstrates a practical expense-tracking application alongside the core concepts of Git-based project management. The project connects application development with repository documentation, commits, branching, integration, recovery, collaboration, release tagging and automated testing. It provides a suitable foundation for a mini-project demonstration and can be extended with additional financial-planning features.

## References
1. Project Management with Git Laboratory Manual, K. S. Institute of Technology, course 25BCSL307A.
2. Git documentation: https://git-scm.com/docs
3. Streamlit documentation: https://docs.streamlit.io/
4. Python SQLite documentation: https://docs.python.org/3/library/sqlite3.html
