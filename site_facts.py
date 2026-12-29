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
SOLO_LINES_NOTE = "What a job made you uses the costs and hours you enter."  # smaller, apart from the seven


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
_PST_NOTE = " Provincial sales tax is added in B.C., Saskatchewan and Manitoba." if PST_OPEN else ""
PRICE_NOTE = f"Prices are in Canadian dollars. We don't charge GST or HST today.{_PST_NOTE}"
POINTS = ("No setup fee", "No per-call fees", "No contract", "Cancel any time")
KNOW_FIRST = (  # "What you should know first", beside the prices
    "Your customers can't pay by card through NPS. They pay you by e-transfer, cash or cheque.",
    "One login, for you. There are no logins for a crew.",
    "Nobody answers your calls for you. Your cell rings. If you miss it, the caller can leave a voicemail, and most new "
    "callers on a mobile get a text.",
)
KNOW_FIRST_SOLO = "It's one calendar for one person. Your customers can't book themselves in."
CALLERS_NOTE = (  # small print wherever the text-back is shown
    "New callers get the text if they rang from a Canadian mobile and didn't hang up right away. People you already "
    "know get your voicemail, and you're told they called."
)

# ---------------------------------------------------------------- the visit reminder (the words follow EVENING_REMINDER)

REMINDER_MENU = "Book the visit. They get a reminder " + ("the evening before." if EVENING_REMINDER else "before you come.")
REMINDER_HEAD = "A reminder the evening before." if EVENING_REMINDER else "A reminder before you come."
REMINDER_LINE = "Your customer gets a reminder " + ("the evening before." if EVENING_REMINDER else "before you come, usually the day before.")
REMINDER_WHEN = "The evening before" if EVENING_REMINDER else "The day before"

# ---------------------------------------------------------------- the trial and the buttons

TRIAL_DAYS = 14  # app: billing.ts TRIAL_DAYS
TRIAL_LINE = f"No charge today. Your {TRIAL_DAYS} days start when your office line goes live."  # app: SIGNUP_REASSURANCE
TRIAL_SMALL = (  # under every gold button
    f"{TRIAL_LINE} You save a card at sign-up, and it's charged when the {TRIAL_DAYS} days end unless you cancel first."
)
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
NUMBER_EXIT_MORE = "Section 9 of our Terms of Service has the details."  # /faq only; the words before "has" are the link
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

GST_LINE = "No GST or HST today. If we register, we'll give you 30 days' notice before it's added." + (
    " In B.C., Saskatchewan and Manitoba, provincial sales tax is added to our price, and you see it before you save a "
    "card." if PST_OPEN else "")
NUMBER_ANSWER = (
    "You get a dedicated local business number for calls and texts, and you keep your existing phone number. Calls to "
    "the business number ring your own cell. When you can't pick up, new callers get a text. Put it on your website, "
    "your truck and your Google listing. If you like, we can help you forward missed calls from the number you have "
    "now, where your phone company allows it."
)
WEBSITE_ANSWER = (
    "Both plans include a website built and looked after for you. We build it with you after you sign up, and its "
    "inquiries come straight to your phone. Already have a website? We'll build you a new one. Your current one stays "
    "up until you've seen the new one and said yes, and you keep your web address. If you leave, you keep your web "
    "address and the words and photos you gave us. The website itself comes down when your plan ends."
)
CHARGED_ANSWER = (
    f"Not today. You save a card when you sign up so your line isn't cut off after the {TRIAL_DAYS} days. The card "
    "details go straight to Stripe, our payment company; we never see them. We email you the day your line goes live, "
    f"which is day 1, and again before the first charge. Cancel before the {TRIAL_DAYS} days end and you pay nothing."
)
LIVE_ANSWER = (
    "We can't promise a date. A new business number has to clear the phone companies' checks first. You pay nothing "
    f"while you wait, and your {TRIAL_DAYS} days don't start until it's live."
)
SETUP_QUESTION = "How long does setup take?"
SETUP_ANSWER = (
    f"{LIVE_ANSWER} After you sign up, you fill in a short list. We set up your line, build your website with you and "
    "walk you through it."
)

