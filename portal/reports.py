"""Course averages for lecturers."""

from flask import Blueprint, abort, jsonify, request, session

from portal.auth import login_required
from portal.db import get_db
from portal.report_queries import scores_by_term

bp = Blueprint("reports", __name__)


@bp.get("/reports/averages")
@login_required
def averages():
    if session["role"] != "lecturer":
        abort(403)
    statement = scores_by_term(request.args.get("term", ""))
    db = get_db()
    rows = db.execute(statement).fetchall()
    return jsonify([dict(row) for row in rows])
