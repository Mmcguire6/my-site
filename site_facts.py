# -*- coding: utf-8 -*-
"""The facts of the public site: both plans, prices, the trial, where the plans are sold, shared lines and answers.

This is the one place where a price, a plan name, a plan line, the trial line, the open provinces, the sign-up links
or a shared answer is written. The page kit (scripts/site/kit.py) and the generators import it. The words come from
the owner's answers and the approved copy of December 29, 2026.

Two settings change the whole site at once:

    SOLD_WHERE   "eight" (default) or "five". Five until B.C., Saskatchewan and Manitoba are switched on in the app.
    EVENING_REMINDER  False until the app sends the visit reminder the evening before (today it's 24 hours before).
    SIGNUP_OPEN  True or False. False: every gold button becomes "Book a free demo" and no page links to sign-up.

    python -I site_facts.py                    print the facts and run the self-test
    python -I scripts/check_site_facts.py      check every built page (and the app's plan list, when found)

The forced-404 rule for /site_facts.py in netlify.toml keeps this file off the public site.
"""
from __future__ import annotations

import os

# ---------------------------------------------------------------- the settings

# The environment names below are only for trying the other values into a separate folder
# (scripts/site/build.py --out DIR --where five --signup-closed --evening). build.py refuses them for the real site.
SOLD_WHERE = os.environ.get("NPS_TRY_SOLD_WHERE") or "eight"
SIGNUP_OPEN = (os.environ.get("NPS_TRY_SIGNUP") or "open") == "open"
# The visit reminder. The approved words say "the evening before". The app still sends it 24 hours before (appointments.ts,
# REMINDER_DAY_BEFORE_HOURS), so until that is changed the site uses the softer words from 10-final-copy.md part 7. Turn this
# to True and build again when the app does it; the check script compares the two.
EVENING_REMINDER = os.environ.get("NPS_TRY_EVENING") == "on"
# QuickBooks lines are off until it is approved and proven with a real account. When it goes on, the Privacy page names
# Intuit in the same change, and one more line is needed: "It isn't connected yet for businesses outside Alberta".
BOOKS_ON = False
# Reminders to past customers (the app's "reactivation") are off public pricing (Matt, 2026-12-22): no page may say a
# plan includes them, no page may promise a date. The guide page stays, as advice that never says it's included.
REACTIVATION_SOLD = False
REACTIVATION_GUIDE_PAGE = "features/marketing-campaigns.html"

# ---------------------------------------------------------------- the company

BRAND = "Northern Peak Systems"
SITE_URL = "https://northernpeaksystems.ca"
PHONE = "(587) 200-5649"
PHONE_HREF = "tel:+15872005649"
EMAIL = "matt@northernpeaksystems.ca"
CURRENCY = "CAD"

# ---------------------------------------------------------------- the plans (app: PLAN_CATALOG in entitlements.ts)

ANNUAL_MONTHS_CHARGED = 10  # yearly = ten months' price for twelve months ("two months free")
ANNUAL_NOTE = "two months free"  # app: SIGNUP_ANNUAL_NOTE
WEBSITE_LINE = "A website built and looked after for you"


def dollars(amount: int) -> str:
    """$147, $1,470 (the site's price format: no cents, comma thousands)."""
    return f"${amount:,}"


# The first five mirror the app's sign-up page word for word; the check script compares them.
APP_PLAN_LINES = (
    "New callers you miss get a text back",
    "Quotes get followed up",
    "Happy customers get asked for a Google review",
    "Website inquiries come straight to your phone",
    "A monthly report on your calls, quotes and reviews",
)
SITE_PLAN_LINES = (
    "A dedicated local business number for calls and texts",
    "Every customer conversation in one inbox",
    "This month's numbers whenever you want them",
    "Bring your past customers and open quotes with you",
    WEBSITE_LINE,
)
# NPS Solo's seven lines, approved by the owner word for word. Never reworded, never added to.
SOLO_LINES = (
    "Everything in NPS Essentials",
    "Estimates your customers approve online",
    "Your schedule, with your customer told before each visit",
    "Every job from first call to paid",
    "Invoices, deposits and receipts, and a record of who has paid",
    "Reminders for invoices still owed",
    "What each job made you",
)


