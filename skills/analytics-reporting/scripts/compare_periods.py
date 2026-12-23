#!/usr/bin/env python3
"""Compare the latest period with the one before it and with the same days a year earlier.

Usage
    python compare_periods.py daily.csv --days 28
    python compare_periods.py daily.csv --days 28 --end 2026-11-29 --ratio leads/sessions

The CSV has a "date" column (2026-11-29 or 20261129) and one number column for each
metric, one row for each day. Rates are worked out from the period totals, never by
averaging daily rates. Standard library only.
"""
import argparse
import csv
import datetime
import sys


def to_date(text):
    t = text.strip()
    for fmt in ("%Y-%m-%d", "%Y%m%d", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.datetime.strptime(t, fmt).date()
        except ValueError:
            pass
    raise ValueError(f'"{text}" is not a date this script reads. Use 2026-11-29.')


def number(text):
    t = str(text or "").replace(",", "").replace(" ", "")
    return float(t) if t else 0.0


def window(data, end, days):
    start = end - datetime.timedelta(days=days - 1)
    picked = {d: v for d, v in data.items() if start <= d <= end}
    return start, end, picked


def total(picked, metric):
    return sum(v[metric] for v in picked.values())


def fmt(x):
    return f"{x:,.0f}" if abs(x) >= 100 or x == int(x) else f"{x:,.2f}"


def change(now, then):
    if then == 0:
        return "n/a"
    return f"{100 * (now - then) / then:+.1f}%"


def main():
    parser = argparse.ArgumentParser(description="Period over period and year over year comparison from daily rows.")
    parser.add_argument("file")
    parser.add_argument("--days", type=int, default=28, help="length of each period, best in whole weeks")
    parser.add_argument("--end", help="last day of the current period, default is the last date in the file")
    parser.add_argument("--metrics", help="comma separated column names, default is every number column")
    parser.add_argument("--ratio", action="append", default=[], metavar="A/B",
                        help="a rate from two columns, such as leads/sessions. Can be given more than once")
    parser.add_argument("--min-base", type=float, default=100,
                        help="below this earlier total a percent change is flagged as a small base")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as fh:
            raw = [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh)]
        if not raw or "date" not in raw[0]:
            raise ValueError('The CSV needs a column named "date".')
        metrics = [m.strip() for m in args.metrics.split(",")] if args.metrics else [c for c in raw[0] if c != "date"]
        for m in metrics:
            if m not in raw[0]:
                raise ValueError(f'No column "{m}". Columns are {", ".join(raw[0])}.')
        data = {}
        for r in raw:
            day = to_date(r["date"])
            row = data.setdefault(day, {m: 0.0 for m in metrics})
            for m in metrics:
                row[m] += number(r[m])
        end = to_date(args.end) if args.end else max(data)
        ratios = []
        for item in args.ratio:
            top, _, bottom = item.partition("/")
            if top not in metrics or bottom not in metrics:
                raise ValueError(f'--ratio {item} needs two of these columns, {", ".join(metrics)}.')
            ratios.append((top, bottom))
    except (OSError, ValueError) as err:
        print(f"Input problem. {err}")
        return 2
    days = args.days
    cur = window(data, end, days)
    prev = window(data, end - datetime.timedelta(days=days), days)
    year = window(data, end - datetime.timedelta(days=364), days)
    print(f"Current period        {cur[0]} to {cur[1]}, {len(cur[2])} of {days} days with data")
    print(f"Previous period       {prev[0]} to {prev[1]}, {len(prev[2])} of {days} days with data")
    print(f"Same days last year   {year[0]} to {year[1]}, {len(year[2])} of {days} days with data (364 days back, weekdays line up)")
    notes = []
    if days % 7:
        notes.append(f"{days} days is not whole weeks, so the two periods hold a different mix of weekdays.")
    if len(cur[2]) < days:
        notes.append("The current period has missing days. Totals are low for that reason alone.")
    has_prev, has_year = len(prev[2]) == days, len(year[2]) == days
    if not has_prev:
        notes.append("The previous period is incomplete, so that comparison is left out.")
    if not has_year:
        notes.append("Last year is incomplete in this file, so that comparison is left out.")
    print()
    print(f"{'Metric':22} {'Current':>12} {'Previous':>12} {'Change':>9} {'Last year':>12} {'Change':>9}")
    def line(name, now, before, last, is_rate=False):
        show = (lambda x: f"{100 * x:.2f}%") if is_rate else fmt
        p = (show(before), change(now, before)) if has_prev else ("n/a", "n/a")
        y = (show(last), change(now, last)) if has_year else ("n/a", "n/a")
        print(f"{name[:22]:22} {show(now):>12} {p[0]:>12} {p[1]:>9} {y[0]:>12} {y[1]:>9}")
    for m in metrics:
        now, before, last = total(cur[2], m), total(prev[2], m), total(year[2], m)
        line(m, now, before, last)
        if has_prev and 0 < before < args.min_base:
            notes.append(f"{m} started from {fmt(before)}. Report the count change {now - before:+,.0f}, not only the percent.")
    for top, bottom in ratios:
        def rate(w):
            b = total(w[2], bottom)
            return total(w[2], top) / b if b else 0.0
        line(f"{top} per {bottom}", rate(cur), rate(prev), rate(year), is_rate=True)
        if has_prev:
            notes.append(f"{top} per {bottom} moved {100 * (rate(cur) - rate(prev)):+.2f} percentage points against the previous period.")
    if notes:
        print()
        for n in notes:
            print(f"Note                  {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
