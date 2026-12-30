# Building the site

```
export PYTHONIOENCODING=utf-8
python -B scripts/site/build.py                 every page and css/site.css
python -B scripts/site/build.py features-a      one group and the stylesheet
python -B scripts/site/build.py --list          the groups
python -B scripts/site/build.py --out D:/tmp/try --signup-open --where canada_minus_quebec --books    a trial copy with other settings (also --signup-closed, --day-before)
python -I -B scripts/check_site_facts.py features/x.html          only this page; none means all
python -I -B scripts/check_site_facts.py --release                before the site goes up: fails until the app sells the same three plans
python -I -B scripts/test_check_site_facts.py
cd D:/np-wt/setup/website/shots && MSYS_NO_PATHCONV=1 node check-pages.mjs http://localhost:5500 /features/x
cd D:/np-wt/setup/website/shots && node check-site.mjs              every page, every address, the menus and the forms
```

Needs Python 3.12 or newer. Nothing is published. The build ends with `LOOK` lines: small mistakes to fix. A link to
a page another group hasn't written yet is fine until the end.

| File | What |
| --- | --- |
| `site_facts.py` (site root) | Every price, plan line, free-day rule, place, button name and shared answer. Three settings change the whole site: see "The three switches" below. `EVENING_REMINDER` is `True`: D:/np-wt/solo-join sends the first reminder the evening before, and the site goes up after that version |
| `kit.py` | The shared pieces, and `write()` |
| `pages_<group>.py`, `css/<group>.css` | One group's pages and their own look |
| `css/base.css plans.css kit.css foot.css` | Shared look. All css is joined into `css/site.css`: never edit that file |
| `clicks.html`, `counters.html` | Click counter and visit counters, put on every page by `write()` |
| `site_files.py` | Runs at the end of every build: `sitemap.xml`, the `.md` copies, `llms.txt`, and the made part of `netlify.toml` (one address per page, headers, where the old sign-up links go) |
| `make_picture.py` | An app picture (`D:/np-wt/setup/website/shots/app`) into `img/site/*.webp` |

## The three switches

All in `site_facts.py`. Set, build all, check. To see one first: a trial copy with `--out`, then the checker with `--root` on it and the same
settings as `NPS_TRY_SIGNUP=open`, `NPS_TRY_SOLD_WHERE=...`, `NPS_TRY_BOOKS=on`.

| Switch | Today | Turn it when |
| --- | --- | --- |
| `SIGNUP_OPEN` | `False`: every trial button is "Book a free demo", and no page says anybody can sign up alone. Also none says it's closed | The app takes sign-ups for the three plans with no card. Buttons, small lines, answers and the click counter follow by themselves |
| `SOLD_WHERE` | `opening`: "Built for Canadian trades", no list of provinces, and the answer "We're opening one group of provinces at a time" | `canada_minus_quebec` once all are open: "Available everywhere in Canada except Quebec." |
| `BOOKS_ON` | `False`: QuickBooks is named nowhere | The QuickBooks connection works for customers, and the Privacy page names it |

Deposits always stand with "where your province allows it" (`deposit` rule).

## Three plans (December 29, 2026)

NPS Lite $69, NPS Solo $147, NPS Complete $247. Keys `lite`, `solo`, `complete`, always in that order. Each holds everything in the one before it.
NPS Essentials is gone everywhere, and "solo" no longer means the $247 plan. The names that meant the old plans (`F.ESSENTIALS`, `F.MONTHLY_LINE`,
`F.SOLO_MONTHLY_LINE`, `F.BOTH_PRICES_LINE`, `F.PLAN_LABEL`, `K.IN`, `K.SOLO`, `K.FEAT`, `K.SFEAT`) stop the build and say what to use, because most
things changed plan:

| Now in | Tag | What |
| --- | --- | --- |
| Every plan | `K.EVERY` | Estimates, visits and reminders, jobs and photos, invoices, receipts, follow-ups, review requests, this month's money |
| From NPS Solo | `K.FROM_SOLO` | Missed calls, business number, voicemail, one inbox, texting, "On my way" from the business number, requests from their own website, job profit |
| NPS Complete only | `K.COMPLETE` | The website we build and look after, setup done with them |

| Facts to use | Reads as |
| --- | --- |
| `F.LITE["monthly_line"]`, `["annual_line"]`, `["monthly_text"]` (same for `F.SOLO`, `F.COMPLETE`, `F.PLANS[key]`) | $69 CAD a month, $690 CAD a year, $69 |
| `["label"]`, `["name"]`, `["tagline"]`, `["sentence"]`, `["fit"]`, `["ticks"]`, `["lines"]` | NPS Lite, Lite, "Quote, book and get paid.", ... |
| `F.PRICES_LINE`, `F.FROM_LINE`, `F.NAMES_PRICES_LINE` | $69, $147 or $247 CAD a month; From $69 CAD a month; NPS Lite is $69 CAD a month. NPS Solo is ... |
| `F.TRIAL_SMALL`, `TRIAL_START`, `TRIAL_WHEN`, `TRIAL_CARD`, `TRIAL_CARD_NUMBER`, `TRIAL_EMAIL`, `TRIAL_NO_CARD`, `FIRST_EMAILS`, `WEBSITE_START`, `PAY_STEPS` | The free-day rules: the days start when NPS can work for them, one trial each. Never type one, use the name |