def _plan(key: str, label: str, monthly: int, **rest) -> dict:
    annual = monthly * ANNUAL_MONTHS_CHARGED
    return {
        "key": key, "label": label, "monthly": monthly, "annual": annual,
        "monthly_text": dollars(monthly), "annual_text": dollars(annual),
        "monthly_line": f"{dollars(monthly)} {CURRENCY} a month", "annual_line": f"{dollars(annual)} {CURRENCY} a year",
        **rest,
    }


PLANS = {
    "essentials": _plan(
        "essentials", "NPS Essentials", 147,
        page="essentials", fit="You already have a way to quote and invoice.", lines=APP_PLAN_LINES + SITE_PLAN_LINES,
        service_type="Missed-call text-back, quote follow-up, review requests and websites for trades",
        summary="New callers you miss get a text back, quotes get followed up, happy customers get asked for a Google "
                "review, and a website is built and looked after for you."),
    "solo": _plan(
        "solo", "NPS Solo", 247,
        page="solo", fit="You want to quote, book and invoice from your phone.", lines=SOLO_LINES,
        service_type="Estimates, scheduling, jobs and invoicing for trades",
        summary="Everything in NPS Essentials, plus estimates customers approve online, scheduling, invoices and what "
                "each job made you."),
}
SOLD_PLANS = tuple(PLANS)  # ("essentials", "solo"); Team exists in the app and is never named or priced in public
ESSENTIALS, SOLO = PLANS["essentials"], PLANS["solo"]

# Short names.
PLAN_KEY, PLAN_LABEL, PLAN_LINES = "essentials", ESSENTIALS["label"], ESSENTIALS["lines"]
SOLO_LABEL = SOLO["label"]
MONTHLY_PRICE, ANNUAL_PRICE = ESSENTIALS["monthly"], ESSENTIALS["annual"]
MONTHLY_LINE, ANNUAL_LINE = ESSENTIALS["monthly_line"], ESSENTIALS["annual_line"]  # "$147 CAD a month"
SOLO_MONTHLY_LINE, SOLO_ANNUAL_LINE = SOLO["monthly_line"], SOLO["annual_line"]
BOTH_PRICES_LINE = f"{ESSENTIALS['monthly_text']} or {SOLO['monthly_text']} {CURRENCY} a month"

# App plan lines the site has dropped and the app hasn't yet. Empty since the app dropped the last one.
APP_LINES_PENDING_REMOVAL: tuple[str, ...] = ()

# ---------------------------------------------------------------- where the plans are sold (one setting, both plans)

# Never "across Canada", "anywhere in Canada" or "every province" (owner, 2026-12-29).
_PROVINCES = {  # short name, full name
    "eight": (("B.C.", "British Columbia"), ("Alberta", "Alberta"), ("Saskatchewan", "Saskatchewan"),
              ("Manitoba", "Manitoba"), ("Ontario", "Ontario"), ("New Brunswick", "New Brunswick"),
              ("Nova Scotia", "Nova Scotia"), ("P.E.I.", "Prince Edward Island")),
    "five": (("Alberta", "Alberta"), ("Ontario", "Ontario"), ("New Brunswick", "New Brunswick"),
             ("Nova Scotia", "Nova Scotia"), ("P.E.I.", "Prince Edward Island")),
}
SOLD_WHERE_VALUES = tuple(_PROVINCES)


def _and(words) -> str:
    return ", ".join(words[:-1]) + " and " + words[-1]


def place_line(where: str) -> str:
    return f"For trades in {_and([s for s, _ in _PROVINCES[where]])}"


OPEN_PROVINCES = tuple(full for _, full in _PROVINCES[SOLD_WHERE])
OPEN_PROVINCE_CODES = tuple({"British Columbia": "BC", "Alberta": "AB", "Saskatchewan": "SK", "Manitoba": "MB", "Ontario": "ON",
                             "New Brunswick": "NB", "Nova Scotia": "NS", "Prince Edward Island": "PE"}[p] for p in OPEN_PROVINCES)
PROVINCE_COUNT = f"{SOLD_WHERE} provinces"  # "eight provinces", in running text
PST_OPEN = SOLD_WHERE == "eight"  # B.C., Saskatchewan and Manitoba are the three with provincial sales tax on our price
PLACE_LINE = place_line(SOLD_WHERE)  # under both plan cards; it ends with the full stop of "P.E.I."
PLACE_FULL = f"Both plans are for businesses in {_and(OPEN_PROVINCES)}."
PLACE_ELSEWHERE = "Somewhere else? Leave your email and we'll write to you if we open there."
BASED_LINE = "Based in Edmonton, Alberta."

