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
