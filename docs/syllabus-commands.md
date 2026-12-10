# 25BCSL307A Syllabus Command Reference — FinPulse

1. **Setup & Commits (Exp 1):** `git init -b main`, `git add .`, `git commit -m "..."`
2. **Branching & Custom Merge (Exp 2):** `git switch -c feature-login`, `git merge --no-ff feature-login -m "..."`
3. **Conflict & Stash (Exp 3):** Manual conflict resolution in `src/categories.py`, `git stash push` / `git stash pop`
4. **Recovery & Selective Integration (Exp 4):** `git revert HEAD`, `git cherry-pick <sha>`, `git reflog`
5. **Remote Sync & Rebase (Exp 5):** `git fetch origin`, `git pull --rebase origin main`, `git push origin main`
6. **Pull Requests (Exp 6):** Feature branch push, PR review comments, updates, approval & merge
7. **History Audit (Exp 7):** `git log --oneline --graph`, `git show`, `git blame src/app.py`
8. **Release Tags (Exp 8):** `git tag v1.0`, `git tag -a v1.1 -m "..."`, `git push origin --tags`
9. **Pre-Commit Quality & Secret Gate (Exp 9):** `.githooks/pre-commit` blocking trailing spaces & API keys
10. **CI Automation (Exp 10 & Part B):** `.github/workflows/ci.yml` running `pytest -v` on every push
