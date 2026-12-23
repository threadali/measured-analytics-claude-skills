---
name: ga4-bigquery
description: Write and check SQL for the GA4 BigQuery export, covering the event table shape, unnesting event parameters, building sessions, traffic sources, purchases without repeats, landing pages and funnels, keeping query cost down and explaining why the result differs from the GA4 interface, with a reference file of ready queries. Use when asked for GA4 BigQuery SQL, how to query the GA4 export, unnest event_params, count sessions or users in BigQuery, get source and medium or revenue from the export, build a funnel in SQL, cut BigQuery cost, or why BigQuery numbers do not match GA4.
metadata:
  version: 1.0.0
---

# GA4 BigQuery

The export gives you every event as a raw row, with no sampling and no row limits. It also gives you none of the interface's convenience. Sessions, sources and revenue have to be built by hand, and a careless query scans the whole history and bills for it. This skill writes the query, keeps it cheap and checks it against the interface.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The question in plain words and the dates.
2. The project, the dataset name and whether tables are daily, streaming or both.
3. The events and parameters involved, from the tracking plan.
4. The figure in the GA4 interface for the same question, to check against.

## The shape of the export
| Thing | How it is stored |
|---|---|
| Tables | One for each day, named `events_YYYYMMDD`, in a dataset named `analytics_` plus the property number. Today's rows sit in `events_intraday_` tables when streaming is on |
| A row | One event |
| Parameters | A repeated list in `event_params`. Each has a `key` and a `value` with `string_value`, `int_value`, `float_value` and `double_value`. Only one is filled |
| A person | `user_pseudo_id`, the browser's id. `user_id` only if the site sends one |
| A session | `user_pseudo_id` together with the `ga_session_id` parameter. The session id alone is not unique |
| Time | `event_timestamp` is microseconds in UTC. `event_date` is the day in the property's time zone |
| Source of the session | `session_traffic_source_last_click` in exports since 2024. `traffic_source` is the person's first ever source, not the session's |
| Orders | `ecommerce.transaction_id` and `ecommerce.purchase_revenue` on `purchase` events, with products in `items` |

## The method
1. **Write the question as a sentence** with its unit. Sessions, people, events or orders.
2. **Start from a query in** `references/queries.md` and change the names.
3. **Limit the dates** with `_TABLE_SUFFIX`. Always. This is what keeps the cost down.
4. **Select only the columns you need.** Never `SELECT *`.
5. **Run it on one day first** and read the bytes it will scan before running the full range.
6. **Check against the interface** for the same dates. Use the table below to explain the gap.
7. **Save it** as a view or a scheduled query only after the check.

## The pattern every query uses
```sql
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS day,
  COUNT(DISTINCT user_pseudo_id) AS users,
  COUNT(DISTINCT CONCAT(user_pseudo_id, '-', CAST((
    SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
  ) AS STRING))) AS sessions,
  COUNTIF(event_name = 'page_view') AS page_views
FROM `your-project.analytics_123456789.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
GROUP BY day
ORDER BY day;
```

Three things to notice. The date filter is on `_TABLE_SUFFIX`, so only 28 tables are read. A parameter is pulled out with a small `SELECT` over `UNNEST(event_params)`. A session is the person's id joined to the session id.

## What is in the reference file
| Query | Answers |
|---|---|
| Daily totals | Users, sessions and page views by day |
| Sessions by source and medium | Where sessions and leads came from |
| Orders and revenue | Orders by day with repeats removed |
| Repeated transactions | Which order ids were sent more than once |
| Landing pages | The first page of each session |
| Closed funnel | People who passed each store step in order |
| AI assistant sessions | Sessions from AI assistants by source |
| Parameter inventory | Every parameter each event sends and its type |

## Why the result differs from the interface
| Cause | Effect |
|---|---|
| The interface estimates large user counts | User totals differ by a small share |
| Modelled data for visitors who declined cookies | In the interface, never in the export |
| Google Signals | Used by the interface to join devices, not in the export |
| Attribution | The interface applies its model. The export holds raw source fields |
| Time zone | `event_date` follows the property. A filter on `event_timestamp` follows UTC |
| Late events | Daily tables can still change for up to three days |
| Rows withheld on small numbers | Hidden in the interface, present in the export |

A gap of a few percent on sessions and users is normal. Orders and revenue should match closely once repeats are removed.

## Keeping the cost down
- Filter `_TABLE_SUFFIX` with fixed dates, not with a calculation the engine cannot plan around.
- Name the columns. `event_params` and `items` are the heavy ones, so leave them out when they are not needed.
- Build a small daily summary table once and point dashboards at that, never at the raw events.
- Set a maximum bytes billed on the query and a budget alert on the project.
- Test on one day. Then one week. Then the range.

## Rules that matter
- Count sessions with both ids. Counting `ga_session_id` alone merges different people.
- Read each parameter from the value field its type uses. A number stored as `int_value` is null in `string_value`.
- Remove repeats before adding revenue.
- Use `event_date` for days so they match the interface.
- Do not use `traffic_source` for session or campaign questions.
- Say the unit in every column name. `sessions`, `users`, `orders`.

## Output format
1. The question as one sentence with its unit and dates.
2. The query, with comments on the lines that were changed.
3. What it will scan and how to test it on one day.
4. The check against the interface and the reason for any gap.
5. The result as a small table when it was run, or marked not run.
6. What to save and how to schedule it.

## Related skills
`ga4-setup` (link the export on day one), `measurement-plan` (the events and parameters), `funnel-analysis`, `attribution-analysis`, `ai-traffic-tracking`, `marketing-dashboard` (build on summary tables), `data-reconciliation`.

## Limits
The queries follow Google's published export schema as of December 2026. They were written from the schema and were not run against a live dataset when this skill was written, so run each on one day and check the result before relying on it. Say whether a query was run or only written. Field names in older tables differ, and the reference file notes where.
