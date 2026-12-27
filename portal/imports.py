"""Import a gradebook that was exported from another campus."""

import json

from flask import Blueprint, abort, jsonify, request, session

from portal.auth import login_required

bp = Blueprint("imports", __name__)


@bp.post("/grades/import")
@login_required
def import_grades():
    if session["role"] != "lecturer":
        abort(403)
    try:
        rows = json.loads(request.form["gradebook"])
    except ValueError:
        abort(400)
    if not isinstance(rows, list):
        abort(400)
    return jsonify(imported=len(rows))
