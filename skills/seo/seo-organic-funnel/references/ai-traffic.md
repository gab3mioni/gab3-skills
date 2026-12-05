# AI-referred traffic reference

How to measure visits that arrive from AI engines, and what the numbers
cannot say. Read this before reporting any AI number.

## What reaches analytics

Every visit arrives with a source and a medium. AI assistants usually arrive
with the medium `referral`, so for years they vanished into the Referral
channel next to ordinary blog mentions.

- ChatGPT (web): source `chatgpt.com`, older sessions `chat.openai.com`.
- Perplexity: source `perplexity.ai`.
- Claude: source `claude.ai`.
- Gemini (web): source `gemini.google.com`.
- Copilot: source `copilot.microsoft.com`.
- DeepSeek: source `deepseek.com`. Grok: source `grok.com`.
- Google AI Overviews and AI Mode: source `google`, medium organic. They
  count as Organic Search, not as AI traffic, and there is no native way to
  isolate them in GA4.

## The native channel and its gaps

In May 2026 GA4 added an AI Assistants channel to the default channel group:
when the referrer matches a recognised assistant, GA4 sets the medium to
`ai-assistant`. The channel is partial by design:

- Perplexity and Claude sessions often land in plain Referral instead of the
  AI Assistants channel. Check the property's own source and medium report
  before trusting the channel row.
- The channel is not retroactive. Sessions recorded before the rollout keep
  their old labels.

## The custom channel group

Build a custom channel group that catches what the native channel misses.
This is a manual analytics task, and it needs someone with admin access to
the GA4 property.

- Copy the default channel group and add a channel named "AI assistants".
- Condition: source matches this regex (GA4 regex is full-match, so wrap
  with `.*` to catch subdomains):

  `.*(chatgpt\.com|chat\.openai\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|deepseek\.com|grok\.com).*`

- Drag the AI channel above Referral and save. GA4 assigns traffic to the
  first matching channel, so an AI channel below Referral never fires.
- One channel per engine is better than one total: separate regexes show
  each engine as its own row.
- Add any AI domain spotted in Referral or Direct to the regex.
- Custom groups apply retroactively, so the trendline reaches back before
  May 2026.
- Standard properties allow 2 custom channel groups with up to 50 channels
  each.

## What GA4 will never count

- ChatGPT links now strip the referrer and add `utm_source=chatgpt.com`
  instead. A visit with no referrer and no medium falls through the channel
  rules and lands in Unassigned or Direct. The UTM tag survives when the
  referrer does not, so check the source value, not only the channel.
- Visits from AI mobile apps, deep-research features and copied links carry
  no referrer at all. They land in Direct, indistinguishable from people who
  typed the address by hand.
- Missing referrers run between roughly a third and two thirds of AI visits
  depending on the platform.

State this plainly in every report: GA4 AI numbers are a floor, not the
total. A floor that rises is still a signal. A floor of zero is not proof
that no one arrived from AI.

## The Search Console side

- The Search Console generative-AI report shows generative-AI impressions
  per page. It combines AI Overviews with AI Mode. Use it for the Google
  side, which GA4 cannot isolate.
- Impressions in that report are visibility, not visits. Report them as
  impressions, never as sessions.

## Visibility without a click

A citation that sends no visit is invisible to GA4 and to Search Console.
Measure it directly:

- Fix a prompt set: the questions a buyer asks before choosing this kind of
  product, written the way a person asks them, plus the brand name and the
  main competitors.
- Run the same set monthly in each AI engine: ChatGPT, Perplexity, Claude,
  Gemini, Copilot, and the Meta AI assistant.
- Record per prompt and per engine: was the brand mentioned, was it cited
  with a link, what was said about it, and which competitors were cited
  instead. That is share of voice.
- A prompt set that changes every month measures nothing. Fix the set, and
  change it only with a note saying what changed and why.
- Server logs are a cross-check for crawler visits: which AI crawlers
  fetched which pages and when. Logs say the engine looked. They do not say
  the engine cited.
