# Weekly report template

Fill every row. A row with no data says why there is no data. The report is
in Brazilian Portuguese.

## Header

- Site:
- Period: GA4 last 28 days (dates), Search Console last 28 days and last 3
  months (dates).
- Property IDs: GA4, Search Console.
- Previous period for comparison:

## Funnel

| Stage | This period | Previous period | Change | Note |
| --- | --- | --- | --- | --- |
| Discovery: indexed pages | | | | |
| Discovery: impressions (28 days) | | | | |
| Discovery: impressions (3 months) | | | | |
| Discovery: average position | | | | |
| Click: clicks (28 days) | | | | |
| Click: CTR | | | | |
| Arrival: sessions | | | | |
| Arrival: users | | | | |
| Arrival: organic sessions | | | | |
| Arrival: landing page sessions | | | | |
| Engagement: engaged sessions | | | | |
| Engagement: rate | | | | |
| Engagement: average time per session | | | | |
| Conversion: key event count | | | | |
| Second step: count | | | | |
| Activation and payment | Not measured in analytics | Not measured in analytics | | Funnel limit |

## Top queries and pages

- Top queries (Search Console, 28 days): query, impressions, clicks, position.
- Top pages (Search Console, 28 days): page, impressions, clicks.
- Top landing pages (GA4): page, sessions, users.
- If a list is empty, write "none" and the reason.

## Indexation

- Indexed pages and not-indexed pages, with the reason for each group.
- Sitemap: status, last read date, URLs found, errors.
- Pages requested for indexing since the last report, and their status.
- What changed since the last report.

## AI traffic

- GA4 AI Assistants channel: sessions, and the custom channel group total.
- Per engine: ChatGPT, Perplexity, Claude, Gemini, Copilot, others.
- Sessions that arrived with `utm_source=chatgpt.com` and no referrer.
- Search Console generative-AI impressions per page.
- Prompt set (monthly): mentions, citations with link, share of voice per
  engine. State the date the set was last run.
- State the limit: GA4 AI numbers are a floor, not the total.

## Diagnosis

One paragraph: the first stage that drops, the evidence, and what it means.
Name the stage. Quote the numbers.

## Next actions

- Action, owner, and the acceptance that closes it.
- Each action points to a task in the configured repository and epic, or
  says why it does not need one.

## Decisions only the human can make

- The decision, the options, and what happens with each one. No code until
  the human decides.

## What was not verified

- What was not collected, what could not be checked, and what is still open.
  A report that hides its gaps is worse than no report.
