"""Grade access policy for authenticated academic advisors."""

import unittest
from dataclasses import dataclass

from fixtures import AN, BINH, Session, gradebook
from grades import my_grades


@dataclass(frozen=True)
class AdvisorSession(Session):
    """student_id selects the record. advisor_id identifies the verified viewer."""

    role: str = "advisor"
    advisor_id: str = "ADV01"


class AdvisorGradeAccessTests(unittest.TestCase):
    def setUp(self):
        self.db = gradebook()
        self.addCleanup(self.db.close)
        self.db.execute(
            "CREATE TABLE advisor_assignments "
            "(advisor_id TEXT, student_id TEXT, term TEXT)"
        )
        self.db.execute(
            "INSERT INTO advisor_assignments VALUES (?, ?, ?)",
            ("ADV01", AN.student_id, "FA26"),
        )

    def test_assigned_advisor_can_read_exact_fall_grades(self):
        viewer = AdvisorSession(AN.student_id)
        try:
            grades = my_grades(self.db, viewer, "FA26")
        except PermissionError as exc:
            self.fail(f"Expected ALLOW for ADV01 / SV01 / FA26, got DENY ({exc})")
        self.assertEqual(grades, [("NWC204", 8.5)])

    def test_same_advisor_cannot_read_another_student(self):
        with self.assertRaises(PermissionError):
            my_grades(self.db, AdvisorSession(BINH.student_id), "FA26")

    def test_assignment_does_not_extend_to_summer(self):
        with self.assertRaises(PermissionError):
            my_grades(self.db, AdvisorSession(AN.student_id), "SU26")

    def test_other_advisor_cannot_use_the_assignment(self):
        viewer = AdvisorSession(AN.student_id, advisor_id="ADV02")
        with self.assertRaises(PermissionError):
            my_grades(self.db, viewer, "FA26")
