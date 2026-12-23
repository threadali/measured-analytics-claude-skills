---
name: ga4-setup
description: Set up or configure a Google Analytics 4 property in the right order, covering the data stream, enhanced measurement, data retention, internal traffic filters, cross domain tracking, unwanted referrals, key events, custom dimensions, Google Signals, attribution settings and the links to Google Ads, Search Console and BigQuery, with a check that data arrives. Use when asked to set up GA4 or Google Analytics, install or configure a new property, what settings to change after creating a property, how to exclude internal traffic, set up cross domain tracking, mark a key event or conversion in GA4, register a custom dimension, or link GA4 to another Google product.
metadata:
  version: 1.0.0
---

# GA4 setup

A new GA4 property works out of the box and is wrong in about ten places. Most of those settings do not apply backwards, so the order matters and the first day matters most.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The sites and apps to measure and every domain a visitor crosses on the way to a sale or lead. Checkout, booking tool, payment page.
2. The tracking plan, or the three to five actions that count. With none, write a short one first with `measurement-plan`.
3. How the tag goes on the site. Google Tag Manager, a platform plugin or code.
4. The reporting time zone, the currency and where the business must ask for consent.

## The method, in this order
1. **Property.** One property for one business. A site and its app share a property when the same people use both. Set the time zone and currency now, because changing them later does not restate old data.
2. **Web data stream.** Create it and open enhanced measurement. Keep page views, scrolls, outbound clicks, site search and file downloads. Turn form interactions off if the site's forms are not standard, because that event misfires often, and track forms from the plan instead.
3. **Install once.** One Google tag on every page, through Google Tag Manager where possible. Never a plugin and a container and pasted code together.
4. **Data retention.** Set event data retention to 14 months. The default is 2 months and it limits every exploration.
5. **Internal traffic.** Define the office and agency addresses, then set the data filter to Testing, check it, and set it to Active. An active filter removes data for good.
6. **Domains.** List every domain the visitor crosses under the tag's domain settings. Add payment and login providers to the unwanted referrals list so a sale is not credited to the payment page.
7. **Events and key events.** Build the events from the plan. Mark the key events. For leads, count once in a session so a double submit is one lead. For orders, count every event.
8. **Custom dimensions.** Register each custom parameter from the plan. Until it is registered it cannot be used in reports.
9. **Signals and identity.** Decide on Google Signals. It adds demographics and it also causes rows to be withheld on small numbers. When reports hide rows, switch the reporting identity to device based.
10. **Attribution settings.** Leave the reporting model on data driven unless there is a reason. Note the lookback windows, 30 days for first visits and 90 days for other key events by default, and set them to match the real buying cycle.
11. **Links.** Google Ads, Search Console and Merchant Center where used. Link BigQuery on day one, because the export starts on the day of the link and never backfills.
12. **Consent.** Wire the banner before launch with `consent-mode`.
13. **Access.** The business owns the account from a company login. At least two administrators. Agencies get a role, not ownership.
14. **Check that data arrives.** Use the steps below, then add an annotation with the launch date.

## What does not apply backwards
| Setting | What happens if it is late |
|---|---|
| Data retention | Older event data is already gone from explorations |
| Internal traffic filter | Earlier visits from the team stay in the numbers |
| Key events | An event counts as a key event only from the day it is marked |
| Custom dimensions | Values sent before registration are not reportable |
| BigQuery link | No raw data from before the link |
| Time zone and currency | Old data keeps the old setting |

## Check that data arrives
1. Open the site with the Tag Assistant preview on. One Google tag fires on each page, once.
2. In GA4 open DebugView. Walk the journey and see each planned event arrive with its parameters.
3. Cross a domain boundary. The address gains a `_gl` value and the session does not restart.
4. Complete one test lead or order. The key event shows with the right value and currency.
5. Next day, open the reports. The numbers are there, the team's visits are not, and the top referrers do not include your own domain or a payment provider.

## Rules that matter
- One install. Two installs double every page view and make engagement look perfect.
- Do not build events in the GA4 interface when the site can send them properly. Interface made events are hard to audit.
- Do not mark a page view or a click as a key event unless it truly means money.
- Write down every setting changed, with the date. The next person will need it.
- Standard reports can take a day or two to settle. Do not judge a launch on the first morning.

## Output format
1. The brief in four lines.
2. A settings sheet as a table. Setting, where it lives, set to, why, who does it, checked yes or no.
3. Key events and custom dimensions to create, taken from the plan.
4. The domain list and the unwanted referrals list.
5. The five arrival checks with the result of each, or marked not checked.
6. What cannot be recovered because it was set late, in plain words.
7. Open questions with a recommended answer for each.

## Related skills
`measurement-plan` (what to track), `gtm-setup` (how the tag and events get on the site), `consent-mode`, `ecommerce-tracking`, `ga4-audit` (check a property that already exists), `ga4-bigquery`.

## Limits
Menu names and limits are those of standard GA4 properties as read in December 2026, and Google moves menus often, so describe the setting as well as the path. Say which checks were run and which were not. This skill does not change a live property. It returns the sheet for a person to apply.
