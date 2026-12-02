# SEO / AI-search changelog

One row per shipped change. A change ships when it's pushed to `main`, and Netlify deploys it.
After each ship, run URL Inspection, then Request indexing in Search Console for the URLs listed.

Positioning sentence (use verbatim everywhere):
> Northern Peak Systems is a missed-call text-back and lead follow-up system for Canadian trades: it texts back every missed call and follows up on every lead and estimate until the customer replies.

## 2026-12-01: Task 1, positioning, plain headings, Canada-only

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | / | `<title>` and og:title: "Missed-Call Text-Back & Lead Follow-Up for Canadian Trades". The meta description, og:description and Organization JSON-LD description are now the positioning sentence. Hero eyebrow, H1 ("Every missed call texted back. Every lead followed up.") and sub-line (the positioning sentence) rewritten. | One plain, repeatable definition of what we are, so AI answers and snippets quote it word for word. "Digital Marketing Solutions" described nothing. | missed call text back for trades; missed-call text-back Canada |
| 2026-12-01 | / | First H2 is now the buyer question "What happens when I miss a call?". The lede below already answers it. Nine slogan headings were replaced with plain lines: estimates, website, lead list, trades list, 1–5 trucks, ROI H2, final CTA. Trades tile changed from "Canada & United States" to "Across Canada". | Question headings match how people search and ask AI tools; slogans can't be quoted as answers. | how can service businesses book jobs after a missed phone call; losing jobs from missed calls |
| 2026-12-01 | /platform | New first H2 "What does Northern Peak Systems do?", answered in its first sentence by the positioning sentence. H1 and five headings made plain. New "Who is Northern Peak Systems for?" block (for / not for) in static HTML before the final CTA. | Gives AI tools a quotable definition plus an honest fit/non-fit list. | what does Northern Peak Systems do; missed call text back system for small trades business |
| 2026-12-01 | /about | Meta description, og:description and the hero paragraph now open with the positioning sentence. "Our process. Built for results." became "Our process, step by step." | Same entity description on every page that describes the company. | Northern Peak Systems |
| 2026-12-01 | /how | H1 is now "How we set you up, step by step." First H2 is "What happens on the demo call?". "Everything, working together." became "What do I get with The Peak System?". | Question headings; plain language. | — |
| 2026-12-01 | /pricing | First H2 is now "What happens after I subscribe?", with a first sentence that answers it. | Question heading answered in the first sentence. | — |
| 2026-12-01 | /faq | First H2 is now "What do people ask before signing up?". The "What areas do you serve?" answer (visible text and FAQPage JSON-LD) now says Canada only. | Question heading; Canada-only targeting. | — |
| 2026-12-01 | /features/missed-call-text-back | First H2 is now "How does missed-call text-back work?", answered in its first sentence. "Capture more opportunities…" became "Every missed caller gets a reply, even when you're on a job." | Matches cluster 1 question wording. | how can a tradesperson stop losing jobs from missed calls while on site |
| 2026-12-01 | /features/lead-follow-up | "More follow-ups. More jobs. Less effort." became "Every estimate followed up, without you having to remember." The CTA copy now says "close more of the estimates you send". | Plain, concrete claims. | — |
| 2026-12-01 | /features/crm-and-booking | H1 is now "Every lead, call, text and booking in one app." First H2 is "How do I keep track of every lead?", answered in its first sentence. Three more headings made plain. | Question heading; plain language. | — |
| 2026-12-01 | /features/review-automation | First H2 is now "Why do Google reviews matter so much?". | Question heading (the content below answers it with the BrightLocal stat). | — |
| 2026-12-01 | /features/marketing-campaigns | First H2 is now "How do I get more repeat work from past customers?", answered in the first sentence of the lede. | Question heading. | — |
| 2026-12-01 | /features/website | First H2 is now "What makes a website bring in calls?". "Everything you need, nothing you don't." became "What comes with the $97 plan?". | Question headings. | — |
| 2026-12-01 | /locations | "Canada and the US" removed from the meta description, hero, and the "Don't see your city?" CTA (also changed in gen_locations.py). | Canada-only targeting. | — |
| 2026-12-01 | all main pages (sync_nav.py) | Menu: the Company blurb is now the positioning sentence; the location block reads "Based in Edmonton, Alberta / Working with trades across Canada."; the Solutions line reads "Alberta-based, working with trades across Canada"; the Platform and Resources blurbs are now plain. The footer now ends "Based in Edmonton, Alberta, working with trades across Canada." | Canada-only; consistent location line; no slogans in site-wide chrome. | — |
| 2026-12-01 | /, /about, /how, /pricing, /platform, /contact, /book, /work, /features/* | JSON-LD `areaServed` now lists Canada only (the United States was removed). | Canada-only targeting in structured data. | — |
| 2026-12-01 | /sitemap.xml | `lastmod` set to 2026-12-01 on the pages whose content changed. | Honest freshness signal. | — |
| 2026-12-01 | / | "In seconds" confirmed. The first section's lede now opens "The caller gets a text back in seconds." Hero pillars are now plain: Capture "Every missed call texted back in seconds", Convert "Every estimate followed up until the customer replies", Book "Customers pick a time on your online calendar" (replaces "Grow: A more profitable business"). Retain is held. The hero band "Simple pricing. Serious results." became "One flat monthly price. No setup fee." | Concrete, confirmed facts instead of slogans. | how can service businesses book jobs after a missed phone call |
| 2026-12-01 | /features/missed-call-text-back | H1 is now "Missed a call? The caller gets a text back in seconds." | Confirmed fact in the H1. | how to recover missed calls for a home service business |
| 2026-12-01 | /platform | "One platform. One connected customer record. Complete visibility." became "Each customer's calls, texts, estimates and bookings in one record." The diagram hub's "Your Business. Connected." became "Calls, texts and forms in one place". | Plain language. | — |
| 2026-12-01 | netlify.toml | Forced 404s for /seo/*, /blog_posts/* (the raw post Markdown was served at 200), /credits.md and the 7 root .py scripts (served at 200). Dotfiles and netlify.toml were already 404. | Keeps source files and working notes off the public site; the raw Markdown duplicated every blog post. | — |
| 2026-12-01 | all pages | Location confirmed as Edmonton, Alberta. Google Business Profile is a service-area business with no public address. Structured data is addressLocality Edmonton, addressRegion AB, addressCountry CA, with no street address or postal code, and areaServed is Canada. | One consistent location everywhere. | — |

## 2026-12-01: Task 2, missed-calls post refresh

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /blog/stop-losing-jobs-to-missed-calls | `<title>` changed from "5 Ways to Stop Losing Jobs to Missed Calls" to "How to Stop Losing Jobs to Missed Calls (On Site & After Hours)". H1 is now "How to Stop Losing Jobs to Missed Calls (On the Job and After Hours)". The meta description was rewritten from the cluster 1 query wording. | Cluster 1 queries rank at positions 1–13 with zero clicks, so the title and description need to match what people type. | how can a tradesperson stop losing jobs from missed calls while on site; i keep missing calls when i'm on a job |
| 2026-12-01 | /blog/stop-losing-jobs-to-missed-calls | Four question H2s, each answered in its first two sentences: on site; booking after a missed call; after hours without a night receptionist ("text back within seconds of the missed call, any hour of the day"); recovering missed calls without hiring (the five methods). The old "5 ways", "why the phone rings" and voicemail sections are merged in. A new "How Northern Peak Systems handles missed calls" section uses the positioning sentence. | Question-and-answer structure that AI answers and featured snippets can quote. | how can service businesses book jobs after a missed phone call; how to stop losing inbound leads after business hours; what are the best ways to recover missed calls for a home service business without hiring |
| 2026-12-01 | /blog/stop-losing-jobs-to-missed-calls | Every external stat now has an inline source link and year: Invoca 2024, Lead Response Management Study 2007, HBR 2011. The 2007 and 2011 figures are framed as dated. The HBR attribution is corrected: 7× and 60× come from HBR's lead-response analysis, and the 42-hour average from its audit of 2,241 US companies (the old post credited 7× to the audit). | Accuracy; the sourced-or-cut rule. | — |
| 2026-12-01 | /blog/stop-losing-jobs-to-missed-calls | FAQ is now 5 questions: two kept, "What is missed-call text-back?" (in seconds), "Is a missed-call text-back better than an answering service?" (to link to the Task 9 page later), and "Does this work for HVAC, plumbing and electrical companies?". The cost FAQ is held. FAQPage schema regenerated. | FAQ matches the new sections; no duplicate questions. | i keep missing calls after hours at my hvac company…; our electricians miss calls after hours… |
| 2026-12-01 | /blog/* (all published posts) | The byline now shows "Published <date>" and, if the post was revised, "Updated <date>", with `<time datetime>` (gen_blog.py). | Visible freshness dates. | — |
| 2026-12-01 | /sitemap.xml, /blog/ | Blog `lastmod` now comes from each post's `modified` date, matching the visible "Updated" date and the JSON-LD `dateModified`. The blog index card shows the new title and description. | Consistent dates. | — |

## 2026-12-01: Task 3, Google Maps post refresh

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /blog/why-isnt-my-business-on-google-maps | `<title>` changed from "7 Reasons You're Not Showing on Google Maps" to "Why Isn't My Business Showing Up on Google Maps? How to Fix It". H1 is now "Why Isn't My Business Showing Up on Google Maps? Causes and Fixes". The meta description now covers the "disappeared" searches too. | Cluster 2 queries rank at positions 24–90; the title and H1 now match the exact question. | why isn't my business showing up on google maps; why is my business not showing on google maps |
| 2026-12-01 | /blog/why-isnt-my-business-on-google-maps | First H2 is the exact question, answered in two sentences with Google's own ranking wording, followed by a 10-second name-search test. New question H2s: "Why did my business disappear from Google Maps?" (suspension, edits under review, re-verification, closed status, duplicates) and "Why is my business location not showing on Google Maps?" (service-area address rules, P.O. boxes and virtual offices, the ~2-hour service area). The old 7 reasons became H3 fixes under "How do I make my business show up on Google Maps?". | Matches the cluster 2 question variants; quotable answers. | why did my business disappear from google maps; my business location is not showing on google maps; how to make my business show up on google maps |
| 2026-12-01 | /blog/why-isnt-my-business-on-google-maps | Accuracy fixes against Google Business Profile Help (checked Dec 2026). Verification makes a profile "more likely to show up", not required to appear. Suspension visibility is no longer overstated. Ranking is "mainly based on relevance, distance, and popularity". Reviews: "more reviews and positive ratings can help". The website claim was reworded (Google only cites links to your business). Every Google statement is quoted and linked to its help page. The BrightLocal 2026 figure (68% want 4+ stars, up from 55% in 2025) was re-verified on the source page. | Sourced-or-cut rule; the old post overstated what Google says. | — |
| 2026-12-01 | /blog/why-isnt-my-business-on-google-maps | New section "How Northern Peak Systems helps trades across Canada get found": Google Business Profile optimization and a local website (both pricing.html facts), plus a missed-call text-back in seconds, with a link to /blog/stop-losing-jobs-to-missed-calls (anchor "stop losing jobs from missed calls"). The CTA now ends "…and every missed call gets a text back in seconds." The FAQ has 6 questions: 4 kept and corrected, plus 2 new (service-area business without an address; shows for name but not services). | Ties the problem to the offer; internal link to the page sitting at positions 1–13. | — |

## 2026-12-01: Task 4, technical fixes

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | netlify.toml (every page) | Forced 301 from each page's .html URL to its clean URL: /index.html → /, 11 root pages, 6 feature pages, the locations index and 10 city pages, /blog/index.html → /blog/ and the 6 posts (35 rules). Query strings pass through. Not redirected: client.html, welcome.html, 404.html, and portfolio/closecombat/datafuse (fate undecided). Before the change the live site answered /pricing.html and /index.html with 200. The live HTML already uses clean hrefs (Netlify Pretty URLs rewrites them on output), so no internal links were changed in the source. | One URL per page; no .html duplicates for crawlers. | — |
| 2026-12-01 | gen_locations.py | (a) A redirect that only drops .html no longer removes the page from the sitemap (the new rules would have deleted /pricing and 30 other URLs on the next build). (b) Blog `lastmod` now comes from each post's `modified`/`date` frontmatter, matching gen_blog.py, so a locations rebuild never restamps the posts; blog entries were dropped from docs/sitemap-lastmod.json. | Sitemap stays correct across rebuilds. | — |
| 2026-12-01 | /api/checkout (checkout.js) | Cancel and error redirects go to /pricing?checkout=… instead of /pricing.html?checkout=…; test expectations updated. | No redirect hop after a cancelled checkout. | — |
| 2026-12-01 | /features/missed-call-text-back | Calculator: new "Your profit margin" slider (default 40%). Jobs to cover the system = ceil($297 ÷ (job value × margin)), and "ahead" is profit after the fee, matching the homepage calculator. Fallback text: 1 job, $43 ahead (was $553, which counted the whole job as profit). | No overstated payback. | — |
| 2026-12-01 | /platform | Three href-less `<a>View All</a>` labels in the demo dashboard became `<span>`. | No dead links. | — |
| 2026-12-01 | all pages (footer, sync_nav.py) | Footer link columns wrapped in `<nav aria-label="Footer">`. Homepage mobile band label now reads "Built for trades like yours" (was "BUILT FORTRADES" when the line break was hidden). | Accessibility; typo. | — |
| 2026-12-01 | AI crawlers | Checked: no _headers file, no headers block in netlify.toml, no noai meta, robots.txt allows every user agent on the public pages. Nothing in the repo blocks GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended or Bingbot. Netlify dashboard bot settings are not visible from the repo. | — | — |

## 2026-12-01: Task 5, llms.txt and Markdown pages

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /llms.txt | New: the positioning sentence, who it's for and not for (the /platform block), both plans with the confirmed facts, a "How it starts" line (demo, five steps, 7–10 days), and links to the Markdown copies of 12 pages (home, platform, how, pricing, two feature pages, FAQ, service areas, about, contact, and the two refreshed posts). Indexable, served as text/plain. | A plain-text map AI assistants can read in one request. | — |
| 2026-12-01 | /index.md, /platform.md, /how.md, /pricing.md, /faq.md, /locations.md, /about.md, /contact.md, /features/missed-call-text-back.md, /features/lead-follow-up.md, /blog/stop-losing-jobs-to-missed-calls.md, /blog/why-isnt-my-business-on-google-maps.md | New: a clean Markdown copy of each page at the page URL plus .md, generated by gen_md.py from each page's main content (blog posts from their Markdown source), with the title, description, canonical URL and last-updated date at the top. Demo widgets, calculators and buttons are left out. Served as text/markdown with X-Robots-Tag noindex (netlify.toml headers block written by gen_md.py), so they never compete with the HTML pages, and they are not in the sitemap. | Readable copies for AI crawlers without duplicate-content risk. | — |
| 2026-12-01 | the same 12 HTML pages | `<link rel="alternate" type="text/markdown">` added after the canonical tag (sync_nav.py, keyed by canonical, so generated pages get it too). | Points machines at the Markdown copy. | — |
| 2026-12-01 | netlify.toml | Forced 404 for /gen_md.py (root script convention). | Source stays off the public site. | — |

### Confirmed 2026-12-01: holds released

Matt confirmed: no contract, no setup fee, cancel with 30 days' notice, free 15-minute demo, five steps from sign-up, review requests after every job, past-customer reminders and reactivation campaigns, live in 7–10 days. Every `TODO(fact-check` comment was removed and its approved rewrite applied:

| URL | Change |
|---|---|
| / | Hero "Retain" pillar: "Every finished job followed by a review request". Reviews H2: "After every job, the customer gets a text asking for a Google review." Retention H2: "Reminders that bring past customers back for repeat work." Process H2: "Five steps from sign-up to your first texted-back call." with the lede "Book a 15-minute demo or subscribe online. We do the setup and launch it with you." |
| /platform | Final CTA H2: "See it on your own business in a 15-minute demo." |
| /pricing | H1: "Pricing: $97 or $297 a month" (was "Two options. No surprises."). FAQ H2: "Pricing questions" (was "Straight answers."). Final CTA H2: "Two plans: $97 or $297 a month, no contract." |
| /features/review-automation | First H2: "After every job, the customer gets a text asking for a Google review." |
| /blog/stop-losing-jobs-to-missed-calls | FAQ gains "How much does missed-call text-back cost?" (The Peak System, $297/month, no setup fee, no contract; the $97 Base System is the website only). FAQPage schema regenerated. |
| /blog/why-isnt-my-business-on-google-maps | "Reputation Management … sends those review requests for you after every job" restored; the CTA lede ends "…and every happy customer gets an automatic review request." |

## 2026-12-01: portfolio.html removed

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /portfolio, /closecombat, /datafuse | The old matthewmcguire.ca pages (portfolio.html, closecombat.html, datafuse.html) were removed with their images (mm-logo.svg, matthew_mcguire_hero.svg, img/closecombat/, img/datafuse/). All three URLs, with and without .html, 301 to /work. The /work cards for CloseCombat and DataFuse still link to the live apps. | Old personal site, not part of Northern Peak Systems. | — |

## 2026-12-01: Task 7, internal links

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /, /platform, /how, /pricing, /about, /features/missed-call-text-back, /features/lead-follow-up, all 5 blog posts | 41 contextual body links added (3–5 per page, one per target per page): 8 to /faq, 9 to /platform, 7 to /pricing, 7 to /features/missed-call-text-back, 5 to /features/lead-follow-up, 5 to /blog/stop-losing-jobs-to-missed-calls. Anchors are the target's own wording or the sentence already on the page; 9 links sit in a short new sentence. The "View All FAQs" button on / and the "full FAQ" button on /pricing became text links in the sentence above them. Blog links were made in blog_posts/*.md and regenerated; Markdown copies regenerated. | /faq was "Discovered, not indexed" with only nav/footer links; the other targets sit at positions 4–30 and convert. | the queries already landing on the missed-calls post |

### Held (historical): the list below was confirmed on 2026-12-01, see above

- Google Maps post: "Reputation Management… sends those requests for you" and the CTA's "automatic review requests to every happy customer" (held in the post's front matter, `held_review_claims`)
- Missed-calls post FAQ "How much does missed-call text-back cost?" (held in the post's front matter, `held_faq_cost`), tied to the pricing hold below
- "$97 or $297 a month, no contract" (/pricing final CTA)
- "15-minute demo" (/ working-with-us lede, /platform final CTA)
- "Five steps from sign-up to your first texted-back call" (/ working-with-us H2)
- Review-request line (/, /features/review-automation), past-customer reminder line (/), and the hero "Retain" pillar description (/)

Note: per pricing.html, Missed Call Text-Back is only in The Peak System ($297/month). The Base System ($97/month) is the website only.
