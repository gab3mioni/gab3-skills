# Funnel reference

The funnel, the collection checklist, and the baseline rules. The skill body
decides what to do; this file holds the numbers to collect and the order to
collect them in.

## The seven stages

| Stage | Source | Metrics | Question |
| --- | --- | --- | --- |
| Discovery | Search Console | Indexed pages, not-indexed pages with reasons, impressions, queries, average position | Does the engine know the pages exist? |
| Click | Search Console | Clicks, CTR per query and per page | Do people choose the result? |
| Arrival | GA4 | Sessions, users, landing pages, source and medium, device | Do they reach the site? |
| Engagement | GA4 | Engaged sessions, engagement rate, average engagement time, scroll | Do they stay? |
| Conversion | GA4 | Key event count, split by its parameter when the event carries one | Do they do the thing the site sells? |
| Second step | Project measurement | Count of the off-site step, split by its parameter | Does the step after conversion happen? |
| Activation and payment | Team | None from analytics | What happens after the site hands over? |

The last stage has no analytics number by design. The site hands the person
over to the team, and the team completes the sale. Record the handover as a
funnel limit, never as an invented number.

## Collection checklist: GA4

Period: last 28 days, excluding the current day. Record the property ID, the
stream ID, and the exact period.

- Active users, new versus returning.
- Sessions, engaged sessions, engagement rate.
- Average engagement time per session and per active user.
- Total events and the key event count.
- Landing pages: sessions and users per page, with the share of the total.
- Source and medium: sessions per source, and the organic share.
- Device: sessions per device category.
- Events: the full event list. A conversion event that does not exist is a
  finding, not a zero. Say that the event does not exist.
- Property details: country, timezone, currency. Blank fields are findings.

## Collection checklist: Search Console

Periods: last 28 days and last 3 months. Record the property ID and type, and
the date the indexation report was last updated.

- Sitemaps: submitted URL, submitted date, last read date, status, URLs found,
  errors and warnings.
- Performance: total clicks, total impressions, average CTR, average position,
  for both periods. Top queries and top pages, even when the answer is none.
- Indexation: indexed pages, not-indexed pages, and the reason for each group
  (crawled but not indexed, discovered but not crawled, error, redirect,
  duplicate, not found, blocked).
- URL inspection for the home page and the top pages: indexed or not, last
  crawl date and crawler, whether crawling and indexing are allowed, and the
  declared canonical.
- A live URL test that says the page is available and indexable is a test
  result, not an indexation. Say which one it is.

## Baseline rules

- Compare every stage with the previous period. A number without a previous
  period is a snapshot, not a trend.
- A small sample is unreliable for decisions. Report the numbers and say the
  base is small. Do not compute rates from a handful of sessions and present
  them as decisions.
- A session count and an event count that disagree by one or two is normal
  (a session that starts at the edge of the period). Note the divergence, do
  not reconcile it by editing a number.
- Traffic concentrated on login or dashboard pages is internal or test use
  until proven otherwise. The landing page is the page the funnel measures.
- When a stage has no data, record the stage as unmeasured and say why: the
  event does not exist, the page was never crawled, the channel does not
  report it. Never write zero for an unmeasured stage.
