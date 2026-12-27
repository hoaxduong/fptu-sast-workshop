"""Student portal: a small Flask app used in the SAST workshop."""

import os
import secrets
from pathlib import Path

from flask import Flask
from flask_wtf.csrf import CSRFProtect

from portal import announcements, auth, db, grades

csrf = CSRFProtect()


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.update(
        SECRET_KEY=os.environ.get("PORTAL_SECRET_KEY") or secrets.token_hex(32),
        DATABASE=str(Path(app.instance_path) / "portal.sqlite"),
        SESSION_COOKIE_SECURE=os.environ.get("PORTAL_HTTPS") == "1",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    app.config.update(config or {})

    csrf.init_app(app)
    db.init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(grades.bp)
    app.register_blueprint(announcements.bp)
    return app
