---
name: conversion-tracking
description: Set up, audit or fix conversion tracking for ad platforms, covering Google Ads, Meta, LinkedIn, TikTok and Microsoft Ads, with one primary conversion for each real outcome, values, click ids, enhanced conversions, browser and server events without double counting, offline conversions from the CRM and the checks that prove each platform is recording. Use when asked to set up or fix conversion tracking, the Meta pixel or Conversions API, Google Ads conversions or enhanced conversions, why an ad platform shows no conversions or too many, whether to import GA4 key events into Google Ads, how to send qualified leads or closed deals back to ad platforms, or to audit pixels before scaling spend.
metadata:
  version: 1.0.0
---

# Conversion tracking

Analytics tells you what happened. An ad platform's conversions tell its bidding what to chase. Feed it late, doubled or junk signals and it spends your money chasing the wrong people. This skill sets a clean signal for each platform and proves it arrives.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The platforms in use and the monthly spend on each.
2. The real outcomes. An order, a booked call, a qualified lead, a closed deal.
3. What exists today. Tags, pixels, imports, and what each platform reports against the backend.
4. Where the consent banner applies and whether the site collects an email or phone at conversion.

## The method
1. **List every conversion action** on every platform, with its source, its count setting and whether bidding uses it.
2. **Choose one primary action for each real outcome** on each platform. Everything else is set to observe only.
3. **Fire on confirmed success** with a value, a currency and the order or lead id.
4. **Keep the click id.** Store it with the lead in a hidden form field and in the CRM, so later sales can be sent back.
5. **Add first party match data** where consent allows. Hashed email or phone at the moment of conversion.
6. **Send the server copy** where spend justifies it, with the same event id as the browser event so the platform keeps one. See `server-side-tracking`.
7. **Pass consent** to every tag. See `consent-mode`.
8. **Verify in each platform's own tool**, then compare seven days of platform counts with the backend.

## Platform sheet
| Platform | Browser tag | Server route | Click id to keep | Repeat protection | Where to verify |
|---|---|---|---|---|---|
| Google Ads | Google tag with a conversion event, or an imported GA4 key event | Enhanced conversions, offline import | `gclid`, `gbraid`, `wbraid` | Order id as transaction id | Conversion status and Tag Assistant |
| Meta | Pixel | Conversions API | `fbclid`, kept in the `_fbc` cookie | Same event name and `event_id` from both sides | Events Manager test events |
| LinkedIn | Insight Tag | Conversions API | `li_fat_id` | Event id from both sides | Campaign Manager conversion status |
| TikTok | Pixel | Events API | `ttclid` | Same `event_id` from both sides | Events Manager test events |
| Microsoft Ads | UET tag | Offline conversion import | `msclkid` | The goal's count setting, unique or all | UET Tag Helper and goal status |

## Primary or observe only
| Situation | Setting |
|---|---|
| The outcome the business is paid for | Primary |
| The same outcome arriving a second way, such as a GA4 import beside the platform tag | Observe only, or remove |
| A soft step such as a page view or a scroll | Observe only |
| Leads where quality varies | Primary on the qualified lead sent back from the CRM once volume allows |

## Count settings
- **Orders.** Count every one.
- **Leads.** Count one for each click, so a person who sends the form twice is one lead.
- **Value.** Real order value for stores. For leads, an agreed value for each lead type, revised when close rates are known.

## Audit verdicts
| What you see | Verdict |
|---|---|
| Platform conversions above the backend count | Over counting. Look for two primary actions on one outcome, a tag on a page that reloads, or a missing repeat key |
| Platform conversions far below the backend | Under counting. Look for consent blocking, a tag that fires on click and not on success, or a broken thank you page |
| Conversions with no value | Value or currency is not passed. Value based bidding cannot work |
| Browser and server events both counted | The event id differs between the two or is missing |
| A jump on the day a tag changed | Treat the new number as a new baseline, not as growth |

## Rules that matter
- Never optimise toward a click on a button. It rewards the platform for cheap clicks.
- One source for each outcome. A GA4 import and a platform tag on the same order, both primary, doubles reported sales.
- Hash personal data before it leaves the browser or server, and send it only with consent.
- A platform's own count is its claim. Judge channels against the backend with `attribution-analysis`.
- Changing the primary action resets the platform's learning. Plan the change and avoid peak weeks.
- Write the date of every change in a log. A conversion jump without a log entry is a tracking change until proven otherwise.

## Output format
1. The brief in four lines.
2. The conversion action inventory. Platform, action, source, count setting, primary or observe, problem found.
3. The target setup for each platform from the platform sheet.
4. The changes to make, in order, with who does each.
5. The verification result for each platform, or not checked.
6. Seven day comparison of platform counts with the backend, when numbers are given.
7. Open questions with a recommended answer for each.

## Related skills
`gtm-setup` (build the tags), `server-side-tracking` (the server copy), `consent-mode`, `ecommerce-tracking` (the purchase data), `attribution-analysis` (which platform to believe), `data-reconciliation`.

## Limits
Say which accounts were seen and which were described. Platform menus, tool names and default windows are those of December 2026 and change often. This skill proposes settings. A person applies them in each ad account.
