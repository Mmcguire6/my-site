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

### Held: waiting on Matt to confirm the facts (search the code for `TODO(fact-check`)

- "$97 or $297 a month, no contract" (/pricing final CTA)
- "15-minute demo" (/ working-with-us lede, /platform final CTA)
- "Five steps from sign-up to your first texted-back call" (/ working-with-us H2)
- Review-request line (/, /features/review-automation), past-customer reminder line (/), and the hero "Retain" pillar description (/)

Note: per pricing.html, Missed Call Text-Back is only in The Peak System ($297/month). The Base System ($97/month) is the website only.
