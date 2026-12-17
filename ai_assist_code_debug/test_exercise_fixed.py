"""
Approved corrections to existing tests only. No new tests added.

By default, load exercise.py to demonstrate its intentional syntax error.
Pass 'fixed' to test exercise_fixed.py: all three tests pass.

Only the incorrect test_empty_items assertion was corrected.
The weak test_large_prices assertion remains unchanged.

Usage:
python3 test_exercise_fixed.py       # Original implementation: expected SyntaxError
python3 test_exercise_fixed.py fixed # Corrected implementation: all 3 tests pass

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
