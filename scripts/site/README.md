# Building the site

```
export PYTHONIOENCODING=utf-8
python -B scripts/site/build.py                 every page and css/site.css
python -B scripts/site/build.py features-a      one group and the stylesheet
python -B scripts/site/build.py --list          the groups
python -B scripts/site/build.py --out D:/tmp/try --where five --signup-closed --evening    a trial copy with other settings
python -I -B scripts/check_site_facts.py --app-src D:/np-wt/solo-join/packages/core/src features/x.html
python -I -B scripts/test_check_site_facts.py
cd D:/np-wt/setup/website/shots && MSYS_NO_PATHCONV=1 node check-pages.mjs http://localhost:5500 /features/x
cd D:/np-wt/setup/website/shots && node check-site.mjs              every page, every address, the menus and the forms
```

Needs Python 3.12 or newer. Nothing is published. The build ends with `LOOK` lines: small mistakes to fix. A link to
a page another group hasn't written yet is fine until the end.

| File | What |
| --- | --- |
| `site_facts.py` (site root) | Every price, plan line, place, button name and shared answer. `SOLD_WHERE` and `SIGNUP_OPEN` change the whole site: set, build all, check. `EVENING_REMINDER`: leave it `False` until the app itself sends the reminder the evening before; the checker compares it with the app |
| `kit.py` | The shared pieces, and `write()` |
| `pages_<group>.py`, `css/<group>.css` | One group's pages and their own look |
| `css/base.css plans.css kit.css foot.css` | Shared look. All css is joined into `css/site.css`: never edit that file |
| `clicks.html`, `counters.html` | Click counter and visit counters, put on every page by `write()` |
| `site_files.py` | Runs at the end of every build: `sitemap.xml`, the `.md` copies, `llms.txt`, and the made part of `netlify.toml` (one address per page, headers, where the old sign-up links go) |
| `make_picture.py` | An app picture (`D:/np-wt/setup/website/shots/app`) into `img/site/*.webp` |

## A new page

Write it in a `pages_*.py`, build, and it is in the sitemap and has one address by itself. For a plain-text copy, add it to `MD_PAGES`
in `kit.py` and to `NOTES` in `site_files.py`. A page that goes away needs a redirect written by hand in `netlify.toml`, above the made
part, straight to its new place. Never write a rule for `/work/*`: another site lives there. A new script in the site's root needs its
own 404 rule; put scripts in `scripts/` instead.

## Groups

| Group | Pages |
| --- | --- |
| `home`, `plans`, `estimates` | Finished. `pages_estimates.py` is the example to copy |
| `features-a` | features/missed-call-text-back, lead-follow-up, review-automation, website |
| `features-b` | features/crm-and-booking, invoices, marketing-campaigns; compare/answering-service-vs-missed-call-text-back; trades/index, plumbing, hvac, electrical |
| `company` | how, faq, about, contact, book, 404, welcome, client, terms, privacy |
| `local-blog` | locations and locations/edmonton, st-albert, sherwood-park, spruce-grove, leduc; blog/index and every article |

## Rules for a group

1. Edit only your `pages_*.py` and your css. Need a change in the kit? Make the piece in your own file, or say so in your report. Another group is building at the same time.
2. Start your css class names with your page (`.mc-...`, `.how-...`). Short names such as `yes`, `doc`, `two` are taken.
3. Write addresses from the site root, with `.html`: `features/estimates.html`, `trades/`, `img/site/x.webp`. `write()` corrects them for the page's folder.
4. Take prices, places, buttons and shared answers from `K.F` (site_facts), never by typing them. No "eight provinces" by hand: `F.PROVINCE_COUNT`.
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
            crumbs=here, faq=Q, sells=("essentials", "solo"))
```

`write()` makes the title, description, canonical address, social tags, hidden data, menu, footer, counters and picture
sizes. `sells` adds one hidden price entry for each plan (every page that sells has both; `/essentials` and `/solo` one).
More hidden data goes in `ld=[...]`: `K.service(...)`, `K.ld_steps(name, steps)`, `K.ld_post(...)`, or your own dict.
Also: `robots="noindex"`, `kind="article"`, `any_depth=True` (404), `scripts="<script>..</script>"`, `chrome=False`.

## The pieces

| Piece | Example |
| --- | --- |
| Dark page top | `K.page_top("White. <em>Gold.</em>", "One or two lines.", kind="Small line above", plan="both", points=["a", "b"], acts=K.trial("how-top") + K.demo("how-top"), small=F.TRIAL_SMALL, photo="site/hvac", pic=K.phone("est-phone", "what it shows"))`. Leave out `photo` and `pic` for a short one |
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
| Prices | `K.plans_section("edmonton-plans")`: both short cards, the small line and the way to the full comparison |
| Local | `K.facts([(name, words, source name, source address)])`, `K.cities("Edmonton")`, `K.trades_strip()` |
| Trial band | `K.trialbar("home-band", "You do the work. Let NPS do the chasing.")`: a gold band with one line and the trial button |
| Plan tags | `K.IN`, `K.SOLO` as `tag=` on a section or tile |
| Article, legal page | `K.article("Headline", html_with_h2, kind="Guide", meta=("Updated December 22, 2026",), lede="...")`. Headings get ids and a contents list |
| Last section | `K.close("Heading", "Line.", "how-close", img="contractor", more=K.FAQ_LINK)`. A `trade-*` photo shows as a card, `hero-van-m` fills its half. `""` for no line. Don't use the photo of the page's own top; `acts=K.demo(place, "ink", always=True), small="..."` where only the demo fits |

Any other address in the app or a phone number: `F.APP_LOGIN_URL`, `F.PHONE`, `F.PHONE_HREF`, `F.EMAIL`.
