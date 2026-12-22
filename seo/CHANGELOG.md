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

## 2026-12-01: Task 8, trade pages

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /trades/hvac, /trades/plumbing, /trades/electrical | New pages from gen_trades.py (feature-page design; CSS shared with the missed-call page). Each answers "what happens when a [trade] company misses a call" in its first 100 words, shows one example timeline labelled as an example, says plainly what to do in a real emergency (gas smell: leave and call the gas utility or 911; sparking, burning smell or downed lines: stay clear and call the utility or 911), has a trade FAQ (new local number that rings straight to your phone; text written during setup and changeable any time; replies from the app; cost), and links the missed-calls post, both feature pages, /pricing and /faq once. CTA: watch the walkthrough, then book a free demo. Service + FAQPage + Breadcrumb schema. | The missed-calls post already ranks 1–13 for HVAC and electrician after-hours queries; these pages give that intent a product page per trade. | i keep missing calls after hours at my hvac company; our electricians miss calls after hours; emergency plumbing calls at night |
| 2026-12-01 | Solutions menu, / (#trades cards), /blog/stop-losing-jobs-to-missed-calls | The Plumbing, HVAC and Electrical menu cards and the matching homepage trade cards now link to the trade pages (Roofing, Landscaping and General Contractors still go to #trades). The post's "Does this work for HVAC, plumbing and electrical companies?" FAQ links all three pages. | Internal links both ways, so the pages support the post instead of competing. | — |
| 2026-12-01 | sitemap.xml, llms.txt, netlify.toml | Sitemap 32 → 35 URLs (priority 0.75). llms.txt gains a Trades section with the three Markdown copies. Forced 404 for /gen_trades.py; .html → clean 301s for the three pages. | Same plumbing as every other page. | — |
| 2026-12-01 | /, /how, /pricing, /platform, /faq, /about, /contact, /book, both feature pages, all blog pages (gen_blog.py), locations (gen_locations.py), llms.txt (gen_md.py), the three trade pages | Demo wording fixed site-wide, as confirmed: the sales call is "a free demo; we send you a short walkthrough video first, so the call is all about your questions" (the video goes out in the booking confirmation email). Every "we show you the system running/working" sentence rewritten; /faq questions renamed "What happens on the demo?" / "Is the demo really free?" with FAQPage schema updated; /book title and H1 are "Book a free demo" with one line above the calendar about the emailed video; /features/lead-follow-up software FAQ now "Tell us what software you use on the demo and we'll tell you straight how it fits." "Book a Demo" button labels and the /book URL unchanged. | Describe the sales call the way it actually happens. | — |

## 2026-12-01: Task 6, location pages

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-01 | /locations/edmonton, /locations/sherwood-park, /locations/st-albert, /locations/spruce-grove, /locations/leduc | Rewritten around the offer (gen_locations.py). Title "[City] Websites & Missed-Call Text-Back for Trades", H1 "Missed-call text-back and websites for [City] trades." New intro leads with the text-back (seconds, one inbox, online booking) and puts the website second ($97 Base System, built free). New first section "Miss a call in [City]? The caller gets a text back in seconds." with three cards (text-back, estimate follow-up, website) linking the feature pages and pricing. The sourced local facts stay as a shorter "Working in [City]" section (3 stat tiles, the 2 strongest cards, areas line, nearby links among the five). City FAQ unchanged. Service schema renamed to match. | The pages ranked 40–77 for web-design queries we won't win; the offer is missed-call text-back for trades. | [city] missed call text back; [city] website for trades |
| 2026-12-01 | /locations/red-deer, /locations/fort-saskatchewan, /locations/beaumont | Pages removed; each is now an anchored section on /locations (intro plus its two best sourced facts). Both URL forms 301 to /locations#[slug]. | Inside the service area, but 0–3 clicks in six months each; the hub carries them without a doorway-style page per town. | — |
| 2026-12-01 | /locations/calgary, /locations/airdrie | Pages removed; both URL forms 301 to /locations. | Removed from the Google Business Profile service area. | — |
| 2026-12-01 | /locations | Rewritten as the hub: H1 "Edmonton-based. Working with trades across Canada.", lede with the positioning sentence and the Edmonton + ~2 h service area, cards for the five city pages, "Also serving" sections for the three merged cities, a "By trade" block linking the three trade pages, and the "why" section reworded around the offer. Title "Service Areas: Edmonton-Based, Trades Across Canada". | One hub instead of ten thin city pages. | northern peak systems service area |
| 2026-12-01 | sitemap.xml, netlify.toml | Sitemap 35 → 30 URLs. Five .html → clean rules for the removed pages replaced by the 301s above. | — | — |
| 2026-12-02 | site-wide (hand pages, gen_blog.py, gen_locations.py, gen_trades.py, gen_md.py, blog sources, Markdown copies, llms.txt) | Sales-call wording revised on Matt's decision: "free demo" everywhere (not "free 15-minute call"), the walkthrough-video sentence removed from every page and CTA, and the remote-demo line now reads "a free 15-minute demo over Google Meet". /book title and H1 are "Book a free demo" and the emailed-video line above the calendar is gone; FAQ questions are "What happens on the demo?" / "Is the demo really free?" again. Button labels unchanged. Supersedes the Task 8 wording row. | Matt's call on how the demo is described. | — |

## 2026-12-03: Task 9, answering service comparison page

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-03 | /compare/answering-service-vs-missed-call-text-back | New page from gen_compare.py (feature-page design; CSS shared with the missed-call page). Title "Answering Service vs Missed-Call Text-Back for Trades", H1 "Answering Service vs Missed-Call Text-Back". The first H2 is the buyer question and the first two sentences answer it with the one sourced fact (about 1 in 4 (27%) of calls unanswered, Invoca, May 2024), then a ~110-word trade-off. Sections: how each works, an 8-row side-by-side table (caller experience, booking/quoting, after-hours, emergencies, cost model, contract terms, who owns the conversation, setup time; columns answering service / text-back / both), when the answering service is the better choice (4 cases), when text-back is (4 cases), using both, what Northern Peak does (positioning sentence, $297 flat, no contract, 30 days' notice, Edmonton-based, Canada, free demo over Google Meet), 5-question FAQ with FAQPage schema plus WebPage + BreadcrumbList. Answering-service pricing is described as a model only (per-minute/per-call, minimum, setup fee, after-hours/holiday surcharges, overage, notice period) with no dollar figures and no vendor names; **TODO(Matt)** in the source for a sourced Canadian range. Emergency copy: text-back is not a live answer, the caller waits on the owner's reply, the text can ask "Is this an emergency?" and the reply alerts the owner's phone (the normal reply alert, confirmed on both feature pages); only gas smells point to the gas utility or 911; **TODO(Matt)** to confirm whether any priority alert exists beyond the normal one. No client results claimed. Outbound links: missed-call feature, missed-calls post, /pricing, /trades/plumbing, /book, /faq. | The comparison intent had no page of its own: /vs-answering-services 301'd to the feature page and the post answered it in two sentences. A fair page that says when the answering service wins is the one Google and AI assistants can quote. | missed call text back vs answering service; answering service vs text back for plumbers/hvac; do I need an answering service for my trades business |
| 2026-12-03 | /blog/stop-losing-jobs-to-missed-calls, /features/missed-call-text-back, /trades/plumbing | One inbound link each: the post's FAQ "Is a missed-call text-back better than an answering service?" keeps its answer and ends with "Full comparison: answering service vs missed-call text-back"; the feature page's FAQ intro adds "Weighing it against an answering service? Read the comparison"; the plumbing page's "wrong tool" paragraph links "an answering service" (gen_trades.py; hvac and electrical unchanged). | Three inbound links on day one, from the pages that already discuss the trade-off. | — |
| 2026-12-03 | /vs-answering-services, /vs-answering-services.html | Both 301s repointed from /features/missed-call-text-back to the new page. | The old URL's intent is the comparison, not the feature. | — |
| 2026-12-03 | sitemap.xml, llms.txt, netlify.toml, sync_nav.py, gen_locations.py, gen_md.py | Sitemap 30 → 31 URLs (priority 0.75, fingerprint lastmod like every other page). llms.txt gains a Compare section with the Markdown copy; the Markdown converter now renders tables (the side-by-side table comes through as a pipe table). Forced 404 for /gen_compare.py; .html → clean 301 and the text/markdown + noindex header for the new .md. compare/ added to sync_nav SUB_DIRS and to the sitemap scan. | Same plumbing as every other page. | — |

## 2026-12-03: Task 10, weekly loop

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-03 | seo/WEEKLY.md | New weekly checklist (about 2 hours): Search Console pull with the long-question and comparison regex filters and the /faq + /locations/leduc watch list (re-check mid-January 2027); internal-linking pass (table approved before edits); Bing Webmaster Tools AI Performance check; AI answer check of 30 buyer questions across ChatGPT, Claude, Gemini, Perplexity and Google AI Mode, scored Named / Cited / Recommended / Missing and logged to seo/ai-checks/YYYY-MM-DD.csv; work queue; open TODOs carried forward (answering-service price range, emergency priority alert, first client results). No site changes. | A repeatable loop so refreshes and AI-visibility checks happen weekly instead of in one-off tasks. | — |

## 2026-12-05: Plumbing landing page (outcome-led rebuild)

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-05 | /trades/plumbing | Rebuilt by the new gen_plumbing.py in the homepage design system (index.html's stylesheet, hero, section bands, pricing and final CTA read at build time). Title "More Booked Jobs for Canadian Plumbers \| The Peak System", H1 "Your phone books jobs while you're under a sink." Outcome sections only: every missed call turns into a booked job, forgotten quotes turn into paid work, Google reviews keep climbing, past customers call you back, finish the job and go home, pricing ($297 a month, one water heater job pays for months of it), 5-question FAQ with FAQPage schema (new number, real emergency, "Is this legal in Canada?" in two sentences linking /privacy, go-live, answering service linking the compare page), Book a Free Demo CTA. The four homepage demo scenes are reused and re-skinned as the fictional "Flow Right Plumbing" with plumbing conversations (missed call → text-back → "no hot water" booked same day; follow-up on a $2,100 water heater swap quote; review request after a paid invoice; spring sump pump reminder), no star counts or percentages, every scene labelled "Demo content • Not a real customer". No mechanics words in the body (the generator fails the build if CASL, STOP, consent, pipeline, workflow or stage appear above the FAQ). Plumbing removed from gen_trades.py; hvac and electrical unchanged. URL, canonical, sitemap entry (31), Markdown copy and all inbound links unchanged. Mobile checked at 390 px with headless Chrome. | Matt's direction: sell the outcome, not the mechanics; plumbers are the primary audience. | plumber missed calls; plumbing company missed call text back; get more plumbing jobs; plumbing estimate follow up |

## 2026-12-05: Site-wide consistency pass (pricing, "coming soon", trade cards, naming)

| Date | URL | What changed | Why | Target query |
|---|---|---|---|---|
| 2026-12-05 | /, /pricing, /faq, /how, /trades/plumbing, /trades/hvac, /trades/electrical, /blog/stop-losing-jobs-to-missed-calls, llms.txt, Stripe product description | One canonical description of The Peak System everywhere: "Missed-call text-back, estimate follow-up, review requests and past-customer reactivation, plus the website." Terms stated the same way everywhere: no setup fee, no contract, cancel with 30 days' notice. Amounts ($97 / $297) and the checkout price check were already consistent and are unchanged. The pricing page's pillar bullets stay as the product's feature names. | Five different "what's included" lists had drifted across pages; CLAUDE.md pricing is the source of truth. | northern peak systems pricing; what does the peak system include |
| 2026-12-05 | Solutions menu (every page), /, /how, /features/crm-and-booking, /features/marketing-campaigns, gen_features.py | Every "Coming soon" removed: the Revenue Insights badge in the menu rail, "Referrals coming soon" in the menu's Customer Retention card, the Referral Requests bullet and the two Referral Request steps in the homepage retention demo (and the plumbing page copy of it), the Revenue Insights card on /how, the Revenue Insights tile in the lead-management mockup, and the referral line and bullet on the retention feature page. | No unshipped features on the site. | — |
| 2026-12-05 | Solutions menu (every page) | The Roofing, Landscaping and General Contractors cards, which only linked to /#trades, are removed. Plumbing, HVAC and Electrical remain; the "Don't see your industry?" box still links to the trades section. | Cards that linked to an anchor instead of a page. | — |
| 2026-12-05 | /, /platform, /features/missed-call-text-back, /client, Company menu (every page) | Naming standardised: "The Peak System" on the homepage pricing card, the platform notification mockup (11), the missed-call page's inbox and dashboard lines and schema, and the Client Hub app link; "About Northern Peak Systems" in the Company menu; "The Northern Peak Systems Team" on Client Hub notes. The GHL tag "Peak System Subscription" is left alone (internal, asserted by the checkout tests). | CLAUDE.md naming rule. | — |
| 2026-12-05 | /terms | Guarantee definition of a booked job replaced with Matt's wording: "A job booked from a call the system texted back or a quote it followed up on, recorded in the system." The Free trials and Our guarantee sections stay in /terms only; nothing else on the site mentions them. | Matt's decision. | — |

## 2026-12-06: Client Hub retired, part 1 (site and emails)

Matt's decision: the magic-link Client Hub goes; customers use email and The Peak System app (GHL). Part 2 removes the backend; part 3 changes the cancellation policy.

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /client | Rewritten as the post-checkout page only: confirms the payment with Stripe, shows the plan and price, three next steps (setup form by email within one business day, build, review and launch). Peak buyers get a "Sign in to The Peak System" button; Base buyers don't. Old links, expired or unpaid sessions land on a "Looking for your account?" state pointing to the app and to email/phone. ?preview=peak / ?preview=base still render the paid state without a server call. | No more sign-in box, setup form, uploads, progress or billing pages. | — |
| 2026-12-06 | Client Login (header, mobile menu, footer on every page) | Now links to https://app.northernpeaksystems.ca/ instead of /client. | Matt: take them straight to the app. | — |
| 2026-12-06 | /, /how (step + HowTo schema), /pricing (2), /faq (3 answers + schema), /about, /contact, /locations (2 city intros via gen_locations.py), llms.txt (gen_md.py) | "in your Client Hub" → "in the short setup form we email you" (or "setup by email"). | The setup form is sent from GHL, not collected on the site. | — |
| 2026-12-06 | /terms (guarantee, measurement window) | "the launch date we confirm with you by email and show in your Client Hub" → "...by email". | The Hub no longer exists. | — |
| 2026-12-06 | welcome email (netlify/lib/mail.js, customers.js) | No Hub button or sign-in sentence. Says a short setup form arrives within one business day; Peak customers are told their app sign-in details come by email too. Step 1 of "how it works" updated to match. Test helper issues the Hub token directly until part 2 removes the Hub API. | — | — |
| 2026-12-06 | /welcome | Title and copy no longer mention the Client Hub; still forwards old Stripe success URLs to /client. | — | — |

## 2026-12-06: Client Hub retired, part 2 (backend)

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | netlify/functions/client.js | Only the post-checkout `verify` action remains, and it no longer issues a sign-in token or returns the customer's email. load, save, submit, signin, upload-url, files, delete-file and portal are gone. | The Hub is retired. | — |
| 2026-12-06 | deleted: netlify/functions/onboarding.js, onboarding-reminders.js, netlify/lib/token.js, fields.js, storage.js | Alias endpoint, day-2/day-5 reminder job, signed links, setup-field validation and the upload library removed. netlify.toml loses the /api/onboarding redirect and the daily schedule. | No code path used them any more. | — |
| 2026-12-06 | netlify/lib/mail.js, customers.js, ghl.js | Sign-in-link, setup-received, reminder and team "setup complete" emails removed. GHL no longer receives onboarding_url, onboarding_status or the Onboarding Required/Complete tags; onboarding is the GHL workflow's job now. | — | — |
| 2026-12-06 | scripts/test-checkout.mjs, scripts/dev-server.mjs, docs/checkout-setup.md | Tests down from 26 to 17 (Hub, upload, reminder and setup scenarios dropped; verify now asserts nothing sensitive is returned). Docs rewritten for the new flow and the GHL workflow's new duties. Supabase Hub columns and the client-files bucket are left in place, unused. | — | — |

## 2026-12-06: Cancellation policy: no notice period

Matt's decision ("simpler"): cancel any time, the subscription ends at the end of the billing period already paid for. Replaces "cancel with 30 days' notice" everywhere.

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /terms (Cancellation) | "cancel at any time with 30 days' written notice ... At the end of the notice period" → "cancel at any time. There is no minimum term, no notice period and no early termination fee. Your subscription ends at the end of the billing period you have already paid for". "How to cancel" now confirms the last day of the paid period; the "payment inside the notice period is still charged" sentence is gone. Trial, guarantee and refund clauses untouched. | Policy change. | — |
| 2026-12-06 | /, /how, /pricing (hero, plan card, FAQ, schema), /faq (three answers + schema), the three trade pages and the compare page (gen_trades.py, gen_compare.py), the missed-calls post (blog source), llms.txt and every Markdown copy (gen_md.py), checkout custom text (checkout.js) | "cancel with 30 days' notice" → "cancel any time"; the two cancel FAQs explain the end-of-period rule. | Copy follows the terms. | — |
| 2026-12-06 | scripts/stripe-setup.mjs, CLAUDE.md, docs/checkout-setup.md | Portal cancellation switched on at period end, and the script now updates the existing portal configuration (return URL is the homepage, not /client). CLAUDE.md pricing rule updated. Self-serve cancelling still needs the portal's hosted login link from the Stripe dashboard placed on the site (TODO). | — | — |

## 2026-12-06: Base System is no longer "built free"

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /pricing (meta, OG, JSON-LD, hero, Base card sub + first bullet, "no setup fee" FAQ), /faq (cost + ownership answers and schema), / (JSON-LD offer, pricing-section line), /features/website (meta, OG, JSON-LD, hero sub, closing lede), /features/marketing-campaigns (cross-link card), all five city pages + /locations hub (gen_locations.py: card heading "The website is included", pricing lede, metas, city intros), the website-cost blog post (source), llms.txt (gen_md.py), gen_features.py | Every "built free" / "we build it free" / "free website" claim about the Base System removed. The website is described as designed and built, with the $97/month covering the build, hosting, security, edits and local SEO. "No setup fee" stays. | Matt: take out the fact that it's a free website. | — |

## 2026-12-06: UX sweep, commit 1 of 5 (copy, link and small layout fixes)

Findings and plan: docs/ux-sweep-2026-12-06.md (not public). Matt approved commits 1–5 on 2026-12-06.

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /how | "What do I get with The Peak System?" grid had one card; now eight (missed-call text-back, estimate follow-up, review requests, lead management & booking, past-customer reactivation, your website, hosting & security, ongoing support), copy drawn from the pricing bullets. | B1 | — |
| 2026-12-06 | /terms (Free trials) | "The 30-day notice period below doesn't apply to trials: if your email reaches us before day 31, you won't be charged" → "If your email reaches us before day 31, you won't be charged." | B4: leftover from the no-notice-period change | — |
| 2026-12-06 | /features/website, /features/review-automation | Hero gains "Book a Demo" (gold) + "Get Started" (outline). | B3 | — |
| 2026-12-06 | /trades/hvac, /trades/electrical (gen_trades.py) | FAQ-band sentence "How the text-back itself works, in detail: missed-call text-back." → "How the text-back works, in detail: Missed-Call Text-Back →". Inline links on dark bands are now gold and underlined (also gen_compare.py). | A14, A13 | — |
| 2026-12-06 | / | "See If You're a Good Fit →" and the industries strip's "Explore All Industries →" (both already pointing at /book) relabelled "Book a Demo →". "Enquiries/enquiry" → "inquiries/inquiry" (3). Mockup sidebar "Automation" → "Automations" (3). "See pricing →" no longer wraps its arrow. | A2, A7, B13 | — |
| 2026-12-06 | /contact, /book | "Phone · Open 24/7" → "Phone". "15 minutes, on the phone" → "15 minutes over Google Meet". | A10, B22 | — |
| 2026-12-06 | /404 | Two buttons (Back to home, Book a Demo); "Get in touch" moves to the text-link row. | A11 | — |
| 2026-12-06 | /platform | "the FAQ" was already a link (reviewer missed it). "$ —" on new-inquiry rows → "No estimate yet" / "No estimate". | B12 | — |
| 2026-12-06 | /locations + five city pages (gen_locations.py) | Eyebrow "Now accepting new projects" → "Now taking new customers"; "Start a project" → "Next step" (2); merged-city sub-labels now per city ("about 25 km northeast of Edmonton", "just south of Edmonton", "about 1.5 hours south of Edmonton") instead of "Edmonton + about 2 hours"; merged-city stat grid 2 columns; city "How it works" cards 3 columns; card links gold + underlined. | B19, B20 | — |
| 2026-12-06 | /pricing, /features/crm-and-booking, /privacy, both rebuilt feature pages (and the trade/compare/plumbing pages that copy their stylesheet) | Non-breaking spaces in the pricing H1 and Lead Management H1; phone numbers no longer wrap; body colour #0c0c0e → #0a0a0c to match the site. | Low items | — |
| 2026-12-06 | /trades/plumbing (gen_plumbing.py) | The two blue placeholder image slots in the reviews and repeat-work mockups now show the plumbing hero photo. | B16 | — |

Deferred from commit 1 (need source digging or Matt's assets): FAQ hero graphic labels (likely baked into an image), lead-follow-up pipeline column counts, missed-call hero status-bar/notch overlap, plumbing missed-call phone state (animation frame), the tiny five-step strip under the plumbing repeat-work mockup, terms heading accents.

## 2026-12-06: UX sweep, commit 2 of 5 (one CTA system)

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | every page and generator | Demo button label is "Book a Demo" everywhere; the "Book a Free Demo" variant is gone (the free demo stays in the copy). | Label drift across five variants; Matt's Dec rule: "free demo" in copy, button labels stay "Book a Demo". | — |
| 2026-12-06 | all six feature pages (closing band), / (final band), /platform (final band), city pages (hero + closing band via gen_locations.py) | Button order flipped: "Book a Demo →" is the gold button, "Get Started" the outline. The pricing page cards and final band, the homepage pricing band and the plumbing pricing card keep "Get Started" gold (checkout-led). | Headlines said "book a demo" while the gold button went to checkout. | — |
| 2026-12-06 | /faq, /how, /compare (gen_compare.py), /trades/plumbing (gen_plumbing.py) | FAQ closing button black → gold. How hero "See pricing" ghost → outline. Compare page outline buttons on the cream band get dark text and border. Plumbing hero buttons drop the title-case modifier so they match the rest of the page (uppercase). | Contrast and case drift. | — |

## 2026-12-06: UX sweep, commit 3 of 5 (structure and navigation)

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | NEW /trades/ (gen_trades.py index_html) | Trades index: hero, three trade cards (plumbing, HVAC, electrical), the other-trades chip list with the "if your customers call, text or search, it works for you too" copy, demo CTA. CollectionPage JSON-LD. In the sitemap; /trades/index.html 301s to /trades/. | A1/A2: "Explore All Industries" finally has a page. | trades missed-call text-back |
| 2026-12-06 | Solutions menu (both "Explore All Industries" buttons) and mobile "Solutions", every page | Now link to /trades/ instead of the homepage #trades anchor. | A1 | — |
| 2026-12-06 | Resources menu, every page | Two new items after Help & FAQs: "Answering Service vs Text-Back" (compare page) and "Service Areas" (/locations). Company menu untouched (fixed-size mockup). | A12 discoverability | — |
| 2026-12-06 | / "Featured industries" | The three cards with pages (Plumbers, Electricians, HVAC) are whole-card links; the other five lose the hover lift and pointer so they read as labels. | A3 | — |
| 2026-12-06 | /features/website, /features/crm-and-booking, /features/review-automation, /features/marketing-campaigns | "Home / Products / …" breadcrumb removed (it pointed at a homepage anchor). Lead Management's "▶ See it in action" link removed (no video). Websites page's "See Our Work" button removed; /work is now unlinked from the site (page kept, noindex). | A4, A5, A6 | — |
| 2026-12-06 | /about | Hero headline "We build the websites — and help you turn more calls into booked jobs." → "Every missed call texted back. Every estimate followed up." Process band shows the same five steps as /how (Subscribe, Set up, Build, Review, Launch) in its existing five-column grid, which previously held three. | B14 | — |

Not done: the Contact page's three-step block has no heading to relabel (left as is).

## 2026-12-06: UX sweep, commit 4 of 5 (content fills and de-duplication)

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /platform | Band 02 ("Here's what happens behind the scenes", three text columns) removed: band 01's diagram already says it. Band 05 ("Automation", four cards) removed: band 07 lists the same parts. Remaining bands renumbered 01–05. | B12 | — |
| 2026-12-06 | / | Section 01 eyebrow "Convert" → "Capture" so the six sections read Capture / Convert / Attract / Convert / Retain / Retain; the hero's fourth pillar "Book" → "Attract: a fast website so nearby customers find you" to match. The four-item reassurance strip under "Five steps" removed; the strip under the closing CTA stays. | B13 | — |
| 2026-12-06 | /features/review-automation | The first four-step row is now labelled "Why it matters / More reviews mean more calls." (it's a benefits chain, not the process). The four-item strip that sat after the final CTA is removed. | B9 | — |
| 2026-12-06 | /features/marketing-campaigns | "Why it matters" right column has three bullets instead of one. The three "How it works" steps get distinct icons (plane, pointer, message). "The rest of The Peak System" drops the Pricing card and lays out 3 + 2 centred. | B7, B8 | — |
| 2026-12-06 | /compare (gen_compare.py) | Second "Straight talk" eyebrow → "The other side". The note explaining the middle column moved from above the table to below it. | B17 | — |
| 2026-12-06 | /blog (gen_blog.py) | Post list is a two-column grid; the CTA band uses the same width as the list; CTA heading line-height tightened (also applies to the post pages' closing CTA). | B18 | — |

Not done in this commit: the platform demo's first paint (it animates in view; the capture couldn't trigger it, so no change needed), the Lead Management integration-diagram caption and mini-mockup fills (markup not located), the compare "Using both" band contrast, blog featured images, the homepage's second feature-chip strip (not found in the source).

## 2026-12-06: UX sweep, commit 5a (HVAC and Electrical rebuilt on the plumbing structure)

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /trades/hvac, /trades/electrical (gen_plumbing.py, now the per-trade generator; gen_trades.py only writes /trades/) | Both pages rebuilt as outcome-led landing pages with the plumbing structure: photo hero (Matt's new images img/hero-hvac*.webp and img/hero-electrical*.webp), four pillars, "built for" job strip, the four homepage demo mockups re-skinned for Northstar Heating & Cooling / Bright Line Electric (furnace-out missed call, $6,800 AC replacement quote, AC install review, fall furnace reminder; dead-outlets missed call, $3,400 panel upgrade quote, panel upgrade review, annual EV-charger reminder), "Finish the job, go home", pricing band, five FAQs, closing CTA. Emergency answers keep the existing rules: gas smell → gas utility or 911 (HVAC); sparking, burning or downed lines → stay clear, utility or 911 (electrical). | B6: the old template pages were text-only next to the rebuilt plumbing page. | missed-call text-back hvac / electricians |
| 2026-12-06 | /trades/plumbing | Regenerated by the same generator; content unchanged (only the homepage stylesheet it copies had moved on). | — | — |
| 2026-12-06 | llms.txt, trades/*.md (gen_md.py) | Page notes for HVAC and Electrical rewritten for the new pages. | — | — |

## 2026-12-06: UX sweep, commit 5b-1 (Websites & SEO on the lead-follow-up structure)

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /features/website (NEW gen_website.py; the example-designs carousel kept verbatim in website_carousel.py) | Rebuilt on the fp kit shared by the two rebuilt feature pages: light hero with the laptop/phone mockup and two buttons; "Does your website bring in calls?" problem band (three checks, no numbers); example designs carousel on its own dark band with the copy above it instead of over the slides; four-step how-it-works; "What comes with the $97 plan?" (six items, website included, nothing "free"); five FAQs copied word for word from /faq (SEO, existing site, launch time, ownership, support) with FAQ schema; photo CTA. Title and description unchanged. | B2, B3, B11 | plumber website Alberta / contractor website |
| 2026-12-06 | netlify.toml | Forced 404 for /gen_website.py and /website_carousel.py. | Root script convention. | — |

## 2026-12-06: UX sweep, commits 5b-2 to 5b-4 (Lead Management, Reputation, Retention on the lead-follow-up structure)

All three come from the NEW gen_feature_pages.py (kit CSS read from features/lead-follow-up.html; blocks kept verbatim from the old pages in feature_blocks.py). Copy is the old pages' copy plus answers copied from /faq and the trade pages; no new claims. "Smart Booking" → "Online Booking" and "smart sequences" → "follow-up sequences" (banned word).

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /features/crm-and-booking | Hero (existing dashboard illustration, two buttons, three pills) → "How do I keep track of every lead?" with three checks → four steps → "What can I do in the app?" with the four app cards that had content (pipeline, calendar, texts, review) in a 2x2 → five FAQs (what is The Peak System, data security, new number, launch time, support) → photo CTA. Breadcrumb and the fake play link are gone (commit 3). | B10, B11 | — |
| 2026-12-06 | /features/review-automation | Hero (existing stars mockup) → "More reviews mean more calls." with three checks, the BrightLocal 68% line now carrying its source link → the original four-step row with its mini mockups and the "past customers" note (now a gold button) → five FAQs (do customers have to leave a review, what if they forget, past customers, legal in Canada, launch time) → photo CTA. The duplicate benefits strip after the CTA is gone (commit 4). | B9, B11 | — |
| 2026-12-06 | /features/marketing-campaigns | Hero now has a visual: a static phone built from the kit's phone classes showing the seasonal reminder thread (demo-labelled). Three checks, three steps with distinct icons, a campaign-list card (spring reminder sent, fall prep and win-back scheduled, two example replies) as the product view, five FAQs (the page's three plus launch time and support), photo CTA. | B7, B8, B11 | — |
| 2026-12-06 | /features/website, website_carousel.py, feature_blocks.py | The style extraction for carried-over blocks now keeps media queries, so the carousel and the app cards keep their tablet/phone layouts. Websites page regenerated. | Correctness | — |
| 2026-12-06 | netlify.toml, CLAUDE.md | Forced 404 for the two new scripts; generator map updated. | — | — |

## 2026-12-06: UX sweep, commit 5c (locations hub) and the deferred small fixes

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-06 | /locations (gen_locations.py build_locations_index + HUB_CSS) | The five cities with pages are a card row at the top (name, one line, "Trades in … →"). The three merged cities are compact cards in one row under "Also in the service area", each with its distance label, intro and two sourced stats; their anchors (#red-deer, #fort-saskatchewan, #beaumont) still work for the old 301s. "By trade" gains "All trades" → /trades/. The "Based in Edmonton" band is centred with a 780px measure. | B19 | — |
| 2026-12-06 | /features/lead-follow-up | Pipeline board column headers now match the number of cards shown in each column. | Low item | — |
| 2026-12-06 | /terms | One-word section headings (Cancellation, Refunds, Liability, Indemnity, Contact) get the same gold accent as the two-word ones. | Low item | — |

Still deferred (need assets or a design decision): the FAQ hero graphic with "AI AUTOMATION" baked in, blog featured images, the missed-call hero status-bar/notch overlap (couldn't reproduce in the stylesheet), the tiny step strip under the plumbing repeat-work mockup.

### Held (historical): the list below was confirmed on 2026-12-01, see above

- Google Maps post: "Reputation Management… sends those requests for you" and the CTA's "automatic review requests to every happy customer" (held in the post's front matter, `held_review_claims`)
- Missed-calls post FAQ "How much does missed-call text-back cost?" (held in the post's front matter, `held_faq_cost`), tied to the pricing hold below
- "$97 or $297 a month, no contract" (/pricing final CTA)
- "15-minute demo" (/ working-with-us lede, /platform final CTA)
- "Five steps from sign-up to your first texted-back call" (/ working-with-us H2)
- Review-request line (/, /features/review-automation), past-customer reminder line (/), and the hero "Retain" pillar description (/)

Note: per pricing.html, Missed Call Text-Back is only in The Peak System ($297/month). The Base System ($97/month) is the website only.

## 2026-12-22: NPS Essentials launch (launch plan SITE-1 to SITE-6)

SITE-1 shipped on 2026-12-22 (commit 4db17f2 on `main`). SITE-2 to SITE-6 are on branch `essentials-launch` (worktree `my-site-essentials`) and ship when Matt pushes. Matt's QA package: `docs/qa-2026-12-22/index.md`. The sources for every price, plan line and trial line are `site_facts.py` and the app's catalogue; `python -I scripts/check_site_facts.py --require-app` passes (55 pages).

| date | where | what changed | why | target query |
|---|---|---|---|---|
| 2026-12-22 | netlify.toml (/start/\*, /api/checkout) | Shipped: both answer 302 to /book (force). Forced 404 for /site_facts.py. | The old $97/$297 checkout is retired; no link or crawler can open a live Checkout session. | — |
| 2026-12-22 | all pages (site_facts.py, sync_nav.py) | NPS Essentials, $147 a month or $1,470 a year (two months free), is the one plan on every page, in CAD with no GST. Header and footer say NPS Essentials; page buttons say "Book a free demo". Gone everywhere: the old plan names and prices, "subscribe online", "charged at checkout", "7–10 days", integrations, "unlimited edits", any guarantee. The HVAC menu line no longer says reminders are automated. | Matt's decisions, 2026-12-22. | — |
| 2026-12-22 | /pricing, / | One NPS Essentials card with a Monthly / Yearly toggle, the trial line ("No charge today. Your 14 days start when your office line goes live."), a Today $0 strip, a new pricing FAQ (charges, card, cancelling, yearly, the number on exit, GST, website, older plans) and JSON-LD offers at 147 and 1470 CAD. Homepage: pricing card, FAQ, five steps and the calculator at $147; the Lead Management tiles drop "Bookings & Calendar" for "Bring Your Customers With You"; the Customer Retention tiles no longer promise automatic seasonal or recurring reminders. | SITE-3; SITE-6 fact-check (NPS Essentials has no booking or calendar, and past-customer texts go out when the owner asks). | NPS Essentials price |
| 2026-12-22 | /terms, /privacy | Version 2.0 of both, written for NPS Essentials (the 14 days, renewals, cancelling, refunds, the business number, the website, texting rules, support access, data; PIPA and PIPEDA, where data is kept, providers, retention). | SITE-4. | — |
| 2026-12-22 | /features/\*, /trades/\*, /compare/answering-service-vs-missed-call-text-back, /locations and the five city pages, five blog posts, /platform, /how, /faq, /about, /contact, /book, /404, /work, /client | Every offer statement now says NPS Essentials at $147; features NPS Essentials doesn't have (online booking, a calendar, invoices, a quote builder) are gone from what-you-get lines; How it works is demo, sign-up with $0 today, setup list, we set up your line and website, go live, 14 days. Edited posts carry modified 2026-12-22. | SITE-5. | — |
| 2026-12-22 | /features/lead-follow-up | The schedule is the app's: up to three check-ins, 2, 5 and 10 days after the quote, stopping when the customer replies; you can pause a quote's follow-ups or move the next one. "Custom timing", "on your schedule" and "day 3 and day 7" are gone (meta description, FAQ and FAQ schema too). | SITE-6 fact-check against the app (fixed follow-up schedule). | — |
| 2026-12-22 | /features/marketing-campaigns | Rewritten to the app's "Get more work": you pick the work, when you have room and who hears; the text is written for you plus one line of your own; texts go a few at a time and stop at your target. Texted only (not emailed), nothing pre-built or scheduled; the demo list is one campaign under way. | SITE-6 fact-check against the app. | — |
| 2026-12-22 | /features/review-automation, /features/crm-and-booking, /faq | Review reminders: two, 3 and 7 days later, unless the link was opened. "Is my data secure?" now matches the privacy policy (stored in Montréal, some providers in the US, deleted 90 days after the plan ends). Lead Management no longer suggests email, calendar or social messages come into the app. | SITE-6 fact-check (app reminders; privacy.html; no integrations). | — |
| 2026-12-22 | /how, /faq, /about, /features/website, llms.txt | The setup list is what the app asks for (your details, hours, services and Google listing); logo and photos are sent to us for the website. /about drops "CRM" and "we connect everything into one system", and follow-up runs "until the customer replies". /platform drops "connects the tools" and the follow-up-timing claim. | SITE-6 fact-check (ADR 0018 setup list; no integrations). | — |
| 2026-12-22 | /locations/\* | Quotes get "up to three friendly check-ins" (not "on the schedule you set"); Edmonton's backwater-valve answer says we make reasonable changes you ask for (not "unlimited edits"). | SITE-6 fact-check. | — |
| 2026-12-22 | netlify.toml | Forced 404 for /CLAUDE.md (it answered 200 on the live site). | Internal working notes off the public site (OPEN_DECISIONS SITE5-10). | — |
| 2026-12-22 | /sitemap.xml, /llms.txt, *.md copies | Regenerated; lastmod 2026-12-22 on the pages whose content changed. | Honest freshness signal. | — |

After the push: URL Inspection and Request indexing for /, /pricing, /terms, /privacy, /how, /faq, /platform and the six feature pages. The note above about Missed Call Text-Back being only in the $297 plan is historical (retired 2026-12-22).
