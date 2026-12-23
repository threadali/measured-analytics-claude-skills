---
name: tracking-debugging
description: Find and fix a specific tracking fault by following one event through the site, the tag manager container, the network request and the GA4 property until the first broken link shows, with a symptom table for missing events, double counting, (not set) values, self referrals and events that work in preview but not in reports. Use when asked why an event is not firing, why GA4 is not tracking, why conversions or page views are doubled, why a parameter shows (not set), why a tag works in preview but not live, why data stopped overnight, how to use GTM preview or GA4 DebugView, or to debug any single tracking problem.
metadata:
  version: 1.0.0
---

# Tracking debugging

A tracking fault sits in one of four places. The site, the container, the request or the property. Guessing across all four wastes hours. This skill follows one event along the chain and stops at the first link that is wrong.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The symptom as expected against actual. "One lead event for each form send, GA4 shows two."
2. Since when, and what changed around that date. A deploy, a container version, a banner, a plugin update.
3. Where it happens. Every page or one, every browser or one, test visits or real ones.
4. What can be opened. The site, the container in preview, the GA4 property.

## The four links
| Link | Question | Tool | Good looks like |
|---|---|---|---|
| 1. Site | Did the thing happen and did the page announce it | Browser console, `dataLayer` | One push with the right event name and values |
| 2. Container | Did the trigger match and the tag fire | Tag manager preview | The tag fired once on that event, variables filled |
| 3. Request | Did a hit leave the browser | Network tab, filter on `collect` | One request, status 204, the right event name and values |
| 4. Property | Did GA4 accept and show it | DebugView, then reports next day | The event with its parameters, not filtered out |

## The method
1. **Reproduce it** in a clean browser profile with no blockers. Do the action once.
2. **Check link 1.** Type `dataLayer` in the console and find the push.
3. **Check link 2.** In preview, click the event in the left column and read which tags fired and why others did not.
4. **Check link 3.** Read the request. The fields are in the table below.
5. **Check link 4.** DebugView for now, the report tomorrow.
6. **Stop at the first link that is wrong.** Fix there. Everything after it is a consequence.
7. **Retest the whole chain** and one neighbouring event, to prove nothing else broke.
8. **Log it.** Date, cause, fix, container version.

## Reading a GA4 request
| Field | Holds |
|---|---|
| `tid` | The measurement ID. Wrong ID, wrong property |
| `en` | The event name |
| `ep.name` | A text parameter |
| `epn.name` | A number parameter |
| `dl` | The page address |
| `cid` and `sid` | The browser id and the session id |
| `gcs` | The consent state. `G111` granted, `G100` denied |

A quick look at what the page has announced.

```js
console.table(window.dataLayer.filter(e => e.event).map(e => ({ event: e.event })));
```

## Symptoms and usual causes
| Symptom | Usual causes, most likely first |
|---|---|
| Event never arrives | Trigger name does not match the push exactly, including capitals. Tag paused. Consent denied. Wrong measurement ID. Your own blocker |
| Event counted twice | Two installs of the Google tag. Two triggers on one tag. A page load trigger plus a history change trigger. A thank you page that reloads. An event also created inside GA4 |
| Works in preview, missing in reports | Container not published. Your visits removed by the internal traffic filter. Reports not processed yet. Real visitors decline consent |
| Parameter shows `(not set)` | No custom dimension registered. Registered after the data was sent. The variable reads the value before it exists. Wrong key or nesting in the data layer |
| Sessions restart mid journey | A domain missing from the domain list. A redirect that drops the linker value. A payment provider not on the unwanted referrals list |
| Your own site as a referrer | Pages without the tag. Cross domain not configured. UTM tags on internal links |
| Data stopped overnight | A deploy removed the snippet. A container version changed a trigger. A new banner blocks everything. A security policy blocks the request |
| Revenue is zero or odd | Value sent as text. Currency missing. Price scraped from the page with a symbol in it |
| A spike from one city with no engagement | Bot traffic. Check the hostname and the pages hit |
| Two reports disagree | Different scope, one counts users and one sessions. Rows withheld on small numbers. Sampling in a large exploration. An `(other)` row |

## Worked example
Symptom given. Lead count doubled from 4 December. Nothing else changed.

| Link | What was found |
|---|---|
| 1. Site | One `generate_lead` push for each form send. The site is fine |
| 2. Container | The GA4 event tag fired twice. Once on the custom event and once on a history change trigger added in the version published on 3 December |
| 3. Request | Two requests with `en=generate_lead`, a second apart |
| 4. Property | Two events for each lead from 4 December |

Cause. The form moves to a thank you route without a reload, which fires the new history change trigger, and that trigger was attached to the lead tag by mistake. Fix. Remove the history change trigger from the lead tag, publish, retest. Note for reports. Leads from 4 December to the fix date are doubled and should be halved in any comparison.

## Rules that matter
- Change one thing, then retest. Two fixes at once hide which one worked.
- Test as a real visitor would. Logged out, consent given through the banner, outside the office network.
- Preview shows what the container did. Only the request and the property show what GA4 received.
- A fix does not repair old data. Say which dates are wrong and by how much.
- If the cause is not found, say so and list what was ruled out. Do not invent a cause.

## Output format
1. The symptom as expected against actual, and since when.
2. The four links with what was found at each, or not checked.
3. The cause in one sentence, or the shortlist of what remains.
4. The fix, who makes it and how to retest.
5. The dates and numbers affected and how to treat them in reports.
6. The log entry.

## Related skills
`gtm-setup` (how it should be built), `ga4-audit` (a full review, not one fault), `consent-mode`, `ecommerce-tracking`, `data-reconciliation` (when the fault is a gap between two systems), `traffic-drop-analysis` (when it is unclear whether tracking or real traffic changed).

## Limits
Say which links were checked directly and which rest on a description. Request field names are those GA4 used in December 2026. Without access to the site or the container, this skill returns the test steps for a person to run and the causes in order of likelihood.
