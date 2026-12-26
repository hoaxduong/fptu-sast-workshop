# Reading the results

## How the three tools work

| | Semgrep | CodeQL | SonarQube Cloud |
| --- | --- | --- | --- |
| Main idea | Matches code patterns, with some data flow inside one function | Builds a database of the program and queries it, following data across files | Runs quality and security rules, following data across files |
| Runs from | The `Semgrep` job in [ci.yml](../.github/workflows/ci.yml) | GitHub code scanning, default setup | SonarQube Cloud, automatic analysis |
| Strength here | Fast, runs locally, easy to add your own rules | Shows the full path from input to dangerous call | Combines security, code quality and one pass/fail gate |
| Weakness here | Loses the trail between functions | Harder to extend | Rules are fixed by the service |

This describes the free setup used in this repo. Semgrep also sells an engine that follows data across files.

## Three words you need

- **Source**: where untrusted data enters, such as `request.args.get("name")`.
- **Sink**: a call that is dangerous with untrusted data, such as `db.execute(sql)`.
- **Sanitizer**: a step that makes the data safe on the way, such as a lookup in a fixed dictionary.

Data flow (or taint) analysis reports a problem when data can travel from a source to a sink without a sanitizer.

## The checks on a pull request

| Check | What it tells you |
| --- | --- |
| `Unit tests` | The feature works in the cases that the tests cover |
| `Semgrep` | The CI job. Fails on **any** finding. The log lists each one |
| `Semgrep OSS` | The same findings in GitHub code scanning. Fails only on error-level findings |
| `CodeQL` | New CodeQL alerts in this PR |
| `Analyze (python)`, `Analyze (actions)` | The CodeQL scan itself ran. Green here does **not** mean no alerts |
| `SonarCloud Code Analysis` | The SonarQube quality gate for the new code |

PR [#12](https://github.com/hoaxduong/fptu-sast-workshop/pull/12) shows why this matters: `Semgrep` is red while `Semgrep OSS` is green, because all its findings there are warnings.

## Reading one alert

Take the CodeQL alert on PR [#8](https://github.com/hoaxduong/fptu-sast-workshop/pull/8).

1. **Rule**: `py/sql-injection`. Which kind of flaw is claimed?
2. **Location**: `portal/reports.py:19`. This is the sink, often not the line to fix.
3. **Path**: click **Show paths**. The data starts at `request.args`, goes through `scores_by_term` in `report_queries.py` and returns to `db.execute`.
4. **Severity**: a default for the rule. The tool does not know who can reach this route or what the data is worth.
5. **Decision**: can you write an input that proves it? Then fix it. If not, explain which step makes it safe.

In SonarQube, open the issue from the PR comment. The numbered steps in the code show the same path. For Semgrep, open the job log or the annotation in **Files changed**, then read the rule message.

## Choosing an outcome

| Outcome | When | What to record |
| --- | --- | --- |
| Fix | The input can reach the sink | A test that fails before the fix |
| Dismiss as false positive | A specific step makes it safe | The line that does so |
| Accept the risk | Real, but tolerable for now | Who accepted it and until when |

## Findings are not proof

- An alert is a claim to verify. See PR [#9](https://github.com/hoaxduong/fptu-sast-workshop/pull/9).
- No alert means that no rule matched. See PR [#14](https://github.com/hoaxduong/fptu-sast-workshop/pull/14).
- Several alerts can describe one flaw. See PR [#11](https://github.com/hoaxduong/fptu-sast-workshop/pull/11).
