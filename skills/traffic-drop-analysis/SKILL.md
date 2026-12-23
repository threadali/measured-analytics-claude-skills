---
name: traffic-drop-analysis
description: Diagnose a sudden drop or spike in traffic, leads or sales by first separating a real change from a tracking fault, then finding which channel, page, device or country explains it, matching the pattern to its likely cause and saying how sure the answer is, with a script that ranks segments by their share of the change. Use when asked why traffic dropped, why organic traffic, conversions, leads or revenue fell or spiked, whether a drop is real or a tracking problem, what happened on a given date in GA4, whether a Google update or a cookie banner caused a fall, or to investigate any anomaly in analytics. Use it whenever before and after numbers are shared, even when the sums look easy to do by hand, because it runs the breakdown script and tests whether every segment moved together.
metadata:
  version: 1.0.0
---

# Traffic drop analysis

When a number falls, the first answer people reach for is usually wrong. This skill works in a fixed order. Is it real, where exactly is it, what pattern does it match, how sure are we. It ends with one cause and its evidence, or an honest shortlist.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The number that moved, by how much and from which date.
2. Compared with what. The weeks before, the same days last year, a target.
3. What changed around that date. A release, a banner, a campaign ending, a price change, a holiday.
4. What can be read. GA4, Search Console, ad accounts, backend orders or leads.

## The method
1. **Size it properly.** Compare whole weeks with whole weeks. Then compare with the same days a year earlier to rule out season.
2. **Ask whether it is real.** Use the real or measurement table. If the backend did not move, stop looking for a marketing cause.
3. **Read the shape.** A cliff on one day points to something switched off or broken. A slope over weeks points to rankings, demand or competition.
4. **Break it down** with the script, even when the sums look easy. Channel first. Then split the largest mover again by landing page, device and country.
5. **Match the pattern** to the causes table.
6. **Look for a second source** that should show the same thing. Search Console for search, the ad account for paid, the send log for email.
7. **State the cause and how sure you are**, with what would confirm it.
8. **Say what to do and what to watch**, with a date to look again.

## Real or measurement
| Check | If yes |
|---|---|
| Backend orders or leads fell by a similar share | It is real. Look for a marketing or site cause |
| Backend is steady while GA4 fell | Measurement. Go to `tracking-debugging` |
| A banner, tag or site release went live on the first day of the drop | Measurement until proven otherwise |
| Every channel fell by about the same percent | Measurement, an outage or a holiday. One channel rarely drags the others |
| Search Console clicks are steady while GA4 organic fell | Measurement |
| Engagement or pages for each session changed sharply on the same day | A tag is firing differently. Measurement |

## The breakdown script
Export sessions, leads or revenue for each segment in the two periods and run this from the skill's folder. Two samples are in `assets`.

```
$ python scripts/change_breakdown.py assets/sample-channels.csv
Total before        34,020
Total after         27,174
Change              -6,846 (-20.1%)

Segment                        Before      After     Change   Percent  Share of change  Note
Organic Search                 18,240     11,310     -6,930    -38.0%             101%  
Direct                          5,310      5,488       +178     +3.4%              -3%  moved the other way
AI assistants                      61        143        +82   +134.4%              -1%  small base, read the count not the percent, moved the other way
Paid Search                     6,120      6,045        -75     -1.2%               1%  
Organic Social                  1,265      1,190        -75     -5.9%               1%  
Email                           2,140      2,096        -44     -2.1%               1%  
Referral                          884        902        +18     +2.0%               0%  moved the other way

Largest mover       Organic Search is 97% of the gross drop
Top two movers      Organic Search and Paid Search are 98% of the gross drop
Reading             Concentrated. Start with Organic Search and split it again by page, device or campaign.
```

Use `python3` where `python` is not found. When every sizeable segment falls by about the same percent, the script says so and points at tracking, consent, season or a site wide cause. Try `assets/sample-even-drop.csv` to see that reading.

When the numbers were pasted into the chat, type them in and skip the file. Write each number without commas.

```
python scripts/change_breakdown.py --rows "Organic Search=18240,11310" "Paid Search=6120,6045" "Direct=5310,5488"
```

## Patterns and likely causes
| Pattern | Likely causes | Confirm with |
|---|---|---|
| Organic Search down, a handful of pages | Those pages lost rankings, were changed, redirected or removed | Search Console by page, position and clicks |
| Organic Search down, whole site, on one date | A search engine update, an indexing or robots fault, a migration | Search Console coverage and the dates of known updates |
| Organic impressions steady, clicks down | Search results changed above your listing, such as an AI answer or a new feature | Search Console click rate by query |
| Organic impressions down, position steady | Fewer people searching. Season or fading demand | Last year's curve and a trends tool |
| Paid down on one date | Budget ran out, a card failed, ads disapproved, a campaign ended | The ad account's change history |
| Direct up while another channel is down | Source information is being lost. Redirects, a missing tag, an app opening links | Landing pages in Direct |
| Email down | Fewer sends, a deliverability problem, a broken link | The send log |
| Referral down | One referring site removed or changed a link | Referral by source |
| Everything down by a similar share | Tracking, a banner, an outage, a public holiday | The backend and the release log |
| One country or city spikes with no engagement | Bots | Hostname, pages hit, engagement time |

## Confidence
| Level | Standard |
|---|---|
| Confirmed | Two independent sources agree and the timing fits to the day |
| Likely | One source and the timing fit, and no other change explains it |
| Possible | The pattern fits but timing or a second source is missing |
| Unknown | Nothing fits. List what was ruled out |

## Rules that matter
- Never name a cause from one report. Find the second source.
- Compare whole weeks. A period that ends on a Sunday against one that ends on a Wednesday invents a change.
- Percent changes on small numbers mislead. Give the count.
- A search update is a cause only when the date matches and the loss is in search. It is the most over used explanation there is.
- Several small causes are common. If the top mover explains half the drop, keep going.
- Say what you could not check.

## Output format
1. The answer in two sentences. What fell, why, how sure.
2. The size, with whole week and last year comparisons.
3. Real or measurement, with the evidence.
4. The breakdown output, and the second split of the largest mover.
5. The cause with its confidence level and what would confirm it.
6. What to do now and what to watch, with a date.
7. What was not checked.

## Related skills
`tracking-debugging` (when it is measurement), `consent-mode` (a drop after a banner), `data-reconciliation`, `funnel-analysis` (when conversions fell and traffic did not), `analytics-reporting`, `ai-traffic-tracking`.

## Limits
Say which sources were read and for which dates. This skill finds where the change is and what it matches. Proving a ranking cause needs search data, and proving a tracking cause needs a look at the site.