# ---------------------------------------------------------------- prices, tax and shared lines (10-final-copy.md, part 1)

PLAN_LINE = (
    "NPS Essentials texts new callers back and follows up on your quotes. NPS Solo adds estimates, scheduling, "
    "invoicing and job profit tracking."
)
POSITIONING = (
    f"{BRAND} (NPS) is field service software for Canadian trades, built for the person who does the work and runs the business. {PLAN_LINE} "
    "We build and manage your website with either plan."
)
PRICE_LINE = f"NPS Essentials is {MONTHLY_LINE}. NPS Solo is {SOLO_MONTHLY_LINE}. No setup fee, no contract."
YEARLY_LINE = (
    f"Pay yearly and get two months free: {ESSENTIALS['annual_text']} {CURRENCY} for Essentials, "
    f"{SOLO['annual_text']} {CURRENCY} for Solo."
)
FOOTER_LINE = "Field service software built for the person who does the work and runs the business."  # the owner's own line
PRICE_NOTE = "Prices are in Canadian dollars."  # sales tax is explained on the Terms page and at the card step, not here
POINTS = ("No setup fee", "No per-call fees", "No contract", "Cancel any time")

# ---------------------------------------------------------------- the visit reminder (the words follow EVENING_REMINDER)

REMINDER_MENU = "Book the visit. They get a reminder " + ("the evening before." if EVENING_REMINDER else "before you come.")
REMINDER_HEAD = "A reminder the evening before." if EVENING_REMINDER else "A reminder before you come."
REMINDER_LINE = "Your customer gets a reminder " + ("the evening before." if EVENING_REMINDER else "before you come.")
REMINDER_WHEN = "The evening before" if EVENING_REMINDER else "The day before"

# ---------------------------------------------------------------- the trial and the buttons

TRIAL_DAYS = 14  # app: billing.ts TRIAL_DAYS
TRIAL_LINE = f"No charge today. Your {TRIAL_DAYS} days start when your office line goes live."  # app: SIGNUP_REASSURANCE
# Under a gold button. Sell the vacation (owner, 2026-12-29): how the card works is said on the pricing page ("When you pay"),
# in the answers and on the sign-up screen itself; the small print lives on the Terms and Privacy pages only.
TRIAL_SMALL = f"{TRIAL_DAYS} days free. No setup fee. Cancel any time."
TOP_STRIP = f"{TRIAL_DAYS} days free once your office line is live, then {BOTH_PRICES_LINE}."
CANCEL_LINE = (  # app: cardStepSummary (OPEN_DECISIONS 42)
    "To cancel before you're charged: before go-live, reply to any of our emails; after go-live, use Settings, then Billing."
)

TRIAL_LABEL = "Start your free trial"
DEMO_LABEL = "Book a free demo"
COMPARE_LABEL = "Compare plans"
BOOK_LABEL = DEMO_LABEL

APP_HOST = "my.northernpeaksystems.ca"
APP_URL = f"https://{APP_HOST}"
APP_LOGIN_URL = f"{APP_URL}/login"
# The yearly switch on the pricing page adds &interval=annual.
APP_SIGNUP_URL = {key: f"{APP_URL}/start?plan={key}" for key in SOLD_PLANS}
PRICING_URL = "pricing.html#plans"  # from the site's root; kit.py adds ../ on pages in folders
BOOK_PAGE = "book.html"
BOOK_URL = "/book"
BOOK_URL_ABSOLUTE = f"{SITE_URL}/book"  # the app's BOOK_A_CALL_URL

# ---------------------------------------------------------------- the free demo, quote follow-ups, the business number

DEMO_MINUTES = 15
DEMO_LINE = f"A free {DEMO_MINUTES}-minute demo over Google Meet (a video call, on your phone or computer)."

# App: send-window.ts FOLLOWUP_OFFSETS_DAYS. Up to three texts; never open-ended ("until they reply").
FOLLOWUP_DAYS = (2, 5, 10)
FOLLOWUP_COUNT = len(FOLLOWUP_DAYS)
FOLLOWUP_SPAN_DAYS = FOLLOWUP_DAYS[-1]
FOLLOWUP_SHORT = f"up to three follow-ups over {FOLLOWUP_SPAN_DAYS} days"
FOLLOWUP_LINE = f"Your quotes get {FOLLOWUP_SHORT}, and they stop as soon as your customer answers."

