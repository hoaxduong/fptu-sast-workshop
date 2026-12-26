"""Sign-in, sign-out and the login_required decorator."""

from functools import wraps

from flask import (
    Blueprint,
    abort,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash

from portal.db import get_db

bp = Blueprint("auth", __name__)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            abort(401)
        return view(*args, **kwargs)

    return wrapped


@bp.get("/login")
def login_form():
    return render_template("login.html")


@bp.post("/login")
def login():
    user = (
        get_db()
        .execute("SELECT * FROM users WHERE id = ?", (request.form["user_id"],))
        .fetchone()
    )
    if user is None or not check_password_hash(
        user["password_hash"], request.form["password"]
    ):
        abort(401)
    session.clear()
    session["user_id"] = user["id"]
    session["role"] = user["role"]
    return redirect(url_for("grades.my_grades"))


@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login_form"))
