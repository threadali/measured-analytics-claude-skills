#!/usr/bin/env python3
"""Compare the orders your store or CRM recorded with the purchases analytics recorded.

Usage
    python reconcile_orders.py --backend orders.csv --analytics ga4.csv
    python reconcile_orders.py --backend orders.csv --analytics ga4.csv --by payment_method
    python reconcile_orders.py --backend orders.csv --analytics ga4.csv \
        --backend-id "Order ID" --backend-value Total --analytics-id "Transaction ID" --analytics-value Revenue

Both files are CSV exports for the same dates. Each needs an order id column, and a
value column if you want revenue compared. --by names a backend column, such as
payment method or device, and shows where the missing orders pile up.
Standard library only.
"""
import argparse
import csv
import sys
from collections import Counter


def norm_id(text):
    return str(text or "").strip().lstrip("#").strip().lower()


def money(text):
    t = str(text or "").strip()
    for sign in ("$", "USD", "EUR", "GBP", " "):
        t = t.replace(sign, "")
    if "," in t and "." in t:
        t = t.replace(",", "") if t.rfind(".") > t.rfind(",") else t.replace(".", "").replace(",", ".")
    elif "," in t:
        head, _, tail = t.rpartition(",")
        t = head.replace(",", "") + "." + tail if len(tail) in (1, 2) else t.replace(",", "")
    return float(t) if t else 0.0


def load(path, id_col, value_col, by_col=None):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh)]
    if not rows:
        raise ValueError(f"{path} has no rows")
    if id_col not in rows[0]:
        raise ValueError(f'{path} has no column "{id_col}". Columns are {", ".join(rows[0])}')
    if by_col and by_col not in rows[0]:
        raise ValueError(f'{path} has no column "{by_col}". Columns are {", ".join(rows[0])}')
    has_value = value_col in rows[0]
    out, groups = [], {}
    for r in rows:
        if norm_id(r[id_col]):
            out.append((norm_id(r[id_col]), money(r[value_col]) if has_value else None))
            if by_col:
                groups[norm_id(r[id_col])] = r[by_col] or "(blank)"
    return out, has_value, groups


def sample(ids, limit=8):
    ids = sorted(ids)
    return ", ".join(ids[:limit]) + (f" and {len(ids) - limit} more" if len(ids) > limit else "")


def main():
    parser = argparse.ArgumentParser(description="Compare backend orders with analytics purchases by order id.")
    parser.add_argument("--backend", required=True, help="orders export from the store, CRM or database")
    parser.add_argument("--analytics", required=True, help="transactions export from GA4 or another analytics tool")
    parser.add_argument("--id", default="transaction_id", help="id column name used in both files")
    parser.add_argument("--value", default="revenue", help="value column name used in both files")
    parser.add_argument("--backend-id")
    parser.add_argument("--backend-value")
    parser.add_argument("--analytics-id")
    parser.add_argument("--analytics-value")
    parser.add_argument("--by", help="backend column to split the missing orders by")
    parser.add_argument("--tolerance", type=float, default=0.01, help="value gap that still counts as equal")
    parser.add_argument("--ok-rate", type=float, default=0.90, help="capture rate treated as acceptable")
    args = parser.parse_args()
    try:
        back, back_val, groups = load(args.backend, args.backend_id or args.id, args.backend_value or args.value, args.by)
        ana, ana_val, _ = load(args.analytics, args.analytics_id or args.id, args.analytics_value or args.value)
    except (OSError, ValueError) as err:
        print(f"Input problem. {err}")
        return 2
    back_map = {}
    for i, v in back:
        back_map[i] = (back_map.get(i) or 0.0) + (v or 0.0)
    ana_count = Counter(i for i, _ in ana)
    ana_first = {}
    for i, v in ana:
        ana_first.setdefault(i, v or 0.0)
    matched = set(back_map) & set(ana_first)
    missing = set(back_map) - set(ana_first)
    extra = set(ana_first) - set(back_map)
    dupes = {i: c for i, c in ana_count.items() if c > 1}
    values = back_val and ana_val
    rate = len(matched) / len(back_map)
    print(f"Backend orders               {len(back_map):,}" + (f"   value {sum(back_map.values()):,.2f}" if back_val else ""))
    print(f"Analytics rows               {len(ana):,}, {len(ana_first):,} different ids"
          + (f"   value {sum(v or 0 for _, v in ana):,.2f}" if ana_val else ""))
    print(f"Matched by id                {len(matched):,}   capture rate {100 * rate:.1f}% of backend orders")
    print(f"Missing from analytics       {len(missing):,}" + (f"   value {sum(back_map[i] for i in missing):,.2f}" if back_val else ""))
    print(f"In analytics, not backend    {len(extra):,}" + (f"   value {sum(ana_first[i] for i in extra):,.2f}" if ana_val else ""))
    extra_rows = sum(c - 1 for c in dupes.values())
    print(f"Counted more than once       {len(dupes):,} ids, {extra_rows:,} extra rows")
    differ = []
    if values:
        differ = [i for i in matched if abs(back_map[i] - ana_first[i]) > args.tolerance]
        gap = sum(ana_first[i] - back_map[i] for i in differ)
        print(f"Value differs on a match     {len(differ):,} orders, analytics minus backend {gap:+,.2f}")
    print()
    if missing:
        print(f"Missing ids                  {sample(missing)}")
    if extra:
        print(f"Extra ids                    {sample(extra)}")
    if dupes:
        print(f"Repeated ids                 {sample(dupes)}")
    if differ:
        print(f"Value gap ids                {sample(differ)}")
    if args.by:
        print()
        print(f"Missing orders by {args.by}")
        print(f"  {args.by[:22]:22} {'Orders':>8} {'Missing':>8} {'Missing rate':>13}")
        names = sorted(set(groups.values()), key=lambda g: -sum(1 for i in missing if groups[i] == g))
        for g in names:
            total = sum(1 for i in back_map if groups[i] == g)
            gone = sum(1 for i in missing if groups[i] == g)
            print(f"  {g[:22]:22} {total:>8,} {gone:>8,} {100 * gone / total:>12.1f}%")
    print()
    steps = []
    if dupes:
        steps.append("Stop the purchase event firing again on reload or on a second tag.")
    if extra:
        steps.append("Check the extra ids for test orders, another store or a different date cut off.")
    if rate < args.ok_rate:
        steps.append("Look at the missing orders by payment method, device and browser to find the pattern.")
    if differ:
        steps.append("Agree one definition of value. Tax, shipping, discounts and currency are the usual gaps.")
    if rate >= args.ok_rate and not dupes and not extra and not differ:
        print(f"Verdict                      Analytics caught {100 * rate:.1f}% of orders with no repeats. That is above the")
        print(f"                             working line of {100 * args.ok_rate:.0f}%. Treat the backend as the record of revenue.")
    else:
        print(f"Verdict                      Capture rate {100 * rate:.1f}% against a working line of {100 * args.ok_rate:.0f}%. Next steps")
        for n, s in enumerate(steps, start=1):
            print(f"                             {n}. {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
