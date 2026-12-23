#!/usr/bin/env python3
"""Compare the latest period with the one before it and with the same days a year earlier.

Usage
    python compare_periods.py daily.csv --days 28
    python compare_periods.py daily.csv --days 28 --end 2026-11-29 --ratio leads/sessions
    python compare_periods.py --current sessions=30952 leads=711 --previous sessions=28918 leads=686 \
                              --last-year sessions=25178 leads=589 --ratio leads/sessions

The CSV has a "date" column (2026-11-29 or 20261129) and one number column for each
metric, one row for each day. When you only have period totals, type them in with
--current and --previous and no file is needed. Rates are worked out from the period
totals, never by averaging daily rates. Standard library only.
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


def typed(items):
    out = {}
    for item in items or []:
        name, _, value = item.rpartition("=")
        if not name:
            raise ValueError(f'"{item}" needs the form name=number.')
        out[name.strip()] = number(value)
    return out


def fmt(x):
    return f"{x:,.0f}" if abs(x) >= 100 or x == int(x) else f"{x:,.2f}"


def change(now, then):
    return "n/a" if then == 0 else f"{100 * (now - then) / then:+.1f}%"


def from_file(args, notes):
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
        row = data.setdefault(to_date(r["date"]), {m: 0.0 for m in metrics})
        for m in metrics:
            row[m] += number(r[m])
    end = to_date(args.end) if args.end else max(data)
    days = args.days

    def window(last):
        first = last - datetime.timedelta(days=days - 1)
        picked = [v for d, v in data.items() if first <= d <= last]
        return first, last, len(picked), {m: sum(v[m] for v in picked) for m in metrics}

    cur = window(end)
    prev = window(end - datetime.timedelta(days=days))
    year = window(end - datetime.timedelta(days=364))
    print(f"Current period        {cur[0]} to {cur[1]}, {cur[2]} of {days} days with data")
    print(f"Previous period       {prev[0]} to {prev[1]}, {prev[2]} of {days} days with data")
    print(f"Same days last year   {year[0]} to {year[1]}, {year[2]} of {days} days with data (364 days back, weekdays line up)")
    if days % 7:
        notes.append(f"{days} days is not whole weeks, so the two periods hold a different mix of weekdays.")
    if cur[2] < days:
        notes.append("The current period has missing days. Totals are low for that reason alone.")
    if prev[2] < days:
        notes.append("The previous period is incomplete, so that comparison is left out.")
    if year[2] < days:
        notes.append("Last year is incomplete in this file, so that comparison is left out.")
    return metrics, cur[3], prev[3] if prev[2] == days else None, year[3] if year[2] == days else None


def from_typed(args, notes):
    cur, prev, year = typed(args.current), typed(args.previous), typed(args.last_year)
    if not cur or not prev:
        raise ValueError("Typed totals need both --current and --previous.")
    metrics = [m for m in cur if m in prev]
    if not metrics:
        raise ValueError("--current and --previous share no metric names.")
    print("Totals were typed in. Check that each period covers the same number of days and the same weekdays.")
    if year and any(m not in year for m in metrics):
        notes.append("Last year is missing some metrics, so those cells show n/a.")
    return metrics, cur, prev, year or None


def main():
    parser = argparse.ArgumentParser(description="Period over period and year over year comparison.")
    parser.add_argument("file", nargs="?")
    parser.add_argument("--days", type=int, default=28, help="length of each period, best in whole weeks")
    parser.add_argument("--end", help="last day of the current period, default is the last date in the file")
    parser.add_argument("--metrics", help="comma separated column names, default is every number column")
    parser.add_argument("--current", nargs="+", metavar="NAME=NUMBER", help="typed totals for the current period")
    parser.add_argument("--previous", nargs="+", metavar="NAME=NUMBER", help="typed totals for the previous period")
    parser.add_argument("--last-year", nargs="+", metavar="NAME=NUMBER", help="typed totals for the same days last year")
    parser.add_argument("--ratio", action="append", default=[], metavar="A/B",
                        help="a rate from two metrics, such as leads/sessions. Can be given more than once")
    parser.add_argument("--min-base", type=float, default=100,
                        help="below this earlier total a percent change is flagged as a small base")
    args = parser.parse_args()
    notes = []
    try:
        if args.file:
            metrics, cur, prev, year = from_file(args, notes)
        elif args.current:
            metrics, cur, prev, year = from_typed(args, notes)
        else:
            raise ValueError("Give a CSV file, or type totals with --current and --previous.")
        ratios = []
        for item in args.ratio:
            top, _, bottom = item.partition("/")
            if top not in metrics or bottom not in metrics:
                raise ValueError(f'--ratio {item} needs two of these metrics, {", ".join(metrics)}.')
            ratios.append((top, bottom))
    except (OSError, ValueError) as err:
        print(f"Input problem. {err}")
        return 2
    print()
    print(f"{'Metric':22} {'Current':>12} {'Previous':>12} {'Change':>9} {'Last year':>12} {'Change':>9}")

    def line(name, now, before, last, show):
        p = (show(before), change(now, before)) if before is not None else ("n/a", "n/a")
        y = (show(last), change(now, last)) if last is not None else ("n/a", "n/a")
        print(f"{name[:22]:22} {show(now):>12} {p[0]:>12} {p[1]:>9} {y[0]:>12} {y[1]:>9}")

    def get(period, m):
        return None if period is None or m not in period else period[m]

    for m in metrics:
        before = get(prev, m)
        line(m, cur[m], before, get(year, m), fmt)
        if before is not None and 0 < before < args.min_base:
            notes.append(f"{m} started from {fmt(before)}. Report the count change {cur[m] - before:+,.0f}, not only the percent.")
    for top, bottom in ratios:
        def rate(period):
            if period is None or top not in period or not period.get(bottom):
                return None
            return period[top] / period[bottom]
        now, before = rate(cur) or 0.0, rate(prev)
        line(f"{top} per {bottom}", now, before, rate(year), lambda x: f"{100 * x:.2f}%")
        if before is not None:
            notes.append(f"{top} per {bottom} moved {100 * (now - before):+.2f} percentage points against the previous period.")
    if notes:
        print()
        for n in notes:
            print(f"Note                  {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
