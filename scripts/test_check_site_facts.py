# -*- coding: utf-8 -*-
"""Rule tests for check_site_facts.py: every rule fails on the retired wording and passes the approved wording.
First the rules of 2026-12-22 (the business number, reminders off public pricing, the 15-minute Google Meet demo,
follow-ups as the app sends them), then the rules of 2026-12-29 (CAD, tax, where it's sold, the buttons) and those for the three plans.

    python -I scripts/test_check_site_facts.py        exit 1 when a rule misses old wording or flags approved wording
"""
import contextlib
import importlib.util
import io
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SITE))
spec = importlib.util.spec_from_file_location("chk", SITE / "scripts" / "check_site_facts.py")
chk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk)

BAD = {
    "number": [
        "The number stays with Northern Peak Systems.",
        "For 30 days after your plan ends, we forward its calls to your cell.",
        "Calls forward to your cell for thirty days after you leave.",
        "We forward its calls after your plan ends.",
        "After that we release the number.",
        "It can't be moved to another provider.",
        "Your business number stays with us.",
        "We keep the number when you leave.",
        "You keep your business number if you cancel.",
        "The number is yours to keep.",
        "Cancel anytime and the number is yours.",
        "We can port your number in.",
        "Number porting is not offered.",
        "No port-out.",
        "You can transfer the number to another carrier.",
    ],
    "porting": ["Move my number over to Northern Peak.", "Port your existing number to us."],
    "reactivation": ["Past customers reminded to book again.", "Reactivation campaigns bring them back.", "Coming soon.",
                     "Capture emergency calls, follow up on estimates, and generate repeat business.",
                     "See how Northern Peak Systems turns inquiries into repeat customers.",
                     "Mike Thompson. Past customer &middot; Service reminder", "Seasonal service reminders go out for you."],
    "demo-format": ["Book a 30-minute demo.", "The demo is a quick phone call.", "A short call over Google Meet to see the demo."],
    "followup-wording": ["Every estimate followed up until the customer replies.", "Quotes are followed up until answered.",
                         "We follow up forever."],
}
GOOD = [
    "With NPS Solo: get a dedicated local business number for calls and texts, while keeping your existing phone number.",
    "You keep the number customers already call.",
    "Any existing phone number you have remains with your current provider.",
    "Access to your Northern Peak Systems (NPS) business number ends when your subscription ends, subject to applicable law and carrier requirements.",
    "With NPS Solo, every quote gets up to three follow-ups over 10 days, and they stop as soon as the customer replies.",
    "A free 15-minute demo over Google Meet.",
    "If we register, you get 30 days' notice before tax is added.",
    "Your inbox stays readable for 30 days.",
    "Read our report on support.",
    "Capture emergency calls, follow up on estimates, and ask for Google reviews.",
    "See how Northern Peak Systems (NPS) turns inquiries into booked jobs.",
    "Mike Thompson. Review request &middot; Link opened",
    "Two friendly reminders follow, 3 and 7 days later, unless they've already opened the link.",
    "Put a call to action at the top and repeat it at the bottom.",
]


