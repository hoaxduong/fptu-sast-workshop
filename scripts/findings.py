"""Print what Semgrep, CodeQL and SonarQube Cloud report on each lesson PR.

Needs the GitHub CLI, signed in to an account with write access to the repo.
Usage: python3 scripts/findings.py [PR number ...]
"""

import json
import subprocess
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

REPO = "hoaxduong/fptu-sast-workshop"
SONAR_PROJECT = "hoaxduong_fptu-sast-workshop"


def github(path: str):
    done = subprocess.run(
        ["gh", "api", f"repos/{REPO}/{path}"],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(done.stdout)


def sonar(path: str, **params):
    query = urllib.parse.urlencode(params)
    url = f"https://sonarcloud.io/api/{path}?{query}"
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def report(number: int) -> str:
    pull = github(f"pulls/{number}")
    lines = [f"\n## #{number} {pull['title']}"]
    runs = github(f"commits/{pull['head']['sha']}/check-runs?per_page=100")
    for run in sorted(runs["check_runs"], key=lambda item: item["name"]):
        lines.append(f"check   {run['name']}: {run['conclusion'] or run['status']}")
    for alert in github(f"code-scanning/alerts?pr={number}&per_page=100"):
        rule, where = alert["rule"], alert["most_recent_instance"]["location"]
        severity = rule.get("security_severity_level") or rule["severity"]
        lines.append(
            f"{alert['tool']['name']:<11} {alert['state']:<6} {severity:<8} "
            f"{where['path']}:{where['start_line']} {rule['id']}"
        )
    issues = sonar(
        "issues/search", componentKeys=SONAR_PROJECT, pullRequest=number, ps=100
    )
    for issue in issues["issues"]:
        path = issue["component"].split(":", 1)[1]
        lines.append(
            f"Sonar       {issue['status']:<6} {issue['type']} {issue['severity']} "
            f"{path}:{issue.get('line', '-')} {issue['rule']} {issue['message']}"
        )
    spots = sonar(
        "hotspots/search", projectKey=SONAR_PROJECT, pullRequest=number, ps=100
    )
    for spot in spots["hotspots"]:
        path = spot["component"].split(":", 1)[1]
        lines.append(
            f"Sonar       HOTSPOT {spot['vulnerabilityProbability']} "
            f"{path}:{spot.get('line', '-')} {spot['ruleKey']} {spot['message']}"
        )
    return "\n".join(lines)


def main() -> None:
    numbers = [int(value) for value in sys.argv[1:]]
    if not numbers:
        pulls = github("pulls?state=open&per_page=100")
        numbers = sorted(
            pull["number"]
            for pull in pulls
            if pull["head"]["ref"].startswith("lesson/")
        )
    with ThreadPoolExecutor(max_workers=5) as pool:
        for text in pool.map(report, numbers):
            print(text)


if __name__ == "__main__":
    main()
