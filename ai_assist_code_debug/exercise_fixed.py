"""
Corrected implementation of the nested-orders JSON-to-CSV contract.

Author: Dmytro Manannykov
"""

import csv
import io
import json


def orders_json_to_csv(json_text: str) -> str:
    orders = json.loads(json_text)
    if not isinstance(orders, list):
        raise ValueError("top-level JSON must be an array of orders")

    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["order_id", "country", "sku", "quantity", "line_total_usd"])

    for order in orders:
        if not isinstance(order, dict):
            raise ValueError("each order must be an object")

        order_id = order.get("order_id")
        if not isinstance(order_id, str) or not order_id:
            raise ValueError("order_id must be a nonempty string")

        customer = order.get("customer")
        if not isinstance(customer, dict):
            raise ValueError("customer must be an object")
        country = customer.get("country", "")
        if not isinstance(country, str):
            raise ValueError("country must be a string")

        items = order.get("items")
        if not isinstance(items, list):
            raise ValueError("items must be an array")

        for item in items:
            if not isinstance(item, dict):
                raise ValueError("each item must be an object")

            sku = item.get("sku")
            if not isinstance(sku, str) or not sku:
                raise ValueError("sku must be a nonempty string")

            quantity = item.get("quantity")
            if (not isinstance(quantity, int)
                    or isinstance(quantity, bool) or quantity <= 0):
                raise ValueError("quantity must be a positive integer")

            price = item.get("unit_price_cents")
            if (not isinstance(price, int)
                    or isinstance(price, bool) or price < 0):
                raise ValueError("unit_price_cents must be a nonnegative integer")

            total_cents = quantity * price
            dollars, cents = divmod(total_cents, 100)
            writer.writerow([
                order_id, country, sku, quantity, f"{dollars}.{cents:02d}"
            ])

    return output.getvalue()
