"""SQL used by the reports. Kept apart from the routes."""


def scores_by_term(term: str) -> str:
    return (
        "SELECT course, COUNT(*) AS students, AVG(score) AS average FROM grades "
        "WHERE term = '" + term + "' GROUP BY course"
    )
