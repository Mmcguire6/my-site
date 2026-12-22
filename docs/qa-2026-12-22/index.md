# NPS Essentials website: QA package (2026-12-22)

Branch `essentials-launch` in the worktree `PORTFOLIO_SITE/my-site-essentials`. Nothing is pushed or merged; the live
site still shows the old pages, except SITE-1 (the old checkout links already go to /book).

How these were made: the worktree served on this computer (`python -m http.server 8765`), photographed with Playwright's
Chromium at 390 px wide (a phone) and 1,280 px (a laptop), full page, with motion turned down so every section is
showing and every FAQ answer opened. Google Analytics and Clarity were blocked, so these visits never reached the site's statistics. Pages taller
than 14,000 px are split into parts. To take them again: serve the worktree, then from `northern-peak` run
`node <my-site-essentials>/docs/qa-2026-12-22/shoot.mjs`.

Your Live Server check at mobile width is still the real QA; these are a head start.

## The screenshots

| File | What it shows |
|---|---|
| home-390-part1.jpg | Homepage on a phone, top half: hero, missed calls, quote follow-up, websites, Lead Management (no more "Bookings & Calendar"), reviews, past customers (no more automatic or recurring reminders) and who it's for. |
| home-390-part2.jpg | Homepage on a phone, bottom half: the five steps, the FAQ (answers open), the $147 price card, the calculator and the final call to action. |
| home-1280.jpg | Homepage on a laptop, whole page. |
| pricing-monthly-390.jpg | Pricing on a phone with Monthly picked: $147 a month, the trial line, Today $0, the four steps and the pricing FAQ. |
| pricing-yearly-390.jpg | Pricing on a phone after tapping Yearly: $1,470 a year, "two months free". |
| pricing-monthly-1280.jpg | Pricing on a laptop, Monthly. |
| pricing-yearly-1280.jpg | Pricing on a laptop, Yearly. |
| terms-390-part1.jpg | Terms of Service on a phone, first half: the summary box, the contents and sections 1 to 10. |
| terms-390-part2.jpg | Terms of Service on a phone, second half: sections 11 to 24 and the footer. |
| terms-1280-part1.jpg | Terms of Service on a laptop, first half: the summary box, the contents and sections 1 to 10. |
| terms-1280-part2.jpg | Terms of Service on a laptop, second half: sections 11 to 24 and the footer. |
| privacy-390-part1.jpg | Privacy Policy on a phone, first half: the summary box, the contents and sections 1 to 6. |
| privacy-390-part2.jpg | Privacy Policy on a phone, second half: sections 7 to 16 and the footer. |
| privacy-1280.jpg | Privacy Policy on a laptop, whole page. |
| book-390.jpg | Book a free demo on a phone. The calendar box is your live Google booking page; it says "Phone call" (see the last section). |
| book-1280.jpg | Book a free demo on a laptop. |
| how-it-works-390.jpg | How it works on a phone: the new demo, sign-up, setup list, we set you up, go live then 14 days steps. |
| how-it-works-1280.jpg | How it works on a laptop. |
| faq-390.jpg | FAQ on a phone, every answer opened: setup list, data answer, pricing and cancel answers. |
| faq-1280.jpg | FAQ on a laptop, every answer opened. |
| customer-retention-390.jpg | Customer Retention on a phone, rewritten to match the app's Get more work page. |
| customer-retention-1280.jpg | Customer Retention on a laptop. |
| estimate-follow-up-390.jpg | Estimate Follow-Up on a phone: check-ins 2, 5 and 10 days after the quote, three at most. |
| estimate-follow-up-1280.jpg | Estimate Follow-Up on a laptop. |
| plumbing-390.jpg | Plumbing page on a phone, with the new $147 price card and trial line. |
| plumbing-1280.jpg | Plumbing page on a laptop. |

## Checklist: what changed

