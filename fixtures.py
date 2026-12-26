"""Fictional classroom records. Each call creates an isolated in-memory database."""

import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Session:
    """An identity already verified by the server, simulated in this workshop."""

    student_id: str
    role: str = "student"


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
    return db