Lite, be exact: everything goes by email, one follow-up, one review request, replies land in the owner's own mailbox. Never "stops when they reply" (use
`F.ANSWERS["follow_stop"]`), never a number, a missed call, an inbox or job profit, and an email in the picture, not a text bubble. The checker's
rules `plan-price`, `two-plans`, `website-plan`, `lite-claim`, `reply-stop` and `trial` catch these. The app still has the old plans: that is a NOTE
now and a failure with `--release`.

## A new page

Write it in a `pages_*.py`, build, and it is in the sitemap and has one address by itself. For a plain-text copy, add it to `MD_PAGES`
in `kit.py` and to `NOTES` in `site_files.py`. A page that goes away needs a redirect written by hand in `netlify.toml`, above the made
part, straight to its new place. Never write a rule for `/work/*`: another site lives there. A new script in the site's root needs its
own 404 rule; put scripts in `scripts/` instead.

## Groups

| Group | Pages |
| --- | --- |
| `home`, `walkthrough` | index; how-it-works |
| `plans` | pricing, lite, solo, complete |
| `estimates`, `website` | features/estimates; features/website |
| `features-a` | features/missed-call-text-back, lead-follow-up, review-automation |
| `features-b` | features/crm-and-booking, invoices, job-profit, marketing-campaigns; compare/answering-service-vs-missed-call-text-back; trades/index, plumbing, hvac, electrical |
| `company` | how, faq, about, contact, book, 404, welcome, client, terms, privacy |
| `features-index` | features/index |
| `local-blog` | locations and locations/edmonton, st-albert, sherwood-park, spruce-grove, leduc; blog/index and every article |

A new group: write `pages_<name>.py` with a `build()`, and `css/<name>.css` if it needs its own look. Both join the build by themselves.
features/index ("Everything NPS does") and features/job-profit are new and already in the menu, the footer, the sitemap and llms.txt.
The old spot `features/invoices#what-it-made` is sent on to features/job-profit by js/site.js: don't use that id on the invoices page.

## Rules for a group

1. Edit only your `pages_*.py` and your css. Need a change in the kit? Make the piece in your own file, or say so in your report. Another group is building at the same time.
2. Start your css class names with your page (`.mc-...`, `.how-...`). Short names such as `yes`, `doc`, `two` are taken.
3. Write addresses from the site root, with `.html`: `features/estimates.html`, `trades/`, `img/site/x.webp`. `write()` corrects them for the page's folder.
4. Take prices, places, buttons and shared answers from `K.F` (site_facts), never by typing them. No place by hand: `F.PLACE_SHORT`, `F.PLACE_ANSWER`.
5. The first "NPS" on a page needs "Northern Peak Systems" beside it: `page_top(plan=...)` or `kind=`.
6. A gold trial button always has the small line in its section. `K.both()`, `K.close()` and `K.trialbar()` do that for you.
7. Vary the page: not three equal cards twice, one gold section besides the last, few words in a block.
8. App pictures: only from `shots/app`, large enough to read, with no caption. Only where figures could be read as a real customer's results: `E["label"]` ("Example job"); under a website `E["label_business"]` ("Example website"). `make_picture.py` lists what may never show. Photos: `img/site` only. `trade-*` are 552 wide: cards, not bands. Only `hvac`, `contractor` and `electrician` are big enough for a page top.
9. Texts in bubbles are copied from `shots/app/words.md` or the copy files.
10. Old anchors stay: `faq.html#...`, `terms.html#number` and the rest named in the plans. Give them with `id=`.
11. Look at your pages at 375, 430, 768, 1440 and 1920. Commit by exact path, `css/site.css` last: build once more right before.
12. Sell the vacation, not the headache of getting there (the owner, 2026-12-29). No disclaimers, tax notes, caveats, "Reply STOP" or lists of what NPS
    doesn't do on any page but Terms and Privacy. Usually delete the sentence; don't write another. Shared answers: one to three short sentences. The checker's
    `fine-print` rule catches the usual ones.
13. The old `gen_*.py` are in `scripts/retired/`: don't run them. `blog_posts/quote-follow-up-for-contractors.md` is a draft with numbers that have no source: don't build it.

## A page

```python
import kit as K
F, E = K.F, K.E          # facts, and the one example job (E["job"], F.cents(E["total"]))

def build():
    here = [("Questions", "faq")]                       # breadcrumbs: (name, address without .html)
    Q = K.qa_items("charged", "number_exit", ids={"number_exit": "number-if-i-leave"}) + [("Own question?", "Own answer.", "")]
    main = K.page_top(...) + K.section(...) + K.questions(Q) + K.close(...)
    K.write("faq", K.with_name("Questions"), "The description, about 155 characters.", main,
            crumbs=here, faq=Q, sells=F.SOLD_PLANS)
```

