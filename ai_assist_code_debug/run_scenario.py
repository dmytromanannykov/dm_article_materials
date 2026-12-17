"""
Run sample cases, displaying actual and expected results.

Usage:

    python3 run_scenario.py        # expected: original syntax error
    python3 run_scenario.py fixed  # expected: 4/4 scenarios passed

Author: Dmytro Manannykov
"""
import importlib
import json
import sys


def main() -> int:

    selection = sys.argv[1] if len(sys.argv) > 1 else "exercise"
    module_name = "exercise_fixed" if selection == "fixed" else selection

    try:
        converter = importlib.import_module(module_name).orders_json_to_csv
    except (SyntaxError, ImportError, AttributeError) as exc:
        print(f"Cannot load {module_name}: {type(exc).__name__}: {exc}")
        return 1

    header = "order_id,country,sku,quantity,line_total_usd\n"
    cases = [
        (
            "nested country and CSV escaping",
            [{"order_id": "o1", "customer": {"country": "CA"},
              "items": [{"sku": "Widget, XL", "quantity": 2,
                         "unit_price_cents": 1250}]}],
            header + 'o1,CA,"Widget, XL",2,25.00\n',
        ),
        (
            "empty items yield header only",
            [{"order_id": "o2", "customer": {}, "items": []}],
            header,
        ),
        (
            "large cents stay exact",
            [{"order_id": "o3", "customer": {},
              "items": [{"sku": "p3", "quantity": 1,
                         "unit_price_cents": 999999999999999999}]}],
            header + "o3,,p3,1,9999999999999999.99\n",
        ),
        (
            "invalid zero quantity is rejected",
            [{"order_id": "o4", "customer": {},
              "items": [{"sku": "p4", "quantity": 0,
                         "unit_price_cents": 99}]}],
            ValueError,
        ),
    ]

    passed = 0
    for label, payload, expected in cases:
        try:
            actual = converter(json.dumps(payload))
            ok = actual == expected if isinstance(expected, str) else False
            print(f"{label}: {'PASS' if ok else 'FAIL'}")
            if isinstance(expected, str):
                print(f"  Expected: {expected!r}")
            else:
                print(f"  Expected exception: {expected.__name__}")
            print(f"  Actual:   {actual!r}")
        except Exception as exc:
            ok = isinstance(expected, type) and isinstance(exc, expected)
            print(f"{label}: {'PASS' if ok else 'FAIL'}")
            print(f"  Expected: {getattr(expected, '__name__', expected)!r}")
            print(f"  Actual exception: {type(exc).__name__}: {exc}")
        passed += bool(ok)

    print(f"\n{passed}/{len(cases)} scenarios passed")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
