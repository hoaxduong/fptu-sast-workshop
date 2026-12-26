# Lesson answers

Spoilers: decide on each PR before reading its section. Results were recorded on 26 December 2026. Refresh them with `python3 scripts/findings.py`.

The exploits work only on your own local copy. Switch to the lesson branch, start the portal and sign in as the user named in the lesson.

Lessons 06 and 10 need a POST request, which the portal rejects without a CSRF token. For these two, start a local copy with that protection off and use `curl`:

```sh
flask --app "portal:create_app({'WTF_CSRF_ENABLED': False})" run
curl -c cookies.txt -d 'user_id=GV01&password=GV01' http://127.0.0.1:5000/login
curl -b cookies.txt --data-urlencode 'title={{ config.SECRET_KEY }}' http://127.0.0.1:5000/announcements/preview
```

## Lesson 01

**SQL injection in one function** · [PR #7](https://github.com/hoaxduong/fptu-sast-workshop/pull/7) · `GV01`

- **Exploit:** search for `' UNION SELECT id, password_hash FROM users --`. The response lists every password hash.
- **Results:** all three tools report it. Semgrep has two alerts for one flaw: line 16, where the input enters, and line 19, where the SQL text is built. SonarQube marks line 18 (`S3649`) and CodeQL line 19 (`py/sql-injection`).
- **Why tests pass:** they only send an ordinary name.
- **Fix:** keep the SQL constant and bind the value.

```python
db.execute(
    "SELECT id, full_name FROM users WHERE role = 'student' AND full_name LIKE ?",
    (f"%{name}%",),
)
```

## Lesson 02

**SQL injection across two files** · [PR #8](https://github.com/hoaxduong/fptu-sast-workshop/pull/8) · `GV01`

- **Exploit:** `term=' UNION SELECT id, password_hash, 1 FROM users --`
- **Results:** CodeQL and SonarQube follow the value from `reports.py` into `report_queries.py` and back. Semgrep is green: in `reports.py` it sees a call that returns something, and in `report_queries.py` it sees text being joined with no sign that the text is untrusted.
- **Takeaway:** the flaw is the same as in lesson 01. Only the code layout changed.
- **Fix:** return a constant statement with `?` and pass `term` as a parameter to `db.execute`.

## Lesson 03

**A false alarm** · [PR #9](https://github.com/hoaxduong/fptu-sast-workshop/pull/9) · `GV01`

- **Exploit:** none. Any `sort` value other than `id` or `name` gets a 400.
- **Results:** Semgrep reports SQL injection on line 24 because request data influences a formatted SQL string. CodeQL and SonarQube are quiet: the value in the string comes from the fixed `SORT_COLUMNS` dictionary, not from the request.
- **Triage:** dismiss as a false positive and point to `SORT_COLUMNS`. A `# nosemgrep: <rule-id>` comment also works, but always name the rule and give the reason.
- **Takeaway:** a column name cannot be a bound parameter, so an allowlist is the correct solution.

## Lesson 04

**Path traversal and a missing sign-in** · [PR #10](https://github.com/hoaxduong/fptu-sast-workshop/pull/10) · no sign-in needed

- **Exploit:** `file=../auth.py` returns the source code of the portal.
- **Results:** all three report the path traversal. Only Semgrep reports the missing `@login_required`, through the project rule in [.semgrep/portal.yml](../.semgrep/portal.yml). A general tool cannot know that this project requires a sign-in on every route.
- **Fix:** build the file name from the session instead of the request. Checking the path alone would still let anyone download `SV01.txt`.

```python
@login_required
def download():
    return send_from_directory(FILES, f"{session['user_id']}.txt")
```

## Lesson 05

**Command injection** · [PR #11](https://github.com/hoaxduong/fptu-sast-workshop/pull/11) · `GV01`

- **Exploit:** `course=x' /dev/null; id; echo '` runs `id` on the server.
- **Results:** three Semgrep alerts, one CodeQL alert and one SonarQube alert, all for one flaw. Count root causes, not alerts.
- **Fix:** no shell is needed. Read the file in Python and keep the lines that contain the course. Removing `shell=True` and passing a list also stops the injection, but use `["grep", "-F", "-e", course, str(LOG)]` so that the value cannot become a `grep` option.

## Lesson 06

**Template injection and XSS** · [PR #12](https://github.com/hoaxduong/fptu-sast-workshop/pull/12) · `GV01`

- **Exploits:**
  - Preview: `title={{ config.SECRET_KEY }}` prints the key that signs sessions. This is server-side template injection.
  - Search: `q=<script>alert(1)</script>` comes back unescaped. This is reflected XSS.
- **Results:** CodeQL and SonarQube report the template injection as critical and blocker, but neither reports the XSS on line 17. Semgrep reports both lines, only as warnings and with messages about raw HTML.
- **Takeaway:** the better data flow engines missed a real flaw that a simple pattern caught. Semgrep's severity also undersells the template injection, which can lead to code execution.
- **Fix:** put the HTML in a template file and pass the values to `render_template`. Jinja escapes them.

## Lesson 07

**Secrets and weak cryptography** · [PR #13](https://github.com/hoaxduong/fptu-sast-workshop/pull/13)

| Problem | Semgrep | CodeQL | SonarQube |
| --- | --- | --- | --- |
| MD5 for a password | Yes | Yes | Yes |
| Password written in the code | – | – | Yes |
| `debug=True` | – | Yes | Yes |
| Listening on `0.0.0.0` | Yes | – | Yes |
| `random` used for a reset code | – | – | – |
| Reset code stored in a readable cookie | – | – | – |

- **The last two:** `random` is predictable, so use `secrets`. Flask signs its session cookie but does not encrypt it, so the user can read the code. Store a hash of it on the server.
- **The password:** deleting the line leaves it in the git history. Change the password first, then load the new one from the environment.

## Lesson 08

**Reading another student's grades** · [PR #14](https://github.com/hoaxduong/fptu-sast-workshop/pull/14) · `SV02`

- **Exploit:** open `/api/students/SV01/grades`. Student SV02 reads the grades of SV01. This is broken access control, also called IDOR.
- **Results:** every check is green. The SQL is bound correctly and the route requires a sign-in. No tool knows the rule "students may only read their own grades".
- **Prove it with a test:**

```python
def test_student_cannot_read_another_student(sign_in):
    assert sign_in("SV02").get("/api/students/SV01/grades").status_code == 403
```

- **Fix:** compare `student_id` with `session["user_id"]`, and decide what lecturers may see.

## Lesson 09

**Script injection in a workflow** · [PR #15](https://github.com/hoaxduong/fptu-sast-workshop/pull/15)

- **Exploit:** GitHub pastes the issue title into the script before the shell starts. A title such as `"; env; echo "` runs `env`. On a public repo, anyone who can open an issue can do this. The workflow is not on `main`, so it never runs here.
- **Results:** all three tools report line 14. SAST also covers CI files, not only application code.
- **Fix:** pass the title through `env:` as the **Reply** step does, then use `"$TITLE"` in the script.

## Lesson 10

**Unsafe deserialization, before and after** · [PR #16](https://github.com/hoaxduong/fptu-sast-workshop/pull/16) · `GV01`

- **Problem:** `pickle.loads` can run code chosen by whoever made the file. A signed-in lecturer may be passing on a file from someone else.
- **Results on the [first commit](https://github.com/hoaxduong/fptu-sast-workshop/commit/580412e9b016d1cbeeb49abbe4554154ae67f358):** CodeQL and SonarQube are red. Semgrep is green, because the rule packs in CI have no matching rule. Adding `--config p/security-audit` finds it.
- **Results on the [second commit](https://github.com/hoaxduong/fptu-sast-workshop/commit/4c5ca0a0962680fba354261c064dbb39d5064ed5):** everything is green. The CodeQL alert is now **Fixed**. Nobody dismissed it, the scan stopped finding it.
- **Takeaway:** a tool only finds what its enabled rules describe.
