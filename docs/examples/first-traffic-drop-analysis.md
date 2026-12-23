# A first traffic drop analysis

One real request to the `traffic-drop-analysis` skill, run through the plugin in Claude Code on 23 December 2026 with web search turned off. The store and its numbers are made up, so the skill worked only from the figures in the request. Claude loaded the skill from the plain words of the request and ran the breakdown script by itself. The reply is shown as it came back, with nothing edited. Your wording will differ from run to run. The method and the sums will not.

## The request

> Sessions on our outdoor gear store fell from 41,870 to 34,310 week on week. By channel: Organic Search 21,450 to 13,920, Paid Search 8,300 to 8,140, Direct 6,480 to 6,655, Email 3,020 to 2,890, Organic Social 1,610 to 1,540, Referral 940 to 985, AI assistants 70 to 180. Orders in the store backend fell about 17 percent too. No release or banner change that week. What happened and what should I do?

## What the script printed

```
$ python scripts/change_breakdown.py --rows "Organic Search=21450,13920" "Paid Search=8300,8140" "Direct=6480,6655" "Email=3020,2890" "Organic Social=1610,1540" "Referral=940,985" "AI assistants=70,180"
Total before        41,870
Total after         34,310
Change              -7,560 (-18.1%)

Segment                        Before      After     Change   Percent  Share of change  Note
Organic Search                 21,450     13,920     -7,530    -35.1%             100%  
Direct                          6,480      6,655       +175     +2.7%              -2%  moved the other way
Paid Search                     8,300      8,140       -160     -1.9%               2%  
Email                           3,020      2,890       -130     -4.3%               2%  
AI assistants                      70        180       +110   +157.1%              -1%  small base, read the count not the percent, moved the other way
Organic Social                  1,610      1,540        -70     -4.3%               1%  
Referral                          940        985        +45     +4.8%              -1%  moved the other way

Largest mover       Organic Search is 95% of the gross drop
Top two movers      Organic Search and Paid Search are 97% of the gross drop
Reading             Concentrated. Start with Organic Search and split it again by page, device or campaign.
```

## The reply

**This is a real loss of Google/Bing search traffic, not a tracking fault.** Organic Search explains almost all of it. The cause isn't provable from these numbers: it could be lost rankings, an indexing fault or lower search demand, and Search Console will tell you which.

## Where the drop is

| Channel | Before | After | Change | % |
|---|---|---|---|---|
| **Organic Search** | 21,450 | 13,920 | **-7,530** | **-35.1%** |
| Paid Search | 8,300 | 8,140 | -160 | -1.9% |
| Email | 3,020 | 2,890 | -130 | -4.3% |
| Organic Social | 1,610 | 1,540 | -70 | -4.3% |
| Referral | 940 | 985 | +45 | +4.8% |
| AI assistants | 70 | 180 | +110 | small base |
| Direct | 6,480 | 6,655 | +175 | +2.7% |
| **Total** | **41,870** | **34,310** | **-7,560** | **-18.1%** |

Without Organic Search, the site was flat (20,420 to 20,390).

## What the numbers say
- **Real (likely):** backend orders don't depend on analytics, and they fell about 17%. That is roughly what you'd expect if organic visitors buy at about the site's average rate.
- **Not a site-wide problem:** an outage, broken checkout or general tracking fault should have hit the other channels too.
- **Not mislabelled traffic:** Direct rose by only 175, so the missing visits didn't move there.
- **Not lost to AI assistants:** they gained only 110 visits. AI answers inside Google could still be taking clicks, and that wouldn't show here.
- **Season is less likely, but not ruled out:** Direct and Paid held up, but non-brand searches can fall on their own, especially around holidays.

## What to do, in order
**Today, in Search Console:** compare the same two full weeks, by day, for web search. Confirm that clicks fell too. If they didn't, go back to tracking.

| What you see | Likely cause | Action |
|---|---|---|
| A few pages or one category lost most clicks | Those pages lost rankings or changed | Check they load, are indexable and have the right canonical, then compare them with what now outranks them |
| Whole site fell on one day, pages dropping out of the index | Technical fault | Check robots.txt, noindex, canonicals, server errors and Manual Actions. Fix the same day |
| Whole site lost positions, no technical fault | Possible Google update | Match the date to Google's Search Status Dashboard before blaming it |
| Impressions steady, position steady, clicks down | Results page changed (AI answers, shopping blocks) | Review the affected queries and improve listings and product data |
| Impressions down, position steady | Fewer people searching | Compare with the same weeks last year |

Do the technical checks even though there was no release. A CMS, app, CDN or firewall setting can change without one.

**This week:** split the loss by brand/non-brand, device and country. If key product categories lost rankings, consider a small, capped Paid Search top-up on those terms while you fix them.

**Don't yet:** rewrite pages, disavow links or make bulk changes. You could damage pages that are fine and hide the cause.

**Watch:** organic clicks and orders daily, then review again after one more full week.

## Not checked
I worked only from your figures. I haven't seen Search Console, the site, last year's data, orders by channel or Google's update dates.

## Open questions
1. **What date did the fall start, and was it sudden or gradual?** Sudden points to a fault or update; gradual points to rankings or demand.
2. **Can you export Search Console pages and queries for both weeks?** With those I can narrow down the cause and list the pages to fix first.
3. **What did the same two weeks look like last year?** This settles the season question.
