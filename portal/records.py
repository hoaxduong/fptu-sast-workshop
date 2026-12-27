"""Grades of one student as JSON, for the mobile app."""

from flask import Blueprint, jsonify

from portal.auth import login_required
from portal.db import get_db

bp = Blueprint("records", __name__)


@bp.get("/api/students/<student_id>/grades")
@login_required
def student_grades(student_id):
    rows = (
        get_db()
        .execute(
            "SELECT term, course, score FROM grades WHERE student_id = ? ORDER BY term",
            (student_id,),
        )
        .fetchall()
    )
    return jsonify([dict(row) for row in rows])
