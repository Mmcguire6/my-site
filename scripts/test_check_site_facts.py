# -*- coding: utf-8 -*-
"""Rule tests for check_site_facts.py: every rule fails on the retired wording and passes the approved wording.
First the rules of 2026-12-22 (the business number, reminders off public pricing, the 15-minute Google Meet demo,
follow-ups as the app sends them), then the rules of 2026-12-29 (two plans, CAD, tax, where it's sold, the buttons).

    python -I scripts/test_check_site_facts.py        exit 1 when a rule misses old wording or flags approved wording
"""
import importlib.util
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
    "Get a dedicated local business number for calls and texts, while keeping your existing phone number.",
    "You keep the number customers already call.",
    "Any existing phone number you have remains with your current provider.",
    "Access to your Northern Peak Systems (NPS) business number ends when your subscription ends, subject to applicable law and carrier requirements.",
    "Every quote gets up to three follow-ups over 10 days, and they stop as soon as the customer replies.",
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
        p.write_text(f"<html><body><main><p>{text}</p></main></body></html>", encoding="utf-8")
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
E_URL, S_URL = F.APP_SIGNUP_URL["essentials"], F.APP_SIGNUP_URL["solo"]
SMALL, TRIAL = F.TRIAL_SMALL, F.TRIAL_LINE
OTHER_PLACE = next(F.place_line(v) for v in F.SOLD_WHERE_VALUES if v != F.SOLD_WHERE)
BOTH = f"<footer>Northern Peak Systems. NPS Essentials, {F.MONTHLY_LINE}. NPS Solo, {F.SOLO_MONTHLY_LINE}.</footer>"
GO = f'<a class="btn" href="{F.PRICING_URL}">{F.TRIAL_LABEL}</a>'
CARD = f'<article class="plan"><h3>NPS Essentials</h3><p>$147 <small>CAD a month</small></p><a class="btn" href="{E_URL}">{F.TRIAL_LABEL}</a><p>{SMALL}</p></article>'
CARD2 = CARD.replace("NPS Essentials", "NPS Solo").replace("$147", "$247").replace(E_URL, S_URL)


def page(main, head="", after=BOTH, before=""):
    return f"<html><head>{head}</head><body>{before}<main><section><h1>Northern Peak Systems (NPS)</h1></section>{main}</main>{after}</body></html>"


def ld(**entry):
    base = {"@type": "Service", "name": "NPS Solo", "areaServed": [{"@type": "State", "name": n} for n in F.OPEN_PROVINCES],
            "offers": F.ld_offers("solo", "solo")}
    return f'<script type="application/ld+json">{chk.json.dumps({**base, **entry})}</script>'


