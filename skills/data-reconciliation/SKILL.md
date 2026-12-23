---
name: data-reconciliation
description: Explain why two systems report different numbers for the same thing and decide which one to use, covering GA4 against the store or CRM, GA4 against Google Ads or Meta, ad clicks against sessions, Search Console against GA4 and the GA4 interface against BigQuery, with a script that matches orders by id and shows what is missing, doubled or valued differently. Use when asked why GA4 does not match Shopify, the backend, the CRM, Google Ads, Meta or Search Console, why revenue or conversions differ between tools, which number is right, what gap is normal, or to reconcile analytics orders with real orders.
metadata:
  version: 1.0.0
---

# Data reconciliation

Two tools never agree, and they are not supposed to. Each counts different people, on different dates, by different rules. The job is to line the definitions up, explain the gap that remains and name one system of record for each number.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The two numbers that disagree, with the tool, the report and the dates for each.
2. What the number is used for. A board report, ad bidding, a commission payment.
3. What can be exported. Order or lead lists with ids from both sides are best.
4. Changes in the period. A banner, a checkout change, a new payment method.

## The method
1. **Align before comparing.** Work down the alignment table until both numbers mean the same thing.
2. **Check the direction.** The expected gaps table says which side is normally higher. A gap in the wrong direction is a fault, not a difference.
3. **Match record by record** when both sides can export ids. The script does this for orders. Run it, do not compare two lists by eye.
4. **Find the pattern in what is missing.** By payment method, device, browser, country or day.
5. **Build the bridge.** Start at the record number and subtract each explained cause until you reach the other number. What is left over is the finding.
6. **Name the system of record** for each number and write it down.
7. **Watch the gap, not the numbers.** A steady gap is a known difference. A gap that moves is a new fault.

## Align before comparing
| Check | Question |
|---|---|
| Dates and time zone | Same days, same time zone, and is the order dated at purchase or at payment |
| What counts | Orders or items, with test orders, cancelled orders and refunds in or out |
| Value | With tax, shipping and discounts or without, and in which currency |
| Where it came from | Web only, or also phone orders, shop sales, the app and renewals |
| Who is counted | Everyone, or only visitors who accepted cookies |
| Date of credit | The day of the sale, or the day of the ad click that led to it |

## Expected gaps
| Pair | Normally | Why |
|---|---|---|
| GA4 orders against the store | GA4 lower | Declined cookies, blockers, buyers who never return from the payment page, orders taken off the site |
| Ad platform conversions against GA4 | Platform higher | The platform also credits ad views and other devices, and dates the sale to the click |
| All ad platforms added up against the store | The sum higher | Each platform claims the same sale |
| Ad clicks against GA4 sessions | Clicks higher | Visitors leave before the tag loads, decline cookies or click twice |
| Search Console clicks against GA4 organic sessions | Either way | Search Console counts Google clicks only and needs no consent. GA4 counts every search engine and needs the tag to run |
| GA4 interface against the BigQuery export | Interface a little different | The interface estimates user counts and can add modelled data. The export is raw |
| CRM leads against GA4 leads | Either way | The CRM has phone and email leads and removes spam. GA4 has every form send that was tracked |

## The order matcher
Export orders from the store and transactions from GA4 for the same dates and run this from the skill's folder. Sample files are in `assets`.

```
$ python scripts/reconcile_orders.py --backend assets/sample-backend-orders.csv --analytics assets/sample-ga4-transactions.csv --by payment_method
Backend orders               60   value 8,891.93
Analytics rows               52, 50 different ids   value 7,595.82
Matched by id                49   capture rate 81.7% of backend orders
Missing from analytics       11   value 1,630.89
In analytics, not backend    1   value 1.00
Counted more than once       2 ids, 2 extra rows
Value differs on a match     3 orders, analytics minus backend -82.53

Missing ids                  1006, 1025, 1030, 1032, 1034, 1044, 1045, 1047 and 3 more
Extra ids                    test-001
Repeated ids                 1012, 1038
Value gap ids                1007, 1023, 1041

Missing orders by payment_method
  payment_method           Orders  Missing  Missing rate
  paypal                       10        8         80.0%
  card                         36        3          8.3%
  klarna                       14        0          0.0%

Verdict                      Capture rate 81.7% against a working line of 90%. Next steps
                             1. Stop the purchase event firing again on reload or on a second tag.
                             2. Check the extra ids for test orders, another store or a different date cut off.
                             3. Look at the missing orders by payment method, device and browser to find the pattern.
                             4. Agree one definition of value. Tax, shipping, discounts and currency are the usual gaps.
```

Use `python3` where `python` is not found. Column names differ between tools, so the script takes `--backend-id`, `--backend-value`, `--analytics-id` and `--analytics-value`.

How to read this run. Eight of ten orders paid through one provider never reached GA4, while card orders are almost complete. Buyers are not returning from that provider's page to the confirmation page. That one fault explains most of the gap. The repeats and the three value gaps are separate, smaller faults.

## The bridge
Write the explanation as a bridge the owner can follow.

| Line | Orders |
|---|---|
| Store orders | 60 |
| Lost on the payment redirect | minus 8 |
| Lost to consent and blockers | minus 3 |
| Orders GA4 should hold | 49 |
| Counted twice | plus 2 |
| Test order | plus 1 |
| Rows in GA4 | 52 |

## System of record
| Number | Record | Use the other tools for |
|---|---|---|
| Orders, revenue, refunds | The store or finance system | Nothing. This is the number |
| Leads and their quality | The CRM | Nothing. This is the number |
| Where visits and sales came from | GA4 | Shares and trends, applied to the record's totals |
| Results inside one ad platform | That platform | Comparing ads and audiences within it |
| Google search demand | Search Console | Queries and pages |

## Rules that matter
- Never average two tools to get a third number.
- Never report the bigger number because it is bigger.
- A normal gap has a known cause and a steady size. Write both down.
- When the gap is in the wrong direction, stop and find the fault before any report goes out.
- The line of 90 percent in the script is a working line to start from. Set your own once the steady gap is known.

## Output format
1. The two numbers, the gap and whether its direction is the expected one.
2. The alignment checks, each marked done, differs or not checked.
3. The matcher output when ids were available.
4. The bridge from one number to the other, with the unexplained remainder.
5. The faults to fix, in order of size.
6. The system of record for each number.
7. The gap to expect from now on and when to check it again.

## Related skills
`ecommerce-tracking` (fix the purchase event), `tracking-debugging`, `attribution-analysis` (platform claims against real sales), `ga4-audit`, `consent-mode`, `ga4-bigquery`.

## Limits
Say which numbers were exported and which were read off a screen. Without ids on both sides the gap can be explained only in outline. Consent and blocker losses are inferred from what remains unless the banner's own decline rate is known.
