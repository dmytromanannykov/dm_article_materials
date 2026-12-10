"""
Approved corrections to existing tests only. No new tests added.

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
        # Corrected only this assertion: header is the sole line.
        self.assertEqual(len(result.splitlines()), 1)

    def test_large_prices(self):
        result = orders_json_to_csv(
            '[{"order_id":"o3","customer":{},'
            '"items":[{"sku":"p3","quantity":1,'
            '"unit_price_cents":999999999999999999}]}]'
        )
        self.assertTrue(result)  # Kept unchanged; outside approved scope.


if __name__ == "__main__":
    unittest.main()
