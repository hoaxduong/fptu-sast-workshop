"""Grades of the signed-in student."""

from flask import Blueprint, render_template, session

from portal.auth import login_required
from portal.db import get_db

bp = Blueprint("grades", __name__)


@bp.get("/")
@login_required
def my_grades():
    rows = (
        get_db()
        .execute(
            "SELECT term, course, score FROM grades WHERE student_id = ? ORDER BY term",
            (session["user_id"],),
        )
        .fetchall()
    )
    return render_template("grades.html", rows=rows)