PRICES = f"<section>{CARD}{CARD2}</section>"
# rule: ([pages it must catch], [pages it must let through]); a page is html, or (html, its name)
NEW = {
    "trial-button": (
        [page(f"<section>{GO.replace(F.PRICING_URL, 'book.html')}<p>{SMALL}</p></section>"),
         page(f"<section>{GO.replace(F.PRICING_URL, E_URL + 'x')}<p>{SMALL}</p></section>"),
         (page(f"<section>{GO}<p>{SMALL}</p></section>"), "essentials.html"),
         (page(f'<section><a href="{E_URL}">{F.TRIAL_LABEL}</a><p>{SMALL}</p></section>'), "solo.html")],
        [page(f"<section>{GO}<p>{SMALL}</p></section>"), page(f"<section>{GO}</section>"), page(PRICES),
         (page(f"<section>{GO.replace('pricing.html', '../pricing.html')}<p>{SMALL}</p></section>"), "features/x.html"),
         (page(f'<section><a href="{S_URL}&amp;interval=annual">{F.TRIAL_LABEL}</a><p>{SMALL}</p></section>'), "solo.html"),
         page("", before=f'<div id="mnav">{GO}<p>{SMALL}</p></div>')]),
    "button-names": (
        [page(f'<a class="btn" href="book.html">{w}</a>') for w in ("Get Started", "See the two plans", "Sign up, $0 today", "Book a Demo")],
        [page('<a class="btn" href="book.html">Book a free demo</a><a href="faq.html">How do I get started?</a>')]),
    "retired-lines": (
        [page(f"<p>{w}</p>") for w in ("Catch the next job.", "Get paid for the last one.", "Essentials helps you land the work.",
         "For Alberta businesses for now.", "NPS isn&rsquo;t for Quebec yet.", "One plan, one price.", "For trades across Canada.",
         "Sold anywhere in Canada.", "In every province.", "For Atlantic Canada.", "You get the message and call back.", "TODO: words")],
        [page("<p>Two plans, no contract. Pick one plan and change later. For Canadian trades.</p>")]),
    "price-cad": (
        [page("<p>NPS Solo is $247 a month.</p>"), page("<ul><li>$147</li><li>CAD</li></ul>"),
         page("", head='<meta name="description" content="From $147 a month.">'), page(ld(description="$2,470 a year.")),
         ("NPS Essentials: $147 a month\n", "llms.txt")],
        [page("<p>$147 or $247 CAD a month.</p>"), page("<p><b>$247</b> <small>CAD a month or $2,470 a year</small></p>"),
         page("<p>The fee is CA$147 a month.</p>"), page("<p>A $340 job.</p>"), ("NPS Essentials: $147 CAD a month\n", "llms.txt")]),
    "price-tax": (
        [page("<p>No GST added.</p>"), page("<p>The price you see is the full price.</p>")],
        [page(PRICES)]),
    "where": (
        [page(PRICES + f"<p>{OTHER_PLACE}</p>"),
         page(f"<p>Open in {'five' if F.SOLD_WHERE == 'eight' else 'eight'} provinces.</p>"), page(ld(areaServed={"@type": "Country", "name": "Canada"}))],
        [page(PRICES), page(f"<p>Open in {F.PROVINCE_COUNT}.</p>"), page(ld())]),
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
         (page(PRICES + "<p>After 14 days, we charge the card you saved.</p>"), "pricing.html")]),
    "voice": (
        [page(f"<p>{w}</p>") for w in ("A seamless switch.", "Streamline your day.", "All-in-one software.", "Powerful tools.")],
        [page("<p>It works from your phone.</p>")]),
    "both-plans": (
        [page(PRICES, after="").replace(CARD2, ""), page(f"<section>{GO}<p>{SMALL}</p></section>", after="")],
        [page(PRICES), page("<p>A page that sells nothing.</p>", after="")]),
    "missed-call": ([page("<p>Every missed call gets a text.</p>")], [page("<p>New callers you miss get a text.</p>")]),
    "zapier": ([page("<p>Works with Zapier.</p>")], [page("<p>Nothing to connect.</p>")]),
    "books": ([page("<p>Works with QuickBooks.</p>")], [(page("<p>Export it to QuickBooks.</p>"), "blog/x.html")]),
    "check-in": ([page("<p>Three friendly check-ins.</p>")], [page('<p class="msg me">Just a quick check-in, Ivy.</p>'), page("<p>NPS checks in with them.</p>")]),
    "solo-named": (
        [page("<p>Your price book, on site.</p>"), page("<p>NPS Solo</p>", head='<meta name="description" content="Your customer approves it online.">')],
        [page("<p>Your price book, in NPS Solo.</p>"), page("<p>NPS Solo</p>", head='<meta name="description" content="In NPS Solo your customer approves it online.">')]),
    "offer-mix": (
        [page(ld(offers=F.ld_offers("solo", "solo") + F.ld_offers("essentials", "essentials"))),
         page(ld(name="NPS Essentials", description="Estimates and invoices.", offers=F.ld_offers("essentials", "essentials")))],
        [page(ld()), page(ld(name="NPS Essentials", description="Missed-call texts.", offers=F.ld_offers("essentials", "essentials")))]),
    "signup-closed": ([page('<a href="https://my.northernpeaksystems.ca/start?plan=team">x</a>')], [page(f'<a href="{E_URL}">x</a><a href="{S_URL}&amp;interval=annual">x</a>')]),
    "retired-price": ([page("<p>$297 a month</p>"), page("<p>$97</p>")], [page(PRICES)]),
    "period-price": ([page("<p>$199 CAD a month</p>"), page("<p>$247 CAD a year</p>")],
                     [page("<p>$2,470 CAD a year</p>"), page("<table><tr><th>Monthly</th><td>$247 CAD</td></tr><tr><th>Yearly</th><td>$1,470 CAD</td></tr></table>")]),
    "offer-price": ([page(ld(offers=[{"@type": "Offer", "price": "297", "priceCurrency": "CAD"}]))], [page(ld())]),
    "script-price": ([page("<script>var price = 297;</script>")], [page("<script>var price = {essentials: 147, solo: 247, year: 2470};</script>")]),
    "plan-name": ([page("<p>NPS Team</p>"), page("<p>The Peak System</p>")], [page("<p>NPS Solo and NPS Essentials</p>")]),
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
F.SIGNUP_OPEN = True
new_ok = new_ok and closed
if not closed:
    print("MISSED sign-up closed")

# The app comparison: a price, a plan that isn't on sale and a different list of provinces each fail.
def app(**change):
    cat = chk.AppCatalog(Path("."))
    for key, p in F.PLANS.items():
        cat.plans[key] = {"label": p["label"], "monthly": p["monthly"] * 100, "annual": p["annual"] * 100, "sellable": True,
                          "lines": list(F.APP_PLAN_LINES if key == "essentials" else F.SOLO_LINES), **change.get(key, {})}
    cat.essentials_features, cat.provinces = [], change.get("provinces", F.OPEN_PROVINCE_CODES)
    cat.reminder_hours = change.get("reminder", 24)
    return chk.check_app(cat)[0]


app_ok = not app() and all(app(**c) for c in (
    {"solo": {"monthly": 24800}}, {"solo": {"sellable": False}}, {"solo": {"lines": ["Something else"]}},
    {"essentials": {"annual": 147100}}, {"provinces": ("AB", "ON")}))
# "The evening before" may only be on the site when the app no longer counts 24 hours back.
F.EVENING_REMINDER = True
app_ok = app_ok and bool(app()) and not app(reminder=None)
F.EVENING_REMINDER = False

# Pages that are retired but still in the folder are skipped.
skip_ok = not {p.relative_to(SITE).as_posix() for p in chk.built_pages()} & set(F.RETIRED_PAGES)
print("bad wording caught:", bad_ok, "| good wording passes:", good_ok, "| section 9 exact:", s9_ok,
      "| new rules:", new_ok, "| app comparison:", app_ok, "| retired pages skipped:", skip_ok)
raise SystemExit(0 if all((bad_ok, good_ok, s9_ok, new_ok, app_ok, skip_ok)) else 1)
