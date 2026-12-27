"""AI-assisted checks for the 27 December exercises. Run with Python 3."""
from contextlib import redirect_stdout
from io import StringIO
import unittest

import practice


def output(function, *args):
    stream = StringIO()
    with redirect_stdout(stream):
        function(*args)
    return stream.getvalue().strip()


class OperatorChecks(unittest.TestCase):
    def test_bitwise_and_logical(self):
        self.assertEqual(5 & 3, 1)
        self.assertEqual(5 and 3, 3)
        self.assertEqual(5 | 3, 7)
        self.assertEqual(5 ^ 3, 6)
        self.assertEqual(~5, -6)
        self.assertEqual(5 << 1, 10)
        self.assertEqual(5 >> 1, 2)

    def test_missing_scholarship_differs_from_zero(self):
        awards = [None, 0, 250]
        self.assertEqual([award is None for award in awards], [True, False, False])

    def test_bill(self):
        self.assertEqual(output(practice.shopping_bill, 1000, 2, 10),
                         "Total: 2000\nDiscount: 200.0\nFinal bill: 1800.0")

    def test_both_eligibility_limits(self):
        for attendance, marks, expected in [(75, 40, True), (74, 40, False), (75, 39, False)]:
            with self.subTest(attendance=attendance, marks=marks):
                self.assertEqual(output(practice.exam_eligibility, attendance, marks),
                                 f"Eligible: {expected}")

    def test_whole_skill(self):
        self.assertEqual(output(practice.skill_and_scholarship, "Py", 0),
                         "Skill available: False\nScholarship received: False")

    def test_savings(self):
        report = output(practice.expense_report, 100, 50, 20, 10, 0)
        self.assertIn("Saving at least 20%: True", report)
        self.assertIn("Projected yearly savings: 240", report)
        self.assertIn("unavailable", output(practice.expense_report, 0, 0, 0, 0, 0))

    def test_marks_boundaries(self):
        for mark, expected in [(-1, "Invalid Marks"), (0, "Fail"), (39, "Fail"),
                               (40, "Pass"), (100, "Pass"), (101, "Invalid Marks")]:
            with self.subTest(mark=mark):
                self.assertEqual(output(practice.pass_fail, mark), expected)

    def test_parity(self):
        self.assertEqual(output(practice.salary_parity, 15000), "15000 is Even")
        self.assertEqual(output(practice.salary_parity, 15001), "15001 is Odd")


if __name__ == "__main__":
    unittest.main()
