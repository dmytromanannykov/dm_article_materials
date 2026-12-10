"""
Intentionally broken practice implementation; see README.md for the contract.
This example adapts an earlier debugging drill. The missing colon below was
added for this article to demonstrate a genuine syntax failure.

Author: Dmytro Manannykov
"""

import csv
import io
import json


def orders_json_to_csv(json_text: str) -> str:
    orders = json.loads(json_text)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["order_id", "country", "sku", "quantity", "line_total_usd"])

    for order in orders:
        items = order.get("items") or [{}]
        country = order.get("country", "US")
        for item in items
            quantity = item.get("quantity", 1)
            price = item.get("unit_price_cents", 0)
            writer.writerow([
                order.get("order_id"),
                country,
                item.get("sku", ""),
                quantity,
                f"{quantity * price / 100:.2f}",
            ])
    return output.getvalue()
