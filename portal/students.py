"""Sortable student list for lecturers."""

from flask import Blueprint, abort, jsonify, request, session

from portal.auth import login_required
from portal.db import get_db

bp = Blueprint("students", __name__)

# A column name cannot be a bound parameter, so the choice is limited here.
SORT_COLUMNS = {"id": "id", "name": "full_name"}


@bp.get("/students")
@login_required
def list_students():
    if session["role"] != "lecturer":
        abort(403)
    column = SORT_COLUMNS.get(request.args.get("sort", "id"))
    if column is None:
        abort(400)
    db = get_db()
    rows = db.execute(
        f"SELECT id, full_name FROM users WHERE role = 'student' ORDER BY {column}"
    ).fetchall()
    return jsonify([dict(row) for row in rows])
