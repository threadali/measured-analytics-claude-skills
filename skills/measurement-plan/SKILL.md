---
name: measurement-plan
description: Write a measurement plan and GA4 tracking plan that starts from the decisions the business has to make, then sets the KPIs, the events, the parameters, the key events and an owner for each row, and checks every name against GA4 naming rules and limits with a script. Use when asked what to track, for a tracking plan, measurement plan, KPI framework, event taxonomy, event naming convention, analytics requirements or a data layer spec for developers, which events should be key events, or how to measure a new site, app, campaign or feature before anything is installed.
metadata:
  version: 1.0.0
---

# Measurement plan

Tracking that starts from the tool collects everything and answers nothing. This skill starts from the decisions the business has to make and works down to a table a developer can build from and a marketer can read.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The business and how it earns. Leads, orders, bookings, subscriptions or ad views.
2. The decisions the numbers must support in the next quarter. Where to spend, what to fix, what to stop.
3. The places to measure. Site, app, a checkout or booking tool on another domain, the CRM.
4. What is installed today and who can change the site.

When line 2 is missing, ask "What decisions will this data inform?" as the first open question and still draft the plan on the most likely answer.

## The method
1. **Write the decisions.** Three to five questions the owner asks every month, such as "which channel brings customers who stay".
2. **Give each decision one KPI** and at most two supporting numbers. Write the exact definition, where it is read and the baseline.
3. **Map the journey.** List the steps from first visit to money. Each step that changes a decision becomes an event.
4. **Name the events.** Use Google's recommended name where one fits, so the built in reports fill in. Name your own events as object then action in lowercase with underscores, such as `quote_requested`.
5. **Give each event its parameters.** Only the ones a report will be split by. Each custom parameter needs a custom dimension or it never shows in a report.
6. **Mark the key events.** Only actions that mean money or a qualified step toward it. Most sites need two to five.
7. **Give every row a purpose and an owner.** A row with no purpose is cut.
8. **Run the checker** on every name, even when they look fine, fix what it flags, then split the rows into launch and next.

## KPI table
| Decision | KPI | Exact definition | Read from | Baseline |
|---|---|---|---|---|
| Which channel gets more budget | Cost for each qualified lead by channel | Spend divided by leads the sales team accepted | Ad platforms and CRM | Fill from last quarter |
| Is the site turning visits into leads | Lead rate | Sessions with `generate_lead` divided by sessions | GA4 | Fill from last 28 days |

A KPI needs a number, a period and a comparison. "More traffic" is a wish.

## Tracking plan columns
| Column | What goes in it |
|---|---|
| event | The exact name sent |
| trigger | The moment it fires, in words a developer can test |
| parameters | Name, type and one example value for each |
| key_event | yes or no |
| purpose | The decision or KPI it feeds |
| owner | Who builds it and who checks it |
| phase | launch or next |

## Naming rules
- **Recommended names first.** `sign_up`, `login`, `generate_lead`, `search`, `share`, `select_content`, and for stores `view_item`, `add_to_cart`, `begin_checkout`, `purchase`, `refund`. Keep Google's exact spelling. This is the one exception to object then action.
- **Fire on success, not on a click.** `generate_lead` fires when the server accepts the form. A click on Send counts people who then saw an error.
- **One event, many values.** Send `generate_lead` with `form_name`, not one event for each form.
- **GA4 limits on a standard property.** Names up to 40 characters, starting with a letter, with letters, numbers and underscores only. 25 parameters on an event. Values up to 100 characters. 50 event scoped custom dimensions, 25 user scoped, 50 custom metrics and 30 key events. Names are case sensitive.
- **Never send personal data.** No email, phone, name or full address in any event, parameter or page address.

## The checker
Save the plan as a CSV with the columns above and run this from the skill's folder. A sample plan is in `assets/sample-plan.csv`.

```
$ python scripts/lint_tracking_plan.py assets/sample-plan.csv
Level   Row  Event                        Finding
NOTE      2  page_view                    GA4 collects this one itself. Keep it in the plan as automatic and do not send your own.
ERROR     4  Phone Click                  Name must start with a letter and use only letters, numbers and underscores.
WARN      5  signup                       GA4 has a recommended event for this, sign_up. Use it so built in reports fill in.
ERROR     6  quote_calculator_completed_w Name is 51 characters. GA4 allows 40.
ERROR     6  quote_calculator_completed_w Parameter ga_step starts with a prefix GA4 reserves.

Events in the plan         6
Key events                 4 of 30 allowed
Custom parameters          5 need a custom dimension, 50 event scoped slots allowed
Errors and warnings        3 and 1
Verdict                    Fix the errors before anyone builds from this plan.
```

Use `python3` where `python` is not found. The fixed rows read `phone_click`, `sign_up` and `quote_calculator_completed` with the parameter `calculator_step`.

To check a few names before a plan exists, type them in.

```
python scripts/lint_tracking_plan.py --names "Quote Form Submit" signup phone_click
```

## Rules that matter
- Fewer events that people use beat a long list nobody reads. Ten well built events cover most lead sites.
- Decide the definition of a lead, an order and revenue once and write it at the top of the plan. With tax or without, with shipping or without, before refunds or after.
- A plan is not done until someone can test each trigger from its wording alone.
- Version the plan. Every change gets a date, a name and a reason.
- Do not design an A/B test here. Track the exposure with `experiment_id` and `variant` and leave the test design to a testing method.

## Output format
1. The brief in four lines and the first open question.
2. The decisions and the KPI table.
3. The tracking plan table, launch rows first, then next.
4. Custom dimensions to register and the key events to mark.
5. The checker output and what was fixed.
6. A test line for each launch event. Do this, expect that event with these values.
7. Open questions with a recommended answer for each.

## Related skills
`ga4-setup` and `gtm-setup` (build it), `ecommerce-tracking` (store events), `conversion-tracking` (send the key events to ad platforms), `ga4-audit` (check an existing setup against the plan).

## Limits
Say which numbers came from the owner and which are placeholders. The limits are those of standard GA4 properties as published by Google in December 2026, and paid properties allow more. The checker tests names and counts. It cannot tell whether an event is worth tracking.
