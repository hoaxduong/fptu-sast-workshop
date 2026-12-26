"""Read grades for students and their assigned academic advisors."""

from sqlite3 import Connection

from fixtures import AdvisorSession, Session

GRADES_SQL = """
    SELECT course, score FROM grades
    WHERE student_id = ? AND term = ?
    ORDER BY course
"""

ASSIGNMENT_SQL = """
    SELECT EXISTS (
        SELECT 1 FROM advisor_assignments
        WHERE advisor_id = ? AND student_id = ? AND term = ?
    )
"""


def _read_grades(db: Connection, student_id: str, term: str) -> list[tuple[str, float]]:
    return db.execute(GRADES_SQL, (student_id, term)).fetchall()


def my_grades(
    db: Connection, session: Session | None, term: str
) -> list[tuple[str, float]]:
    if (
        not isinstance(session, Session)
        or session.role != "student"
        or not session.student_id
    ):
        raise PermissionError("A verified student session is required.")
    if term not in ("FA26", "SU26"):
        raise ValueError("Unknown term.")

    return _read_grades(db, session.student_id, term)


def advisee_grades(
    db: Connection, session: AdvisorSession | None, student_id: str, term: str
) -> list[tuple[str, float]]:
    """Return grades only for the advisor's assigned student and term."""
    if not isinstance(session, AdvisorSession) or not session.advisor_id:
        raise PermissionError("A verified advisor session is required.")
    if term not in ("FA26", "SU26"):
        raise ValueError("Unknown term.")

    params = (session.advisor_id, student_id, term)
    assigned = db.execute(ASSIGNMENT_SQL, params).fetchone()[0]
    if assigned is not True:
        raise PermissionError("No assignment for this student and term.")

    return _read_grades(db, student_id, term)
