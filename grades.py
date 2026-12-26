"""Read grades for the authenticated student in a selected teaching term."""

from decimal import Decimal
from sqlite3 import Connection

from fixtures import Session

GRADES_SQL = """
    SELECT course, score FROM grades
    WHERE student_id = ? AND term = ?
    ORDER BY course
"""


def my_grades(
    db: Connection, session: Session | None, term: str
) -> list[tuple[str, float]]:
    if session is None or session.role != "student" or not session.student_id:
        raise PermissionError("A verified student session is required.")
    if term not in ("FA26", "SU26"):
        raise ValueError("Unknown term.")

    student_id = session.student_id
    rows = db.execute(GRADES_SQL, (student_id, term)).fetchall()
    return [(course, float(int(score))) for course, score in rows]


def term_summary(grades: list[tuple[str, float]]) -> str:
    """Summarize course results using the workshop's ten-point scale."""
    if not grades:
        return "No grades available."

    lines = []
    total = 0.0
    passed = 0
    for course, score in grades:
        if score >= 5:
            passed += 1
            if score >= 8:
                if score >= 9:
                    label = "Excellent"
                else:
                    label = "Very good"
            else:
                if score >= 7:
                    label = "Good"
                else:
                    label = "Pass"
        else:
            if score >= 4:
                label = "Below pass mark"
            else:
                label = "Needs support"
        total += score
        lines.append(f"{course} | {score:.1f} | {label}")

    lines.append(f"Average score | {total / len(grades):.1f}")
    lines.append(f"Courses passed | {passed}/{len(grades)}")
    if passed < len(grades):
        lines.append("Review the courses below the pass mark.")
    return "\n".join(lines)


def markdown_term_summary(grades: list[tuple[str, float]]) -> str:
    """Format the term summary as a Markdown table."""
    if not grades:
        return "No grades available."

    lines = ["Course | Score | Result", "--- | ---: | ---"]
    total = 0.0
    passed = 0
    for course, score in grades:
        if score >= 5:
            passed += 1
            if score >= 8:
                if score >= 9:
                    label = "Excellent"
                else:
                    label = "Very good"
            else:
                if score >= 7:
                    label = "Good"
                else:
                    label = "Pass"
        else:
            if score >= 4:
                label = "Below pass mark"
            else:
                label = "Needs support"
        total += score
        lines.append(f"{course} | {score:.1f} | {label}")

    lines.append(f"Average score | {total / len(grades):.1f}")
    lines.append(f"Courses passed | {passed}/{len(grades)}")
    if passed < len(grades):
        lines.append("Review the courses below the pass mark.")
    return "\n".join(lines)
