---
name: ga4-audit
description: Audit an existing Google Analytics 4 property and its tracking, covering collection, configuration, events and key events, revenue, traffic sources, data quality and governance, and return ranked findings with evidence plus a plain verdict on which numbers can be trusted today. Use when asked to audit GA4 or Google Analytics, review an analytics setup, check an inherited property, find out whether the data can be trusted, why GA4 looks wrong overall, whether key events or conversions are set up right, or for an analytics health check before a report, a migration or a new campaign.
metadata:
  version: 1.0.0
---

# GA4 audit

Most GA4 properties were set up once and never checked. An audit answers one question for the owner. Which of these numbers can I act on today, and what must be fixed before I trust the rest.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The property, the site and every domain in the journey.
2. What the business uses the numbers for. Ad budget, monthly reports, board numbers.
3. What can be seen. Read access to GA4, the tag manager container, a backend order or lead count for the same dates.
4. Known changes in the last year. A redesign, a new cookie banner, a platform move.

## The method
1. **Pick the period.** The last 28 full days, plus the same days a year earlier if the property is that old.
2. **Check collection first.** If the tag fires twice or not at all, nothing after it matters.
3. **Walk the seven areas** in the table below and record every finding with its evidence.
4. **Compare with the backend.** Orders or leads in GA4 against the store or CRM for the same dates. Use `data-reconciliation` when the gap is large.
5. **Rate each finding** for severity and effort.
6. **Give the trust verdict** for each family of numbers.
7. **Order the fixes.** Collection, then configuration, then events, then reporting.

## The seven areas
| Area | What to check | A problem looks like |
|---|---|---|
| Collection | One tag on every page, fires once, respects consent | Two page views on each load, engagement rate near 100 percent, pages with no data |
| Configuration | Retention, time zone, currency, internal traffic filter, domain list, unwanted referrals | Retention at 2 months, the team's visits in the data, your own domain as a referrer |
| Events and key events | Names follow one convention, key events mean money, counting method | `Form_Submit` and `form_submit` side by side, page views marked as key events, more key events than sessions |
| Revenue | `purchase` has an id, value and currency, fires once | Orders well above or below the backend, repeated ids, value with tax in one place and without in another |
| Traffic sources | Campaign tags are consistent, channels are filled | A visible Unassigned slice, payment providers credited with sales, a jump in Direct |
| Data quality | No personal data, few `(not set)` rows, no bot spikes, no hidden rows | Emails in page addresses, one city with thousands of zero second visits, an `(other)` row |
| Links and governance | Ads, Search Console and BigQuery links, who has access, a written plan | Ex staff as administrators, no export, nobody knows what an event means |

## Evidence ladder
Mark every finding with how it was established.

| Mark | Meaning |
|---|---|
| Seen in the property | Read from a report, an exploration or the admin screens |
| Seen on the site | Watched the tag fire in preview or in the browser network tab |
| Told | The owner or a developer said so |
| Not checked | No access or no time. Say what would be needed |

## Severity
| Level | Meaning |
|---|---|
| Critical | A number used for money decisions is wrong today |
| High | A number is misleading or data is being lost for good |
| Medium | Reports are harder to read or will break as the site grows |
| Low | Tidiness |

## Trust verdict
End with this table. It is what the owner reads first.

| Numbers | Trust | Why |
|---|---|---|
| Traffic totals | Yes, with care or no | One line |
| Channel split | Yes, with care or no | One line |
| Leads or orders | Yes, with care or no | One line |
| Revenue | Yes, with care or no | One line |

## Worked example
Three of eleven findings from an audit of a made up furniture store.

| # | Area | Finding | Evidence | Severity | Fix | Effort |
|---|---|---|---|---|---|---|
| 1 | Collection | The theme and the tag manager container both load the Google tag, so every page view is counted twice | Seen on the site | Critical | Remove the theme snippet, keep the container | Low |
| 2 | Traffic sources | The payment provider is the source for 31 percent of revenue | Seen in the property | Critical | Add the provider to unwanted referrals | Low |
| 5 | Configuration | Event data retention is 2 months | Seen in the property | High | Set 14 months. Lost months cannot be recovered | Low |

Verdict given. Traffic totals no, about double. Channel split no for revenue. Orders with care, 9 percent under the store. Revenue with care.

## Rules that matter
- No finding without evidence. A guess is written as a question.
- Compare like with like. Same dates, same time zone, same definition of an order.
- A gap between GA4 and the backend is normal when visitors decline cookies. A sudden change in the gap is the finding.
- Do not list forty findings of equal weight. Rank them and say which three to fix this week.
- An audit changes nothing in the property. Fixes are proposed and a person applies them.

## Output format
1. The verdict in two sentences.
2. The trust table.
3. Findings as a table. Number, area, finding, evidence, severity, fix, effort.
4. The first three fixes with who should do each.
5. What was not checked and what access it needs.
6. Open questions with a recommended answer for each.

## Related skills
`tracking-debugging` (fix a single broken event), `data-reconciliation` (GA4 against the backend), `ga4-setup` (the correct settings), `measurement-plan` (when there is no plan to audit against), `consent-mode`.

## Limits
Say which access was available and which areas rest on what the owner said. Without the tag manager container or a backend count, mark those areas not checked. The signs in the table are working signs from practice, not thresholds published by Google.
