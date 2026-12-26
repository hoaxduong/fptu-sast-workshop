# Instructor guide

The plan takes 120 minutes. Students need a browser. A local setup is useful for the exploits but optional.

## Before the class

1. Run `python3 scripts/findings.py` and compare the output with [lessons.md](lessons.md). It needs the GitHub CLI signed in with write access to this repo.
2. Check that PRs #7 to #16 are still open.
3. Set up the portal locally on `lesson/01-student-search` and try the exploit once.
4. Be signed in to GitHub. The full code scanning alerts need repo access, so show them on the projector. Students can see the checks, the annotations and the SonarQube project.

## Session plan

| Minutes | PR | Activity |
| --- | --- | --- |
| 0–15 | none | Source, sink and sanitizer from [reading-results.md](reading-results.md). Show `main`, where the tools report no open findings |
| 15–35 | [#7](https://github.com/hoaxduong/fptu-sast-workshop/pull/7) | Vote on the diff. Run the exploit. Open the same flaw in all three tools |
| 35–50 | [#8](https://github.com/hoaxduong/fptu-sast-workshop/pull/8) | Ask why Semgrep is green. Walk through **Show paths** |
| 50–65 | [#9](https://github.com/hoaxduong/fptu-sast-workshop/pull/9) | Pairs try to exploit it, then write a reason for dismissing the alert |
| 65–75 | | Break |
| 75–90 | [#14](https://github.com/hoaxduong/fptu-sast-workshop/pull/14) | Vote again with every check green. Then show the exploit |
| 90–105 | [#16](https://github.com/hoaxduong/fptu-sast-workshop/pull/16) | Compare the two commits. Watch the alert become fixed |
| 105–120 | [#13](https://github.com/hoaxduong/fptu-sast-workshop/pull/13) | Each pair lists the problems, then compares with the table in the answers |

Use #10, #11, #12 and #15 as homework or for a longer session.

## Questions that work well

- What input would prove this alert?
- What does this green check actually cover?
- If the alert disappeared, what would still be unproven?

## Homework

Pick one open lesson PR. Submit the input that proves the flaw, a test that fails because of it, and the fix. Work in a fork.

## Maintenance

- Never merge a lesson PR. Its flaw would then count as existing code and new PRs would stop reporting it.
- After a change to `main`, rebase the lesson branches only if they conflict.
- The `ci/*.txt` files are locked with hashes. To update one, edit its `.in` file and run `uv pip compile --universal --python-version 3.12 --generate-hashes ci/tests.in -o ci/tests.txt`.
- If the SonarQube check is missing from a PR, check that every folder in `.sonarcloud.properties` exists.
