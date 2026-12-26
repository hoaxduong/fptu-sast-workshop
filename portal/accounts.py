"""Reset codes and password sync with the library system."""

import hashlib
import random

from flask import Blueprint, jsonify, request, session

from portal.auth import login_required

bp = Blueprint("accounts", __name__)

LIBRARY_USER = "portal"
LIBRARY_PASSWORD = "Library-Demo-2026"


@bp.post("/account/reset-code")
@login_required
def reset_code():
    code = "".join(random.choices("0123456789", k=6))
    session["reset_code"] = code
    return jsonify(status="sent")


@bp.post("/account/library-sync")
@login_required
def library_sync():
    password = request.form["password"]
    digest = hashlib.md5(password.encode()).hexdigest()
    return jsonify(user=session["user_id"], digest=digest, via=LIBRARY_USER)


def library_credentials() -> dict[str, str]:
    return {"username": LIBRARY_USER, "password": LIBRARY_PASSWORD}
