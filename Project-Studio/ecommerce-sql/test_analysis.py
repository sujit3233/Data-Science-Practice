import unittest
from analysis import build_db, monthly_revenue, category_revenue, repeat_customers

class TestAnalytics(unittest.TestCase):
    def setUp(self):
        self.db = build_db()
    def tearDown(self):
        self.db.close()
    def test_monthly(self):
        self.assertEqual(monthly_revenue(self.db), [("2026-01", 1650.0), ("2026-02", 1350.0)])
    def test_categories(self):
        self.assertEqual(category_revenue(self.db)[0], ("Electronics", 2000.0))
    def test_repeat(self):
        self.assertEqual(repeat_customers(self.db), [("A", 2), ("B", 2)])

if __name__ == "__main__":
    unittest.main()
