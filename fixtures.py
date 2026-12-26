"""Fictional classroom records. Each call creates an isolated in-memory database."""

import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Session:
    """An identity already verified by the server, simulated in this workshop."""

    student_id: str
    role: str = "student"


@dataclass(frozen=True)
class AdvisorSession:
    """An advisor identity verified by the server."""

    advisor_id: str


AN = Session("SV01")
BINH = Session("SV02")


def gradebook():
    db = sqlite3.connect(":memory:")
    db.execute(
        "CREATE TABLE grades (student_id TEXT, term TEXT, course TEXT, score REAL)"
    )
    db.executemany(
        "INSERT INTO grades VALUES (?, ?, ?, ?)",
        [
            ("SV01", "FA26", "NWC204", 8.5),
            ("SV02", "FA26", "NWC204", 6.0),
            ("SV01", "SU26", "PRF192", 7.0),
        ],
    )
    db.execute(
        """CREATE TABLE advisor_assignments (
            advisor_id TEXT NOT NULL,
            student_id TEXT NOT NULL,
            term TEXT NOT NULL,
            PRIMARY KEY (advisor_id, student_id, term)
        )"""
    )
    db.execute(
        "INSERT INTO advisor_assignments VALUES (?, ?, ?)",
        ("ADV01", AN.student_id, "FA26"),
    )
    return db
