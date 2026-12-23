# NPS Essentials website: QA package (2026-12-22)

Branch `essentials-launch` in the worktree `PORTFOLIO_SITE/my-site-essentials`. Nothing is pushed or merged; the live
site still shows the old pages, except SITE-1 (the old checkout links already go to /book).

How these were made: the worktree served on this computer (`python -m http.server 8765`), photographed with Playwright's
Chromium at 390 px wide (a phone) and 1,280 px (a laptop), full page, with motion turned down so every section is
showing and every FAQ answer opened. Google Analytics and Clarity were blocked, so these visits never reached the site's statistics. Pages taller
than 14,000 px are split into parts. To take them again: serve the worktree, then from `northern-peak` run
`node <my-site-essentials>/docs/qa-2026-12-22/shoot.mjs`.

Your Live Server check at mobile width is still the real QA; these are a head start.

**Retaken on 2026-12-22 (evening)** for your final business-number decision and the other decisions of the day:
every page whose words changed was photographed again, and the Platform menu was photographed open. The Terms and
Privacy changes are listed one by one, before and after, in `legal-changes-2026-12-22.md` (next to this file), so
you only need to read what changed since the draft you read.

## The screenshots

| File | What it shows |
|---|---|
| home-390-part1.jpg | Homepage on a phone, top half: hero, missed calls, quote follow-up ("up to three follow-ups over 10 days"), websites, Lead Management, reviews and who it's for. The past-customers section (06) is gone. |
| home-390-part2.jpg | Homepage on a phone, bottom half: the five steps, the FAQ (answers open), the $147 price card, the calculator and the final call to action. |
| home-1280.jpg | Homepage on a laptop, whole page. |
| menu-platform-1280.jpg | The Platform menu, opened: five feature cards (Customer Retention is out; the last card is wide so there's no gap). |
| menu-trades-1280.jpg | The Trades menu, opened (verification pass, 2026-12-22 night): the Plumbing card reads "Capture emergency calls, follow up on estimates, and ask for Google reviews." (it said "generate repeat business"). |
| menu-resources-1280.jpg | The Resources menu, opened: How It Works reads "See how NPS Essentials turns inquiries into booked jobs." (it said "repeat customers"). |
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
| book-390.jpg | Book a free demo on a phone: "15 minutes over Google Meet". The calendar box is your live Google booking page; it says "Phone call" (see the last section). |
| book-1280.jpg | Book a free demo on a laptop. |
| how-it-works-390.jpg | How it works on a phone: the new demo, sign-up, setup list, we set you up, go live then 14 days steps. |
| how-it-works-1280.jpg | How it works on a laptop. |
| faq-390.jpg | FAQ on a phone, every answer opened: setup list, data answer, pricing and cancel answers. |
| faq-1280.jpg | FAQ on a laptop, every answer opened. |
| repeat-work-guide-390.jpg | The old Customer Retention page (same address), now a guide to repeat work from past customers: advice only, no claim that NPS Essentials does it, no price offer. Replaces customer-retention-*.jpg. |
| repeat-work-guide-1280.jpg | The same guide on a laptop. |
| estimate-follow-up-390.jpg | Estimate Follow-Up on a phone: check-ins 2, 5 and 10 days after the quote, three at most. |
| estimate-follow-up-1280.jpg | Estimate Follow-Up on a laptop. |
| plumbing-390.jpg | Plumbing page on a phone, with the new $147 price card and trial line. |
| plumbing-1280.jpg | Plumbing page on a laptop. |
| platform-390.jpg | NPS Essentials (Platform) on a phone: the demo screens now show the app's real menu and its Home page (Up Next instead of appointments). Added in the adversarial review. |
| platform-1280.jpg | NPS Essentials (Platform) on a laptop. |
| lead-management-390.jpg | Lead Management on a phone, with the redrawn dashboard picture (no calendar, schedule or payments). Added in the adversarial review. |
| lead-management-1280.jpg | Lead Management on a laptop. |
| about-390.jpg, about-1280.jpg | About: "Business Number" replaces "Customer Retention" in the six circles; the demo step says 15 minutes. |
| contact-390.jpg, contact-1280.jpg | Contact: "A free 15-minute demo over Google Meet." |
| hvac-*.jpg, electrical-*.jpg | HVAC and electrical pages: same changes as plumbing (no "Repeat work" section, the number answer, three follow-ups over 10 days). |
| trades-390.jpg, trades-1280.jpg | The Trades index: "Up to three follow-ups on every quote". |
| website-390.jpg, website-1280.jpg | Websites & SEO: the plan summary names the business number instead of reminders. |
| compare-390.jpg, compare-1280.jpg | Answering service vs text-back: the new positioning sentence and "15 minutes over Google Meet". |
| locations-*.jpg, edmonton-*.jpg, leduc-*.jpg, sherwood-park-*.jpg, spruce-grove-*.jpg, st-albert-*.jpg | Service areas and the five city pages: the number line, the plan summary and follow-ups as the app sends them. |
| blog-missed-calls-*.jpg, blog-website-cost-*.jpg | The two posts that named reminders or the old positioning sentence. |

## Checklist: what changed

Everywhere (SITE-2, SITE-5)
- [ ] NPS Essentials is the only plan: $147 a month or $1,470 a year (two months free), in Canadian dollars, no GST.
- [ ] No Peak System, Base System, $97, $297, Solo or Team anywhere (terms.html's older-plans clause is the one exception).
- [ ] The trial line reads exactly "No charge today. Your 14 days start when your office line goes live."
- [ ] Page buttons say "Book a free demo"; the menu keeps "Book a Demo" and "Get Started"; Client Login still goes to the GoHighLevel login.
- [ ] No guarantee, no "7–10 days", no "integrations", no "unlimited edits", no "subscribe online" or "charged at checkout".
- [ ] The Trades menu's HVAC line now reads "Turn service inquiries into booked tune-ups and installs." (it named reminders to past customers until 2026-12-22 evening).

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

Adversarial review fixes (after SITE-6): the site matches the app, the decisions and the copy rules
- [ ] Every demo screen (homepage, Platform, trade pages, Missed Call Recovery, Estimate Follow-Up) shows the app's real menu: Home, Inbox, Customers, Estimates, Reviews, Get More Work, Reports, Settings. No Calendar, Automations, Opportunities, Contacts, Marketing or pipeline.
- [ ] Homepage Lead Management screen: Quotes Sent and Booked (not Appointments and Revenue), Lead Stages (New Leads, Replied, Quote Sent, Booked, Job Done), Up Next (not Upcoming Appointments), and the last steps are Follow-Up on day 3 then Job Won.
- [ ] Estimate demos: the quote goes on your list (not "emailed"), the first check-in is 2 days later, and accepted means "Marked won, follow-ups stop" (not "ready for scheduling").
- [ ] Past-customer demos: the next reminders say "When you have room" (nothing scheduled ahead); "retention flow" and "recurring reminder sequence" are gone.
- [ ] The Lead Management picture and the Platform menu's small preview picture were redrawn from the corrected demo screens. Please look at both: they replace AI-made renders that showed calendars, appointments and card payments.
- [ ] The link-preview picture (og-image.jpg) is the wordmark without "AI GROWTH SYSTEMS".
- [ ] The menu says "Trades" (was "Solutions") and "Everything in one plan" (was "The complete solution").
- [ ] Privacy section 9: file links expire within 10 minutes in the app, within a day for a picture sent by text (was "5 minutes").
- [ ] Reputation Management: you send past customers the request from your Reviews page (no "we'll send them").
- [ ] Trade pages and How it works: "up to three friendly check-ins" (no "until they say yes or no").
- [ ] Locations: "a short setup list online, and your line goes live" (no "setup by email"). Book a free demo: "Pick a time that suits you" (no "we'll call you").

Checks run on this branch
- 2026-12-22 night (verification pass): `python -I site_facts.py` self-test ok; `python -I scripts/check_site_facts.py --require-app`: 55 pages, 55 clean, app catalogue ok (days 2, 5, 10), same NOTEs as below; `python -I scripts/test_check_site_facts.py`: old wording caught, approved wording passes, section 9 exact; run on the previous commit's index.html, platform.html and terms.html, the new rules flag both old menu lines, the Platform demo row and the section 9 heading; every generator, `sync_nav.py`, `build_sitemap` and `gen_md.py` re-run, and a second run changes nothing; 2,284 internal links and #anchors on 38 pages resolve. The stop rules in Terms section 2 (reply, won, lost) match the app (`jobs.ts` cancels follow-ups on "replied", "won" and lost jobs).
- 2026-12-22 evening (number decision): `python -I site_facts.py` self-test ok; `python -I scripts/check_site_facts.py --require-app`: 55 pages, 55 clean, app catalogue ok (follow-ups on days 2, 5, 10), with NOTEs for the app's reminder plan line, its "Move my number over" choice and its porting number statuses; `python -I scripts/test_check_site_facts.py`: the new rules catch the old wording and pass the new; 2,525 internal links and #anchors on 38 pages all resolve.
- `python -I scripts/check_site_facts.py --require-app`: 55 pages, 55 clean; the app catalogue matches ($147, $1,470, 14 days, plan lines). Re-run after the adversarial review: still 55 of 55 clean.
- Adversarial review: 2,355 internal links on 38 pages and 115 links in llms.txt and the .md copies all resolve; no page scrolls sideways at 390 px; no demo text sticks out of its card at 1,280 px.
- Every generator, `sync_nav.py`, `build_sitemap` and `gen_md.py` ran without errors; a second run changes nothing.
- Internal links: 2,805 links on 38 pages, plus llms.txt and the .md copies, all resolve (pages, netlify.toml redirects and #anchors). Nothing links to /api/checkout or /start/.
- Launch plan search (`$97|$297|"price": "(97|297)"|charged at checkout|first month is charged|setup form`): no public page matches; only terms.html's older-plans clause, the internal docs, the legacy webhook code and CLAUDE.md.

Business number, reminders, follow-ups and the demo (2026-12-22 evening; your final number decision)
- [ ] Terms section 9 is your three paragraphs, word for word; the summary, section 7 and the rest follow it (see `legal-changes-2026-12-22.md`). Version 2.1 of both legal pages.
- [ ] Everywhere the number is "a dedicated local business number for calls and texts", and customers keep their existing phone number; forwarding help is offered as "if you like, we can help". No porting, no ownership, no transfers, no 30 days, no "stays with us" on any page.
- [ ] Pricing and FAQ: "What happens to my business number if I leave?" is now a short answer that points to Terms section 9. The FAQ has a new "Do I need a new phone number?" answer (the same one as the trade and Lead Management pages).
- [ ] Reminders to past customers are off every plan list, price card, JSON-LD offer and llms.txt summary; the homepage's section 06, the trade pages' "Repeat work" sections, the menu and footer links and the Platform cards for it are gone. The page at /features/marketing-campaigns is now a guide (advice only). Nothing says "coming soon".
- [ ] Quote follow-ups read "up to three" over 10 days everywhere (the app's days 2, 5 and 10). The positioning sentence was reworded to match (see below).
- [ ] The demo is "a free 15-minute demo over Google Meet" everywhere it is described.
- [ ] Cancel before go-live: "we remove the card you saved" (Terms summary and section 7, pricing and FAQ answers).
- [ ] The check script now fails on the old number wording, reminders in plan lists, a phone-call demo, a Google Meet demo without its 15 minutes, and open-ended follow-up claims; `site_facts.py` holds the new number lines.

Verification pass (2026-12-22 night): an independent check of the built pages after the change above
- [ ] Terms section 9 heading is now exactly your words, "9. Your business number", with no closing full stop (every other heading keeps one). The three paragraphs were already word for word. Retaken: terms-*.jpg.
- [ ] The menu on every page: the Plumbing card no longer says "generate repeat business", and How It Works no longer says "repeat customers" (both pointed at reminders to past customers). Retaken: menu-trades-1280.jpg and menu-resources-1280.jpg (new).
- [ ] Platform: the demo's Recent Conversations list showed "Mike Thompson, Past customer · Service reminder"; it now shows "Review request · Link opened" (the app records whether the review link was opened). Retaken: platform-*.jpg.
- [ ] About: "Follow-ups, reminders, and review requests should happen on their own" is now "Quote follow-ups and review requests ...". Retaken: about-*.jpg.
- [ ] FAQ: the "Ownership & support" group, which holds the two business-number questions, is now "Your account & support", and the page description says "your business number" instead of "ownership", so nothing pairs the number with ownership. Retaken: faq-*.jpg.
- [ ] Answering service vs text-back: "How the two share your number depends on how your calls are routed today" is now "How the two work together ...", which no longer suggests we use the customer's existing number. Retaken: compare-*.jpg.
- [ ] The check script now also fails on "generate repeat business", "repeat customers", "service reminders" and a "Past customer · reminder" demo row, and on any terms.html section 9 that isn't exactly your heading and three paragraphs (nothing added, nothing missing).

## Not changed: for you to decide

- The positioning sentence was reworded on 2026-12-22 (evening) because "follows up ... until the customer replies" promised more than the app does. It now reads: "Northern Peak Systems is a missed-call text-back and lead follow-up system for Canadian trades: it texts back every missed call and follows up on every estimate up to three times over 10 days, stopping when the customer replies." (`site_facts.POSITIONING`). Please approve or reword it; the site's CLAUDE.md still quotes the old one.
- Done on 2026-12-22 (evening): "Past customers reminded to book again" is off the site. The app's catalogue still lists it, so the check script prints a NOTE until the app drops the line.
- The Google booking page embedded on Book a free demo says "Phone call", while the page says "15 minutes over Google Meet" (your rule in CLAUDE.md). Our own wording no longer adds "we'll call you"; the Google side is your account's setting.
- Settled by your final number decision: no port-in. The app's setup list still offers "Move my number over to Northern Peak"; the check script prints a NOTE until the app drops it. The site never offers it.
- Feature-page addresses still contain old words (/features/crm-and-booking, /features/review-automation, /features/marketing-campaigns). Changing them needs redirects; they're not shown as text.
- client.html (the retired checkout's return page) still describes the old emailed setup list; nothing links to it.
