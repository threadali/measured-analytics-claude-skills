#!/usr/bin/env python3
"""Show which segments explain a change between two periods.

Usage
    python change_breakdown.py channels.csv
    python change_breakdown.py pages.csv --segment-col page --before-col last_month --after-col this_month
    python change_breakdown.py --rows "Organic Search=18240,11310" "Paid Search=6120,6045" "Direct=5310,5488"

The CSV has one row for each segment (channel, device, country, landing page)
with its number before and after. With --rows the numbers are typed in as
Name=before,after and no file is needed. Standard library only.
"""
import argparse
import csv
import sys


def number(text):
    return float(str(text).replace(",", "").replace(" ", "") or 0)


def main():
    parser = argparse.ArgumentParser(description="Which segments explain a change between two periods.")
    parser.add_argument("file", nargs="?")
    parser.add_argument("--rows", nargs="+", metavar="NAME=BEFORE,AFTER",
                        help="segments typed in directly, in place of a file")
    parser.add_argument("--segment-col", default="segment")
    parser.add_argument("--before-col", default="before")
    parser.add_argument("--after-col", default="after")
    parser.add_argument("--min-base", type=float, default=100,
                        help="below this starting number a percent change is flagged as a small base")
    args = parser.parse_args()
    rows, raw = [], []
    if args.rows:
        for item in args.rows:
            name, _, pair = item.rpartition("=")
            parts = pair.replace(" ", "").split(",") if name else []
            try:
                if len(parts) != 2:
                    raise ValueError
                rows.append((name.strip(), float(parts[0]), float(parts[1])))
            except ValueError:
                print(f'Input problem. "{item}" needs the form Name=before,after with no commas inside the numbers.')
                return 2
    elif args.file:
        try:
            with open(args.file, encoding="utf-8-sig", newline="") as fh:
                raw = list(csv.DictReader(fh))
        except OSError as err:
            print(f"Cannot read {args.file}: {err}")
            return 2
    else:
        print("Give a CSV file or use --rows.")
        return 2
    for line, r in enumerate(raw, start=2):
        r = {(k or "").strip(): (v or "").strip() for k, v in r.items()}
        try:
            rows.append((r[args.segment_col], number(r[args.before_col]), number(r[args.after_col])))
        except KeyError as err:
            print(f"Column {err} not found. Columns are {', '.join(r)}.")
            return 2
        except ValueError:
            print(f"Row {line} has a value that is not a number.")
            return 2
    if not rows:
        print("No rows found.")
        return 2
    before = sum(r[1] for r in rows)
    after = sum(r[2] for r in rows)
    change = after - before
    total_pct = 100 * change / before if before else 0.0
    print(f"Total before        {before:,.0f}")
    print(f"Total after         {after:,.0f}")
    print(f"Change              {change:+,.0f} ({total_pct:+.1f}%)")
    if change == 0:
        print("No net change. Segments may still have moved against each other, see below.")
    print()
    print(f"{'Segment':26} {'Before':>10} {'After':>10} {'Change':>10} {'Percent':>9} {'Share of change':>16}  Note")
    rows.sort(key=lambda r: abs(r[2] - r[1]), reverse=True)
    same_way = []
    for name, b, a in rows:
        d = a - b
        p = f"{100 * d / b:+.1f}%" if b else "new"
        share = f"{round(100 * d / change) + 0:.0f}%" if change else "n/a"
        notes = []
        if b < args.min_base:
            notes.append("small base, read the count not the percent")
        if change and d and (d > 0) != (change > 0):
            notes.append("moved the other way")
        elif d:
            same_way.append((name, d, 100 * d / b if b else None))
        print(f"{name[:26]:26} {b:>10,.0f} {a:>10,.0f} {d:>+10,.0f} {p:>9} {share:>16}  {', '.join(notes)}")
    if not change or not same_way:
        return 0
    gross = sum(d for _, d, _ in same_way)
    top_name, top_d, _ = same_way[0]
    top_share = top_d / gross
    word = "drop" if change < 0 else "rise"
    print()
    print(f"Largest mover       {top_name} is {100 * top_share:.0f}% of the gross {word}")
    if len(same_way) > 1:
        two = (same_way[0][1] + same_way[1][1]) / gross
        print(f"Top two movers      {same_way[0][0]} and {same_way[1][0]} are {100 * two:.0f}% of the gross {word}")
    sized = [(n, p) for n, d, p in same_way if p is not None]
    big = [r for r in rows if r[1] >= args.min_base]
    even = len(big) >= 3 and all(b and abs(100 * (a - b) / b - total_pct) <= 10 for _, b, a in big)
    if even:
        print(f"Reading             Every sizeable segment moved by about the same percent. Suspect tracking,")
        print(f"                    consent, seasonality or a site wide cause before blaming one channel.")
    elif top_share >= 0.6:
        print(f"Reading             Concentrated. Start with {top_name} and split it again by page, device or campaign.")
    else:
        print(f"Reading             Spread over several segments with different sizes. Split the top two again")
        print(f"                    by another dimension before naming a cause.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
