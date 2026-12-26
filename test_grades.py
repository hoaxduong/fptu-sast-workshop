import unittest

from fixtures import AN, BINH, Session, gradebook
from grades import my_grades


class MyGradesTests(unittest.TestCase):
    def setUp(self):
        self.db = gradebook()
        self.addCleanup(self.db.close)

    def test_an_only_sees_her_fall_grade(self):
        self.assertEqual(my_grades(self.db, AN, "FA26"), [("NWC204", 8.5)])

    def test_binh_sees_a_different_result_for_the_same_term(self):
        self.assertEqual(my_grades(self.db, BINH, "FA26"), [("NWC204", 6.0)])

    def test_an_can_select_summer(self):
        self.assertEqual(my_grades(self.db, AN, "SU26"), [("PRF192", 7.0)])

    def test_valid_term_without_grades_is_empty(self):
        self.assertEqual(my_grades(self.db, BINH, "SU26"), [])

    def test_signed_out_is_denied(self):
        with self.assertRaises(PermissionError):
            my_grades(self.db, None, "FA26")

    def test_only_a_student_session_can_use_this_view(self):
        with self.assertRaises(PermissionError):
            my_grades(self.db, Session("SV01", "staff"), "FA26")

    def test_missing_identity_is_denied(self):
        with self.assertRaises(PermissionError):
            my_grades(self.db, Session(""), "FA26")

    def test_unlisted_term_is_rejected(self):
        with self.assertRaises(ValueError):
            my_grades(self.db, AN, "SP00")
