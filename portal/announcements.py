"""Search announcements and preview a new one."""

from flask import Blueprint, abort, render_template_string, request, session

from portal.auth import login_required

bp = Blueprint("announcements", __name__)

ANNOUNCEMENTS = ["NWC204 exam on 12 January", "Library closed on 1 January"]


@bp.get("/announcements/search")
@login_required
def search():
    keyword = request.args.get("q", "")
    found = [text for text in ANNOUNCEMENTS if keyword.lower() in text.lower()]
    return f"<h1>Results for {keyword}</h1><p>{len(found)} found</p>"


@bp.post("/announcements/preview")
@login_required
def preview():
    if session["role"] != "lecturer":
        abort(403)
    title = request.form["title"]
    return render_template_string("<h1>" + title + "</h1>")
