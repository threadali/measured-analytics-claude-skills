# Measured · Claude Analytics Skills and Agents for GA4, Tag Manager and Conversion Tracking

Claude analytics skills for Claude Code that make your marketing numbers trustworthy. You get 18 skills and 6 agents for GA4 setup and audits, Google Tag Manager, conversion tracking, UTM links, marketing attribution, GA4 BigQuery SQL, dashboards and reports. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 18](https://img.shields.io/badge/skills-18-brightgreen.svg)](#the-18-analytics-skills)
[![Agents 6](https://img.shields.io/badge/agents-6-brightgreen.svg)](#the-analytics-agent-team)

**Who it is for.** Marketers, founders, store owners, freelancers and agencies who decide budgets from Google Analytics and ad platform numbers and are not sure those numbers are right.

**What you get.**

- A tracking plan that starts from your decisions, with every event name checked against GA4's rules
- A GA4 property set up in the right order, or an audit that says which numbers you can trust today
- A Google Tag Manager build sheet a developer can follow, with events that fire on real success
- Conversion tracking for Google Ads, Meta, LinkedIn, TikTok and Microsoft Ads without double counting
- Consent Mode v2 wired and tested, and a straight answer on whether server side tracking pays for you
- UTM links built and checked before they go out
- A method for the day traffic drops, for tools that disagree and for finding which channel really works
- Seven small scripts that do the sums, so no number is guessed from a screen
- Nothing changed in your accounts without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/measured-analytics-claude-skills
/plugin install measured-analytics@measured-analytics
```

Then just ask. "Audit our GA4 setup", "Why does GA4 not match Shopify", "Build a UTM link for the newsletter" or "Why did organic traffic drop last week". Claude picks the right analytics skill by itself.

Prefer plain files? Copy the skills and agents into your Claude folder instead.

```
git clone https://github.com/threadali/measured-analytics-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r measured-analytics-claude-skills/skills/* ~/.claude/skills/
cp measured-analytics-claude-skills/agents/*.md ~/.claude/agents/
```

## The 18 analytics skills

The skills follow the order real measurement work takes. Decide what to measure, set it up, check it, then analyse and report.

```mermaid
flowchart LR
  A[Plan] --> B[Set up]
  B --> C[Check]
  C --> D[Analyse]
  D --> E[Report]
  E --> A
```

### Measurement plan, GA4 setup and Google Tag Manager skills

| Skill | Ask it to |
|---|---|
| `measurement-plan` | Turn business decisions into KPIs and a tracking plan a developer can build from |
| `ga4-setup` | Configure a new GA4 property in the right order, before data is lost for good |
| `gtm-setup` | Design a Google Tag Manager container, the data layer and tags that fire on real success |
| `ecommerce-tracking` | Write the GA4 ecommerce events and purchase payload for a store, and stop doubled revenue |

### Conversion tracking, consent mode and UTM skills

| Skill | Ask it to |
|---|---|
| `conversion-tracking` | Set up or fix conversions for Google Ads, Meta, LinkedIn, TikTok and Microsoft Ads |
| `server-side-tracking` | Decide whether server side tracking pays for you, then plan it with deduplication |
| `consent-mode` | Wire a cookie banner to Consent Mode v2 and prove nothing fires before a choice |
| `utm-tracking` | Set a UTM naming convention, build campaign links and catch mistakes before they go out |
| `ai-traffic-tracking` | Measure visits from ChatGPT, Perplexity, Gemini and other AI assistants in GA4 |

### GA4 audit and tracking debugging skills

| Skill | Ask it to |
|---|---|
| `ga4-audit` | Audit a GA4 property and say which numbers can be trusted today |
| `tracking-debugging` | Find why one event is missing, doubled or showing as not set |
| `data-reconciliation` | Explain why GA4, the store, the CRM and the ad platforms disagree, and which to use |

### Marketing analytics, attribution and reporting skills

| Skill | Ask it to |
|---|---|
| `traffic-drop-analysis` | Work out why traffic, leads or sales dropped, and whether the drop is real |
| `funnel-analysis` | Find the funnel step that loses the most people and compare phone with desktop |
| `attribution-analysis` | Decide which channels really drive sales when every platform claims the credit |
| `ga4-bigquery` | Write GA4 BigQuery SQL for sessions, sources, revenue and funnels without a large bill |
| `marketing-dashboard` | Design a KPI dashboard that answers one question on one screen |
| `analytics-reporting` | Write a monthly report that leads with the conclusion and ends with actions |

## UTM builder, tracking plan checker and five more scripts

Seven small scripts ship inside the skills. They use the Python standard library only, so there is nothing to install. Claude runs them for you, or you can run them yourself.

| Script | What it does |
|---|---|
| `lint_tracking_plan.py` | Checks event and parameter names against GA4 naming rules and limits |
| `utm.py` | Builds a campaign URL, or checks a file of links for UTM mistakes |
| `check_purchase.py` | Validates a GA4 purchase payload before it goes live |
| `reconcile_orders.py` | Matches store orders with analytics purchases by order id |
| `change_breakdown.py` | Shows which channel, page or device explains a drop or rise |
| `funnel.py` | Works out step rates, the biggest leak and whether a gap between two segments is real |
| `compare_periods.py` | Compares the latest period with the one before and with the same days last year |

The UTM checker on a sample file of seven campaign links.

```
$ python skills/utm-tracking/scripts/utm.py lint skills/utm-tracking/assets/sample-links.csv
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

The order matcher on a sample store export and a sample GA4 export. It finds that nearly every missing order was paid through one provider.

```
$ python skills/data-reconciliation/scripts/reconcile_orders.py --backend skills/data-reconciliation/assets/sample-backend-orders.csv --analytics skills/data-reconciliation/assets/sample-ga4-transactions.csv --by payment_method
Backend orders               60   value 8,891.93
Analytics rows               52, 50 different ids   value 7,595.82
Matched by id                49   capture rate 81.7% of backend orders
Missing from analytics       11   value 1,630.89
In analytics, not backend    1   value 1.00
Counted more than once       2 ids, 2 extra rows
Value differs on a match     3 orders, analytics minus backend -82.53

Missing ids                  1006, 1025, 1030, 1032, 1034, 1044, 1045, 1047 and 3 more
Extra ids                    test-001
Repeated ids                 1012, 1038
Value gap ids                1007, 1023, 1041

Missing orders by payment_method
  payment_method           Orders  Missing  Missing rate
  paypal                       10        8         80.0%
  card                         36        3          8.3%
  klarna                       14        0          0.0%

Verdict                      Capture rate 81.7% against a working line of 90%. Next steps
                             1. Stop the purchase event firing again on reload or on a second tag.
                             2. Check the extra ids for test orders, another store or a different date cut off.
                             3. Look at the missing orders by payment method, device and browser to find the pattern.
                             4. Agree one definition of value. Tax, shipping, discounts and currency are the usual gaps.
```

Every script example in this README and in the skills is run by `scripts/validate.py`, which fails if a script no longer prints what the page shows.

## The analytics agent team

Talk to `analytics-lead`. It plans the job and hands parts to the GA4 specialist, tag manager engineer, attribution analyst, dashboard builder and data QA checker, then checks their work and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

## A worked example

One request to the `traffic-drop-analysis` skill about a made up outdoor gear store. Sessions fell from 41,870 to 34,310 in a week. The owner pasted the numbers by channel and said store orders fell about 17 percent too.

Claude loaded the skill from those plain words and ran the breakdown script on the pasted numbers.

```
$ python skills/traffic-drop-analysis/scripts/change_breakdown.py --rows "Organic Search=21450,13920" "Paid Search=8300,8140" "Direct=6480,6655" "Email=3020,2890" "Organic Social=1610,1540" "Referral=940,985" "AI assistants=70,180"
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

Then it answered. The drop is real, because store orders fell and they do not depend on analytics. It sits in one channel, so an outage or a tracking fault is ruled out. It did not name a cause it could not prove. It gave a table of what to look for in Search Console and what each finding would mean, told the owner not to rewrite pages yet, and listed what it had not checked. The full reply, unedited, is in [docs/examples/first-traffic-drop-analysis.md](docs/examples/first-traffic-drop-analysis.md).

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked. Numbers are worked out, not read off a screen. It never invents a benchmark or a cause, and it treats your store or CRM as the record of revenue. It never designs a way around a visitor who declined cookies. Suggestions stay suggestions until you confirm them. Nothing is published or changed in your accounts for you.

## FAQ

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that tells Claude how to do one job. Claude reads the short description of each skill and loads the full method only when your request needs it. Install this set with the two plugin commands above or copy the folders into `~/.claude/skills`.

### Can Claude set up or audit Google Analytics 4?

Yes, when it follows a method. The `ga4-setup` skill gives the settings in the order they must be made, with the ones that cannot be fixed later marked. The `ga4-audit` skill checks seven areas and ends with a plain verdict on which numbers you can trust.

### Does it connect to my GA4 account?

Not by itself. The skills work from what you share, such as exports, screenshots, numbers you paste and what Claude can see on your live site. If your Claude setup has a Google Analytics connector, the skills use what it returns.

### Why does GA4 not match Shopify or my store?

GA4 counts only visitors whose browser ran the tag and who accepted cookies, so it normally shows fewer orders than the store. A buyer who never returns from the payment page is missed as well. The `data-reconciliation` skill lines the two up, and its script matches orders by id to show what is missing and why.

### How do I track ChatGPT traffic in GA4?

Build a custom channel group with a rule on the session source. The `ai-traffic-tracking` skill gives the rule and the report, and it says plainly what GA4 cannot see, such as visits from an assistant's phone app and clicks from AI answers inside Google search.

### What is a key event in GA4?

A key event is an action you mark as important, such as a lead or a purchase. Google renamed GA4 conversions to key events in 2024. The word conversion now belongs to Google Ads. Most sites need two to five key events.

### Why do my campaigns show as Unassigned in GA4?

Usually because the UTM medium is one GA4 does not recognise, or a tag is misspelt. The `utm-tracking` skill lists the mediums GA4 understands and its script shows the channel each link will most likely land in.

### What is Consent Mode v2 and do I need it?

It is how a cookie banner tells Google tags what a visitor allowed, through four signals. If you ask visitors for consent and use GA4 or Google Ads, the banner has to send those signals. The `consent-mode` skill wires it and gives five tests. Whether you must ask is a legal question for your business.

### Do I need server side tracking?

Often not. It pays when you spend real money on ads, bid on conversions and can see a gap. It does not pay when the browser setup is still messy. The `server-side-tracking` skill gives a verdict before any design.

### Why did my traffic drop?

First find out whether it dropped at all, or whether tracking changed. Then find which channel, page or device holds the drop. The `traffic-drop-analysis` skill works in that order and its script ranks the segments by their share of the change.

### Does it work outside Claude Code?

The plugin install is for Claude Code. Each skill is a standard `SKILL.md` folder, so the same folders work anywhere Claude skills are supported. The agents need Claude Code.

### Will it change anything in my accounts?

No. Every skill returns a plan, a sheet, a query or a report for you to review. You apply it.

### Is it free?

Yes. The skills are MIT licensed. You only need your own Claude plan.

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Page One](https://github.com/threadali/page-one-seo-claude-skills) | SEO from first audit to page one |
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | AEO and getting named in AI answers |
| [Click Magnet](https://github.com/threadali/click-magnet-ads-claude-skills) | Paid ads |
| [Converted](https://github.com/threadali/converted-cro-claude-skills) | Conversion rate optimization and A/B tests |
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Pixel Perfect](https://github.com/threadali/pixel-perfect-design-claude-skills) | Design |
| [Ship It](https://github.com/threadali/ship-it-webdev-claude-skills) | Web development |
| [Feed Worthy](https://github.com/threadali/feed-worthy-social-claude-skills) | Social media content |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |

## Why I built this

I run an SEO and marketing agency, and the first thing we find on most new accounts is that the numbers cannot be trusted. Page views counted twice, sales credited to the payment page, three spellings of the same campaign. These are the checks my team runs before we report a single number. I wanted Claude to work the same way, sums done by script and honest about what it could not check.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Run `python scripts/validate.py` before you send one. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
