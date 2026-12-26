"""Show one positive example of the classroom convention in the fixed demo file."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
if not (root / "grades.py").exists():
    sys.exit("Open the demo/grades or demo/review branch first.")
binary = Path(sys.executable).with_name("semgrep")
tool = str(binary) if binary.is_file() else shutil.which("semgrep")
if not tool:
    sys.exit("Install requirements-dev.txt in the workshop virtual environment.")
command = [
    tool,
    "scan",
    "--config=.semgrep/workshop.yml",
    "--metrics=off",
    "--disable-version-check",
    "--json",
    "grades.py",
]
report = subprocess.run(command, cwd=root, capture_output=True, text=True)
if report.returncode:
    sys.exit(report.stderr or report.stdout or "Semgrep did not complete.")
data = json.loads(report.stdout)
if data.get("errors"):
    sys.exit("Semgrep reported an incomplete analysis. Check the local rule.")
matches = data["results"]
summary = "## Semgrep classroom evidence\n\n"
if len(matches) != 1:
    sys.exit("Expected exactly one example of the workshop query pattern.")
item = matches[0]
line = item["start"]["line"]
message = item["extra"]["message"]
summary += f"**{item['check_id']}** in `grades.py` at line {line}.\n\n{message}\n"
summary += "\nThis match does not establish who may see each row.\n"
print(summary)
if os.getenv("GITHUB_ACTIONS") == "true":
    print(f"::notice file=grades.py,line={line},title=Bound parameters::{message}")
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as output:
        output.write(summary)
