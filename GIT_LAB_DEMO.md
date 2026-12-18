# FinPulse – Git Lab Demonstration Guide

This guide maps the FinPulse project to the ten experiments in the supplied Project Management with Git lab manual. Use Git Bash from this folder. Replace placeholders such as `YOUR_USERNAME` and commit IDs with real values shown on your computer.

## Experiment 1 – Repository setup, Git basics and documentation
```bash
git status
git add .
git status
git commit -m "Initial FinPulse expense tracker setup"
git log --oneline
```
Make a small README edit, then:
```bash
git add README.md
git commit -m "Update FinPulse project documentation"
git log --oneline
```

## Experiment 2 – Branch creation and merge
```bash
git switch -c feature/csv-export
```
Make a small improvement in the app or README, then:
```bash
git add .
git commit -m "Improve expense export feature"
git switch main
git merge --no-ff feature/csv-export -m "Merge CSV export feature"
git branch
git log --oneline --graph --all
```
To show a second independent branch:
```bash
git switch -c bugfix/validation
# make and commit a small validation/documentation change
git add .
git commit -m "Improve amount validation"
git switch main
```

## Experiment 3 – Merge conflict and stash
Create two branches from `main`, edit the same line in `conflict-demo.txt` differently, commit each branch, merge the first, then merge the second to observe the conflict. Resolve the markers manually and finish:
```bash
git add conflict-demo.txt
git commit -m "Resolve demonstration merge conflict"
```
For stash:
```bash
echo "unfinished note" >> README.md
git stash
git stash list
git switch feature/csv-export
git switch main
git stash pop
```
Commit the restored change if appropriate. Do this in a demonstration branch or disposable clone so you do not disturb the working application.

## Experiment 4 – Revert, cherry-pick and reflog
```bash
git log --oneline
git switch -c demo-recovery
# make a harmless change and commit it
git add .
git commit -m "Add temporary demonstration note"
git revert HEAD
git log --oneline
git reflog
```
For cherry-pick, create a commit on a feature branch, copy its hash, switch to another branch and run `git cherry-pick COMMIT_HASH`.

## Experiment 5 – Remote repository, synchronization and rebase
After creating an empty GitHub repository:
```bash
git remote add origin https://github.com/YOUR_USERNAME/FinPulse-Expense-Tracker.git
git push -u origin main
git remote -v
git fetch origin
git pull origin main
```
To demonstrate a second clone, clone the same GitHub URL into another folder, make and push a small README change there, then return to the first clone:
```bash
git fetch origin
git diff main origin/main
git log main..origin/main --oneline
git pull origin main
```
For divergence, create one local commit and one remote commit from the second clone, then:
```bash
git fetch origin
git rebase origin/main
git push origin main
```
If a conflict occurs, resolve it, `git add <file>`, then `git rebase --continue`.

## Experiment 6 – Pull Requests and collaborative review
1. Push a feature branch: `git push -u origin feature/your-feature`.
2. On GitHub, open **Pull requests → New pull request**.
3. Select `main` as base and your feature branch as compare.
4. Add a meaningful title and description; create the Pull Request.
5. Ask a teammate to review, comment and approve using their own GitHub account.
6. Apply feedback, push updates, then merge the Pull Request.

Suggested split: Aarush – expense form; Tejas – dashboard/charts; Rohan – database/tests; Veeresh – documentation and integration. All members should contribute commits using their own GitHub accounts.

## Experiment 7 – Repository history audit
```bash
git log --oneline
git log
git show HEAD
git blame README.md
git log --author="Author Name" --oneline
git log -5 --oneline
```
Export audit records:
```bash
git log --oneline > commit_history.txt
git log > detailed_commit_history.txt
git blame README.md > file_accountability.txt
```

## Experiment 8 – Release management with tags
```bash
git tag v1.0
git tag -a v1.1 -m "FinPulse version 1.1 release"
git tag -n
git show v1.1
git cat-file -t v1.0
git cat-file -t v1.1
git push origin --tags
git switch --detach v1.0
git switch main
```

## Experiment 9 – Pre-commit quality gates and security
The repository includes `.githooks/pre-commit`. Enable it:
```bash
git config core.hooksPath .githooks
git config core.hooksPath
```
The hook checks Python files for trailing whitespace and obvious hard-coded API key assignments. Test only with dummy text; never add a real password, token or API key to Git. To disable the local hook after the demonstration:
```bash
git config --unset core.hooksPath
```

## Experiment 10 – CI automation with GitHub Actions
The workflow `.github/workflows/tests.yml` runs the unit tests on pushes and Pull Requests.
1. Push the repository to GitHub.
2. Open the **Actions** tab.
3. Select the **FinPulse Tests** workflow.
4. Open the run for the latest commit and verify the test step.
5. If a test fails, inspect the log, fix the issue, commit and push again.

## Suggested live demo sequence (5–7 minutes)
1. Start the app and add one sample expense.
2. Show total, category chart and CSV download.
3. Show `git status`, `git log --oneline` and branch list.
4. Switch to a feature branch and show its commit.
5. Show the merge graph and tags.
6. Open GitHub Pull Request and Actions pages (after you complete those online steps).

## Team presentation tip
Each member should explain at least one Git operation and one application module.