def findings(text: str, rel: str = "test.html"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.html"
        p.write_text(f"<html><body><main><h1>Northern Peak Systems (NPS)</h1><p>{text}</p></main></body></html>", encoding="utf-8")
        out = []
        chk.check_page(chk.Page(p, rel), set(chk.F.RETIRED_PRICES), out)
        return {r for _, _, r, _ in out}


bad_ok = True
for rule, samples in BAD.items():
    for s in samples:
        got = findings(s)
        if rule not in got:
            bad_ok = False
            print(f"MISSED [{rule}] {s!r} -> {sorted(got)}")
good_ok = True
for s in GOOD:
    got = findings(s, "terms.html" if "subject to applicable law" in s else "test.html") - {"number"} if "subject to applicable law" in s else findings(s)
    if got:
        good_ok = False
        print(f"FALSE ALARM {s!r} -> {sorted(got)}")
# Terms section 9: Matt's heading and three paragraphs, character for character, and nothing else.
F = chk.F
paras = "".join(f"<p>{x}</p>" for x in F.TERMS_NUMBER_SECTION)
exact = f'<h2 id="number">9. Your business <em>number</em></h2>{paras}<h2 id="website">10. Your website.</h2>'
s9_cases = {
    "exact": (exact, False),
    "heading with a full stop": (exact.replace("<em>number</em>", "<em>number.</em>"), True),
    "an extra paragraph": (exact.replace("<h2 id=\"website\">", "<p>It can't be ported.</p><h2 id=\"website\">"), True),
    "a paragraph missing": (exact.replace(f"<p>{F.TERMS_NUMBER_SECTION[1]}</p>", ""), True),
    "a word changed": (exact.replace("current provider", "phone company"), True),
    "no section 9": ("<h2 id=\"website\">10. Your website.</h2>", True),
}
s9_ok = True
for name, (src, should_fail) in s9_cases.items():
    got = bool(chk.terms_section9_problems(src))
    if got != should_fail:
        s9_ok = False
        print(f"SECTION 9 [{name}] expected {'a failure' if should_fail else 'no failure'}, got {chk.terms_section9_problems(src)}")

# ---------------------------------------------------------------- the rules of 2026-12-29
L_URL, S_URL, C_URL = (F.APP_SIGNUP_URL[k] for k in ("lite", "solo", "complete"))
BOOKS, F.SIGNUP_OPEN, F.BOOKS_ON = F.BOOKS_ON, True, False  # the rules for an open sign-up first; the closed ones have their own part below
SMALL, TRIAL = F.TRIAL_SMALL, F.TRIAL_START
OTHER_PLACE = F.place_line("five")
ALL = f"<footer>Northern Peak Systems. {F.NAMES_PRICES_LINE}</footer>"
GO = f'<a class="btn" href="{F.PRICING_URL}">{F.TRIAL_LABEL}</a>'
CARD, CARD2, CARD3 = (f'<article class="plan"><h3>{p["label"]}</h3><p>{p["monthly_text"]} <small>CAD a month</small></p><a class="btn" href="{F.APP_SIGNUP_URL[k]}">{F.TRIAL_LABEL}</a><p>{SMALL}</p></article>'
                      for k, p in F.PLANS.items())


def page(main, head="", after=ALL, before=""):
    return f"<html><head>{head}</head><body>{before}<main><section><h1>Northern Peak Systems (NPS)</h1></section>{main}</main>{after}</body></html>"


def ld(**entry):
    base = {"@type": "Service", "name": "NPS Solo", "areaServed": [{"@type": kind, "name": n} for kind, n in F.AREAS],
            "offers": F.ld_offers("solo", "solo")}
    return f'<script type="application/ld+json">{chk.json.dumps({**base, **entry})}</script>'


PRICES = f"<section>{CARD}{CARD2}{CARD3}</section>"
# rule: ([pages it must catch], [pages it must let through]); a page is html, or (html, its name)
NEW = {
    "trial-button": (
        [page(f"<section>{GO.replace(F.PRICING_URL, 'book.html')}<p>{SMALL}</p></section>"),
         page(f"<section>{GO.replace(F.PRICING_URL, L_URL + 'x')}<p>{SMALL}</p></section>"),
         (page(f"<section>{GO}<p>{SMALL}</p></section>"), "lite.html"),
         (page(f'<section><a href="{L_URL}">{F.TRIAL_LABEL}</a><p>{SMALL}</p></section>'), "solo.html"),
         (page(f'<section><a href="{S_URL}">{F.TRIAL_LABEL}</a><p>{SMALL}</p></section>'), "complete.html")],
        [page(f"<section>{GO}<p>{SMALL}</p></section>"), page(f"<section>{GO}</section>"), page(PRICES),
         (page(f"<section>{GO.replace('pricing.html', '../pricing.html')}<p>{SMALL}</p></section>"), "features/x.html"),
         (page(f'<section><a href="{S_URL}&amp;interval=annual">{F.TRIAL_LABEL}</a><p>{SMALL}</p></section>'), "solo.html"),
         page("", before=f'<div id="mnav">{GO}<p>{SMALL}</p></div>')]),
    "button-names": (
        [page(f'<a class="btn" href="book.html">{w}</a>') for w in ("Get Started", "See the two plans", "Sign up, $0 today", "Book a Demo")],
        [page('<a class="btn" href="book.html">Book a free demo</a><a href="faq.html">How do I get started?</a>')]),
    "retired-lines": (
        [page(f"<p>{w}</p>") for w in ("Catch the next job.", "Get paid for the last one.", "NPS helps you land the work.",
         "For Alberta businesses for now.", "NPS isn&rsquo;t for Quebec yet.", "One plan, one price.",
         "In every province.", "For Atlantic Canada.", "You get the message and call back.", "TODO: words")],
        [page("<p>Three plans, no contract. Pick one plan and change later. For Canadian trades.</p>")]),
    "price-cad": (
        [page("<p>NPS Solo is $147 a month.</p>"), page("<p>From $69.</p>"), page("<ul><li>$147</li><li>CAD</li></ul>"),
         page("", head='<meta name="description" content="From $147 a month.">'), page(ld(description="$2,470 a year.")),
         ("NPS Solo: $147 a month\n", "llms.txt")],
        [page("<p>$147 or $247 CAD a month.</p>"), page("<p><b>$247</b> <small>CAD a month or $2,470 a year</small></p>"),
         page("<p>The fee is CA$147 a month.</p>"), page("<p>A $340 job.</p>"), ("NPS Solo: $147 CAD a month\n", "llms.txt")]),
    "price-tax": (
        [page("<p>No GST added.</p>"), page("<p>The price you see is the full price.</p>")],
        [page(PRICES)]),
    "where": (
        [page(PRICES + f"<p>{OTHER_PLACE}</p>"),
         page("<p>Open in five provinces.</p>"), page(ld(areaServed={"@type": "Country", "name": "Canada"})),
         page("<p>For trades across Canada.</p>"), page("<p>Sold anywhere in Canada.</p>"), page("<p>Available everywhere in Canada.</p>")],
        [page(PRICES), page(f"<p>{F.PLACE_SHORT} {F.PLACE_LINE} {F.BASED_LINE}</p>"), page(ld()), (page("<p>Trades across Canada quote by phone.</p>"), "blog/x.html")]),
    "example-names": (
        [page(f"<p>{w}</p>") for w in ("Anchor Plumbing", "Ridgeline Plumbing &amp; Heating", "Flow Right", "Northstar Heating", "Bright Line Electric",
         "Summit Yard", "Priya with Copperlark Electric", "it's Sam with Copperlark Heating", "Call (780) 555-2119", "Call (780) 555-0200")],
        [page("<p>Copperlark Plumbing, (780) 555-0140, (780) 555-0199</p>")]),
    "nps-explained": (
        ["<html><body><main><section><h1>NPS Solo</h1></section><section>Northern Peak Systems</section></main></body></html>"],
        ["<html><body><main><section><p>NPS Solo</p><h1>From Northern Peak Systems (NPS)</h1></section></main></body></html>", page("<p>NPS</p>")]),
    "own-phone": (
        [page("<p>Try it on your own phone.</p>"), page("<p>Test the text on your own phone.</p>")],
        [page("<p>Read every message on your own phone.</p>"), page("<p>Try it with a friend's phone.</p>")]),
    "hours": (
        [page("<p>Open 24/7.</p>"), page("<p>Opens 24 hours.</p>"), page("<p>We answer in one business day.</p>"),
         page(ld(openingHoursSpecification=[])), (page("<p>We answer 24/7.</p>"), "blog/x.html")],
        [page("<p>We answer as soon as we can.</p>"), (page("<p>A plumber who answers 24/7 gets the job.</p>"), "blog/x.html")]),
    "trial-once": (
        [page(f"<section><p>{TRIAL}</p><p>{TRIAL}</p></section>")], [page(PRICES), page(f"<section>{SMALL}</section><section>{SMALL}</section>")]),
    "fine-print": (
        [page(f"<p>{w}</p>") for w in ("Example, not a real customer.", "The call may be recorded.", "Reply STOP to opt out.", "Napkin math, not a promise.",
         "We don't charge GST or HST today.", "If they didn't hang up right away.", "What you should know first",
         "No obligation.", "No pressure.", "We tell you which plan fits, or if neither does.", "If it isn't a fit, we'll tell you.", "So there's no set date.",
         "Invoca, 2024, US data.", "Anyone who smells gas should call 911.", "Do I need a business licence?")]
        + [page(ld(description="No contract. Provincial sales tax is added in B.C."))]
        + [(page(PRICES), "pricing.html")],
        [page("<p>14 days free. No setup fee. Cancel any time.</p>"), page("<p>We show you which plan fits. The tax is added up for you.</p>"), (page("<p>The call may be recorded.</p>"), "privacy.html"),
         (page(PRICES + f"<p>{F.TRIAL_EMAIL}</p>"), "pricing.html")]),
    "voice": (
        [page(f"<p>{w}</p>") for w in ("A seamless switch.", "Streamline your day.", "All-in-one software.", "Powerful tools.")],
        [page("<p>It works from your phone.</p>")]),
    "all-plans": (
        [page(PRICES, after="").replace(CARD2, ""), page(PRICES, after="").replace(CARD3, ""), page(f"<section>{GO}<p>{SMALL}</p></section>", after="")],
        [page(PRICES), page("<p>A page that sells nothing.</p>", after="")]),
    "missed-call": ([page("<p>Every missed call gets a text.</p>")], [page("<p>New callers you miss get a text.</p>")]),
    "zapier": ([page("<p>Works with Zapier.</p>")], [page("<p>Nothing to connect.</p>")]),
    "books": ([page("<p>Works with QuickBooks.</p>")], [(page("<p>Export it to QuickBooks.</p>"), "blog/x.html")]),
    "check-in": ([page("<p>Three friendly check-ins.</p>")], [page('<p class="msg me">Just a quick check-in, Ivy.</p>'), page("<p>NPS checks in with them.</p>")]),
    "solo-named": (
        [page("<p>See your job profit.</p>"), page("<p>Missed calls get a text.</p>"),
         page("<p>NPS Solo</p>", head='<meta name="description" content="A business number for your trade.">')],
        [page("<p>Your job profit, in NPS Solo.</p>"), page("<p>Your price list, approved online.</p>"),
         page("<p>NPS Solo</p>", head='<meta name="description" content="With NPS Solo you get a business number.">')]),
    "offer-mix": (
        [page(ld(offers=F.ld_offers("solo", "solo") + F.ld_offers("lite", "lite"))),
         page(ld(name="NPS Lite", description="Invoices and missed-call texts.", offers=F.ld_offers("lite", "lite"))),
         page(ld(name="NPS Lite", description="Invoices and a website.", offers=F.ld_offers("lite", "lite"))),
         page(ld(description="A business number, and a website built and looked after for you."))],
        [page(ld(name=p["label"], description=p["summary"], offers=F.ld_offers(k, k))) for k, p in F.PLANS.items()]),
    "plan-price": (
        [page("<p>NPS Solo, $247 CAD a month.</p>"), page("<p>Essentials is gone: Lite is $147 CAD a month.</p>"), page("<p>$69 CAD a month for NPS Solo.</p>"),
         page("<p>NPS Complete costs $1,470 CAD a year.</p>"), page(f"<section>{CARD2.replace('$147', '$247')}</section>")],
        [page(PRICES), page(f"<p>{F.NAMES_PRICES_LINE} {F.YEARLY_LINE}</p>"), page("<p>Lite, Solo and Complete: $69, $147 or $247 CAD a month.</p>"),
         page("<p>With NPS Solo, Ivy pays a $1,000 deposit.</p>"), page("<ul><li>Everything in NPS Solo</li><li>$247 CAD a month</li></ul>"), page("<p>Everything in Solo plus a website, $247 CAD a month.</p>")]),
    "two-plans": (
        [page(f"<p>{w}</p>") for w in ("In both plans.", "Our two plans.", "With either plan.", "Both NPS plans have it.")],
        [page("<p>In every plan. Three plans. All three plans.</p>")]),
    "website-plan": (
        [page(f"<p>{w}</p>") for w in ("Every plan comes with a website.", "A website we build and manage is included in every plan.", "We build your website with any plan.",
         "NPS Solo gives you a number and a website.", "With NPS Lite, we build your website.", "NPS Solo: calls, quotes and a managed website.")]
        + [page('<section><span class="in">In every plan</span><h2>A managed website</h2></section>')],
        [page(f"<p>{w}</p>") for w in ("NPS Complete includes a website we build and look after.", "Everything in Solo, plus a website our team builds and looks after.",
         "With NPS Solo, requests from the website you already have come to your inbox.", "Keep the website you have, on any plan.")]
        + [page('<section><span class="in in-complete">In NPS Complete</span><h2>A managed website</h2></section>')]),
    "lite-claim": (
        [page(f"<p>{w}</p>") for w in ("NPS Lite texts back the callers you miss, so missed calls turn into work.", "NPS Lite has a business number.", "See job profit in NPS Lite.",
         "With NPS Lite, invoices go by text.")]
        + [(page("<section><p>Your voicemail, written down.</p></section>"), "lite.html"),
           page('<ul><li><span class="in">In every plan</span><h3>Job profit</h3></li></ul>')],
        [page("<p>NPS Lite has no business number.</p>"), page("<p>NPS Lite sends invoices by email. NPS Solo adds a business number.</p>"),
         (page("<section><p>Miss calls while you work?</p><p>NPS Solo has a business number.</p></section>"), "lite.html"),
         page('<ul><li><span class="in">In every plan</span><h3>Invoices</h3></li><li><span class="in in-solo">From NPS Solo</span><h3>Job profit</h3></li></ul>')]),
    "reply-stop": (
        [page("<p>With NPS Lite, the follow-up stops when they reply.</p>"), page("<section><p>NPS checks in for you, and stops when they reply.</p></section>"),
         (page("<section><p>It stops as soon as they text back.</p></section>"), "lite.html")],
        [page("<section><p>From NPS Solo</p><p>NPS checks in for you, and stops when they reply.</p></section>"),
         page("<p>It stops when your customer answers the estimate online, or you tap They answered.</p>"), page(f"<p>{F.ANSWERS['follow_stop'][1]}</p>")]),
    "trial": (
        [page(f"<p>{w}</p>") for w in ("Pick a plan and save a card.", "We charge the card you saved.", "Your saved card.", "Your 14 days start when your office line goes live.",
         "Your 14 free days start when you sign up.", "Your 14 free days begin today.", "The days start right away.", "A 30-day trial.")],
        [page(f"<p>{F.TRIAL_START} {F.TRIAL_WHEN} {F.TRIAL_CARD} {F.TRIAL_CARD_NUMBER} {F.TRIAL_EMAIL} {F.TRIAL_NO_CARD} {F.FIRST_EMAILS}</p>"), page("<p>Set up your office line.</p>")]),
    "signup-closed": ([page('<a href="https://my.northernpeaksystems.ca/start?plan=team">x</a>'),
                       page('<a href="https://my.northernpeaksystems.ca/start?plan=essentials">x</a>'), page('<a href="https://my.northernpeaksystems.ca/start?plan=solo">x</a>')], [page(f'<a href="{L_URL}">x</a><a href="{S_URL}&amp;interval=annual">x</a>')]),
    "deposit": ([page("<p>Ask for a deposit when they say yes.</p>")],
                [page("<p>Ask for a deposit, where your province allows it.</p>"), page("<p>Ivy paid her deposit.</p>"), (page("<p>Ask for a deposit first.</p>"), "blog/x.html")]),
    "retired-price": ([page("<p>$297 a month</p>"), page("<p>$97</p>")], [page(PRICES)]),
    "period-price": ([page("<p>$199 CAD a month</p>"), page("<p>$247 CAD a year</p>")],
                     [page("<p>$2,470 CAD a year</p>"), page("<table><tr><th>Monthly</th><td>$247 CAD</td></tr><tr><th>Yearly</th><td>$1,470 CAD</td></tr></table>")]),
    "offer-price": ([page(ld(offers=[{"@type": "Offer", "price": "297", "priceCurrency": "CAD"}]))], [page(ld())]),
    "script-price": ([page("<script>var price = 297;</script>")], [page("<script>var price = {nps_lite: 69, nps_solo: 147, nps_complete: 247, year: 2470};</script>")]),
    "plan-name": ([page("<p>NPS Team</p>"), page("<p>The Peak System</p>"), page("<p>NPS Essentials</p>"), page("<p>Everything in Essentials.</p>"), (page("<p>NPS Essentials is a service for businesses.</p>"), "terms.html")],
                  [page("<p>NPS Lite, NPS Solo and NPS Complete</p>"), (page(paras), "terms.html")]),
}


def rules_on(sample) -> set:
    src, rel = sample if isinstance(sample, tuple) else (sample, "test.html")
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / ("t" + Path(rel).suffix)
        p.write_text(src, encoding="utf-8")
        out = []
        chk.check_page(chk.Page(p, rel), set(F.RETIRED_PRICES), out)
        return {r for _, _, r, _ in out}


new_ok = True
for rule, (bad, good) in NEW.items():
    for s in bad:
        if rule not in rules_on(s):
            new_ok = False
            print(f"MISSED [{rule}] {str(s)[:400]}")
    for s in good:
        if rule in rules_on(s):
            new_ok = False
            print(f"FALSE ALARM [{rule}] {str(s)[:400]}")

# With sign-up closed the trial words may not be on a page at all.
F.SIGNUP_OPEN = False
closed = {"trial-button", "signup-closed"} <= rules_on(page(PRICES)) and not rules_on(page("<section><a class='btn' href='book.html'>Book a free demo</a></section>"))
said = ("Sign up tonight.", "You're in the app the minute you sign up.", "Create your account now.", "14 days free. No card needed.", "Sign-up opens soon.")
closed = closed and all("signup-closed" in rules_on(page(f"<p>{w}</p>")) for w in said)
F.SIGNUP_OPEN = True
closed = closed and not any("signup-closed" in rules_on(page(f"<p>{w}</p>")) for w in said)
new_ok = new_ok and closed

# "Everywhere in Canada" only when that is the setting, and only with "except Quebec".
place, F.SOLD_WHERE = F.SOLD_WHERE, "canada_minus_quebec"
where = "where" not in rules_on(page("<p>Everywhere in Canada except Quebec.</p>")) and "where" in rules_on(page("<p>Everywhere in Canada.</p>"))
F.SOLD_WHERE = "opening"
where = where and "where" in rules_on(page("<p>Everywhere in Canada except Quebec.</p>"))
F.SOLD_WHERE = place
new_ok = new_ok and where
if not where:
    print("MISSED where we sell")

# The live Terms and Privacy Policy are let through while they are the live ones, and read by every rule after one changed word.
legal = []
for name in chk.LIVE_LEGAL:
    src = (SITE / name).read_text(encoding="utf-8")
    legal.append(not rules_on((src, name)) and bool(rules_on((src.replace("NPS Essentials", "NPS Essential"), name))))
broken = (SITE / "terms.html").read_text(encoding="utf-8").replace("current provider", "phone company")
legal.append("number" in rules_on((broken, "terms.html")))
new_ok = new_ok and all(legal)
if not all(legal):
    print("MISSED the legal pages", legal)
if not closed:
    print("MISSED sign-up closed")

F.BOOKS_ON = BOOKS

# The app comparison. What waits for the app's three plans is told apart from what is wrong today: (failures, waiting, notes).
def app(**change):
    cat = chk.AppCatalog(Path("."))
    for key, p in F.PLANS.items():
        cat.plans[p["code"]] = {"label": p["label"], "monthly": p["monthly"] * 100, "annual": p["annual"] * 100, "sellable": True,
                                "lines": list(p["lines"]), **change.get(key, {})}
    cat.plans.update(change.get("more", {}))
    for gone in change.get("without", ()):
        del cat.plans[gone]
    cat.provinces, cat.reminder_hours = change.get("provinces", F.OPEN_PROVINCE_CODES), change.get("reminder")
    cat.followup_days, cat.trial_days, cat.reassurance = change.get("days", F.FOLLOWUP_DAYS), F.TRIAL_DAYS, change.get("line")
    return chk.check_app(cat)[:2]


app_ok = app() == ([], []) and all(not app(**c)[0] and app(**c)[1] for c in (
    {"solo": {"monthly": 24700}}, {"lite": {"sellable": False}}, {"complete": {"lines": ["Something else"]}}, {"solo": {"annual": 147100}},
    {"without": ("nps_lite",)}, {"more": {"essentials": {"label": "NPS Essentials", "sellable": True}}}, *([{"provinces": ("AB", "ON")}] if F.SOLD_WHERE != "opening" else []),
    {"line": "No charge today. Your 14 days start when your office line goes live."}))
app_ok = app_ok and bool(app(days=(1, 2, 3))[0])
# "The evening before" may only be on the site when the app no longer counts 24 hours back.
F.EVENING_REMINDER = True
app_ok = app_ok and bool(app(reminder=24)[0]) and not app()[0]
F.EVENING_REMINDER = False
app_ok = app_ok and not app(reminder=24)[0]
F.EVENING_REMINDER = True

# The app of today still has two plans: a NOTE while we work, a failure with --release (and so is an app that isn't there).
with tempfile.TemporaryDirectory() as d:
    src, one = Path(d) / "app", Path(d) / "site"
    src.mkdir(), one.mkdir()
    (src / "entitlements.ts").write_text('export const PLAN_CATALOG = {\n  essentials: {\n    label: "NPS Essentials",\n    monthlyCents: 14700,\n    sellable: true,\n  },\n};\n', encoding="utf-8")
    (one / "x.html").write_text(page("<p>Nothing for sale.</p>"), encoding="utf-8")
    run = lambda *a: chk.main(["--root", str(one), *a])  # noqa: E731
    with contextlib.redirect_stdout(io.StringIO()) as said:
        release_ok = run("--app-src", str(src)) == 0 and run("--app-src", str(src), "--release") == 1 and run("--app-src", d) == 0 and run("--app-src", d, "--release") == 1
    release_ok = release_ok and "NOTE app catalogue, before the site goes up: no 'nps_lite' plan yet" in said.getvalue()

# Pages that are retired but still in the folder are skipped.
skip_ok = not {p.relative_to(SITE).as_posix() for p in chk.built_pages()} & set(F.RETIRED_PAGES)
print("bad wording caught:", bad_ok, "| good wording passes:", good_ok, "| section 9 exact:", s9_ok,
      "| new rules:", new_ok, "| app comparison:", app_ok, "| release:", release_ok, "| retired pages skipped:", skip_ok)
raise SystemExit(0 if all((bad_ok, good_ok, s9_ok, new_ok, app_ok, release_ok, skip_ok)) else 1)