# A dedicated local number comes with the plan; the customer's own number stays where it is. Nothing is ported.
NUMBER_LINE = "Get a dedicated local business number for calls and texts, while keeping your existing phone number."
# Approved by the owner word for word, 2026-12-29.
NUMBER_EXIT_ANSWER = "It ends with your plan. The number you have now stays with your phone company the whole time."
# Terms section 9, the owner's text word for word: heading, three paragraphs, nothing else.
TERMS_NUMBER_HEADING = "9. Your business number"
TERMS_NUMBER_SECTION = (
    "NPS Essentials includes a dedicated local business phone number for calling and texting. This number is provided "
    "as part of your subscription through our telecommunications provider.",
    "Any existing phone number you have remains with your current provider.",
    "Access to your NPS business number ends when your subscription ends, subject to applicable law and carrier "
    "requirements.",
)

# ---------------------------------------------------------------- answers used on more than one page

# One to three short, warm sentences each, best news first. The fine print lives on the Terms and Privacy pages (owner, 2026-12-29).
NUMBER_ANSWER = (
    "You get a dedicated local business number for calls and texts, and you keep your existing phone number. The new one "
    "rings your own cell, and new callers you miss get a text. Put it on your website, your truck and your Google listing."
)
WEBSITE_ANSWER = (
    "Both plans include one. We build it with you and look after it, and its inquiries come straight to your phone. Already "
    "have a website? It stays up until you've said yes to the new one, and you keep your web address."
)
CHARGED_ANSWER = (
    f"Not today. You save a card when you sign up, and your first charge comes {TRIAL_DAYS} days after your office line goes "
    "live. We email you before it does, and if you cancel before then you pay nothing."
)
LIVE_ANSWER = (
    f"You pay nothing while you wait: your {TRIAL_DAYS} days don't start until your line is live. We set it up for you, and the "
    "timing depends on the phone companies, who check each new number first."
)
SETUP_QUESTION = "How long does setup take?"
SETUP_ANSWER = (
    "Your part is a short list you can do from your phone. We set up your line, build your website with you and walk you "
    f"through it. Your {TRIAL_DAYS} days don't start until your line is live, so you never pay for the wait."
)

