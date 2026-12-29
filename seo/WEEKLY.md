# Weekly SEO loop (about 2 hours)

Run once a week. Work top to bottom; the time budgets add up to 120 minutes. Everything that ships gets a row in
[CHANGELOG.md](CHANGELOG.md). Same ground rules as every SEO task: proposal before edits, one commit per task, stage by
path, never invent statistics, customer numbers, prices or testimonials.

Standing rules the loop depends on:

- Refresh before writing anything new. A page already in positions 4–20 beats a new page every time.
- Every new H2 that answers a question gets its answer in the first two sentences, with one concrete fact.
- The positioning sentence is fixed (`site_facts.POSITIONING`): "Northern Peak Systems (NPS) makes field service software for
  Canadian tradespeople who run their own businesses. NPS Essentials texts new callers back and follows up on your quotes.
  NPS Solo adds estimates, scheduling, invoicing and job profit tracking. We build and manage your website with either plan."
- Two plans are sold: NPS Essentials, $147 CAD a month, and NPS Solo, $247 CAD a month. Every page that sells names both.
- Sales call wording: "free demo", over Google Meet. No walkthrough-video line.

---

## 1. Search Console pull (20 min)

Performance > Search results, date range **last 28 days vs previous 28 days**.

**Long-question filter.** Query filter, Custom (regex):

```
^(?:\S+\s+){7,}\S+$
```

Sort by impressions. Any question with impressions but roughly zero clicks: add it as an H2 on the page Google already
shows for it, answered in the first two sentences with one concrete fact. Don't make a new page for it.

**Comparison filter.** Query filter, Custom (regex):

```
\b(vs|versus|compare|compared|comparing|comparisons?|alternatives?|competitors?|instead of|replacements?|better than|difference between|switch from|switching from)\b
```

Any page in positions 4–20 on a comparison query: refresh it, or note it as a candidate for a comparison page
(pattern: `compare()` in `scripts/site/pages_features_b.py`, see [/compare/answering-service-vs-missed-call-text-back](https://northernpeaksystems.ca/compare/answering-service-vs-missed-call-text-back)).

**Pages in positions 4–20 overall.** Rewrite the title and H1 using the queries the page already gets. Refresh before
writing anything new.

**Pages report (Indexing > Pages).** Note anything new under "Discovered – currently not indexed" and
"Crawled – currently not indexed".

Watch list:

- /faq (was "Discovered, not indexed" on 2026-12-01; eight contextual links added in Task 7). Re-check mid-January 2027.
- /locations/leduc. Re-check mid-January 2027.

---

## 2. Internal linking pass (20 min)

Use each page's best-ranking queries as the anchor text. Add 3–5 links pointing to pages in positions 4–15.

The agent shows this table first, and makes no edits until it is approved:

| source page | anchor text | target | target's current position |
|---|---|---|---|

One link per target per page. Text links in body copy, not buttons. Change the source (blog_posts/*.md or
scripts/site/pages_*.py) and build (`python -B scripts/site/build.py`), never the built HTML.

---

## 3. Bing Webmaster Tools > AI Performance (10 min)

Check the **Commercial** and **Comparison** intents and the **Grounding Query-Page Mapping**.

If Copilot cites a weaker page when a better one exists (for example the missed-calls post instead of the compare page
on a "vs answering service" query), fix the page being cited: add the direct answer and a link to the better page.

---

## 4. AI answer check (45 min)

Run each of the 30 questions below in **ChatGPT, Claude, Gemini, Perplexity and Google AI Mode**.

Score each one:

| score | meaning |
|---|---|
| Named | Northern Peak Systems is mentioned |
| Cited | a northernpeaksystems.ca URL is linked or quoted |
| Recommended | named as a recommendation for the question |
| Missing | not mentioned at all |

"Missing" is the work queue.

Save every third-party URL the models cite (listicles, Reddit threads, review sites, directories). Getting mentioned
there can matter more than polishing our own pages.

Log the results in `seo/ai-checks/YYYY-MM-DD.csv` (create the folder on the first run) with these columns:

```
question,engine,score,cited_urls,notes
```

One row per question per engine (150 rows per run). Put several URLs in `cited_urls` separated by a space.

### The 30 buyer questions

**Problem-aware**

1. How do plumbers stop missing calls while on a job?
2. What should a small plumbing company do about missed calls?
3. Is it worth getting an answering service for a plumbing business?
4. How do I follow up on plumbing estimates that don't get accepted?
5. How do I get more Google reviews for my plumbing business?
6. How do trades businesses get more jobs without paying for leads?
7. Why do customers call another plumber if I don't pick up?
8. How can an HVAC company handle after-hours calls without staff?

**Solution-aware**

9. What is missed-call text-back?
10. Does missed-call text-back actually work for contractors?
11. Answering service vs missed-call text-back: which is better?
12. Best missed-call text-back service for plumbers in Canada
13. Best automated review request tool for contractors
14. How do I automatically follow up on quotes for my trades business?
15. What's the best CRM for a small plumbing company in Canada?
16. Do I need a new website for my plumbing business?
17. How much should a plumbing website cost in Canada?
18. Website and marketing services for trades in Alberta / Edmonton

**Comparison**

19. Podium alternatives for small trades businesses
20. Jobber vs a missed-call text-back service
21. Housecall Pro alternatives in Canada
22. GoHighLevel agency vs doing it yourself for a contractor
23. Answering service alternatives for plumbers
24. Cheaper alternative to ServiceTitan for a small shop

**Vendor-check**

25. What is Northern Peak Systems?
26. Is Northern Peak Systems legit?
27. Northern Peak Systems pricing
28. Does Northern Peak Systems require a contract?
29. Who owns my website if I cancel Northern Peak Systems?
30. Northern Peak Systems reviews

---

## 5. Work queue (25 min)

Pick the top 1–3 items from sections 1–4 and do them. Priority order when in doubt: a page in positions 4–20 that can
be refreshed, then a "Missing" vendor-check question, then a new H2 for a long question, then anything new.

Log what shipped in [CHANGELOG.md](CHANGELOG.md): date, URL, what changed, why, target query.

---

## 6. Open TODOs (carry forward weekly until closed)

- [ ] Sourced Canadian answering-service price range (`scripts/site/pages_features_b.py`, cost question). The compare page describes the
      pricing model with no dollar figures until a source that isn't a vendor estimate exists.
- [ ] Emergency priority alert: confirm whether an "Is this an emergency?" reply triggers any alert beyond the normal
      reply alert. Update the compare page (emergency row and FAQ) if it gets built.
- [ ] Add first client results anywhere claims are currently held back, once real numbers exist. No outcome
      percentages until then.
