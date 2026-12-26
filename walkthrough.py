"""Project these real SQLite responses after students have voted."""

from contextlib import closing

from fixtures import AN, BINH, gradebook
from grades import my_grades

CASES = [
    ("An", AN, "FA26"),
    ("Binh", BINH, "FA26"),
    ("An", AN, "SU26"),
    ("Binh", BINH, "SU26"),
    ("Signed out", None, "FA26"),
    ("An", AN, "SP00"),
]


if __name__ == "__main__":
    with closing(gradebook()) as db:
        print(f"{'Session':<14}{'Term':<9}Response")
        for name, session, term in CASES:
            try:
                result = my_grades(db, session, term)
                status = f"OK  {result}"
            except PermissionError:
                status = "DENIED  No grades returned"
            except ValueError:
                status = "REJECTED  Unknown term"
            print(f"{name:<14}{term:<9}{status}")