# key: (question, answer). Plain text; kit.qa_items(*keys) turns them into the question list and its hidden data.
# "Leave your email", "our privacy policy" and "Book a free demo" become links there.
ANSWERS = {
    # the pricing page's twelve
    "keep_number": ("Can I keep my current number?", "Yes. It stays with your phone company, just as it is. NPS adds a dedicated local number for calls and texts."),
    "who_answers": ("Does someone answer my calls?", "No, you do: your business line rings your phone. When you can't pick up, NPS texts new callers back in your name, and you see who called."),
    "quoting_software": ("Can I keep using my current quoting software?", "Yes. Mark a quote as sent in NPS, and the follow-up texts go out for you. Got a yes over the phone? Mark it won and they stop."),
    "cards": ("Can my customers pay by card through NPS?", "No. They pay you by e-transfer, cash or cheque, straight to you, and we take nothing off your invoices. With Solo, the invoice shows them how."),
    "employees": ("Can my employees sign in too?", "No. Each plan comes with one login, and it's yours. NPS is made for the person who does the work and runs the business."),
    "charged": ("When will I be charged?", CHARGED_ANSWER),
    "live": ("How long until my line is live?", LIVE_ANSWER),
    "cancel": ("Can I cancel?", f"Yes, any time, with no contract and no cancellation fee. Reply to any of our emails, or use Settings, then Billing, once your line is live. Cancel before your {TRIAL_DAYS} days end and you pay nothing; after that, your plan runs to the end of what you've paid for."),
    "number_exit": ("What happens to my business number if I leave?", NUMBER_EXIT_ANSWER),
    "move_plan": ("Can I move from one plan to the other?", "Yes. Start on Essentials and move up when you're ready: you see the exact amount before you say yes. Moving down happens at the end of what you've paid for."),
    "website": ("What about my website?", WEBSITE_ANSWER),
    "where": ("Where can I use NPS?", f"{PLACE_FULL} {PLACE_ELSEWHERE}"),
    # the questions page
    "yearly": ("Monthly or yearly?", f"Whichever suits you. Monthly is {ESSENTIALS['monthly_text']} CAD for Essentials or {SOLO['monthly_text']} CAD for Solo. Pay the year up front and it's {ESSENTIALS['annual_text']} CAD or {SOLO['annual_text']} CAD: two months free."),
    "solo_setup": ("Can I use NPS Solo while you set up my line?", "You can add your price list and get estimates and invoices ready while we work. They go out once your office line is live."),
    "number_exit_faq": ("What happens to my business number if I leave?", NUMBER_EXIT_ANSWER),
    "invoice_tax": ("Does it add tax to my invoices?", "Yes, with NPS Solo. Enter your GST/HST number and your rates once, and the tax is added up on every invoice."),
    "which_plan": ("Which plan do I need?", "Ask yourself who writes your invoices. If you do it at night, take NPS Solo. If you're happy with how you do estimates and invoices now, take NPS Essentials and keep what you use."),
    "setup": (SETUP_QUESTION, SETUP_ANSWER),
    "deposit": ("Can I ask for a deposit?", "Yes. Put it on the estimate, and your customer sees how much it is and how to send it. Record it when it lands, and it comes off the invoice by itself."),
    # calls and texts
    "new_number": ("Do I need a new phone number?", NUMBER_ANSWER),
    "everyone_text": ("Does everyone who calls get a text?", "New callers on a mobile do. People you already know get your voicemail instead. Either way, your phone tells you they called."),
    "emergency": ("What happens in a real emergency?", "If a caller writes back about a flood, a burst pipe or no heat, it reaches you marked urgent, and we tell you again after 10 minutes if you haven't looked."),
    "legal": ("Is this legal in Canada?", "Yes, when you text people who contacted you, asked you for a price or hired you. Every text we send for you names your business."),
    "stop": ("What happens when a customer texts STOP?", "The texts from your number stop, unless they text START. You can still call them, or email an estimate or invoice yourself."),
    # information and support
    "safe": ("Is my information safe?", "Your customer list is yours. We never sell it or share it with our other customers, and our database is in Canada (Montréal). More in our privacy policy."),
    "support": ("What kind of support do I get?", "Reply to any of our emails and our team answers as soon as we can. It's the same team that sets up your line and builds your website."),
    # getting paid, in NPS Solo
    "how_paid": ("How do my customers pay me?", "The way they do now: e-transfer, cash or cheque, straight to you. The invoice shows them how, with a button that copies your e-transfer address. We take nothing off your invoices."),
    "who_paid": ("How do I know who has paid?", 'You tap "Got paid" when the money lands, for all of it or part of it. After that you always see who still owes you, oldest first.'),
    "unpaid": ("Will you remind customers who haven't paid?", "Yes, once you turn it on. They get up to three polite reminders: the day it's due, then 3 and 10 days after. The reminders stop when you mark it paid."),
    "when_invoice": ("When does my customer get the invoice?", "The email goes right away. The text waits for a decent hour: Monday to Saturday, 9 to 8, and never on a holiday."),
    "job_made": ("How do you work out what a job made me?", "What you billed, less the parts, anything you bought for that job, and your hours at the rate you set. Nobody sees it but you."),
    "no_account": ("Do my customers need an account?", "No. Your estimate or invoice opens from a link in a text or an email."),
    "reminder_when": ("When do the visit reminders go?", "The evening before, and again about two hours ahead when the visit is later in the day. They go at decent hours, never on Sundays or holidays." if EVENING_REMINDER else "Usually the day before, and again about two hours ahead when the visit is later in the day. They go at decent hours: Monday to Saturday, 9 to 8, never on a holiday."),
    # signing up: the words follow SIGNUP_OPEN
    "get_started": ("How do I get started?", "Pick a plan on the pricing page, save a card and fill in a short list. Nothing is charged today, and our team takes it from there. Rather see it first? Book a free demo." if SIGNUP_OPEN else "Sign-up starts with a free demo. If it's a fit, we send you a sign-up link."),
    "sign_up_online": ("Can I sign up online?", "Yes. Pick a plan on the pricing page, with nothing to pay today. Or book a free demo first." if SIGNUP_OPEN else "Sign-up starts with a free demo. If it's a fit, we send you a sign-up link."),
}

# ---------------------------------------------------------------- the made-up business in every picture

