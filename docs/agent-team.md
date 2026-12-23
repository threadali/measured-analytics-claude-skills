# The agent team

A team of Claude Code agents that work like a real analytics team. You talk to the analytics lead. The lead plans the work, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is published, launched or changed in a live account without your approval.

| Agent | Does | Skills it uses |
|---|---|---|
| `analytics-lead` | Plans, writes the measurement plan, hands off, checks and reports back | measurement-plan, and all others through the team |
| `ga4-specialist` | Sets up and audits GA4, plans store tracking, measures AI traffic, writes export queries | ga4-setup, ga4-audit, ecommerce-tracking, ai-traffic-tracking, ga4-bigquery |
| `tag-manager-engineer` | Designs the container and data layer, ad platform conversions, server side tagging and consent | gtm-setup, conversion-tracking, server-side-tracking, consent-mode, ecommerce-tracking |
| `attribution-analyst` | Works out channel credit, tagging rules, funnels and the cause of a drop | attribution-analysis, utm-tracking, funnel-analysis, traffic-drop-analysis, ga4-bigquery |
| `dashboard-builder` | Designs dashboards and writes performance reports | marketing-dashboard, analytics-reporting |
| `data-qa-checker` | Finds broken events and explains numbers that disagree | tracking-debugging, data-reconciliation, ga4-audit, measurement-plan |

## How a job flows
1. You ask the lead, for example "can we trust our GA4 numbers before we raise the ad budget".
2. The lead restates the brief in five lines and plans the tasks.
3. Each specialist gets a short brief with the goal, inputs, scope and what done looks like.
4. The lead checks each result and sends back anything with a gap.
5. You get one answer with the conclusion first, then the findings or the plan, then open questions with a recommended answer for each.

## Hand-off rules every agent follows
- Specialists draft. You approve. Nothing is published, launched or changed by an agent.
- Missing data is marked "not provided" or "not checked", never guessed.
- Numbers are worked out with the scripts, never by eye.
- No invented benchmarks and no promised results.
- Consent comes first. No agent designs a way around a visitor's refusal.
