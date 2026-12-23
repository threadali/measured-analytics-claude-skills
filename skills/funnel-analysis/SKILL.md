---
name: funnel-analysis
description: Analyse a conversion funnel from step counts, find the step that loses the most people by count and by rate, compare two segments such as phone and desktop with a significance check, and size what fixing the leak could be worth, with a script that does the sums. Use when asked for funnel analysis, where users drop off, checkout or signup funnel drop off, how to read a GA4 funnel exploration, which step to fix first, why one device or channel converts worse, or to work out step conversion rates from a list of counts. Use it whenever funnel counts are shared, even when the sums look easy to do by hand, because it runs the funnel script and its significance check.
metadata:
  version: 1.0.0
---

# Funnel analysis

A funnel shows where people stop. Read by eye it misleads, because the step with the worst rate is often not the step losing the most people. This skill works the numbers out, compares segments fairly and says which leak to look at first.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The funnel. Its steps in order and the final action that counts.
2. The counts for each step, what they count and for which dates.
3. The segments worth comparing. Device, channel, new against returning.
4. Whether the step events are known to be tracked correctly.

## The method
1. **Fix the definition.** People or sessions, the period, and whether a person must pass every step in order.
2. **Check the counts are plausible.** A step with more people than the one before it means the funnel is open or a step is not tracked on every path.
3. **Run the script**, even when the sums look easy. Read the loss by count and the loss by rate. They often point at different steps.
4. **Compare segments.** Run both funnels through the script and read which step gaps are real.
5. **Rule out tracking.** A cliff at one step in one browser is usually a broken event, not a broken page.
6. **Size the prize.** What the weaker segment would gain at the stronger segment's step rate. An upper bound, not a forecast.
7. **Say where to look.** The page, form or step behind the leak, and what evidence to collect next.

## Closed or open
| Type | Counts | Use when |
|---|---|---|
| Closed | Only people who entered at the first step and went through in order | You want step rates that mean something |
| Open | Anyone who did each step, wherever they entered | You want raw volume at each step |

Step rates from an open funnel can exceed 100 percent. Use a closed funnel for drop off questions.

## The script
Run it from the skill's folder.

```
$ python scripts/funnel.py --steps "Product page=12400" "Add to cart=1860" "Checkout=930" "Purchase=412"
Funnel
  Step                          Count  From previous  From first  Lost here
  Product page                 12,400
  Add to cart                   1,860          15.0%       15.0%     10,540
  Checkout                        930          50.0%        7.5%        930
  Purchase                        412          44.3%        3.3%        518
  Overall                  3.3% of Product page reach Purchase
  Biggest loss by count    Product page to Add to cart, 10,540 lost
  Biggest loss by rate     Product page to Add to cart, 85.0% lost
```

Two segments side by side.

```
$ python scripts/funnel.py --label Desktop --steps "Cart=900" "Checkout=540" "Purchase=324" --compare-label Phone --compare "Cart=2100" "Checkout=1050" "Purchase=420"
Desktop
  Step                          Count  From previous  From first  Lost here
  Cart                            900
  Checkout                        540          60.0%       60.0%        360
  Purchase                        324          60.0%       36.0%        216
  Overall                  36.0% of Cart reach Purchase
  Biggest loss by count    Cart to Checkout, 360 lost
  Biggest loss by rate     Cart to Checkout, 40.0% lost

Phone
  Step                          Count  From previous  From first  Lost here
  Cart                          2,100
  Checkout                      1,050          50.0%       50.0%      1,050
  Purchase                        420          40.0%       20.0%        630
  Overall                  20.0% of Cart reach Purchase
  Biggest loss by count    Cart to Checkout, 1,050 lost
  Biggest loss by rate     Checkout to Purchase, 60.0% lost

Step rate, Desktop against Phone
  Step                                  Desktop      Phone       Gap  Reading
  Cart to Checkout                        60.0%      50.0%    -10.0p  Real gap, p under 0.0001
  Checkout to Purchase                    60.0%      40.0%    -20.0p  Real gap, p under 0.0001
  Gap is in percentage points. A real gap passed a two sided test at 95 percent confidence.
```

Use `python3` where `python` is not found.

How to read the second run. Phone loses more at both steps and both gaps are real. The larger gap is at payment. If phone buyers completed checkout at the desktop rate, 1,050 checkouts would give 630 orders in place of 420. That is 210 more orders in the period as an upper bound, and it says the phone payment step is the first place to look.

## Reading a step
| What you see | Look at |
|---|---|
| Large loss at the first step | Whether the traffic matches the page. Many visitors were never buyers |
| Loss at add to cart | Price, delivery cost and stock shown on the product page |
| Loss between cart and checkout | Surprise costs, forced account creation |
| Loss at payment | Payment methods offered, errors, the redirect to a provider, phone layout |
| Loss at a form step | The fields on that step and its error messages |
| A cliff in one browser or device only | The step's tracking and the page in that browser, before anything else |

## Rules that matter
- Never average step rates across segments. Add the counts, then divide.
- A low rate at the top of a funnel is normal. The count lost there is large and the fix is rarely on that page.
- Compare segments over the same dates.
- A gap marked as possible noise is not a finding. Collect more data or leave it.
- The prize is an upper bound. No fix closes the whole gap.
- This skill finds the leak. Fixing the page is conversion work, and a test is the way to prove a fix.

## Output format
1. The funnel definition in two lines.
2. The script output.
3. The biggest loss by count and by rate, and which one matters here.
4. The segment comparison with real gaps marked.
5. The prize as an upper bound, with the sum shown.
6. Where to look next and what evidence to collect.
7. What was not checked, including the tracking of each step.

## Related skills
`ecommerce-tracking` (the step events), `tracking-debugging` (when a step looks broken), `traffic-drop-analysis` (when the whole funnel shrank), `ga4-bigquery` (build a funnel from raw events), `analytics-reporting`.

## Limits
Say what the counts are and where they came from. The comparison tests the gap between two rates at one step. It does not account for testing many segments at once, so treat one surprising segment among many as a lead to check. The script reads counts. It cannot tell why people left.
