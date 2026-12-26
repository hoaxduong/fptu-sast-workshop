"""Regression tests for the grade report's SQL parameter binding."""

import unittest
from contextlib import closing
from unittest.mock import Mock

from fixtures import AN, BINH, gradebook
from grades import GRADES_SQL, my_grades


class GradeQueryTests(unittest.TestCase):
    def test_statement_stays_constant_across_students_and_terms(self):
        db = Mock()
        for student, term in [(AN, "FA26"), (BINH, "FA26"), (AN, "SU26")]:
            with self.subTest(student=student.student_id, term=term):
                db.reset_mock()
                my_grades(db, student, term)
                db.execute.assert_called_once_with(
                    GRADES_SQL, (student.student_id, term)
                )

    def test_sqlite_returns_only_the_selected_student_and_term(self):
        with closing(gradebook()) as db:
            self.assertEqual(my_grades(db, AN, "FA26"), [("NWC204", 8.5)])
            self.assertEqual(my_grades(db, BINH, "FA26"), [("NWC204", 6.0)])
            self.assertEqual(my_grades(db, AN, "SU26"), [("PRF192", 7.0)])
            self.assertEqual(my_grades(db, BINH, "SU26"), [])