EXAMPLE = {
    "plumbing": "Copperlark Plumbing", "hvac": "Copperlark Heating", "electrical": "Copperlark Electric",
    "owner": "Mike", "customer": "Ivy Chen", "job": "Basement bathroom rough-in",
    "label": "Example job", "label_business": "Example website",
    "phone": "(780) 555-0142",  # made-up numbers stay inside 555-0100 to 555-0199
    # in cents; 5% GST on every line
    "rough_in": 318000, "permit": 37500, "valve": 64500, "deposit": 100000, "tax_percent": 5,
    # what the job left, before tax
    "billed": 420000, "parts": 107000, "bought": 21400, "time": 91000,
}


def cents(amount: int) -> str:
    return f"${amount / 100:,.2f}"


def _with_tax(amount: int) -> int:
    return amount + round(amount * EXAMPLE["tax_percent"] / 100)


EXAMPLE["total_without_valve"] = _with_tax(EXAMPLE["rough_in"] + EXAMPLE["permit"])  # $3,732.75
EXAMPLE["total"] = _with_tax(EXAMPLE["rough_in"] + EXAMPLE["permit"] + EXAMPLE["valve"])  # $4,410.00
EXAMPLE["left_to_pay"] = EXAMPLE["total"] - EXAMPLE["deposit"]  # $3,410.00
EXAMPLE["left_after_costs"] = EXAMPLE["billed"] - EXAMPLE["parts"] - EXAMPLE["bought"] - EXAMPLE["time"]  # $2,006

# ---------------------------------------------------------------- helpers


def h(text: str) -> str:
    """Plain text -> HTML text."""
    import html as _html

    return _html.escape(text, quote=False)


def ld_offers(plan: str, page: str) -> list[dict]:
    """The hidden price data of one plan: a monthly and a yearly Offer. Never both plans in one entry."""
    p = PLANS[plan]
    after = f"Nothing is charged until {TRIAL_DAYS} days after your office line goes live."

    def offer(name: str, price: int, unit: str, description: str) -> dict:
        return {
            "@type": "Offer", "name": f"{p['label']}, {name}", "price": str(price), "priceCurrency": CURRENCY,
            "url": f"{SITE_URL}/{page}",
            "priceSpecification": {
                "@type": "UnitPriceSpecification", "price": str(price), "priceCurrency": CURRENCY,
                "referenceQuantity": {"@type": "QuantitativeValue", "value": "1", "unitCode": unit}},
            "description": description,
        }

    return [
        offer("monthly", p["monthly"], "MON", f"{p['monthly_line']}, month to month. No setup fee, no contract. {after}"),
        offer("yearly", p["annual"], "ANN", f"{p['annual_line']}: ten months' price for twelve, {ANNUAL_NOTE}. No setup fee. {after}"),
    ]


# ---------------------------------------------------------------- retired or unsold (the check script uses these)

# Never on a public page, except in the legacy clause of terms.html between <!-- legacy-plans:start --> and
# <!-- legacy-plans:end -->. The check script adds every unsold plan's price it reads from the app.
RETIRED_PRICES = (97, 297, 397, 3970)
RETIRED_NAMES = ("The Peak System", "Peak System", "Base System", "NPS Team")
RETIRED_PAGES = ("work.html", "platform.html")  # still in the folder, not on the site any more


def shared_lines() -> list[str]:
    """Every customer-facing line of this file, for the self-test and the check script."""
    out = [PLAN_LINE, POSITIONING, PRICE_LINE, YEARLY_LINE, FOOTER_LINE, PRICE_NOTE, PLACE_LINE, PLACE_FULL,
           PLACE_ELSEWHERE, TRIAL_LINE, TRIAL_SMALL, TOP_STRIP, CANCEL_LINE, DEMO_LINE, FOLLOWUP_LINE,
           NUMBER_LINE, NUMBER_EXIT_ANSWER,
           REMINDER_MENU, REMINDER_HEAD, REMINDER_LINE]
    out += list(POINTS)
    for p in PLANS.values():
        out += [p["fit"], p["summary"], *p["lines"]]
    for q, a in ANSWERS.values():
        out += [q, a]
    return out


