---
name: analytics-reporting
description: Write a weekly or monthly marketing performance report that leads with the conclusion, compares like for like periods, explains what drove each change, is honest about misses and ends with actions that have an owner and a date, with a script that works out period over period and year over year changes from daily data. Use when asked to write an analytics report, a monthly marketing or SEO report, a client report, a performance summary for a manager or board, to compare this month with last month or last year, to turn GA4 numbers into insights, or to explain what the numbers mean and what to do next. Use it whenever period totals or daily numbers are shared for a report, even when the percent changes look easy to do by hand, because it runs the comparison script.
metadata:
  version: 1.0.0
---

# Analytics reporting

A report is read by someone with five minutes who needs to know three things. Are we on track, why, and what happens next. Most reports answer with forty charts. This skill writes one page that a busy owner can act on, with every number worked out, not read off a screen.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. Who reads it and what they decide from it.
2. The goal for the period and the KPIs agreed in the measurement plan.
3. The data on hand, its dates and what changed in tracking or on the site in the period.
4. What was done in the period. Campaigns, pages, fixes.

## The method
1. **Fix the periods.** Whole weeks. The current period against the one before and against the same days last year.
2. **Work the numbers out** with the script, even when the sums look easy. Never by reading two screens and subtracting in your head.
3. **Sort each KPI** as ahead, on track or behind against its target or baseline.
4. **Explain the two or three changes that matter.** For each, what moved, where exactly, why, and how sure you are.
5. **Tie work to results** where the evidence allows, and say where it does not.
6. **Write the headline last.** One sentence a reader could repeat in a meeting.
7. **End with actions.** Each with an owner and a date.
8. **Add the data notes.** Tracking changes, missing days, anything that makes a comparison unfair.

## The script
Export one row for each day and run this from the skill's folder. A sample is in `assets/sample-daily.csv`.

```
$ python scripts/compare_periods.py assets/sample-daily.csv --days 28 --ratio leads/sessions
Current period        2026-11-02 to 2026-11-29, 28 of 28 days with data
Previous period       2026-10-05 to 2026-11-01, 28 of 28 days with data
Same days last year   2025-11-03 to 2025-11-30, 28 of 28 days with data (364 days back, weekdays line up)

Metric                      Current     Previous    Change    Last year    Change
sessions                     30,952       28,918     +7.0%       25,178    +22.9%
leads                           711          686     +3.6%          589    +20.7%
pipeline_value              138,393      135,812     +1.9%      123,738    +11.8%
leads per sessions            2.30%        2.37%     -3.2%        2.34%     -1.8%

Note                  leads per sessions moved -0.08 percentage points against the previous period.
```

Use `python3` where `python` is not found. The script warns when a period is not whole weeks, when days are missing and when a percent sits on a small base. Rates come from the period totals, never from averaging daily rates.

When you only have totals for each period, type them in and skip the file. Write each number without commas.

```
python scripts/compare_periods.py --current sessions=30952 leads=711 --previous sessions=28918 leads=686 --last-year sessions=25178 leads=589 --ratio leads/sessions
```

## The report on one page
| Part | What it holds |
|---|---|
| Headline | One sentence. The result against the goal |
| Scorecard | Each KPI with this period, the previous one, the change, last year and its status |
| What drove it | Two or three changes, each with where, why and how sure |
| What we did | The work in the period, tied to results where the evidence allows |
| What is next | Actions with an owner and a date |
| Data notes | What makes any comparison unfair, and what is not known |

## Worked example
Written from the script output above for a made up bookkeeping firm.

> **Headline.** Leads grew 3.6 percent on the previous four weeks and 20.7 percent on last year, but more slowly than traffic, so the lead rate slipped.
>
> **Scorecard.** Sessions 30,952, up 7.0 percent. Leads 711, up 3.6 percent. Pipeline value 138,393, up 1.9 percent. Lead rate 2.30 percent, down 0.08 points.
>
> **What drove it.** Traffic grew faster than leads. The new visitors are converting below the site average. Which channel brought them is the first thing to check, because it decides whether this is a page problem or a traffic quality problem. Confidence, one source only.
>
> **What is next.** Split sessions and leads by channel for both periods, owner analytics lead, by Friday. Review the two landing pages that took most of the new traffic, owner content lead, by the 12th.
>
> **Data notes.** Both periods are complete and hold the same weekdays. No tracking changes in either period.

## From number to insight
| Weak | Strong |
|---|---|
| Sessions were 30,952 | Sessions rose 7 percent, nearly all from one channel |
| Bounce rate improved | More visitors reached the pricing page, which is the step before a lead |
| Leads are up | Leads are up 25, and 19 of them came from the page rebuilt on the 4th |
| Traffic is down due to seasonality | Traffic is down 12 percent. The same weeks last year fell 11 percent |
| We recommend improving conversion | Shorten the quote form from nine fields to five, owner named, by a date |

## Rules that matter
- Conclusion first. A reader who stops after one line still has the answer.
- Compare whole weeks with whole weeks. Calendar months differ in length and in weekends.
- Give the count beside any percent on a small base.
- Say percent for relative change and points for a change in a rate.
- Report the misses with the same care as the wins.
- Never claim a result for work that the timing does not support.
- Use the same definitions every period. When one changes, say so at the top.
- Search and analytics data arrive late. Do not report the last two days as final.

## Output format
1. The headline.
2. The scorecard table with status for each KPI.
3. What drove it, two or three items, each with its confidence.
4. What was done.
5. What is next, with owners and dates.
6. Data notes.
7. Open questions for the reader.

## Related skills
`measurement-plan` (the KPIs and targets), `marketing-dashboard` (the screen that goes with the report), `traffic-drop-analysis` (when a number fell), `attribution-analysis` (channel credit), `funnel-analysis`, `data-reconciliation` (which source each number comes from).

## Limits
Say where each number came from and which were worked out by the script. A report explains what the data shows. Where a cause is a guess, it is labelled as one. Without a target or a baseline, status cannot be judged, so ask for one or propose it as an open question.
