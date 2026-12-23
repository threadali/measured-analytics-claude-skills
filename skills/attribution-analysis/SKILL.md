---
name: attribution-analysis
description: Work out which marketing channels really drive sales when the tools disagree, by anchoring on real revenue, laying each platform's claim beside GA4 and the backend, reading attribution models and windows, using blended measures such as marketing efficiency ratio, adding what customers say and planning a holdout test for the channel in doubt. Use when asked about marketing attribution, which channel deserves credit, whether Meta or Google ads are really working, why platforms claim more sales than exist, last click against data driven attribution, attribution windows, view through conversions, incrementality, blended ROAS or MER, or where to move budget.
metadata:
  version: 1.0.0
---

# Attribution analysis

Every ad platform marks its own homework, and analytics tools only see clicks. No report tells you what would have happened without a channel. This skill puts the claims side by side, anchors them to real revenue and ends with a budget decision and how sure it is.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The decision. Which budget might move, from where to where, and by how much.
2. Spend by channel for the period, and real revenue and new customers from the backend.
3. What each platform claims, with its attribution window, and what GA4 shows by channel.
4. How long people take to buy and whether sales close on the site or later through a salesperson.

## The method
1. **Anchor on the backend.** Real orders, revenue and new customers for the period. Nothing can add up to more than this.
2. **Lay the claims side by side.** Each platform's conversions and revenue, with its window, beside GA4's split of the same period.
3. **Work out the over claim.** Add the platforms' claims and divide by the backend total. Anything over 100 percent is the same sale claimed twice.
4. **Work out the blended measures.** Revenue divided by all ad spend, and all ad spend divided by new customers. No model can distort these.
5. **Read the models.** Compare last click with data driven in GA4. A channel whose credit swings between models works early in the journey or late in it, and the swing tells you which.
6. **Add what customers say.** A plain "How did you hear about us" on the form or after purchase. It finds what clicks never show.
7. **Test the channel in doubt.** A holdout by region or a planned pause, sized to the decision.
8. **Decide in steps.** Move budget by a fifth or less, watch the blended measures for a buying cycle, then move again.

## What each source is good for
| Source | Trust it for | Do not trust it for |
|---|---|---|
| The backend or CRM | How much was sold and to whom | Where the buyer came from |
| GA4 | The share of click paths across channels, on one set of rules | Views without clicks, other devices, people who declined cookies |
| An ad platform's report | Comparing ads, audiences and creatives inside that platform | Its total, and any comparison with another platform |
| Customer answers | Channels that leave no click, such as podcasts and word of mouth | Precision. People remember the last thing |
| A holdout test | What a channel truly adds | Anything outside the tested period and place |

## Models and windows
| Model | How it gives credit | Tends to favour |
|---|---|---|
| Last click | All to the final click before the sale | Branded search, retargeting, email |
| Data driven | Shared across clicks by their modelled effect | Whoever has the most data. Hard to check |
| Platform reporting | To the platform, for clicks and often for views inside its window | The platform |

Windows decide a great deal. A platform that counts a sale for seven days after a click and one day after a view will claim sales that analytics gives to another channel. Write each platform's current window beside its number, and read it from the account, not from memory.

## Worked example
A made up skincare store, one month. Spend was 9,000 on Meta and 6,000 on Google Ads. The store took 500 orders worth 60,000 from 380 new customers.

| Source | Orders claimed | Notes |
|---|---|---|
| Store | 500 | The anchor |
| Meta | 310 | Seven day click and one day view |
| Google Ads | 280 | 120 of them from searches for the brand name |
| Platforms added up | 590 | 118 percent of real orders |

| GA4 channel, last click | Orders |
|---|---|
| Paid Search | 205 |
| Paid Social | 95 |
| Organic Search | 95 |
| Direct | 70 |
| Email | 35 |

The reading given. Revenue divided by all ad spend is 4.0, and each new customer cost 39.47 in ads. Those two numbers are the scoreboard. Meta claims 310 orders and last click gives it 95. The truth sits between, because Meta creates demand that later arrives through search and direct. Google's 280 includes 120 brand searches from people who already knew the store. The decision asked was whether to move 3,000 from Meta to Google. Answer, not on this evidence. Hold Meta back in one region for three weeks and watch total orders there. If orders hold, Meta is over credited and the money moves. If they fall, the platform numbers were closer to right than last click.

## Signs to read
| What you see | What it suggests |
|---|---|
| Platform results rise while total sales stay flat | The platform is claiming sales that would have happened anyway |
| Branded search has the best return in the account | It is catching demand made elsewhere. Do not scale it as if it created the demand |
| Retargeting looks far better than prospecting | Same reason. Check with a holdout |
| A channel has many view through conversions and few click ones | Weak evidence. Report click and view numbers apart |
| Pausing a channel changes nothing in total sales | It was not adding much. The cheapest test there is |
| Customers name a channel that analytics never shows | It works without clicks. Protect its budget from last click thinking |

## Rules that matter
- Never add platform numbers together and never compare one platform's claim with another's.
- Judge the whole by the blended measures and the parts by tests.
- Do not change the attribution model to get a better looking report.
- Long buying cycles need long windows. A two week read on a three month sale is noise.
- One month is thin. Say so, and widen the period before a large move.
- State the confidence of every conclusion. Tested, supported by two sources, or one source only.

## Output format
1. The decision and the answer in two sentences, with its confidence.
2. The anchor. Backend orders, revenue and new customers.
3. The claims table with each window, and the over claim percent.
4. The blended measures with the sums shown.
5. The reading of each channel. What it likely does and the evidence.
6. The test to run for the channel in doubt. What is held back, where, how long, what result means what.
7. The budget step to take now and when to review.

## Related skills
`conversion-tracking` (clean signals first), `data-reconciliation` (line the numbers up), `utm-tracking` (clean channels), `analytics-reporting`, `ga4-bigquery` (click paths from raw data), `funnel-analysis`.

## Limits
Say which numbers were supplied and which windows were confirmed in the accounts. This method does not build a media mix model, which needs years of spend data and suits large budgets. A holdout test needs enough sales in the held back region to read. With too few, say the test cannot answer.