def self_test() -> list[str]:
    """Internal consistency; returns problems (empty when fine)."""
    problems = []
    if SOLD_WHERE not in SOLD_WHERE_VALUES:
        problems.append(f"SOLD_WHERE must be one of {SOLD_WHERE_VALUES}")
    if SOLD_PLANS != ("essentials", "solo"):
        problems.append("both plans are sold: essentials and solo")
    for key, want in (("essentials", (147, 1470)), ("solo", (247, 2470))):
        if (PLANS[key]["monthly"], PLANS[key]["annual"]) != want:
            problems.append(f"{key}: the price isn't {want}")
        if len(set(PLANS[key]["lines"])) != len(PLANS[key]["lines"]):
            problems.append(f"{key}: a plan line is listed twice")
        if {PLANS[key]["monthly"], PLANS[key]["annual"]} & set(RETIRED_PRICES):
            problems.append(f"{key}: a sold price is listed as retired")
        if APP_SIGNUP_URL[key] != f"https://my.northernpeaksystems.ca/start?plan={key}":
            problems.append(f"{key}: the sign-up link must open the app's /start page with that plan")
    if len(PLANS["essentials"]["lines"]) != 10 or len(SOLO_LINES) != 7:
        problems.append("Essentials has ten lines and Solo has seven")
    if len(TRIAL_SMALL) > 60 or f"{TRIAL_DAYS} days free" not in TRIAL_SMALL:
        problems.append("TRIAL_SMALL is one short, happy line")
    if FOLLOWUP_COUNT != 3 or list(FOLLOWUP_DAYS) != sorted(FOLLOWUP_DAYS):
        problems.append("FOLLOWUP_DAYS must be three ascending day offsets (the wording says 'up to three')")
    if f"{FOLLOWUP_SPAN_DAYS} days" not in FOLLOWUP_LINE or "until" in FOLLOWUP_LINE:
        problems.append("FOLLOWUP_LINE must state the limit, never an open-ended 'until'")
    if f"{DEMO_MINUTES}-minute" not in DEMO_LINE or "Google Meet" not in DEMO_LINE:
        problems.append("DEMO_LINE must say the demo is 15 minutes over Google Meet")
    if NUMBER_EXIT_ANSWER != "It ends with your plan. The number you have now stays with your phone company the whole time.":
        problems.append("NUMBER_EXIT_ANSWER is the owner's approved sentence, word for word")
    e = EXAMPLE
    if (e["total_without_valve"], e["total"], e["left_to_pay"], e["left_after_costs"]) != (373275, 441000, 341000, 200600):
        problems.append("the example job's sums don't add up")
    if e["billed"] != e["rough_in"] + e["permit"] + e["valve"]:
        problems.append("the example job was billed for something else than its three lines")
    closed = ("B.C.", "British Columbia", "Saskatchewan", "Manitoba")
    banned = ("integration", "guarantee", "automat", " ai ", "crm", "zapier", "across canada", "anywhere in canada",
              "every province", "quebec", "one plan,", "every missed call", "check-in", "coming soon")
    old_number = (" port ", "ported", "porting", " transfer", "own the number", "keep the number", "yours to keep",
                  "stays with us")
    for line in shared_lines():
        low = f" {line.lower()} "
        hits = [w for w in banned if w in low] + [w for w in old_number if w in low]
        if not BOOKS_ON and "quickbooks" in low:
            hits.append("quickbooks")
        if hits:
            problems.append(f"customer copy uses {hits}: {line!r}")
        if not PST_OPEN and any(w in line for w in closed):
            problems.append(f"SOLD_WHERE is five, but a closed province is named: {line!r}")
        if not REACTIVATION_SOLD and "past customers" in low and ("remind" in low or "book again" in low):
            problems.append(f"reminders to past customers are off public pricing: {line!r}")
    return problems


if __name__ == "__main__":
    for plan in PLANS.values():
        print(f"{plan['label']}: {plan['monthly_line']} or {plan['annual_line']} ({ANNUAL_NOTE})")
        for line in plan["lines"]:
            print(f"  - {line}")
    print(f"Sold in: {SOLD_WHERE} provinces ({', '.join(OPEN_PROVINCES)})")
    print(f"Sign-up: {'open' if SIGNUP_OPEN else 'closed'}   QuickBooks lines: {'on' if BOOKS_ON else 'off'}")
    print(f"Visit reminder: {'the evening before' if EVENING_REMINDER else 'usually the day before'}")
    print(f"Trial: {TRIAL_SMALL}")
    print(f"Prices: {PRICE_NOTE}")
    issues = self_test()
    for p in issues:
        print(f"FAIL {p}")
    print("self-test:", "FAIL" if issues else "ok")
    raise SystemExit(1 if issues else 0)