`write()` makes the title, description, canonical address, social tags, hidden data, menu, footer, counters and picture
sizes. `sells` adds one hidden price entry for each plan (every page that sells has `F.SOLD_PLANS`; `/lite`, `/solo` and `/complete` their own). `K.offers()` is the company's list for the homepage.
More hidden data goes in `ld=[...]`: `K.service(...)`, `K.ld_steps(name, steps)`, `K.ld_post(...)`, or your own dict.
Also: `robots="noindex"`, `kind="article"`, `any_depth=True` (404), `scripts="<script>..</script>"`, `chrome=False`.

## The pieces

| Piece | Example |
| --- | --- |
| Dark page top | `K.page_top("White. <em>Gold.</em>", "One or two lines.", kind="Small line above", plan="every", points=["a", "b"], acts=K.trial("how-top") + K.demo("how-top"), small=F.TRIAL_SMALL, photo="site/hvac", pic=K.phone("est-phone", "what it shows"))`. `plan`: `every`, `solo` or `complete`. Leave out `photo` and `pic` for a short one |
| Section | `K.section("Heading", body, tone="grey", id="x", lede="...")`. Tones: white, `grey`, `gold`, `dark` |
| Words beside a picture | `K.split("Heading", K.prose("One.", "Two."), K.photo("site/trade-hvac"), flip=True)` |
| Photo with a phone over its corner | `pic=K.pair("site/trade-roofing", K.phone("est-phone", "..."))`; a third value moves the photo, such as `"100% 50%"` |
| "Day 2, 5, 10" in large figures | `K.days([2, 5, 10])` |
| App picture | `K.shot("app-invoice", "what it shows")`, on a phone `K.phone("est-phone", "...")` |
| Text messages | `K.bubbles([("when", "Day 2"), ("them", "Hi"), ("me", "Hello")])`. On a photo: `K.photo("site/x", over=K.bubbles(...))` |
| Buttons | `K.both("how-mid")` both with the small line; `K.trial(place)`, `K.demo(place)`; straight to sign-up: `K.trial(place, "solo")`. `place` is the name in the click counter |
| Steps | `K.steps([("Pick a plan", "..."), ...])`: up to three side by side, more run down |
| Steps with pictures | `K.pic_steps([(K.shot(...), "Heading", "Words")])` |
| Mosaic | `'<div class="tiles my-tiles">' + K.tile("Name", "Line", fig=K.shot(...), tone="gold", cls="my-a") + '</div>'`, laid out in your css (see `.est-tiles`) |
| Lists | `K.names([(name, line)])`, `K.also([(name, line)])`, `K.feats([(picture, name, line, address, link)])` |
| Photo cards | `K.cards([("site/trade-plumbing", "Plumbing", "Line", "trades/plumbing.html", "See plumbing")])`; `""` for no photo |
| Table | `K.table("What it compares", ["A receptionist", "NPS"], [("Group", [("Row", "cell", K.INCLUDED)])])`; two or three columns |
| Questions | `K.questions(Q)`; only the list: `K.qa(Q)`. Shared answers: the keys of `F.ANSWERS` |
| Prices | `K.plans_section("edmonton-plans")`: the three short cards, the small line and the way to the full comparison. The cards alone: `K.short_cards(place)` and `K.under_cards()` |
| Pricing page | `K.plan_cards("pricing-card")`: the three full cards; they follow the Monthly / Yearly switch (`#bill`), and "See all that's included" opens the whole list. `K.compare()`: the comparison of every row in `F.COMPARE` (rows are changed there). `F.PAY_STEPS` in `<ol class="pay-line">` |
| One plan's own card | `K.plan_card("lite", "lite-card", open=True)`: the whole list at once, in `<div class="wrap one-plan">` with `K.points()` beside it |
| Calculator | `K.calculator()` in `<div class="wrap math">`, words on the left. Once on a page |
| Local | `K.facts([(name, words, source name, source address)])`, `K.cities("Edmonton")`, `K.trades_strip()` |
| Trial band | `K.trialbar("home-band", "You do the work.", "NPS follows up.")`: the mountain banner with two short lines and the trial button |
| Plan tags | `K.EVERY`, `K.FROM_SOLO`, `K.COMPLETE` as `tag=` on a section or tile |
| Links by plan | `K.EVERY_FEATS`, `K.SOLO_FEATS`, `K.COMPLETE_FEATS`: (name, line, address) of every feature page, as in the menu. `K.ALL_FEATS`: "Everything NPS does" |
| Article, legal page | `K.article("Headline", html_with_h2, kind="Guide", meta=("Updated December 22, 2026",), lede="...")`. Headings get ids and a contents list |
| Last section | `K.close("Heading", "Line.", "how-close", img="contractor", more=K.FAQ_LINK)`. A `trade-*` photo shows as a card, `hero-van-m` fills its half. `""` for no line. Don't use the photo of the page's own top; `acts=K.demo(place, "ink", always=True), small="..."` where only the demo fits |

Any other address in the app or a phone number: `F.APP_LOGIN_URL`, `F.PHONE`, `F.PHONE_HREF`, `F.EMAIL`.
