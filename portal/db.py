"""SQLite access. All people and grades are fictional."""

import sqlite3
from pathlib import Path

from flask import Flask, current_app, g
from werkzeug.security import generate_password_hash

SCHEMA = """
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL,
    password_hash TEXT NOT NULL
);
CREATE TABLE grades (
    student_id TEXT NOT NULL REFERENCES users (id),
    term TEXT NOT NULL,
    course TEXT NOT NULL,
    score REAL NOT NULL
);
"""

USERS = [
    ("SV01", "Nguyen Van An", "student"),
    ("SV02", "Tran Thi Binh", "student"),
    ("GV01", "Le Minh Chau", "lecturer"),
]
GRADES = [
    ("SV01", "FA26", "NWC204", 8.5),
    ("SV01", "SU26", "PRF192", 7.0),
    ("SV02", "FA26", "NWC204", 6.0),
]


def get_db() -> sqlite3.Connection:
    connection = g.get("db")
    if connection is None:
        connection = sqlite3.connect(current_app.config["DATABASE"])
        connection.row_factory = sqlite3.Row
        g.db = connection
    return connection


def close_db(_error: BaseException | None = None) -> None:
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def create_database(path: str) -> None:
    """Create the demo database. Every demo user signs in with their own ID."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.executescript(SCHEMA)
    connection.executemany(
        "INSERT INTO users VALUES (?, ?, ?, ?)",
        [(uid, name, role, generate_password_hash(uid)) for uid, name, role in USERS],
    )
    connection.executemany("INSERT INTO grades VALUES (?, ?, ?, ?)", GRADES)
    connection.commit()
    connection.close()


def init_app(app: Flask) -> None:
    app.teardown_appcontext(close_db)
    if not Path(app.config["DATABASE"]).exists():
        create_database(app.config["DATABASE"])
