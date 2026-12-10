"""
Starter tests. One assertion is deliberately wrong; one is too weak.
We test exercise_fixed so failures isolate faulty test expectations rather
than the original exercise.py syntax error.

Author: Dmytro Manannykov
"""
import unittest
from exercise_fixed import orders_json_to_csv


class TestOrdersCsv(unittest.TestCase):
    def test_simple(self):
        result = orders_json_to_csv(
            '[{"order_id":"o1","customer":{"country":"US"},'
            '"items":[{"sku":"p1","quantity":2,"unit_price_cents":1250}]}]'
        )
        self.assertIn("o1,US,p1,2,25.00", result)

    def test_empty_items(self):
        result = orders_json_to_csv(
            '[{"order_id":"o2","customer":{},"items":[]}]'
        )
        # WRONG: the contract requires zero data rows for zero items.
        self.assertEqual(len(result.splitlines()), 2)

    def test_large_prices(self):
        result = orders_json_to_csv(
            '[{"order_id":"o3","customer":{},'
            '"items":[{"sku":"p3","quantity":1,'
            '"unit_price_cents":999999999999999999}]}]'
        )
        self.assertTrue(result)  # Weak: doesn't verify the total.


if __name__ == "__main__":
    unittest.main()