# key: (question, answer). Plain text; kit.qa_items(*keys) turns them into the question list and its hidden data.
# "Leave your email" and "Section 9 of our Terms of Service" become links there.
ANSWERS = {
    # the pricing page's twelve
    "keep_number": ("Can I keep my current number?", "Yes. Your current number stays with your phone company. NPS includes a dedicated local number for calls and texts. Some phone companies let you send missed calls to your new number. We'll try it with you. If yours can't, your old number keeps working as it does now."),
    "who_answers": ("Does someone answer my calls?", "No. Your business line rings your phone. If you miss a call from someone new, NPS texts their mobile back. People on your customer list, or who have called or texted before, don't get that text. You still hear about the call."),
    "quoting_software": ("Can I keep using my current quoting software?", "Yes. With Essentials, mark a quote as sent in NPS to start follow-ups. They go by text, so your customer needs a mobile number. If a customer accepts by phone or elsewhere, update the quote in NPS so the follow-ups stop."),
    "cards": ("Can my customers pay by card through NPS?", "No. NPS doesn't process your customers' card payments. With Solo you can send invoices, show your customers how to pay you and record the payments you receive. They pay you by e-transfer, cash or cheque."),
    "employees": ("Can my employees sign in too?", "No. Essentials and Solo are designed for one owner. Each plan includes one login. Separate employee accounts and crew dispatch aren't included."),
    "charged": ("When will I be charged?", CHARGED_ANSWER),
    "live": ("How long until my line is live?", LIVE_ANSWER),
    "cancel": ("Can I cancel?", f"Yes, any time. There's no contract and no cancellation fee. Before your line goes live, reply to any of our emails: you won't be charged, and we remove the card you saved. After it goes live, cancel in your account under Settings, then Billing. Cancel before your {TRIAL_DAYS} days end and you pay nothing. After that, your plan runs to the end of what you've paid for, then stops."),
    "number_exit": ("What happens to my business number if I leave?", NUMBER_EXIT_ANSWER),
    "move_plan": ("Can I move from one plan to the other?", f"Yes. Start on Essentials and move up when you're ready. You see the exact amount before you say yes, and you don't get a second {TRIAL_DAYS} days. Moving down happens at the end of what you've paid for."),
    "website": ("What about my website?", WEBSITE_ANSWER),
    "where": ("Where can I use NPS?", f"{PLACE_FULL} {PLACE_ELSEWHERE}"),
    # the questions page
    "yearly": ("Monthly or yearly?", f"Monthly runs month to month: {ESSENTIALS['monthly_text']} CAD for Essentials, {SOLO['monthly_text']} CAD for Solo. Yearly is paid once a year, up front: {ESSENTIALS['annual_text']} CAD for Essentials, {SOLO['annual_text']} CAD for Solo. That's ten months' price for twelve, so two months free. Both start with the same {TRIAL_DAYS} days. Unused months on a yearly plan aren't refunded. If we ever charge you by mistake, or twice, we refund it in full."),
    "solo_setup": ("Can I use NPS Solo while you set up my line?", "You can add your price list and get estimates and invoices ready. They go out once your office line is live."),
    "number_exit_faq": ("What happens to my business number if I leave?", f"{NUMBER_EXIT_ANSWER} {NUMBER_EXIT_MORE}"),
    "sales_tax": ("Do you charge sales tax?", GST_LINE),
    "invoice_tax": ("Does it add tax to my invoices?", "With NPS Solo, yes. You enter your GST/HST number and your rates once, and the tax is added up on every invoice. Check your rates with your accountant."),
    "which_plan": ("Which plan do I need?", "Ask yourself who writes your invoices. If you do it at night, take NPS Solo. If you're happy with how you do estimates and invoices now, take NPS Essentials and keep what you use."),
    "setup": (SETUP_QUESTION, SETUP_ANSWER),
    "deposit": ("Can I ask for a deposit?", "Yes, where your province allows it. Put it on the estimate, and your customer sees how much it is and how to send it. When it lands, you record it, and it comes off the invoice by itself. In Alberta you usually need a prepaid contracting licence first."),
    # calls and texts
    "new_number": ("Do I need a new phone number?", NUMBER_ANSWER),
    "everyone_text": ("Does everyone who calls get a text?", "New callers do, if they rang from a Canadian mobile and didn't hang up right away. People you already know get your voicemail instead, and you're told they called. Nobody can text a landline or a hidden number, so for those you get the alert and can call back."),
    "emergency": ("What happens in a real emergency?", "A text isn't a live answer, so the caller is waiting on you. If they write that there's a flood, a burst pipe or no heat, it reaches you marked urgent, and we tell you again after 10 minutes if you haven't looked. Anyone who smells gas should call the gas utility or 911 before anything else."),
    "legal": ("Is this legal in Canada?", "Yes, when you use it for people who contacted you, asked you for a price or hired you. Every text we send for you names your business, and one word, STOP, ends them. The details are in our privacy policy. You still need to follow your province's rules for contracts and deposits. We remind you of the main ones."),
    "stop": ("What happens when a customer texts STOP?", "They get no more texts from your number, not even ones you type, unless they text START. Visit and invoice reminders stop too. You can still call them, or email an estimate or invoice yourself."),
    # information and support
    "safe": ("Is my information safe?", "Your customer list is yours. We never sell it or share it with our other customers. Your messages, customer details, estimates and invoices are stored in Canada (Montréal). Some providers we use, such as our phone and email providers, are in the United States. We delete your account's information 90 days after your plan ends, apart from records we must keep. The details are in our privacy policy."),
    "support": ("What kind of support do I get?", "Reply to any of our emails and our team answers as soon as we can. It's the same team that sets up your line and builds your website."),
    # getting paid, in NPS Solo
    "how_paid": ("How do my customers pay me?", "The way they do now: e-transfer, cash or cheque. The invoice shows them how, with a button that copies your e-transfer address. The money goes straight to you, and we take nothing off your invoices. They can't pay by card through us."),
    "who_paid": ("How do I know who has paid?", 'You tap "Got paid" when the money lands, for all of it or part of it. We can\'t see your bank account, so that tap is yours. After that you always see who still owes you, oldest first.'),
    "unpaid": ("Will you remind customers who haven't paid?", "Yes, once you turn it on. We send up to three polite reminders: the day it's due, then 3 and 10 days after. They stop when you mark it paid. If your customer writes back, they stop until you start them again. If an invoice is due the day you send it, the first reminder goes 3 days later."),
    "when_invoice": ("When does my customer get the invoice?", "The email goes right away. Texts go Monday to Saturday, 9 to 8, not on holidays, and we don't send two texts asking for something on the same day. Before you send, the screen shows when the text will go."),
    "job_made": ("How do you work out what a job made me?", "What you billed, less the parts, anything you bought for that job, and your hours at the rate you set. It's before tax, and your truck, insurance and rent aren't in it. It uses the costs and hours you put in. If a part has no cost or your hours are missing, it says so. Nobody sees it but you."),
    "no_account": ("Do my customers need an account?", "No. Your estimate or invoice opens from a link in a text or an email."),
    "reminder_when": ("When do the visit reminders go?", "The evening before the visit. When the visit is later in the day, another goes about two hours before. Texts don't go on Sundays or holidays, so for a Monday visit it goes on Saturday evening. If you book an early visit the night before, there may be no time for a reminder." if EVENING_REMINDER else "Usually the day before. When the visit is later in the day, another goes about two hours before. They go Monday to Saturday, 9 to 8, not on holidays. For a visit early in the morning that can mean the evening before last, or Saturday evening for a Monday."),
    # signing up: the words follow SIGNUP_OPEN
    "get_started": ("How do I get started?", "Pick a plan on the pricing page and save a card (nothing is charged today), then fill in a short list. Our team takes it from there. Rather see it first? Book a free demo." if SIGNUP_OPEN else "Sign-up starts with a free demo. If it's a fit, we send you a sign-up link."),
    "sign_up_online": ("Can I sign up online?", "Yes. Pick a plan on the pricing page and save a card. Nothing is charged today. Or book a free demo first." if SIGNUP_OPEN else "Sign-up starts with a free demo. If it's a fit, we send you a sign-up link."),
}

# ---------------------------------------------------------------- the made-up business in every picture

EXAMPLE = {
    "plumbing": "Copperlark Plumbing", "hvac": "Copperlark Heating", "electrical": "Copperlark Electric",
    "owner": "Mike", "customer": "Ivy Chen", "job": "Basement bathroom rough-in",
    "label": "Example, not a real customer", "label_business": "Example, not a real business",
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
        offer("monthly", p["monthly"], "MON", f"{p['monthly_line']}, month to month. No setup fee, no contract.{_PST_NOTE} {after}"),
        offer("yearly", p["annual"], "ANN", f"{p['annual_line']}: ten months' price for twelve, {ANNUAL_NOTE}. No setup fee.{_PST_NOTE} {after}"),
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
           NUMBER_LINE, NUMBER_EXIT_ANSWER, NUMBER_EXIT_MORE, CALLERS_NOTE, SOLO_LINES_NOTE, KNOW_FIRST_SOLO,
           REMINDER_MENU, REMINDER_HEAD, REMINDER_LINE]
    out += list(KNOW_FIRST) + list(POINTS)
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
    if not TRIAL_SMALL.startswith(TRIAL_LINE):
        problems.append("TRIAL_SMALL must begin with the approved trial line")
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
