"""Download a transcript as a text file."""

import os

from flask import Blueprint, Response, request

bp = Blueprint("transcripts", __name__)

FILES = os.path.join(os.path.dirname(__file__), "files")


@bp.get("/transcripts/download")
def download():
    path = os.path.join(FILES, request.args["file"])
    with open(path, encoding="utf-8") as transcript:
        return Response(transcript.read(), mimetype="text/plain")