Everywhere (SITE-2, SITE-5)
- [ ] NPS Essentials is the only plan: $147 a month or $1,470 a year (two months free), in Canadian dollars, no GST.
- [ ] No Peak System, Base System, $97, $297, Solo or Team anywhere (terms.html's older-plans clause is the one exception).
- [ ] The trial line reads exactly "No charge today. Your 14 days start when your office line goes live."
- [ ] Page buttons say "Book a free demo"; the menu keeps "Book a Demo" and "Get Started"; Client Login still goes to the GoHighLevel login.
- [ ] No guarantee, no "7–10 days", no "integrations", no "unlimited edits", no "subscribe online" or "charged at checkout".
- [ ] The Solutions menu's HVAC line now reads "Convert service inquiries and remind past customers before tune-up season."

Pricing and homepage (SITE-3)
- [ ] Pricing: one card with the Monthly | Yearly toggle, the Today $0 strip, four steps, the ten-question FAQ.
- [ ] Homepage: the price card, FAQ, five steps and the calculator ($340 kept per $850 job at 40%, so $193 ahead) use $147.

Terms and Privacy (SITE-4)
- [ ] Version 2.0 of both, dated December 22, 2026; summary boxes read in plain English.
- [ ] Number on exit, refunds, GST notice, cancel wording and the 14 days match the pricing FAQ.

Fact-check fixes in this pass (SITE-6): the copy now says what the app actually does
- [ ] Homepage Lead Management: "Every inquiry, call and quote in one list"; the fourth tile is "Bring Your Customers With You" (Essentials has no calendar or booking).
- [ ] Homepage Customer Retention: past customers are texted when you have room; "Replies Come to You" replaces "Recurring Service Reminders".
- [ ] Estimate Follow-Up: up to three check-ins at 2, 5 and 10 days, which you can pause or move; the demo timeline shows Day 2 and Day 5.
- [ ] Customer Retention: you pick the work, when you have room and who hears; the text is written for you plus one line of your own; texts go a few at a time and stop at your target; texted, not emailed; the demo shows one campaign under way.
- [ ] Reputation Management: two reminders, 3 and 7 days later, unless the link was opened.
- [ ] "Is my data secure?" (FAQ and Lead Management) matches the privacy policy: stored in Montréal, some providers in the US, deleted 90 days after the plan ends.
- [ ] The setup list (How it works, FAQ, About, Websites, llms.txt) is your details, hours, services and Google listing; logo and photos are sent to us for the website.
- [ ] About and Platform no longer say "CRM", "we connect everything into one system" or "connects the tools"; Lead Management no longer mentions email, calendar or social messages.
- [ ] City pages: "up to three friendly check-ins"; Edmonton's backwater-valve answer no longer says "unlimited edits".
- [ ] netlify.toml: /CLAUDE.md now answers 404 (it answers 200 on the live site today).

Checks run on this branch
- `python -I scripts/check_site_facts.py --require-app`: 55 pages, 55 clean; the app catalogue matches ($147, $1,470, 14 days, plan lines).
- Every generator, `sync_nav.py`, `build_sitemap` and `gen_md.py` ran without errors; a second run changes nothing.
- Internal links: 2,805 links on 38 pages, plus llms.txt and the .md copies, all resolve (pages, netlify.toml redirects and #anchors). Nothing links to /api/checkout or /start/.
- Launch plan search (`$97|$297|"price": "(97|297)"|charged at checkout|first month is charged|setup form`): no public page matches; only terms.html's older-plans clause, the internal docs, the legacy webhook code and CLAUDE.md.

## Not changed: for you to decide

- Demo pictures still show screens the app doesn't have (Calendar, Automations, Opportunities, scheduled seasonal campaigns, "3 days later" follow-ups). They're labelled demo content (OPEN_DECISIONS SITE5-1).
- "Follows up until the customer replies" (your positioning sentence) and "until they say yes or no" (trade pages): the app stops after three check-ins over 10 days.
- Reputation Management: "Already have a list of past customers? We'll send them the same friendly request": the app sends these one customer at a time, by hand.
- "Past customers reminded to book again" is a plan line (it comes from the app's catalogue). The launch notes say reactivation stays off until Twilio answers; if it's still off when customers go live, that line and the Customer Retention page promise something that isn't switched on yet.
- The Book a free demo page says "15 minutes over Google Meet" (your rule in CLAUDE.md), but the Google booking page embedded on it says "Phone call", and the page's own lede says "Pick a time and we'll call you". The booking page's description also says "how the system would work for you". The Google side is your account's setting; we changed nothing there. Decide which it is, then make the two match.
- client.html (the retired checkout's return page) still describes the old emailed setup list; nothing links to it.
