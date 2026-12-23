#!/usr/bin/env python3
"""Work out step rates and the biggest leak in a funnel, and compare two funnels.

Usage
    python funnel.py --steps "Product page=12400" "Add to cart=1860" "Checkout=930" "Purchase=412"
    python funnel.py --label Desktop --steps "Cart=900" "Checkout=540" "Purchase=324" \
                     --compare-label Phone --compare "Cart=2100" "Checkout=1050" "Purchase=420"

Counts are people or sessions that reached each step, in order. Standard library only.
"""
import argparse
import math
import sys


def parse(items):
    steps = []
    for item in items:
        if "=" not in item:
            raise ValueError(f'"{item}" needs the form Name=count')
        name, _, count = item.rpartition("=")
        number = float(count.replace(",", "").strip())
        if number < 0 or number != int(number):
            raise ValueError(f'"{item}" needs a whole number that is zero or more')
        steps.append((name.strip(), int(number)))
    if len(steps) < 2:
        raise ValueError("Give at least two steps")
    return steps


def p_value(x1, n1, x2, n2):
    """Two sided test for the gap between two rates."""
    if not n1 or not n2:
        return None
    pooled = (x1 + x2) / (n1 + n2)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    if se == 0:
        return None
    z = (x1 / n1 - x2 / n2) / se
    return math.erfc(abs(z) / math.sqrt(2))


def pct(part, whole):
    return f"{100 * part / whole:.1f}%" if whole else "n/a"


def show(label, steps):
    first = steps[0][1]
    print(f"{label}")
    print(f"  {'Step':24} {'Count':>10} {'From previous':>14} {'From first':>11} {'Lost here':>10}")
    worst_count, worst_rate, warnings = None, None, []
    for i, (name, count) in enumerate(steps):
        if i == 0:
            print(f"  {name[:24]:24} {count:>10,}")
            continue
        before_name, before = steps[i - 1]
        lost = before - count
        print(f"  {name[:24]:24} {count:>10,} {pct(count, before):>14} {pct(count, first):>11} {lost:>10,}")
        if count > before:
            warnings.append(f"{name} has more than {before_name}. The funnel is open or a step is not tracked on every path.")
            continue
        if worst_count is None or lost > worst_count[2]:
            worst_count = (before_name, name, lost)
        rate_lost = lost / before if before else 0
        if worst_rate is None or rate_lost > worst_rate[2]:
            worst_rate = (before_name, name, rate_lost)
    print(f"  Overall                  {pct(steps[-1][1], first)} of {steps[0][0]} reach {steps[-1][0]}")
    if worst_count:
        print(f"  Biggest loss by count    {worst_count[0]} to {worst_count[1]}, {worst_count[2]:,} lost")
    if worst_rate:
        print(f"  Biggest loss by rate     {worst_rate[0]} to {worst_rate[1]}, {100 * worst_rate[2]:.1f}% lost")
    for w in warnings:
        print(f"  Check                    {w}")


def main():
    parser = argparse.ArgumentParser(description="Funnel step rates, the biggest leak and a comparison of two funnels.")
    parser.add_argument("--steps", nargs="+", required=True, metavar="NAME=COUNT")
    parser.add_argument("--label", default="Funnel")
    parser.add_argument("--compare", nargs="+", metavar="NAME=COUNT")
    parser.add_argument("--compare-label", default="Comparison")
    args = parser.parse_args()
    try:
        a = parse(args.steps)
        b = parse(args.compare) if args.compare else None
    except ValueError as err:
        print(f"Input problem. {err}")
        return 2
    show(args.label, a)
    if not b:
        return 0
    print()
    show(args.compare_label, b)
    if len(a) != len(b):
        print("\nThe two funnels have a different number of steps, so the step rates are not compared.")
        return 0
    print()
    print(f"Step rate, {args.label} against {args.compare_label}")
    print(f"  {'Step':34} {args.label[:10]:>10} {args.compare_label[:10]:>10} {'Gap':>9}  Reading")
    for i in range(1, len(a)):
        n1, x1, n2, x2 = a[i - 1][1], a[i][1], b[i - 1][1], b[i][1]
        if not n1 or not n2 or x1 > n1 or x2 > n2:
            print(f"  {(a[i - 1][0] + ' to ' + a[i][0])[:34]:34} {'n/a':>10} {'n/a':>10} {'n/a':>9}  Counts do not allow a comparison")
            continue
        gap = 100 * (x2 / n2 - x1 / n1)
        p = p_value(x1, n1, x2, n2)
        if p is None:
            reading = "Not tested"
        elif p < 0.0001:
            reading = "Real gap, p under 0.0001"
        elif p < 0.05:
            reading = "Real gap, p %.4f" % p
        else:
            reading = "Could be noise, p %.2f" % p
        print(f"  {(a[i - 1][0] + ' to ' + a[i][0])[:34]:34} {pct(x1, n1):>10} {pct(x2, n2):>10} {gap:>+8.1f}p  {reading}")
    print("  Gap is in percentage points. A real gap passed a two sided test at 95 percent confidence.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
