#!/usr/bin/env python3
"""Check a GA4 purchase payload before it goes live.

Usage
    python check_purchase.py purchase.json

The file holds the object passed to dataLayer.push for the purchase event, as JSON,
with the fields either under "ecommerce" or at the top level. Standard library only.
"""
import json
import re
import sys


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 2
    try:
        with open(argv[1], encoding="utf-8-sig") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as err:
        print(f"Cannot read {argv[1]} as JSON. {err}")
        return 2
    e = data.get("ecommerce", data) if isinstance(data, dict) else {}
    findings = []
    add = lambda level, msg: findings.append((level, msg))
    if data.get("event") != "purchase":
        add("ERROR", f'event is {data.get("event")!r}. GA4 needs the exact name purchase.')
    tid = e.get("transaction_id")
    if tid in (None, ""):
        add("ERROR", "transaction_id is missing. GA4 cannot remove repeats without it.")
    elif not isinstance(tid, str):
        add("WARN", "transaction_id is a number. Send it as text so leading zeros survive.")
    cur = e.get("currency")
    if not cur:
        add("ERROR", "currency is missing. GA4 drops the revenue when it is.")
    elif not re.fullmatch(r"[A-Z]{3}", str(cur)):
        add("ERROR", f"currency is {cur!r}. Use a three letter code in capitals, such as USD.")
    value = e.get("value")
    if value is None:
        add("ERROR", "value is missing.")
    elif not is_number(value):
        add("ERROR", f"value is {value!r}. Send a number, not text.")
    for field in ("tax", "shipping"):
        if field in e and not is_number(e[field]):
            add("ERROR", f"{field} is {e[field]!r}. Send a number, not text.")
    items = e.get("items")
    total = 0.0
    priced = True
    if not isinstance(items, list) or not items:
        add("ERROR", "items is missing or empty.")
        items = []
    for n, item in enumerate(items, start=1):
        if not item.get("item_id") and not item.get("item_name"):
            add("ERROR", f"Item {n} has no item_id and no item_name. One of them is required.")
        price, qty = item.get("price"), item.get("quantity", 1)
        if not is_number(price):
            add("ERROR", f"Item {n} price is {price!r}. Send a number.")
            priced = False
            continue
        if not is_number(qty) or qty < 1 or qty != int(qty):
            add("ERROR", f"Item {n} quantity is {qty!r}. Send a whole number of 1 or more.")
            priced = False
            continue
        disc = item.get("discount", 0)
        if not is_number(disc):
            add("ERROR", f"Item {n} discount is {disc!r}. Send a number.")
            disc = 0
        total += (price - disc) * qty
    if is_number(value) and items and priced:
        tax = e.get("tax") if is_number(e.get("tax")) else 0
        ship = e.get("shipping") if is_number(e.get("shipping")) else 0
        if abs(value - total) <= 0.01:
            add("OK", f"value {value:.2f} equals the items total. Tax and shipping are sent apart.")
        elif abs(value - (total + tax + ship)) <= 0.01:
            add("NOTE", f"value {value:.2f} is items plus tax and shipping. Google's reference leaves those out of value. "
                        "Either is workable if every platform uses the same definition.")
        else:
            add("WARN", f"value {value:.2f} does not match the items total {total:.2f}, "
                        f"nor items plus tax and shipping {total + tax + ship:.2f}. Find the gap.")
    print(f"{'Level':6} Finding")
    for level, msg in findings:
        print(f"{level:6} {msg}")
    errors = sum(1 for f in findings if f[0] == "ERROR")
    warns = sum(1 for f in findings if f[0] == "WARN")
    print()
    print(f"Items               {len(items)}")
    print(f"Errors and warnings {errors} and {warns}")
    print("Verdict             " + ("Fix the errors. This purchase would be lost or wrong in GA4." if errors
          else "Review the warnings before launch." if warns else "The payload is sound."))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
