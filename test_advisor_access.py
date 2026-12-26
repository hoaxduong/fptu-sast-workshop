"""Grade access policy for authenticated academic advisors."""

import unittest

from fixtures import AN, BINH, AdvisorSession, gradebook
from grades import advisee_grades


class AdvisorGradeAccessTests(unittest.TestCase):
    def setUp(self):
        self.db = gradebook()
        self.addCleanup(self.db.close)
        self.advisor = AdvisorSession("ADV01")

    def test_assigned_advisor_can_read_exact_fall_grades(self):
        try:
            grades = advisee_grades(self.db, self.advisor, AN.student_id, "FA26")
        except PermissionError as exc:
            self.fail(f"Expected ALLOW for ADV01 / SV01 / FA26, got DENY ({exc})")
        self.assertEqual(grades, [("NWC204", 8.5)])

    def test_same_advisor_cannot_read_another_student(self):
        with self.assertRaises(PermissionError):
            advisee_grades(self.db, self.advisor, BINH.student_id, "FA26")

    def test_assignment_does_not_extend_to_summer(self):
        with self.assertRaises(PermissionError):
            advisee_grades(self.db, self.advisor, AN.student_id, "SU26")

    def test_other_advisor_cannot_use_the_assignment(self):
        with self.assertRaises(PermissionError):
            advisee_grades(self.db, AdvisorSession("ADV02"), AN.student_id, "FA26")
