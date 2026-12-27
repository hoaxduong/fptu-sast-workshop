"""Search the activity log of a course."""

import subprocess
from pathlib import Path

from flask import Blueprint, Response, abort, request, session

from portal.auth import login_required

bp = Blueprint("activity", __name__)

LOG = Path(__file__).parent / "files" / "activity.txt"


@bp.get("/activity")
@login_required
def search():
    if session["role"] != "lecturer":
        abort(403)
    course = request.args.get("course", "")
    result = subprocess.run(
        f"grep '{course}' '{LOG}'", shell=True, capture_output=True, text=True
    )
    return Response(result.stdout, mimetype="text/plain")
