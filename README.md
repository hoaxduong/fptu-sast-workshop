# SAST and Secure Coding Demo

A small Flask student portal and ten pull requests. Each PR adds a believable feature, and Semgrep, CodeQL and SonarQube Cloud scan it for real. Each PR description shows how to trigger the flaw, what the tools report and what that means. All people and grades are fictional.

> [!WARNING]
> The demo PRs contain working vulnerabilities. Keep them open and unmerged, and never deploy them.

## The demos

| PR | Topic | Semgrep | CodeQL | SonarQube |
| --- | --- | --- | --- | --- |
| [#7](https://github.com/hoaxduong/fptu-sast-workshop/pull/7) | SQL injection in one function | Found | Found | Found |
| [#8](https://github.com/hoaxduong/fptu-sast-workshop/pull/8) | SQL injection across two files | **Missed** | Found | Found |
| [#9](https://github.com/hoaxduong/fptu-sast-workshop/pull/9) | Safe dynamic SQL | **False alarm** | Quiet | Quiet |
| [#10](https://github.com/hoaxduong/fptu-sast-workshop/pull/10) | Path traversal, missing sign-in | Found both | Path only | Path only |
| [#11](https://github.com/hoaxduong/fptu-sast-workshop/pull/11) | Command injection | Found | Found | Found |
| [#12](https://github.com/hoaxduong/fptu-sast-workshop/pull/12) | Template injection and XSS | Found both | Template only | Template only |
| [#13](https://github.com/hoaxduong/fptu-sast-workshop/pull/13) | Weak hash, password in code, debug mode, weak random | Partial | Partial | Partial |
| [#14](https://github.com/hoaxduong/fptu-sast-workshop/pull/14) | Reading another student's grades | **Missed** | **Missed** | **Missed** |
| [#15](https://github.com/hoaxduong/fptu-sast-workshop/pull/15) | Script injection in GitHub Actions | Found | Found | Found |
| [#16](https://github.com/hoaxduong/fptu-sast-workshop/pull/16) | Unsafe deserialization, then the fix | **Missed** | Found, then fixed | Found, then fixed |

The unit tests pass on every PR. Results were recorded on 26 December 2026 and can change when the tools update their rules.

New to these tools? Start with [Reading the results](docs/reading-results.md): how each one works and how to read its report.

## Run it locally

Use Python 3.12 on macOS or Linux.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest
flask --app portal run
```

Open http://127.0.0.1:5000/login and sign in as `SV01` or `SV02` (students) or `GV01` (lecturer). The password is the same as the ID.

Scan the code with the same rules as CI:

```sh
semgrep scan --metrics=off --config p/python --config p/flask --config p/github-actions --config .semgrep/
```

To try a demo, switch to its branch, for example `git switch lesson/01-student-search`.

## Presenting

- Run `python3 scripts/findings.py` beforehand to see the current results of every PR. It needs the GitHub CLI, signed in with write access.
- Show the full code scanning alerts, including **Show paths**, from an account with write access. Other visitors see only the checks, the annotations and the SonarQube project.
- For a short demo, use #7 (all tools agree), #8 (one misses), #9 (false alarm), #14 (all miss) and #16 (before and after the fix).
