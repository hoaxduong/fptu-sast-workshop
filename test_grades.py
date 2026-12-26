import unittest
from contextlib import closing

from fixtures import AN, gradebook
from grades import my_grades


class MyGradesTests(unittest.TestCase):
    def test_an_can_view_nwc204(self):
        with closing(gradebook()) as db:
            grades = my_grades(db, AN, "FA26")
            self.assertIn(("NWC204", 8.5), grades)
