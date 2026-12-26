"""Student directory for lecturers."""

from flask import Blueprint, abort, jsonify, request, session

from portal.auth import login_required
from portal.db import get_db

bp = Blueprint("students", __name__)


@bp.get("/students/search")
@login_required
def search():
    if session["role"] != "lecturer":
        abort(403)
    name = request.args.get("name", "")
    db = get_db()
    rows = db.execute(
        f"SELECT id, full_name FROM users WHERE role = 'student' AND full_name LIKE '%{name}%'"
    ).fetchall()
    return jsonify([dict(row) for row in rows])
