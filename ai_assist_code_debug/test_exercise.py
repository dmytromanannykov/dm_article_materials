"""
Starter tests. One assertion is deliberately wrong; one is too weak.

By default, load exercise.py to demonstrate its intentional syntax error.
Pass 'fixed' to test exercise_fixed.py: two tests pass, and the deliberately
incorrect test_empty_items assertion fails.

Usage:
    python3 test_exercise.py        # original: expected SyntaxError
    python3 test_exercise.py fixed  # corrected: 2 pass, 1 failure

Author: Dmytro Manannykov
"""
import importlib
import sys
import unittest

selection = "exercise"
if len(sys.argv) > 1 and sys.argv[1] in {
    "exercise", "fixed", "exercise_fixed"
}:
    selection = sys.argv.pop(1)

module_name = "exercise_fixed" if selection == "fixed" else selection
orders_json_to_csv = importlib.import_module(module_name).orders_json_to_csv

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
