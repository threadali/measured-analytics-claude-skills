---
name: utm-tracking
description: Create a UTM naming convention, build campaign URLs and check a list of tagged links for mistakes that split or lose traffic in GA4, with a script that builds one link or lints a whole file and shows the GA4 channel each link will most likely land in. Use when asked for UTM parameters, a UTM builder or campaign URL, a UTM naming convention or taxonomy, how to tag email, social, QR code, influencer or ad links, why campaigns show as Unassigned, direct or (not set) in GA4, how to clean up messy source and medium values, or whether a link should have UTMs at all. Use it whenever tagged links are shared for checking, even when the mistakes look easy to spot, because it runs the lint script.
metadata:
  version: 1.0.0
---

# UTM tracking

UTM tags are typed by many hands and read by one report. One capital letter makes a second row, one wrong medium sends a campaign to Unassigned, and nobody notices until the monthly numbers are split in three. This skill sets one convention and checks links before they go out.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The channels that send traffic. Email, social, paid, partners, print, messaging.
2. Who creates links and with what. A sheet, a tool, by hand.
3. How source and medium look in GA4 today. The messy rows, the Unassigned share.
4. Which ad platforms tag links by themselves.

## The method
1. **Write the convention on one page.** Allowed mediums, how sources are spelt, the campaign pattern.
2. **Use a medium GA4 understands.** The table below lists the safe ones.
3. **Name sources as the place.** `facebook`, `newsletter`, `partner_name`. One spelling each.
4. **Name campaigns to a pattern.** Date, goal, theme, such as `202612_leads_winter_offer`. The same campaign keeps the same name on every channel.
5. **Build links with a tool, never by typing.** The script or one shared sheet.
6. **Lint before sending** with the script. Every batch of links, every time.
7. **Check after launch.** The campaign shows in GA4 under the expected source, medium and channel within a day.
8. **Keep a register.** Every link built, with date, owner and where it was used.

## The parameters
| Parameter | Answers | Example | Needed |
|---|---|---|---|
| `utm_source` | Where the click came from | `newsletter` | Always |
| `utm_medium` | What kind of channel | `email` | Always |
| `utm_campaign` | Which push | `202612_leads_winter_offer` | Always |
| `utm_content` | Which link or creative | `hero_button` | When there is more than one link |
| `utm_term` | Which keyword or audience | `bookkeeping_software` | Paid search without auto tagging |
| `utm_id` | The campaign's id for cost import | `c_1042` | When ad cost is imported |

## Mediums GA4 understands
| Medium | Use for | Lands in |
|---|---|---|
| `cpc` | Paid search clicks | Paid Search |
| `paid_social` | Paid ads on social sites | Paid Social |
| `social` | Organic posts and profile links | Organic Social |
| `email` | Newsletters and automated email | Email |
| `affiliate` | Affiliate partners | Affiliates |
| `referral` | Partner sites and guest posts | Referral |
| `display` | Banner ads | Display |
| `sms` | Text messages | SMS |
| `audio` | Podcast ads | Audio |

Anything else, such as `qr`, `offline` or `influencer` with an unknown source, lands in Unassigned unless a custom channel group gives it a home. That is fine when planned and a mess when not.

## The script
Run it from the skill's folder. A sample file of links is in `assets/sample-links.csv`.

```
$ python scripts/utm.py build --url "https://example.com/spring?ref=1#top" --source Newsletter --medium email --campaign "Spring Sale 2026" --content hero_button
Tagged URL        https://example.com/spring?ref=1&utm_source=newsletter&utm_medium=email&utm_campaign=spring_sale_2026&utm_content=hero_button#top
Source and medium newsletter / email
Likely channel    Email
Note              utm_source changed from 'Newsletter' to 'newsletter'. Lowercase, no spaces.
Note              utm_campaign changed from 'Spring Sale 2026' to 'spring_sale_2026'. Lowercase, no spaces.
```

```
$ python scripts/utm.py lint assets/sample-links.csv
Level  Line  Finding
WARN      2  utm_source=Facebook has capital letters. GA4 treats it as a different value from facebook.
WARN      3  utm_medium=Paid Social has capital letters. GA4 treats it as a different value from paid social.
WARN      3  utm_medium='Paid Social' has a space. Use an underscore.
WARN      4  Medium 'guest_post' with source 'partner_blog' will most likely land in Unassigned.
ERROR     5  UTM on a link inside your own site. It overwrites the real source of the visit.
ERROR     6  utm_souce is not a UTM parameter GA4 reads. Check the spelling.
ERROR     6  utm_source is missing.
ERROR     7  UTM parameters sit after the # sign. GA4 does not read them there.
WARN    all  utm_campaign is written 2 ways, spring-sale, spring_sale. Pick one.
WARN    all  utm_medium is written 2 ways, Paid Social, paid_social. Pick one.
WARN    all  utm_source is written 2 ways, Facebook, facebook. Pick one.

Links checked         7
Links with a problem  6
Errors and warnings   4 and 7
Verdict               Fix the errors before these links go out.
```

Use `python3` where `python` is not found. The lint file is one URL on each line, or a CSV with a `url` column. Add a `found_on` column with the page that carries each link and it also catches tags on links inside your own site.

For a few links pasted into the chat, skip the file.

```
python scripts/utm.py lint --url "https://example.com/sale?utm_source=Facebook&utm_medium=email&utm_campaign=sale"
```

## Where not to use UTMs
- **Links inside your own site.** A tagged banner on the homepage overwrites the real source of the visit. Track internal promotions with an event.
- **Google Ads with auto tagging on.** Leave auto tagging on. Add UTMs only as a fallback and keep them in agreement with the campaign.
- **Organic search and plain referrals.** GA4 reads these without help.
- **Anything with personal data.** No emails, names or customer ids in a tag. The address is stored and shared.

## Rules that matter
- Lowercase everything. GA4 treats `Email` and `email` as two channels.
- Underscores between words, no spaces.
- Tags describe the link, not the person. `utm_content=hero_button`, not the subscriber's name.
- Old data cannot be retagged. Fix the convention going forward and group old spellings in the report.
- Redirects and link shorteners must pass the tags through. Test one click before a send.

## Output format
1. The brief in four lines.
2. The convention on one page. Mediums, source spellings, campaign pattern, with examples.
3. The built links as a table, with the likely channel for each.
4. The lint output and the fixed links.
5. The register columns to keep.
6. How to check the campaign in GA4 after launch.
7. Open questions with a recommended answer for each.

## Related skills
`ga4-setup` (channel settings), `ai-traffic-tracking` (a custom channel group), `attribution-analysis` (reading the channels once they are clean), `tracking-debugging`, `analytics-reporting`.

## Limits
The channel shown by the script is a likely match worked out from Google's published channel rules and a short list of well known sites. GA4 uses a longer list, so confirm the first tagged visit in the real property. The script checks the links you give it. It does not crawl a site.
