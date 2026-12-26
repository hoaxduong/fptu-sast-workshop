# Instructor runbook

Open the two PRs, the slides and demo.html in separate tabs. Keep the second PR hidden until peer review. Use the private repository on the projector. Students can work in pairs without GitHub access.

| Minutes | Slides | Teaching cue |
|---|---|---|
| 00–08 | 1–2 | Open PR 1, then Files changed. Vote. Ask what the one test proves. |
| 08–20 | 3–4 | Ask which questions concern source code, runtime behavior or dependencies. |
| 20–35 | 5–7 | Show the SonarQube screenshot, then the real Semgrep job summary. Compare with the GitHub CodeQL screenshot. Only Semgrep and Ruff run in this repo. |
| 35–50 | 8–9 | Use tab 2 in demo.html. Ask for evidence before revealing each explanation. |
| 50–60 | 10 | Explain the two bound values in grades.py. Which one comes from the verified session? |
| 60–65 | 11 | Break. Keep tab 3 hidden. |
| 65–90 | 12–14 | Pairs write pseudocode and three expected responses. |
| 90–105 | 15 | Swap work and request a specific change or justify approval. |
| 105–115 | 16–19 | Open tab 3. Run both examples. Show PR 2, run the tests, then compare tab 4 with walkthrough.py. Vote again. |
| 115–120 | 20 | Ask each student to name a regression test worth keeping and explain why. |

## Rehearsal

Use the first PR to distinguish a passing test from a complete specification. It already uses the approved query. The missing evidence is in the test, not a deliberately broken implementation. The second PR changes the tests, not the grade query.

For a five-minute rehearsal, run the commands on the review branch. An sees NWC204 with 8.5 in FA26, Binh sees 6.0, and Binh has an empty list in SU26. No session means access is denied. If Wi-Fi fails, use the local HTML, Python tests and offline slides. Click **Reset** to restart.

## Assessment

Award 2 points for the alert decisions, 2 for parameter binding, 2 for ownership and term scope, 3 for the three tests and 1 for an evidence-based review comment. The two simulated warnings are distinct from the positive Semgrep annotation in CI.
