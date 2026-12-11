---
Author: Dmytro Manannykov
Development: Examples developed with AI assistance; reviewed and validated by the author.
---

# Runnable Article Examples

This folder accompanies the **"AI-Assisted Code Debugging: From Interview Preparation to a Repeatable Engineering Process"** article.

## Contract

`orders_json_to_csv(json_text)` accepts a JSON **array** of orders. Each order requires a nonempty string `order_id`, an object `customer` with optional string `country` (default `""`), and an `items` array (possibly empty). Each item requires nonempty string `sku`, positive integer `quantity`, and nonnegative integer `unit_price_cents` (booleans are not integers for this contract). Return CSV with header `order_id,country,sku,quantity,line_total_usd`; one row per item in input order and no row for an order with no items. Calculate line totals using exact cents and two decimal places. Reject invalid structures/fields with `ValueError`, escape CSV correctly, and use `\n` for all line endings, including after the final line. The function must not print or write a file.

`exercise.py` deliberately contains a syntax error **introduced for this article**, alongside logic defects based on the practice exercise. It is expected to fail. The correct implementation is in `exercise_fixed.py`.

## Commands (Python 3.10+, standard library only)

Run from this directory:

```bash
python3 -m py_compile exercise.py         # expected SyntaxError: missing colon
python3 run_scenario.py exercise           # expected failure loading broken original
python3 run_scenario.py                    # expected: 4/4 scenarios passed
python3 -m unittest -v test_exercise       # expected: 2 pass, 1 failure (wrong test)
python3 -m unittest -v test_exercise_fixed # expected: 3 pass
```

`test_exercise.py` explicitly imports `exercise_fixed.py` to isolate the intentionally incorrect test expectation from the unrelated syntax error in the starter implementation. No extra test cases were introduced in `test_exercise_fixed.py`; only the specified bad assertion was corrected. The `test_large_prices` assertion remains weak by design because that change was not requested. Precision is checked separately by `run_scenario.py`.

The article's conversation is an illustrative composite of real practice patterns, not a verbatim transcript. The syntax defect was added for the demonstration.
