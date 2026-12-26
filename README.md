# SAST and Secure Coding

A 120-minute workshop for FPT University. Review a change to **My Grades** and decide whether the evidence is enough to approve it. All names and records are fictional.

[Feature PR](https://github.com/hoaxduong/fptu-sast-workshop/pull/1) · [Review PR](https://github.com/hoaxduong/fptu-sast-workshop/pull/2) · [Workshop runs](https://github.com/hoaxduong/fptu-sast-workshop/actions/workflows/workshop.yml)

### Run the workshop

Print **worksheet.html** double-sided or let pairs fill it in locally and print to PDF. Answers only stay in the current tab.

1. Start with the [feature PR](https://github.com/hoaxduong/fptu-sast-workshop/pull/1). Read the diff and vote before opening the job summaries.
2. Open **Checks**. Compare the Semgrep notice with the behavior that the test actually asserts.
3. Open [the review PR](https://github.com/hoaxduong/fptu-sast-workshop/pull/2) after the class has proposed its own tests. This PR builds on the first one. Leave both open so the exercise can be repeated.
4. Open **demo.html** locally. The two alerts in tab 2 are fictional. Tab 3 compares fixed results. Tab 4 simulates the server contract in the browser.

### Run locally

Use Python 3.11 or newer. The demo, SQLite database and unit tests need no external services. Use the branch selector or the commands below in a clone.

```sh
git switch demo/grades
python3 -m unittest -v
python3 compare.py
git switch demo/review
python3 -m unittest -v
```

On the review branch, run `python3 walkthrough.py` to see the actual in-memory SQLite results. The main branch contains the materials and fixtures. The implementation lives in the PRs.

### Optional local tooling

On macOS or Linux with Python 3.12, from either PR branch:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/ruff check .
.venv/bin/python tools/evidence.py
```

VS Code offers the workshop tasks under **Terminal → Run Task**. The extension recommendations include SonarQube for IDE for discussing rule descriptions. No cloud account is required for the exercises.

### What a green check means

The local Semgrep rule recognizes one approved call form in grades.py. A matching line earns an informational annotation. A renamed variable can change this result. The rule does not evaluate the source of the identity or establish authorization. Ruff checks code quality and formatting. Unit tests check only the cases they state.

GitHub Actions runs on PR changes. For a manual rerun, select demo/grades or demo/review in the workflow branch menu. Read the two job summaries after voting. The workflow needs no secrets or external grade database.

[Instructor runbook](INSTRUCTOR.md) · [Semgrep results](https://docs.semgrep.dev/semgrep-appsec-platform/json-and-sarif) · [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [SQLite placeholders](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
