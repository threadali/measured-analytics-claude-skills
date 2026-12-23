---
name: marketing-dashboard
description: Design or review a marketing or analytics dashboard so it answers one question on one screen, covering the dashboard type, layout, KPI tiles with comparisons, date ranges and filters, the right chart for each question, colour that works for colour blind readers, number formatting, data freshness and a checklist before it ships. Use when asked to build or design a dashboard, a KPI dashboard, a Looker Studio, Power BI or Tableau report, a client reporting dashboard, which chart to use, how to lay out KPI tiles, why a dashboard is confusing or slow, or to review an existing dashboard.
metadata:
  version: 1.0.0
---

# Marketing dashboard

A dashboard is one screen that answers one question at a glance. Most fail because they answer none. Thirty tiles, no comparisons, six chart types. This skill designs the screen from the question down and checks it before anyone builds.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. Who looks at it, how often and what they do after looking.
2. The one question it answers, written as a sentence. "Are we getting more qualified leads for the same spend."
3. The data sources, how fresh each is and the tool it will be built in.
4. The screen it will be seen on. A laptop, a wall screen, a phone, a PDF.

## The method
1. **Pick the type.** It sets everything else.
2. **Write the question** as the subtitle. If two questions are needed, build two dashboards.
3. **Choose three to five KPIs** for the top row, taken from the measurement plan.
4. **Give each KPI a comparison.** Previous period, last year or target.
5. **Add one main trend chart** and two to four supporting views that explain the KPIs.
6. **Pick each chart from the question it answers**, using the table.
7. **Set ranges, filters and freshness.**
8. **Run the checklist**, then build.

## Pick the type
| Type | Job | What it needs |
|---|---|---|
| Monitoring | Is something broken right now | Status first, alerts, few charts, red only for real alarms |
| Performance | Are we on track | KPI row, trend, comparison with target and last period |
| Analysis | Why did it change | Date range, filters, breakdowns, drill down |
| Client report | What happened and what is next | KPI row, one trend, plain titles, notes in words |

## Layout
The most important number goes top left. General at the top, detail below.

```
+---------------------------------------------------------------+
| Title and the question          Date range | Compare | Filters |
+---------------+---------------+---------------+---------------+
| KPI           | KPI           | KPI           | KPI           |
| value         | value         | value         | value         |
| vs previous   | vs previous   | vs previous   | vs target     |
+---------------+---------------+---------------+---------------+
| Main trend over time, with the comparison line                |
+-------------------------------+-------------------------------+
| Breakdown by channel          | Top pages or campaigns        |
+-------------------------------+-------------------------------+
| Needs attention. A short table of what fell, with a note      |
+---------------------------------------------------------------+
| Data up to which day | Sources | Definitions                  |
+---------------------------------------------------------------+
```

## KPI tiles
Every tile carries six things.

| Part | Example |
|---|---|
| Name in plain words | Qualified leads |
| Value, shortened to three or four digits | 1,284 or 12.4K |
| Period | Last 28 days |
| Comparison with sign and arrow | Up 8.1 percent on the previous 28 days |
| Which direction is good | Marked, because fewer errors is good and fewer leads is not |
| Definition on hover or in a footnote | Leads the sales team accepted |

A good tile reads "Organic clicks, 12.4K, up 8.1 percent on the previous 28 days". A bad tile reads "12,437" on a green background.

## The right chart
| Question | Use | Avoid |
|---|---|---|
| How do categories compare | Bars, sorted, sideways when labels are long | Pie, radar |
| How did it change over time | Line. Columns when there are few periods | Stacked areas with many series |
| What share of the whole | One stacked bar. A pie only with a few parts and one clear leader | Donut with many slices |
| Are we on target | Bullet bar against the target | Gauge, dial |
| How are two measures related | Scatter | Two lines on two axes |
| Many series over time | Small charts side by side, or one coloured line and the rest grey | A tangle of lines |
| Exact values matter | A table | Any chart |

Bars start at zero. Lines may not, but say so. Never use two different vertical axes on one chart. Split it into two charts that share the time axis.

## Colour and numbers
- One meaning for each colour across the whole dashboard. Paid Search is the same colour in every chart.
- Up to seven series colours. More than that, group them or change the chart.
- Never rely on colour alone. Add labels at the line ends, shapes or patterns. About one man in twelve has some colour vision deficiency.
- Keep red and green for status, not for series.
- Highlight one series and grey the rest when one thing is the story.
- Shorten large numbers and keep the precision the decision needs. 12.4 percent, not 12.4381 percent.
- Write percent change and percentage points differently. "Up 1.2 points, from 3.1 to 4.3 percent."
- When the base is tiny, show the count beside the percent. From 2 to 8 is "plus 6", not only "300 percent".

## Ranges, filters and freshness
- Compare like with like. 28 days against the previous 28, so the weekdays match.
- Presets for 7, 28 and 90 days and 12 months, with a comparison switch.
- Filters at the top apply to every tile. Show which are active.
- State the data's age on the screen. "Data to 7 December. Search data arrives about two days late."
- Mark tracking changes, releases and campaigns on the trend line.

## Tool notes
- Point the dashboard at a small summary table, not at raw events. It loads faster and avoids connector limits.
- Blending sources inside the dashboard tool is fragile. Join the data before it reaches the tool where possible.
- One dashboard with a filter for each client or site beats a copy for each.

## Checklist before it ships
- The type is chosen and the question is written on the screen
- It fits one screen at the size people will use
- Each KPI tile has a name, value, period, comparison, good direction and definition
- Each chart matches its question, bars start at zero and no chart has two vertical axes
- Colours mean one thing each and nothing depends on colour alone
- Labels sit on the data and titles say what the chart shows
- The date range, the comparison and the data's age are visible
- Empty and error states say what is missing, tile by tile
- An export carries the title, range, filters and the time it was made
- Someone who has never seen it can say what it shows in ten seconds

## Rules that matter
- A number with no comparison is decoration.
- If people need to explore, link to a report. Do not add tiles.
- The same chart type for the same kind of question. Variety for its own sake slows reading.
- Do not put vanity numbers in the top row. Top row numbers must change a decision.
- A dashboard nobody opens is cut, not redesigned.

## Output format
1. The brief in four lines and the dashboard type.
2. The question as the subtitle.
3. The layout as a sketch like the one above, with real tile and chart names.
4. A table of every tile and chart. Name, metric and definition, source, comparison, chart type.
5. Ranges, filters and the freshness note.
6. The checklist with each line marked.
7. What the source data must provide before building, and open questions.

## Related skills
`measurement-plan` (the KPIs), `analytics-reporting` (the written report that goes with it), `ga4-bigquery` (summary tables), `data-reconciliation` (which source feeds each number), `attribution-analysis`.

## Limits
This skill returns a design and a review, not a built dashboard. Say which data sources were confirmed and which were assumed. Colour choices need a check in the real tool, in light and dark themes, because contrast changes with the background.
