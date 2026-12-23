---
name: server-side-tracking
description: Decide whether server side tracking is worth it and plan it, covering a server side Google Tag Manager container on your own subdomain, the Meta Conversions API and other server events, event id deduplication with the browser tag, consent forwarding, cost and the before and after test that proves it helped. Use when asked about server side tracking, server side tagging, server side GTM or sGTM, the Conversions API or CAPI, first party tracking, losing conversions to ad blockers or Safari cookie limits, how to deduplicate pixel and server events, or whether a small site needs server side tracking at all.
metadata:
  version: 1.0.0
---

# Server side tracking

Server side tracking moves part of the measurement from the visitor's browser to a server you control. It recovers some lost signal and gives you control over what each vendor receives. It also costs money and attention every month, so the first job is to decide whether it pays.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. Monthly ad spend by platform and how much of the budget is steered by platform conversions.
2. The gap today between platform or GA4 conversions and the backend.
3. Whether the browser setup is already clean. One container, events on success, consent wired.
4. Who will host and maintain a server container, and the budget for it.

## Is it worth it
| Situation | Answer |
|---|---|
| Browser tracking is still messy | Not yet. Fix the browser setup first. A server copies its mistakes |
| Small spend, short buying cycle, gap under control | No. The monthly cost and upkeep outweigh the gain |
| Meaningful spend on Meta or Google, bidding on conversions, a visible gap | Yes |
| Long buying cycle where the sale happens offline days later | Yes, mainly to send CRM outcomes back |
| The aim is to track people who declined consent | No. That is not what it is for and it puts the business at legal risk |

## What it fixes and what it does not
| It helps with | It does not fix |
|---|---|
| Requests to vendor domains blocked in the browser | A visitor who declined consent |
| Short lived browser cookies, by setting them from your own server | Attribution disagreements between platforms |
| Page weight, by moving vendor scripts off the page | Events that were wrong before they left the browser |
| Control over which fields each vendor receives | App tracking limits on phones |
| Sending offline outcomes from the CRM | The need to test and maintain it |

## The method
1. **Clean the browser side** and record a two week baseline of conversions by platform against the backend.
2. **Create the server container** and host it. A cloud host you manage or a managed service.
3. **Map it to your own subdomain**, such as `metrics.example.com`, on the same site as the pages, so cookies are first party.
4. **Point the Google tag at it.** The web container keeps sending one stream of events. The server container receives it.
5. **Add the server tags.** GA4 first, then each ad platform's server event.
6. **Deduplicate.** The browser creates one `event_id` for each event and sends it to both the browser pixel and the server. The platform keeps one.
7. **Forward consent.** The consent state travels with every event and each server tag obeys it.
8. **Test both containers in preview** side by side, then compare two weeks after launch with the baseline.

## Deduplication
| Platform | The rule |
|---|---|
| Meta | Browser and server events with the same event name and the same `event_id` count once |
| TikTok | The same `event_id` on the pixel and the Events API counts once |
| LinkedIn | The same event id on the Insight Tag and the Conversions API counts once |
| Google Ads | The same order id on the conversion counts once |

Create the id once in the browser, for example the order number plus the event name, and pass that same value both ways. Two ids made separately never match.

## The proof it helped
| Measure | Before | After | Reading |
|---|---|---|---|
| Platform conversions as a share of backend orders | Fill | Fill | Should rise toward, not above, the backend |
| Share of events received from both sides | Not applicable | Fill | Most events should arrive both ways |
| Events counted twice | Fill | Fill | Should be none. A rise means the ids do not match |
| Monthly hosting cost | 0 | Fill | Compare with the value of the recovered conversions |

## Rules that matter
- More conversions than the backend after launch means double counting, not success.
- Send each vendor only the fields it needs. The server makes that possible, so use it.
- Hash emails and phones before they leave your server and send them only with consent.
- Keep the browser pixel unless the platform advises otherwise. The two together with one id is the usual setup.
- Set a cost alert on the host. Request logging left on can cost more than the servers.
- Name an owner. A server container nobody watches fails silently.

## Output format
1. The brief in four lines.
2. The verdict. Worth it now, later or not, with the reason from the table.
3. The architecture in five lines. What sends, what receives, the subdomain, the vendors.
4. The event list with the id used for deduplication.
5. The consent rule for each server tag.
6. The baseline and the after launch comparison table.
7. Cost to expect, who maintains it and open questions.

## Related skills
`conversion-tracking` (what each platform needs), `gtm-setup` (the web container), `consent-mode`, `data-reconciliation` (the baseline against the backend), `attribution-analysis`.

## Limits
Hosting prices and platform rules change, so get the current price from the host and the current deduplication rule from each platform's help pages. Say whether the baseline numbers were supplied or are still needed. This is a plan. It does not deploy a server.
