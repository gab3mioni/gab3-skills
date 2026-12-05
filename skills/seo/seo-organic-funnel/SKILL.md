---
name: "seo-organic-funnel"
description: "Run a complete organic-traffic funnel analysis from GA4 and Search Console: collect discovery, click, arrival, engagement, conversion and AI-referred traffic, diagnose the stage that drops, and report SEO, AEO and GEO fixes with measurable acceptance. Use when the user asks for an organic traffic report, a GA4 and Search Console check, why a site gets no search traffic, whether AI engines cite the site, or what to fix first to grow organic and AI-referred visits. Does not write site code, does not request indexing on its own, and does not decide content-use policy for AI training crawlers — those decisions belong to the human."
license: MIT
metadata:
  version: 0.1.0
  author: "Gabriel Mioni"
  category: "seo"
  updated: 2026-12-04
---

# Organic Funnel: GA4 and Search Console

Run one funnel analysis from request to a report the human can act on. You measure, you diagnose, you report. You do not change the site, you do not request indexing, and you do not close or assign work unless the human asked for it.

Talk to the human in Brazilian Portuguese. Everything you write for the human is pt-BR.

## 1. Inputs

Ask for what is missing before you collect anything. Record the answers and reuse them on the next run.

- Site URL and the public pages that should rank.
- GA4 property: account, property ID, stream ID, and the conversion event name.
- Search Console property: property type and ID.
- The conversion: what counts as a conversion, and the step after it when the payment or activation happens off site.
- The audience segments and the plans or prices the site sells.
- The issue tracker: repository and epic where fixes become tasks.
- Report cadence and destination: how often, and where the report goes.

No input, no collection. Guessing a property ID or a URL invents the whole report.

## 2. Collect

Use an account with access to GA4 and Search Console. Reach the data through the route that is available in the current session: a signed-in browser, the official API, or an export. Never require a specific route, and never store a credential to get one.

- GA4, last 28 days, excluding the current day. Search Console, last 28 days and last 3 months.
- From GA4: sessions, users, landing pages, source and medium, device, engaged sessions, engagement rate, average engagement time, scroll, and the key event count.
- From Search Console: sitemaps with status and last read date, indexed versus not-indexed pages with their reasons, clicks, impressions, CTR and average position, and the top queries and pages.
- Record exact numbers, dates and property IDs. Never invent a number, and never fill a gap with a plausible value. A missing number is a missing number.
- A small sample is unreliable for decisions. Say so when the base is small, and report the numbers anyway.

The long checklists for collection live in `references/funnel.md`.

## 3. Build the funnel

Build the seven stages in order. Each stage uses one source and one question.

- Discovery: does the search engine know the pages exist? Search Console, indexed pages, impressions, queries, average position.
- Click: do people choose the result? Search Console, clicks and CTR per query and page.
- Arrival: do they reach the site? GA4, sessions, users, landing pages, source and medium, device.
- Engagement: do they stay? GA4, engaged sessions, engagement rate, average engagement time, scroll.
- Conversion: do they do the thing the site sells? GA4, the key event count, split by its parameter when the event carries one.
- Second step: does the step after conversion happen? Often off site, for example a messaging-app click to pay, and often outside analytics when tracking is off in the authenticated area. Measure it only the way the project already measures it. Never re-enable tracking to see it.
- Activation and payment: outside GA4 and Search Console, with the team. Record it as a funnel limit. Never invent a number for it.

Compare with the previous period at every stage. A stage that moved and a stage that did not are different findings.

## 4. Diagnose

Find the first stage that drops and work from there. The rules live in `references/diagnosis.md`.

- Zero impressions is indexation. Check the indexation report, the sitemap, and whether the page was ever crawled.
- Impressions without clicks is the result itself: title and description, and the position.
- Sessions without conversion is the landing page: the offer, the call to action, and the friction to the next step.
- Conversion without the second step is the second step: where it lives, what it asks, and whether it is measured at all.
- A stage with no data is a measurement gap, not a zero. Say which one it is.

One diagnosis per run, named with its evidence. A list of everything that could be wrong is not a diagnosis.

## 5. Check SEO, AEO and GEO

Check the site against the three layers. The full checklists live in `references/diagnosis.md`.

- SEO: indexation state, sitemap with a real lastmod per URL, a unique title, description and canonical per page, structured data, Core Web Vitals and mobile, whether the page renders without client-side JavaScript, internal links, and authenticated areas kept out of the index. Include the other search engines, not only the first one: submit the same sitemap to the second webmaster tool.
- AEO: answer-first pages, a 40 to 60 word bottom-line-up-front summary per page, short self-contained sections, FAQPage and HowTo schema. A page must be indexed and snippet-eligible before it can appear in an AI answer or an AI overview.
- GEO: crawler access split into search and retrieval crawlers versus training crawlers, as an explicit decision the human makes, never a default; `llms.txt` kept in sync with the site and an `llms-full.txt` evaluation; Markdown versions of the key pages; entity clarity with Organization schema and `sameAs` links to verified profiles and a consistent brand name in title, H1 and meta; citable chunks of 50 to 200 words that answer first and use lists and tables for comparable data; concrete statistics, quotations and sourced claims; freshness with datePublished and dateModified in the schema and on the page; third-party authority from directories, comparisons and mentions; `ai.txt` as an optional decision. No citation is ever guaranteed.

## 6. Measure AI-referred traffic

Read `references/ai-traffic.md` before you report any AI number. The short version:

- The native AI Assistants channel in GA4 covers part of the traffic. Add a custom channel group with an AI-source regex placed above Referral, so the platforms the native channel misses are caught. Custom groups apply retroactively.
- Part of AI traffic has no referrer at all. It lands in Direct or Unassigned, so every GA4 AI number is a floor, not the total. Say so in the report.
- Google AI Overviews and AI Mode count as Organic Search, not as AI traffic. Report them separately through the Search Console generative-AI report.
- Visibility without a click needs a fixed prompt set, run monthly in each AI engine, recording mentions, citations and share of voice. That is the only way to see a citation that sent no visit.

## 7. Report

Write the report from `references/report-template.md`: the funnel table with the current period against the previous one, top queries and pages, indexation, AI traffic, the diagnosis, the next actions, and the decisions only the human can make.

- Report-only by default. Never close, assign or reprioritise anything.
- Never present a partial result as final. Say what was collected, what was not, and what is still unverified.
- No personal data in events or reports. Respect the site's analytics consent rules and its guest-only gates.

## 8. Open tasks

When a fix needs work, open it in the configured repository and epic, with context, acceptance criteria and a priority. Check for duplicates first, and reference the earlier work instead of redoing it.

- P0 blocks production, privacy or security: this week.
- P1 blocks other work or is part of an epic: next.
- P2 is the rest of the prioritised queue: in line.
- A decision the human must make, such as the training-crawler decision, becomes a decision task with no code until it is decided.

## Limits

- Never claim indexing or a citation is guaranteed. Requesting indexing puts a URL in a queue. The engine decides.
- Never treat a tool, a report or a cached copy as live state when the task needs live state. Say what you read and when.
- Never use a third-party service the human does not know to reach GA4 or Search Console. Prefer the official provider, or analysis with no new connection.
- This skill analyses and reports. It does not write site code, and it does not change analytics settings.
