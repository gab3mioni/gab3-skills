# Diagnosis reference

How to find the stage that drops, and what to check at each layer. Work from
the first dropping stage. Do not fix a later stage while an earlier one is
broken.

## Diagnosis rules

- Zero impressions in 28 days is indexation. Check the indexation report
  first, then the sitemap, then whether the page was ever crawled. A page the
  engine never crawled cannot rank, and a page crawled once and not indexed
  was seen and not chosen.
- Impressions without clicks is the result itself. Check the title, the
  description, and the average position. A result on page three does not have
  a CTR problem.
- Clicks without sessions is measurement: a redirect, a slow page, or a
  tracking gap between the click and the landing. Check the landing URL and
  the tag.
- Sessions without conversion is the landing page. Check the offer, the call
  to action, the friction to the next step, and whether the conversion event
  exists at all.
- Conversion without the second step is the second step. Check where it
  lives, what it asks, and whether it is measured. A step in the authenticated
  area, where analytics is off by design, is unmeasured until the project
  measures it another way.
- A sudden drop at one stage with the others unchanged is a change at that
  stage: a deployment, a setting, a sitemap change, a robots change. Ask what
  changed on that date before theorising.

## SEO checklist

- Indexation: request indexing for one URL at a time, and only after the
  live test says the URL is available and indexable. Never repeat a request
  for the same URL to change its priority; the queue does not work that way.
- Sitemap: one sitemap with every public URL, a real lastmod per URL with
  the date of its last change, resubmitted after a change. A sitemap with no
  lastmod gives the engine no reason to return.
- Per page: a unique title and description in the language the audience
  searches in, with the term the person would search for, and a correct
  canonical. Check page by page; a correct home page says nothing about the
  rest.
- Structured data: Organization on the home page, SoftwareApplication or
  Product where the site sells something, FAQPage where it answers questions,
  HowTo where it teaches steps. Markup must match visible content, and valid
  markup does not guarantee a rich result.
- Performance and mobile: Core Web Vitals and mobile usability, checked in
  Search Console. A page that is not indexed has no usability verdict; say
  so instead of reporting a verdict that does not exist.
- Rendering: check whether the page renders without client-side JavaScript.
  A page the crawler must execute to read is slower to be understood than a
  page that arrives as HTML.
- Internal links: the home page links to the key content pages and back, and
  the content pages link to each other and to the conversion. A sitemap lists
  pages; links give them weight.
- Authenticated areas out of the index: login, dashboard, scheduling and
  account pages do not belong in the sitemap and must not be indexable.
- Content: one page per audience segment, each with that segment's problem,
  how the product solves it, and the call to action. Help content written as
  real questions people search for, with steps and a link to convert.
- Other search engines: submit the same sitemap to the second webmaster
  tool. The second engine feeds other search products, so it is the second
  place that matters.

## AEO checklist

- Answer-first pages: the answer in the first block, then the detail.
- A 40 to 60 word bottom-line-up-front summary per page, stating the
  conclusion before the detail.
- Short self-contained sections that stand alone as an answer.
- FAQPage schema that matches a visible FAQ block, and HowTo schema where
  the page teaches steps.
- A page must be indexed and snippet-eligible before it can appear in an AI
  answer or an AI overview. Without indexation there is no AEO.

## GEO checklist

- Crawler access is a decision, never a default. Split the crawlers into
  search and retrieval crawlers (Googlebot, Bingbot, OAI-SearchBot,
  Claude-SearchBot, PerplexityBot, Meta-WebIndexer) and training crawlers
  (GPTBot, ClaudeBot, Google-Extended, meta-externalagent). Allowing a
  training crawler is a content-use decision the human makes. Blocking one
  does not remove the site from that vendor's AI search answers, which use
  the retrieval crawler.
- `llms.txt` at the site root, kept in sync with the home page, the plans
  and the help pages on every change. Evaluate an `llms-full.txt` with the
  help content when the site grows past a single summary page.
- Markdown versions of the key pages, so an agent reads the content and
  nothing else.
- Entity clarity: Organization schema with `sameAs` links to verified
  profiles and directories, and a consistent brand name in the title, H1
  and meta description.
- Citable chunks: sections of 50 to 200 words that answer first, with lists
  and tables for comparable data. A chunk that cannot stand alone cannot be
  cited alone.
- Concrete statistics, quotations and sourced claims. Every third-party
  claim links its source. A claim without a source is a claim the engine
  will not repeat.
- Freshness: datePublished and dateModified in the schema and on the page,
  updated when the page changes.
- Third-party authority: directories, comparisons, reviews and mentions
  outside the site. A site no one else mentions is a site the engine has no
  reason to trust.
- `ai.txt` as an optional, explicit statement of AI use and access
  preferences. It complements robots.txt; it does not replace it.
- No citation is ever guaranteed. GEO removes the reasons an engine would
  skip a page. It does not buy a citation.
