---
name: consent-mode
description: Wire a cookie banner to Google Consent Mode v2 correctly, covering the four consent signals, default and update commands, basic against advanced mode, regional defaults, tags that need their own consent checks, and the tests that prove nothing fires before a choice. Use when asked about Consent Mode v2, cookie consent and GA4 or Google Ads, a cookie banner that breaks tracking, why GA4 traffic dropped after adding a banner, ad_user_data or ad_personalization warnings in Google Ads, how to check that tags respect consent, or how to set up a consent platform with Google Tag Manager.
metadata:
  version: 1.0.0
---

# Consent mode

A cookie banner that is not wired to the tags does one of two things. It tracks people who said no, or it silently drops people who said yes. This skill wires the banner to Google's consent signals and proves the result in the browser.

This is a technical method, not legal advice. Which visitors must be asked, and for what, is a legal question for the business.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. Where the visitors are and where the business has decided consent is required.
2. The banner or consent platform in use and whether it has a Google Tag Manager template.
3. Every tag on the site, Google and others, and what each one stores or sends.
4. What Google Ads and GA4 show today. Warnings, a drop in data, missing audiences.

## The four signals
| Signal | Controls |
|---|---|
| `analytics_storage` | Analytics cookies and identifiers |
| `ad_storage` | Advertising cookies and identifiers |
| `ad_user_data` | Sending user data to Google for advertising |
| `ad_personalization` | Using the data for personalised ads and remarketing |

Map the banner's choices to the signals like this.

| Banner choice | Signals granted |
|---|---|
| Necessary only | None of the four |
| Analytics | `analytics_storage` |
| Marketing | `ad_storage`, `ad_user_data`, `ad_personalization` |

## The method
1. **List every tag** and the consent it needs. Analytics, marketing or none.
2. **Set the default before anything else runs.** All four signals denied for visitors who must be asked.
3. **Send the update** the moment a choice is made, on the same page, and again on every later page from the saved choice.
4. **Choose basic or advanced mode** with the owner, using the table below.
5. **Give other vendors' tags their own check.** They do not read Google's signals by themselves. Each needs a consent requirement in the tag manager.
6. **Set regional defaults** if visitors outside the consent regions should start as granted.
7. **Run the five tests.**
8. **Record the date** the banner went live. Traffic in reports will step down that day and that is expected.

## The default and the update
The default runs first, above the tag manager snippet or on the Consent Initialization trigger.

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    analytics_storage: 'denied',
    wait_for_update: 500
  });
</script>
```

The banner sends the update when the visitor chooses. This one is a visitor who accepted analytics only.

```js
gtag('consent', 'update', { analytics_storage: 'granted' });
```

A consent platform's own template does both for you. Use it and still run the tests.

## Basic or advanced
| | Basic | Advanced |
|---|---|---|
| Before a choice | Google tags do not load | Google tags load and send cookieless signals with no identifiers |
| After a no | Nothing is sent | Cookieless signals only |
| Modelling by Google | Little | Google can model part of the gap, once its volume thresholds are met |
| Who picks it | The cautious choice | The fuller data choice. Confirm it with whoever owns privacy decisions |

## The five tests
1. **Fresh visit, no choice.** In the tag manager preview, the consent tab shows the default as denied before the first tag. No analytics or ad cookie is set.
2. **Accept all.** The update arrives on the same page. Tags fire without a reload. The `gcs` value in the GA4 request reads `G111`.
3. **Reject all.** No marketing tag fires. In basic mode no Google request leaves. In advanced mode `gcs` reads `G100`.
4. **Analytics only.** `gcs` reads `G101`. No ad platform tag fires.
5. **Next page and next visit.** The saved choice is applied before any tag, and the banner does not ask again.

## What usually breaks
| Sign | Cause |
|---|---|
| Tags fire before the banner shows | The default is set too late, or not at all |
| Accepting needs a reload before tags fire | The banner saves the choice but sends no update |
| Google Ads warns about consent signals | `ad_user_data` and `ad_personalization` are not sent |
| The Meta or LinkedIn tag ignores the banner | The tag has no consent requirement of its own |
| GA4 traffic fell on the day of launch | Expected. Visitors who decline are no longer counted |
| Traffic fell far more than the decline rate | The update is not reaching the tags of people who accepted |
| The banner returns on every page | The choice is not being saved |

## Rules that matter
- The default must be the first thing that happens. Order is the most common fault.
- Never default to granted for visitors who must be asked.
- A reject button that is harder to reach than accept is a design choice with legal weight. Flag it and let the owner decide.
- Compare numbers across the launch date with care. The definition of a visitor changed that day.
- Do not use server side tracking to send what the visitor declined.

## Output format
1. The brief in four lines.
2. The tag list with the consent each needs.
3. The default and update code or the consent platform settings.
4. Basic or advanced, with the reason, marked as the owner's decision.
5. The five test results, or not checked.
6. What reports will look like after launch and the date to annotate.
7. Open questions, including the ones for legal counsel.

## Related skills
`gtm-setup` (where the consent checks live), `ga4-setup`, `conversion-tracking` (ad tags that need consent), `server-side-tracking`, `tracking-debugging`, `traffic-drop-analysis` (a drop after a banner launch).

## Limits
Not legal advice. Say which tests were run in a browser and which were not. Signal names and the `gcs` values are those of Google's consent mode in December 2026. Google sets the thresholds for modelling and small sites often do not reach them.
