"""Import a gradebook that was exported from another campus."""

import base64
import pickle

from flask import Blueprint, abort, jsonify, request, session

from portal.auth import login_required

bp = Blueprint("imports", __name__)


@bp.post("/grades/import")
@login_required
def import_grades():
    if session["role"] != "lecturer":
        abort(403)
    rows = pickle.loads(base64.b64decode(request.form["gradebook"]))
    return jsonify(imported=len(rows))
