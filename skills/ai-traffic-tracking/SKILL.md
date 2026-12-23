---
name: ai-traffic-tracking
description: Measure visits from AI assistants such as ChatGPT, Perplexity, Gemini, Copilot and Claude in GA4, with a custom channel group and regex, a report of which pages they land on and whether those visits convert, and an honest account of the AI traffic that analytics cannot see. Use when asked how to track ChatGPT or AI traffic in GA4, AI referral traffic, LLM traffic, traffic from AI search or AI Overviews, whether Perplexity or Gemini sends visitors, how to build an AI channel group, or whether AI visitors convert better than search visitors.
metadata:
  version: 1.0.0
---

# AI traffic tracking

Part of the traffic from AI assistants is easy to see, part is hidden in Direct and part is counted as ordinary Google search. This skill measures the part that can be measured, shows which pages earn it and says plainly what stays invisible.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The property and the period to look at. At least 90 days, because the numbers are small.
2. The question behind the request. Is AI sending visitors, which pages, do they convert, is it growing.
3. Whether the property's default channel group already shows an AI assistant channel.
4. Access to change channel groups, or read only.

## The three kinds of AI traffic
| Kind | Example | Where it shows in GA4 |
|---|---|---|
| Visible referrals | A click on a source link inside an assistant's answer in a browser | A referral, or the AI assistant channel, with the assistant as source |
| Hidden visits | A link opened from an assistant's phone app, or copied and pasted | Direct, with no source at all |
| AI answers inside search | Google AI Overviews and AI Mode | Organic Search, mixed with ordinary Google clicks |

Only the first kind can be counted in GA4. Say so in every report.

## The method
1. **Check the built in channel.** Since 2026 GA4's default channel group has an AI assistant channel for sources it recognises. It is a floor, not the full count, because it follows Google's own list of sources.
2. **Build your own channel group.** Copy the default group, add a channel named AI assistants, and place it above Referral so it wins. Use the rule below.
3. **Report it.** Sessions, engaged sessions, key events and revenue by session source for that channel, by month.
4. **Find the pages.** Landing pages for the channel. These are the pages assistants cite.
5. **Compare quality with care.** Engagement rate and key event rate against Organic Search, with the counts beside the rates.
6. **Read Search Console for the search side.** Its generative AI report covers AI Overviews and AI Mode. Those clicks are already inside the normal performance totals, so never add the two.
7. **Estimate nothing you cannot see.** Describe the hidden part. Do not put a number on it.

## The channel rule
Channel name AI assistants. Condition, session source matches regex.

```
.*(chatgpt|openai|perplexity|gemini\.google|copilot\.microsoft|claude\.ai|deepseek|meta\.ai|grok\.com|mistral\.ai|phind|you\.com|poe\.com).*
```

Add a second condition joined with OR, session medium exactly matches `ai-assistant`, so the sessions GA4 already recognises are kept. A custom channel group applies to past data as well, so the history fills in as soon as it is saved. Review the list every quarter. New assistants appear and old ones change domains.

## Reading the result
| What you see | What it means |
|---|---|
| A few dozen sessions a month | Normal for most sites. Report the count, not a percent change |
| AI visits land on guides, comparisons and data pages | Those pages are being cited. They show what to write more of |
| High engagement, few key events | Visitors arrive informed and late in their research, often on pages with no next step. Add one |
| Direct visits to deep pages rise in step with AI referrals | A sign of hidden AI visits. A sign, not a count |
| The built in channel shows less than your own group | Expected. Google's list is narrower |

## Worked example
A made up software review site, 90 days.

| Source | Sessions | Engaged | Key events | Key event rate |
|---|---|---|---|---|
| chatgpt.com | 412 | 318 | 21 | 5.1% |
| perplexity.ai | 96 | 71 | 6 | 6.3% |
| gemini.google.com | 58 | 40 | 2 | 3.4% |
| copilot.microsoft.com | 37 | 22 | 1 | 2.7% |
| AI assistants in total | 603 | 451 | 30 | 5.0% |
| Organic Search for comparison | 48,210 | 29,890 | 1,205 | 2.5% |

The reading given. AI assistants sent 1.2 percent as many sessions as search. Their key event rate looks twice as high, on 30 key events, which is too few to call it settled. Four comparison pages took 61 percent of the AI landings. Recommendation, add a clear next step to those four pages and look again in 90 days.

## Rules that matter
- Small numbers first. A rise from 20 to 60 is 40 visits, not 200 percent growth.
- AI crawlers fetching pages are not visits. GA4 does not see them. Server logs do.
- Do not claim AI Overviews traffic from GA4. It cannot be separated there.
- Never add Search Console's generative AI clicks to its normal clicks. They are already inside.
- Do not tag links to control this. You cannot tag a link an assistant writes.

## Output format
1. The brief in four lines.
2. What can and cannot be counted, in three lines.
3. The channel group rule and where to add it.
4. The table by source with counts and rates, by month when there is enough data.
5. The top landing pages for the channel and what they have in common.
6. The comparison with Organic Search, with the caution on sample size.
7. What to do next and when to look again.

## Related skills
`ga4-setup` (channel groups), `utm-tracking` (channels you can tag), `ga4-bigquery` (count AI sources from raw data), `analytics-reporting`, `traffic-drop-analysis`.

## Limits
The list of assistants changes fast and the regex is a starting list, not a complete one. The behaviour of the built in channel and of the Search Console report is as described by Google in late 2026. Say which period was read and that hidden visits and AI answers inside search are not in the count.
