import unittest
from app import app, expenses


class ExpenseTrackerTestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.original_count = len(expenses)

    def tearDown(self):
        del expenses[self.original_count:]

    def test_home_route_get(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Personal Expense Tracker", res.data)

    def test_expenses_route_get(self):
        res = self.client.get("/expenses")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"All Recorded Expenses", res.data)

    def test_expenses_category_filter(self):
        res = self.client.get("/expenses?category=Food")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Campus Cafeteria Lunch", res.data)

    def test_about_route_get(self):
        res = self.client.get("/about")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Application Routes", res.data)

    def test_add_valid_expense_post(self):
        res = self.client.post(
            "/add",
            data={
                "title": "Python Flask Handbook",
                "category": "Books & Study",
                "amount": "450.50",
                "date": "2026-10-20",
                "notes": "Reference book for minor project",
            },
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Expense recorded successfully!", res.data)
        self.assertIn(b"Python Flask Handbook", res.data)
        self.assertIn(b"450.50", res.data)

    def test_add_empty_inputs_rejected(self):
        res = self.client.post(
            "/add",
            data={"title": "", "category": "", "amount": "", "date": ""},
        )
        self.assertEqual(res.status_code, 400)
        self.assertIn(b"Please enter an expense title", res.data)
        self.assertIn(b"Please select a valid expense category", res.data)
        self.assertIn(b"Please enter an amount in INR", res.data)

    def test_add_negative_and_non_numeric_amount_rejected(self):
        res_neg = self.client.post(
            "/add",
            data={
                "title": "Test Entry",
                "category": "Food",
                "amount": "-50",
                "date": "2026-10-20",
            },
        )
        self.assertEqual(res_neg.status_code, 400)
        self.assertIn(b"positive number greater than 0", res_neg.data)

        res_text = self.client.post(
            "/add",
            data={
                "title": "Test Entry",
                "category": "Food",
                "amount": "abc",
                "date": "2026-10-20",
            },
        )
        self.assertEqual(res_text.status_code, 400)
        self.assertIn(b"must be a valid number", res_text.data)


if __name__ == "__main__":
    unittest.main()
