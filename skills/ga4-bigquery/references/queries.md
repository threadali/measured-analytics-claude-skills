# GA4 BigQuery queries

Each query reads the daily tables for a fixed date range. Change the project, the dataset number and the dates. Run on one day first. These follow Google's published export schema as of December 2026 and were not run against a live dataset when this file was written.

## Daily totals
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

## Sessions by source and medium
Uses the session source fields that exports have carried since 2024. Change `generate_lead` to your own key event.

```sql
WITH sessions AS (
  SELECT
    CONCAT(user_pseudo_id, '-', CAST((
      SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
    ) AS STRING)) AS session_key,
    ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.source) AS source,
    ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.medium) AS medium,
    COUNTIF(event_name = 'generate_lead') AS leads
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
  GROUP BY session_key
)
SELECT
  IFNULL(source, '(direct)') AS source,
  IFNULL(medium, '(none)') AS medium,
  COUNT(*) AS sessions,
  COUNTIF(leads > 0) AS sessions_with_lead,
  SUM(leads) AS leads
FROM sessions
WHERE session_key IS NOT NULL
GROUP BY source, medium
ORDER BY sessions DESC;
```

For tables older than that field, take the source from the first event of each session that carries one.

```sql
WITH tagged AS (
  SELECT
    CONCAT(user_pseudo_id, '-', CAST((
      SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
    ) AS STRING)) AS session_key,
    collected_traffic_source.manual_source AS source,
    collected_traffic_source.manual_medium AS medium,
    event_timestamp
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20240101' AND '20240128'
),
ranked AS (
  SELECT
    session_key,
    source,
    medium,
    ROW_NUMBER() OVER (
      PARTITION BY session_key
      ORDER BY IF(source IS NULL, 1, 0), event_timestamp
    ) AS position
  FROM tagged
  WHERE session_key IS NOT NULL
)
SELECT
  IFNULL(source, '(direct)') AS source,
  IFNULL(medium, '(none)') AS medium,
  COUNT(*) AS sessions
FROM ranked
WHERE position = 1
GROUP BY source, medium
ORDER BY sessions DESC;
```

## Orders and revenue
Keeps the first event for each order id, so a purchase sent twice counts once. Purchases with a missing, empty or `(not set)` id are left out, so count those separately before you trust the total.

```sql
WITH purchases AS (
  SELECT
    event_date,
    ecommerce.transaction_id AS transaction_id,
    ecommerce.purchase_revenue AS revenue,
    ROW_NUMBER() OVER (
      PARTITION BY ecommerce.transaction_id
      ORDER BY event_timestamp
    ) AS position
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
    AND event_name = 'purchase'
    AND ecommerce.transaction_id NOT IN ('', '(not set)')
)
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS day,
  COUNT(*) AS orders,
  ROUND(SUM(revenue), 2) AS revenue
FROM purchases
WHERE position = 1
GROUP BY day
ORDER BY day;
```

## Repeated transactions
```sql
SELECT
  ecommerce.transaction_id AS transaction_id,
  COUNT(*) AS times_sent
FROM `your-project.analytics_123456789.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
  AND event_name = 'purchase'
  AND ecommerce.transaction_id NOT IN ('', '(not set)')
GROUP BY transaction_id
HAVING COUNT(*) > 1
ORDER BY times_sent DESC;
```

## Landing pages
The first page view of each session, with the query string removed.

```sql
WITH views AS (
  SELECT
    CONCAT(user_pseudo_id, '-', CAST((
      SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
    ) AS STRING)) AS session_key,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'page_location') AS page_location,
    event_timestamp
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
    AND event_name = 'page_view'
),
ranked AS (
  SELECT
    session_key,
    page_location,
    ROW_NUMBER() OVER (PARTITION BY session_key ORDER BY event_timestamp) AS position
  FROM views
  WHERE session_key IS NOT NULL
)
SELECT
  REGEXP_REPLACE(page_location, r'[?#].*$', '') AS landing_page,
  COUNT(*) AS sessions
FROM ranked
WHERE position = 1
GROUP BY landing_page
ORDER BY sessions DESC
LIMIT 50;
```

## Closed funnel
People who did each store step after the one before it, within the date range. It uses the first time each step happened, which is a fair approximation for most stores.

```sql
WITH steps AS (
  SELECT
    user_pseudo_id,
    MIN(IF(event_name = 'view_item', event_timestamp, NULL)) AS t_view,
    MIN(IF(event_name = 'add_to_cart', event_timestamp, NULL)) AS t_cart,
    MIN(IF(event_name = 'begin_checkout', event_timestamp, NULL)) AS t_checkout,
    MIN(IF(event_name = 'purchase', event_timestamp, NULL)) AS t_purchase
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
    AND event_name IN ('view_item', 'add_to_cart', 'begin_checkout', 'purchase')
  GROUP BY user_pseudo_id
)
SELECT
  COUNTIF(t_view IS NOT NULL) AS viewed_item,
  COUNTIF(t_cart > t_view) AS added_to_cart,
  COUNTIF(t_cart > t_view AND t_checkout > t_cart) AS began_checkout,
  COUNTIF(t_cart > t_view AND t_checkout > t_cart AND t_purchase > t_checkout) AS purchased
FROM steps;
```

Feed the four counts to the funnel script in the `funnel-analysis` skill.

## AI assistant sessions
```sql
WITH sessions AS (
  SELECT
    CONCAT(user_pseudo_id, '-', CAST((
      SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
    ) AS STRING)) AS session_key,
    ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.source) AS source,
    ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.medium) AS medium
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20261128'
  GROUP BY session_key
)
SELECT
  source,
  COUNT(*) AS sessions
FROM sessions
WHERE session_key IS NOT NULL
  AND (
    medium = 'ai-assistant'
    OR REGEXP_CONTAINS(LOWER(IFNULL(source, '')),
      r'chatgpt|openai|perplexity|gemini\.google|copilot\.microsoft|claude\.ai|deepseek|meta\.ai|grok\.com|mistral\.ai|phind|you\.com|poe\.com')
  )
GROUP BY source
ORDER BY sessions DESC;
```

## Parameter inventory
Lists every parameter each event sends and the type it arrives as. Useful in an audit, because it shows names that differ only by a letter and numbers sent as text.

```sql
SELECT
  event_name,
  p.key AS parameter,
  COUNT(*) AS events,
  COUNTIF(p.value.string_value IS NOT NULL) AS as_text,
  COUNTIF(p.value.int_value IS NOT NULL) AS as_integer,
  COUNTIF(COALESCE(p.value.float_value, p.value.double_value) IS NOT NULL) AS as_decimal
FROM `your-project.analytics_123456789.events_*`, UNNEST(event_params) AS p
WHERE _TABLE_SUFFIX BETWEEN '20261122' AND '20261128'
GROUP BY event_name, parameter
ORDER BY event_name, events DESC;
```
