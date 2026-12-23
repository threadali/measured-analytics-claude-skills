---
name: gtm-setup
description: Build or tidy a Google Tag Manager container with a data layer contract for developers, a naming convention, variables, triggers that fire on real success, GA4 event tags, consent checks, a preview test and a versioned publish. Use when asked to set up Google Tag Manager or GTM, add a tag, create a trigger or variable, write a dataLayer push, track a form submit, button click or thank you page through GTM, organise a messy container, track a single page app, or explain how the data layer, triggers and tags fit together.
metadata:
  version: 1.0.0
---

# GTM setup

A container is a small program that runs on every page of the site. Treat it like one. This skill builds it from a written contract with the developers, names things so the next person can read them, and tests before publishing.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The site, its platform and whether pages reload or the site is a single page app.
2. The events to build, from the tracking plan. With no plan, write one with `measurement-plan` first.
3. Who can change the site's code, and how fast.
4. What is in the container today and what else loads tags. Plugins, theme settings, pasted code.

## The method
1. **One container, installed once.** The snippet high in the head, the fallback right after the opening body tag. Remove every other copy of the Google tag.
2. **Agree the data layer contract.** The site announces what happened. The container listens. Write each push the developers must add, with names and types.
3. **Create the variables.** A constant for each ID. One data layer variable for each value the tags need.
4. **Create the triggers** from the best signal available, using the ladder below.
5. **Create the tags.** One Google tag for GA4 on every page, then one GA4 event tag for each event, with its parameters mapped.
6. **Set consent.** Each tag requires the consent it needs. See `consent-mode`.
7. **Test in preview.** Each tag fires once, at the right moment, with every value filled. Then confirm in GA4 DebugView.
8. **Publish with a name and a note.** What changed, why and who asked.

## Trigger ladder
Use the highest rung the site allows. Lower rungs count attempts, not successes.

| Rung | Signal | Weakness |
|---|---|---|
| 1 | A data layer event pushed when the server confirms success | Needs a developer once |
| 2 | A thank you page view with its own address | Reloads and bookmarks count again |
| 3 | The built in form submission trigger | Misses forms sent by script and can fire on failed validation |
| 4 | A click on the button | Counts every click, including ones that ended in an error |

## Worked example, one lead event end to end
The developer adds this when the server accepts the quote form.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "generate_lead",
  form_name: "quote_request",
  service_type: "bookkeeping",
  lead_value: 150,
  currency: "USD"
});
```

The container gets these parts.

| Part | Name | Settings |
|---|---|---|
| Variable | `CONST - GA4 ID` | Constant holding the measurement ID |
| Variable | `DLV - form_name` | Data Layer Variable, key `form_name`, version 2 |
| Variable | `DLV - service_type` | Data Layer Variable, key `service_type`, version 2 |
| Variable | `DLV - lead_value` | Data Layer Variable, key `lead_value`, version 2 |
| Variable | `DLV - currency` | Data Layer Variable, key `currency`, version 2 |
| Trigger | `CE - generate_lead` | Custom Event, event name `generate_lead`, exact match |
| Tag | `GA4 - Config` | Google tag, ID from the constant, fires on Initialization for all pages |
| Tag | `GA4 - Event - generate_lead` | GA4 Event, event name `generate_lead`, parameters `form_name`, `service_type`, `value` from `DLV - lead_value`, `currency`, fires on `CE - generate_lead`, requires analytics consent |

What the test must show. In preview, one `generate_lead` event appears in the left column after a real form send, the event tag fired once, and all four variables hold values. In GA4 DebugView the event arrives with the same four values. Sending the form with a missing field fires nothing.

## Naming convention
| Item | Pattern | Example |
|---|---|---|
| Tag | `Platform - Type - Detail` | `GA4 - Event - generate_lead` |
| Trigger | `Type - Detail` | `CE - generate_lead`, `PV - thank you page` |
| Variable | `Type - Name` | `DLV - form_name`, `CONST - GA4 ID` |
| Folder | By platform | `GA4`, `Google Ads`, `Meta`, `Utilities` |
| Version | Date and change | `2026-12 lead events added` |

## Single page apps
The page does not reload, so the page view must be sent on each route change. Pick one way. Either GA4's own setting that listens for browser history changes, or a `page_view` pushed by the app on each route. Using both counts every page twice.

## Rules that matter
- Never run a hard coded Google tag next to the container for the same property.
- A trigger on all pages plus a history change trigger on the same tag doubles page views.
- Push values as the right type. Numbers as numbers, never "150.00 USD" as text scraped from the page.
- Clear the `ecommerce` object before each store push. See `ecommerce-tracking`.
- No personal data in the data layer unless a tag that needs it hashes it and consent allows it.
- A custom HTML tag runs any code on every page. Add one only when its source is known and reviewed.
- Pause, do not delete, a tag you are unsure about, and say why in the version note.

## Output format
1. The brief in four lines.
2. The data layer contract. Each push as code with names, types and when it fires.
3. Variables, triggers and tags as three tables using the naming convention.
4. The consent requirement for each tag.
5. The test script. Do this, expect that, for every event.
6. The version name and note.
7. What already loads on the site that must be removed, and open questions.

## Related skills
`measurement-plan` (what to build), `ga4-setup` (the property the tags send to), `ecommerce-tracking`, `conversion-tracking` (ad platform tags), `consent-mode`, `server-side-tracking`, `tracking-debugging` (when a tag misfires).

## Limits
This skill returns a build sheet. It does not publish a container. Say whether the container was seen or described. Names of menus and tag types are those of Google Tag Manager in December 2026.
