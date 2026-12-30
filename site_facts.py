# -*- coding: utf-8 -*-
"""The facts of the public site: the three plans, prices, the free days, where the plans are sold, shared lines and answers.

This is the one place where a price, a plan name, a plan line, a free-day rule, the open provinces, the sign-up links
or a shared answer is written. The page kit (scripts/site/kit.py) and the page files import it. The plans and their words:
D:/np-wt/setup/website/16-three-plans-brief.md (December 29, 2026) and the owner's own lines where they still hold.

Four settings change the whole site at once (set one, build everything, run the checker):

    SIGNUP_OPEN       False (since December 29, 2026: the site goes up before sign-up opens). False: every gold button is "Book a free
                      demo", and no page tells anybody to sign up. True: "Start your free trial" and the lines about signing up are back.
    SOLD_WHERE        "opening" (default): we open one group of provinces at a time, and no page names where. The other values name the
                      places: "canada_minus_quebec" (the owner's goal), "eight", "five", "alberta". Only with SIGNUP_OPEN = True.
    BOOKS_ON          False. True: QuickBooks shows on Solo and Complete, in the comparison, on "Everything NPS does" and on the invoices page.
    EVENING_REMINDER  True: the app sends the first visit reminder the evening before (appointments.ts, REMINDER_EVENING_HOUR).

    python -I site_facts.py                    print the facts and run the self-test
    python -I scripts/check_site_facts.py      check every built page (and the app's plan list, when found)

The forced-404 rule for /site_facts.py in netlify.toml keeps this file off the public site.
"""
from __future__ import annotations

import os

# ---------------------------------------------------------------- the settings

# The environment names below are only for trying the other values into a separate folder
# (scripts/site/build.py --out DIR --signup-open --where canada_minus_quebec --books). build.py refuses them for the real site.
SOLD_WHERE = os.environ.get("NPS_TRY_SOLD_WHERE") or "opening"
SIGNUP_OPEN = (os.environ.get("NPS_TRY_SIGNUP") or "closed") == "open"
# The visit reminder. "The evening before" is what D:/np-wt/solo-join does since December 2026 (appointments.ts, eveningBefore: six
# in the evening before the visit). The site goes up after that version does; the check script compares the two.
EVENING_REMINDER = os.environ.get("NPS_TRY_EVENING") != "off"
# QuickBooks lines are off until it is approved and proven with a real account. When it goes on, the Privacy page names
# Intuit in the same change. NPS Lite doesn't have it. How it is connected is never said on a selling page, and no page names Zapier.
BOOKS_ON = os.environ.get("NPS_TRY_BOOKS") == "on"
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

# ---------------------------------------------------------------- the plans

ANNUAL_MONTHS_CHARGED = 10  # yearly = ten months' price for twelve months ("two months free")
ANNUAL_NOTE = "two months free"  # app: SIGNUP_ANNUAL_NOTE


def dollars(amount: int) -> str:
    """$147, $1,470 (the site's price format: no cents, comma thousands)."""
    return f"${amount:,}"


# Everything in each plan, for the full cards. Each plan holds everything in the one before it, so a line stands once, in the
# first plan that has it. The website is in NPS Complete only.
LITE_LINES = (
    "Estimates your customers approve online",
    "Add-ons and photos on your estimates",
    "Your schedule, with your customer told before each visit",
    "Every job, its notes and its photos in one place",
    "Invoices and receipts, and a record of who has paid",
    "Reminders for invoices still owed",
    "A follow-up when a quote goes quiet",
    "Customers get asked for a Google review once the job is paid",
    "This month's numbers whenever you want them",
    "Bring your past customers and open quotes with you",
)
SOLO_LINES = (
    "Everything in NPS Lite",
    "A dedicated local business number for calls and texts",
    "New callers you miss get a text back",
    "Missed calls summed up, so you know what they need",
    "Every call, text and voicemail in one inbox",
    "Quotes, visits and invoices by text too",
    "Tell them you're on your way in one tap",
    "Log a job by texting your business number",
    "Requests from the website you already have",
    "More follow-ups on quotes, and reminders for reviews",
    "What each job made you",
    "A monthly report on your calls, quotes and reviews",
    *(("Your invoices and payments in QuickBooks too",) if BOOKS_ON else ()),
)
COMPLETE_LINES = (
    "Everything in NPS Solo",
    "A website built and looked after for you",
    "Changes made for you",
    "Website requests straight to your inbox",
    "Set up with you by our team",
)


def _plan(key: str, name: str, monthly: int, **rest) -> dict:
    """key: ours (the page, the css, K.trial(place, key)). code: the plan's name in the app's sign-up address. The app hasn't
    settled its codes yet; one value per plan, here. Never "solo" or "essentials": in the app those mean the old plans."""
    annual = monthly * ANNUAL_MONTHS_CHARGED
    return {
        "key": key, "code": f"nps_{key}", "name": name, "label": f"NPS {name}", "page": key, "monthly": monthly, "annual": annual,
        "monthly_text": dollars(monthly), "annual_text": dollars(annual),
        "monthly_line": f"{dollars(monthly)} {CURRENCY} a month", "annual_line": f"{dollars(annual)} {CURRENCY} for the year",
        **rest,
    }


# fit: one line. tagline, sentence and ticks: the short card, read in five seconds. lines: everything in it.
PLANS = {
    "lite": _plan(
        "lite", "Lite", 69,
        fit="Run the whole job from your phone, by email.",
        tagline="Quote, book and get paid.",
        sentence="Everything goes to your customer by email.",
        ticks=("Estimates they approve online", "Your calendar, jobs and photos", "Invoices, and who still owes you",
               "Follow-ups and review requests"),
        lines=LITE_LINES, service_type="Estimates, scheduling, jobs and invoicing for trades",
        summary="Estimates customers approve online, a schedule, jobs, invoices, follow-ups and review requests, all by email."),
    "solo": _plan(
        "solo", "Solo", 147,
        fit="Lite, plus a business number that texts back the callers you miss.",
        tagline="Win the calls you miss.",
        sentence="Everything in Lite, plus a business number that texts callers back.",
        ticks=("Missed calls texted back and summed up", "Calls, texts and voicemail in one inbox",
               "Quotes, visits and invoices by text", "What each job made you"),
        lines=SOLO_LINES, service_type="Business number, missed-call text-back, estimates, scheduling and invoicing for trades",
        summary="Everything in NPS Lite, plus a local business number that texts back the callers you miss, one inbox, texting and "
                "what each job made you."),
    "complete": _plan(
        "complete", "Complete", 247,
        fit="Solo, plus a website we build and look after.",
        tagline="Have your website handled.",
        sentence="Everything in Solo, plus a website our team builds and looks after.",
        ticks=("A website built around your work", "Changes made for you", "Website requests straight to your inbox",
               "Set up with you by our team"),
        lines=COMPLETE_LINES, service_type="Business number, field service software and a managed website for trades",
        summary="Everything in NPS Solo, plus a website our team builds and looks after, and setup done with you."),
}
SOLD_PLANS = tuple(PLANS)  # ("lite", "solo", "complete"), the order everywhere
LITE, SOLO, COMPLETE = PLANS.values()

PRICES_LINE = f"{LITE['monthly_text']}, {SOLO['monthly_text']} or {COMPLETE['monthly_text']} {CURRENCY} a month"
FROM_LINE = f"From {LITE['monthly_line']}"
NAMES_PRICES_LINE = " ".join(f"{p['label']} is {p['monthly_line']}." for p in PLANS.values())  # three short sentences

# The comparison on the pricing page (K.compare()). A cell is True (included), False (not in this plan) or a few words: about
# twenty letters fit under a plan's name on a phone.
_MSG = ("By email", "By text or email", "By text or email")
COMPARE = (
    ("Win the work", (
        ("Your customers, your price list and your logo on what you send", True, True, True),
        ("Estimates approved online, with add-ons and photos", *_MSG),
        ("A deposit on the estimate, where your province allows it", True, True, True),
        ("Follow-ups on your quotes, even ones you wrote elsewhere", "One, by email", "Up to three, by text or email", "Up to three, by text or email"),
        ("A business number that texts back the callers you miss", False, True, True),
        ("Calls, texts and voicemail in one inbox", False, True, True),
        ("Requests from the website you already have", False, True, True),
        ("A website we build and look after", False, False, True))),
    ("Do the work", (
        ("Calendar, visits, jobs and photos", True, True, True),
        ("Booking messages and visit reminders", *_MSG),
        ("\u201cOn my way\u201d", "A text from your own phone", "One tap, from your business number", "One tap, from your business number"),
        ("Log a job by texting your business number", False, True, True))),
    ("Get paid", (
        ("Invoices, receipts and your e-transfer details", *_MSG),
        ("Reminders for unpaid invoices", *_MSG),
        ("What you invoiced, received and are owed this month", True, True, True),
        ("What each job made you", False, True, True),
        *((("Your invoices and payments in QuickBooks too", False, True, True),) if BOOKS_ON else ()))),
    ("Grow", (
        ("Google review requests", "One, by email", "One plus two reminders, text or email", "One plus two reminders, text or email"),
        ("Monthly report", "Short", "Full", "Full"))),
    ("Getting started", (
        ("Setup", "On your own, with help pages", "We get your number working with you", "Our team sets it all up with you"),
        ("Help from our team", "By email", "By phone, text or email", "By phone, text or email"),
        ("Room for photos and files", "2 GB", "10 GB", "10 GB"),
        ("Your records, to download any time", True, True, True))),
)

# ---------------------------------------------------------------- where the plans are sold (one setting, all three plans)

# The owner, December 29, 2026: sold everywhere in Canada except Quebec, opened one group of provinces at a time. Until a place is open no
# page says it is: "Built for Canadian trades" and "Based in Edmonton, Alberta" stay true. "Across Canada" only with "except Quebec" beside it.
_PROVINCES = {  # short name, full name
    "opening": (),
    "eight": (("B.C.", "British Columbia"), ("Alberta", "Alberta"), ("Saskatchewan", "Saskatchewan"),
              ("Manitoba", "Manitoba"), ("Ontario", "Ontario"), ("New Brunswick", "New Brunswick"),
              ("Nova Scotia", "Nova Scotia"), ("P.E.I.", "Prince Edward Island")),
    "five": (("Alberta", "Alberta"), ("Ontario", "Ontario"), ("New Brunswick", "New Brunswick"),
             ("Nova Scotia", "Nova Scotia"), ("P.E.I.", "Prince Edward Island")),
    "alberta": (("Alberta", "Alberta"),),
}
_PROVINCES["canada_minus_quebec"] = (*_PROVINCES["eight"], ("Newfoundland and Labrador", "Newfoundland and Labrador"), ("Yukon", "Yukon"),
                                     ("the Northwest Territories", "Northwest Territories"), ("Nunavut", "Nunavut"))
SOLD_WHERE_VALUES = tuple(_PROVINCES)


def _and(words) -> str:
    return ", ".join(words[:-1]) + " and " + words[-1] if len(words) > 1 else words[0]


def place_line(where: str) -> str:
    """One place's own words; the checker looks for the other values' lines, which may not be on a page."""
    if where == "opening":
        return "We're opening one group of provinces at a time."
    return "Available everywhere in Canada except Quebec." if where == "canada_minus_quebec" else f"For trades in {_and([s for s, _ in _PROVINCES[where]])}"


OPEN_PROVINCES = tuple(full for _, full in _PROVINCES[SOLD_WHERE])
OPEN_PROVINCE_CODES = tuple({"British Columbia": "BC", "Alberta": "AB", "Saskatchewan": "SK", "Manitoba": "MB", "Ontario": "ON",
                             "New Brunswick": "NB", "Nova Scotia": "NS", "Prince Edward Island": "PE", "Newfoundland and Labrador": "NL", "Yukon": "YT",
                             "Northwest Territories": "NT", "Nunavut": "NU"}[p] for p in OPEN_PROVINCES)
PLACE_LINE = place_line(SOLD_WHERE)
BASED_LINE = "Based in Edmonton, Alberta."
# Said of the plans, where a page needs it: the menu, "Where we work" and llms.txt. Never a list of provinces on a selling page.
PLACE_SHORT = {"opening": "Built for Canadian trades.", "canada_minus_quebec": "Available everywhere in Canada except Quebec.",
               "alberta": "Available in Alberta."}.get(SOLD_WHERE, f"Available in {SOLD_WHERE} provinces.")
# The answer to "Where can I use NPS?"
PLACE_ANSWER = {
    "opening": "We're opening one group of provinces at a time. Book a free demo and we'll tell you where yours stands. We don't sell in Quebec for now.",
    "canada_minus_quebec": "Everywhere in Canada except Quebec.",
}.get(SOLD_WHERE, f"In {_and(OPEN_PROVINCES or ('Alberta',))}. Somewhere else? Leave your email and we'll write to you if we open there.")
# The hidden search data: (kind, name). While we open a group at a time it says where we are, not where we sell.
AREAS = tuple(("AdministrativeArea", p) for p in OPEN_PROVINCES) or (("City", "Edmonton"),)

# ---------------------------------------------------------------- prices, tax and shared lines (10-final-copy.md, part 1)

PLAN_LINE = (
    "NPS Lite quotes, books and invoices by email. NPS Solo adds a business number that texts back the callers you miss. "
    "NPS Complete adds a website we build and look after."
)
POSITIONING = (
    f"{BRAND} (NPS) is field service software for Canadian trades, built for the person who does the work and runs the business. {PLAN_LINE}"
)
PRICE_LINE = f"{NAMES_PRICES_LINE} No setup fee, no contract."
YEARLY_LINE = (
    f"Pay the year up front and get two months free: {LITE['annual_text']} {CURRENCY} for Lite, {SOLO['annual_text']} {CURRENCY} for Solo, "
    f"{COMPLETE['annual_text']} {CURRENCY} for Complete."
)
FOOTER_LINE = "Field service software built for the person who does the work and runs the business."  # the owner's own line
PRICE_NOTE = "Prices are in Canadian dollars."  # sales tax is explained on the Terms page and at the card step, not here
POINTS = ("14 days free", "No setup fee", "No contract", "Cancel any time")

# ---------------------------------------------------------------- the visit reminder (the words follow EVENING_REMINDER)

REMINDER_MENU = "Book the visit. They get a reminder " + ("the evening before." if EVENING_REMINDER else "before you come.")
REMINDER_HEAD = "A reminder the evening before." if EVENING_REMINDER else "A reminder before you come."
REMINDER_LINE = "Your customer gets a reminder " + ("the evening before." if EVENING_REMINDER else "before you come.")
REMINDER_WHEN = "The evening before" if EVENING_REMINDER else "The day before"

# ---------------------------------------------------------------- the free days and the buttons
# The owner's rules of December 29, 2026 (brief 16, section 8): the free days start when NPS can work for you. NPS Lite: when we've had a
# look at the business and its customer emails can go out. NPS Solo and NPS Complete: when the business number is tested and switched on.
# One trial each: moving up never starts a second one. Each rule stands here once; pages use the names and never type a rule themselves.

TRIAL_DAYS = 14  # app: billing.ts TRIAL_DAYS
# Under a gold button. It follows the switch, so it never promises something the button beside it doesn't do.
TRIAL_SMALL = f"{TRIAL_DAYS} days free. No card needed. Cancel any time." if SIGNUP_OPEN else f"First {TRIAL_DAYS} days free. No setup fee. No contract."
TRIAL_START = f"Your {TRIAL_DAYS} free days don't start until NPS can work for you."
TRIAL_WHEN = "With NPS Lite, that's when your emails can go out. With NPS Solo or NPS Complete, it's when your business number works."
TRIAL_CARD = "Add a card when you want to keep going."
TRIAL_CARD_NUMBER = "We ask for a card before we order your number, and nothing is charged that day."  # Solo and Complete
TRIAL_EMAIL = "We email you before your first charge, with the amount and the date."
TRIAL_NO_CARD = "You pay nothing. For 90 days you can still read everything and download your records."
# Said warmly, and only where the question comes up: "When you pay", How it starts and Questions.
FIRST_EMAILS = "We take a quick look at your business, then your emails start going out."
WEBSITE_START = "We start building once your free days are over and your plan begins."
CANCEL_LINE = "To cancel, reply to any of our emails, or use Settings, then Billing."
# "When you pay" on the pricing page: (heading, words). The first charge is explained here and nowhere else on a selling page.
PAY_STEPS = (
    ("Today: $0.", f"Pick a plan and you're in. Set everything up right away. {FIRST_EMAILS}") if SIGNUP_OPEN else
    ("First, a free demo.", "We show you NPS on a 15-minute video call and help you pick a plan. Then we get you set up."),
    (f"Your {TRIAL_DAYS} free days.", f"They don't start until NPS can work for you. {TRIAL_WHEN}"),
    ("When you want to keep it.", f"Add a card, and pay by the month or once for the year. {TRIAL_EMAIL} No card? {TRIAL_NO_CARD}"),
)

TRIAL_LABEL = "Start your free trial"
DEMO_LABEL = "Book a free demo"
COMPARE_LABEL = "Compare plans"
BOOK_LABEL = DEMO_LABEL

APP_HOST = "my.northernpeaksystems.ca"
APP_URL = f"https://{APP_HOST}"
APP_LOGIN_URL = f"{APP_URL}/login"
# The yearly switch on the pricing page adds &interval=annual.
APP_SIGNUP_URL = {key: f"{APP_URL}/start?plan={p['code']}" for key, p in PLANS.items()}
PRICING_URL = "pricing.html#plans"  # from the site's root; kit.py adds ../ on pages in folders
BOOK_PAGE = "book.html"
BOOK_URL = "/book"
BOOK_URL_ABSOLUTE = f"{SITE_URL}/book"  # the app's BOOK_A_CALL_URL

# ---------------------------------------------------------------- the free demo, quote follow-ups, the business number

DEMO_MINUTES = 15
DEMO_LINE = f"A free {DEMO_MINUTES}-minute demo over Google Meet (a video call, on your phone or computer)."

# App: send-window.ts FOLLOWUP_OFFSETS_DAYS. From NPS Solo: up to three; never open-ended ("until they reply"). NPS Lite sends one, by
# email, and a homeowner's reply lands in the owner's own mailbox: never write that it "stops when they reply" about Lite.
FOLLOWUP_DAYS = (2, 5, 10)
FOLLOWUP_COUNT = len(FOLLOWUP_DAYS)
FOLLOWUP_SPAN_DAYS = FOLLOWUP_DAYS[-1]
FOLLOWUP_SHORT = f"up to three follow-ups over {FOLLOWUP_SPAN_DAYS} days"
FOLLOWUP_LINE = f"With NPS Solo, your quotes get {FOLLOWUP_SHORT}, and they stop as soon as your customer answers."
FOLLOWUP_LITE = "With NPS Lite, a quote that goes quiet gets one follow-up, by email."

# A dedicated local number comes with NPS Solo and NPS Complete; the customer's own number stays where it is. Nothing is ported.
NUMBER_LINE = "Get a dedicated local business number for calls and texts, while keeping your existing phone number."
# Approved by the owner word for word, 2026-12-29.
NUMBER_EXIT_ANSWER = "It ends with your plan. The number you have now stays with your phone company the whole time."
# Terms section 9, the owner's text word for word: heading, three paragraphs, nothing else. It still names the old plan: it changes
# only together with terms.html, when he has approved the new Terms.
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
    "Not with NPS Lite. With NPS Solo you get a dedicated local business number for calls and texts, and you keep your existing "
    "phone number. The new one rings your own cell, and new callers you miss get a text."
)
WEBSITE_ANSWER = (
    "NPS Complete includes one: we build it with you and look after it, and its requests come straight to your inbox. On the other "
    "plans you keep the one you have, and with NPS Solo its requests can come to your inbox too."
)
CHARGED_ANSWER = f"After your {TRIAL_DAYS} free days, and never without a card. The days don't start until NPS can work for you. {TRIAL_WHEN} {TRIAL_EMAIL}"
LIVE_ANSWER = (
    "We set it up with you, and the timing depends on the phone companies, who check each new number first. "
    f"{TRIAL_CARD_NUMBER} Your {TRIAL_DAYS} free days start when it works."
)
SETUP_QUESTION = "How long does setup take?"
SETUP_ANSWER = ("You're in the app the minute you sign up, so you can add your prices and write your first estimate today. " if SIGNUP_OPEN else
                "We start with a free demo, then get you into the app, where you add your prices and write your first estimate. ") + (
    "With NPS Solo, we get your business number working with you. With NPS Complete, our team sets it all up with you."
)

# key: (question, answer). Plain text; kit.qa_items(*keys) turns them into the question list and its hidden data.
# "Leave your email", "our privacy policy" and "Book a free demo" become links there.
ANSWERS = {
    # the pricing page
    "which_plan": ("Which plan do I need?", "Want to quote, book and get paid from your phone? Take NPS Lite. Miss calls while you work? Take NPS Solo. Want your website handled too? Take NPS Complete."),
    "keep_number": ("Can I keep my current number?", "Yes. It stays with your phone company, just as it is. NPS Solo adds a dedicated local number for calls and texts."),
    "who_answers": ("Does someone answer my calls?", "You do: with NPS Solo, your business line rings your phone. When you can't pick up, NPS texts new callers back in your name, and you see who called."),
    "quoting_software": ("Can I keep using my current quoting software?", "Yes. Mark a quote as sent in NPS, and we follow up for you. Got a yes over the phone? Mark it won and that's the end of it."),
    "cards": ("Can my customers pay by card through NPS?", "No. They pay you by e-transfer, cash or cheque, straight to you, and we take nothing off your invoices. The invoice shows them how."),
    "employees": ("Can my employees sign in too?", "No. Each plan comes with one login, and it's yours. NPS is made for the person who does the work and runs the business."),
    "charged": ("When will I be charged?", CHARGED_ANSWER),
    "no_card": ("What if I don't add a card?", TRIAL_NO_CARD),
    "live": ("How long until my business number works?", LIVE_ANSWER),
    "cancel": ("Can I cancel?", f"Yes, any time, with no contract and no cancellation fee. Reply to any of our emails, or use Settings, then Billing. Cancel before your {TRIAL_DAYS} days end and you pay nothing; after that, your plan runs to the end of what you've paid for."),
    "number_exit": ("What happens to my business number if I leave?", NUMBER_EXIT_ANSWER),
    "move_plan": ("Can I move from one plan to another?", f"Yes, straight from Lite to Complete too. Before you say yes, you see the credit for what you've already paid, what you pay today, when it starts and what it renews at. Moving down happens at the end of what you've paid for. Your {TRIAL_DAYS} free days come once, so if you know you want the number, start with Solo."),
    "website": ("What about my website?", WEBSITE_ANSWER),
    "have_website": ("What if I already have a website?", "Keep it, on any plan. If you choose NPS Complete, it stays up until you've said yes to the new one, and you keep your web address."),
    "website_start": ("When do you start on my website?", f"{WEBSITE_START} We build it with you, and nothing goes up until you've said yes."),
    "where": ("Where can I use NPS?", PLACE_ANSWER),
    # the questions page
    "yearly": ("Monthly or yearly?", f"Whichever suits you. Monthly, Lite is {LITE['monthly_text']} CAD, Solo is {SOLO['monthly_text']} CAD and Complete is {COMPLETE['monthly_text']} CAD. Pay for the whole year in one payment up front and it's {LITE['annual_text']} CAD, {SOLO['annual_text']} CAD or {COMPLETE['annual_text']} CAD: two months free."),
    "first_emails": ("Can I start sending right away?", f"You can set everything up on your first day. {FIRST_EMAILS}"),
    "solo_setup": ("Can I use NPS while you set up my business number?", "Yes. Once we've had a quick look at your business, your estimates, bookings and invoices go out by email. They go by text too as soon as your number works."),
    "number_exit_faq": ("What happens to my business number if I leave?", NUMBER_EXIT_ANSWER),
    "invoice_tax": ("Does it add tax to my invoices?", "Yes. Enter your GST/HST number and your rates once, and the tax is added up on every invoice."),
    "setup": (SETUP_QUESTION, SETUP_ANSWER),
    "deposit": ("Can I ask for a deposit?", "Yes, where your province allows it. Put it on the estimate, and your customer sees how much it is and how to send it. Record it when it lands, and it comes off the invoice by itself."),
    # following up, and where the answers go
    "follow_stop": ("When do the follow-ups stop?", 'As soon as your customer answers the estimate online, or you tap "They answered". With NPS Solo, a text back stops them too.'),
    "replies": ("Where do my customers' replies go?", "When they answer an email, it comes to your own email. With NPS Solo and NPS Complete, their calls and texts land in one inbox in the app."),
    "who_followups": ("Who gets a follow-up?", "Customers who've said it's fine: they tick a box on the estimate, or you note it down. For anyone else, NPS fills in the words and you send it yourself, in one tap."),
    # calls and texts, from NPS Solo
    "new_number": ("Do I need a new phone number?", NUMBER_ANSWER),
    "everyone_text": ("Does everyone who calls get a text?", "New callers on a mobile do. People you already know get your voicemail instead. Either way, your phone tells you they called."),
    "emergency": ("What happens in a real emergency?", "If a caller writes back about a flood, a burst pipe or no heat, it reaches you marked urgent, and we tell you again after 10 minutes if you haven't looked."),
    "legal": ("Is this legal in Canada?", "Yes, when you text people who contacted you, asked you for a price or hired you. Every text we send for you names your business."),
    "stop": ("What happens when a customer texts STOP?", "The texts from your number stop, unless they text START. You can still call them, or email an estimate or invoice yourself."),
    # information and support
    "safe": ("Is my information safe?", "Your customer list is yours. We never sell it or share it with our other customers, and our database is in Canada (Montréal). More in our privacy policy."),
    "support": ("What kind of support do I get?", "Reply to any of our emails and our team answers as soon as we can. With NPS Solo and NPS Complete, you can call or text us too."),
    # getting paid, in every plan
    "how_paid": ("How do my customers pay me?", "The way they do now: e-transfer, cash or cheque, straight to you. The invoice shows them how, with a button that copies your e-transfer address. We take nothing off your invoices."),
    "who_paid": ("How do I know who has paid?", 'You tap "Got paid" when the money lands, for all of it or part of it. After that you always see who still owes you, oldest first.'),
    "unpaid": ("Will you remind customers who haven't paid?", "Yes, once you turn it on. They get up to three polite reminders: the day it's due, then 3 and 10 days after. The reminders stop when you mark it paid."),
    "when_invoice": ("When does my customer get the invoice?", "The email goes right away. With NPS Solo they can get a text too, at a decent hour: Monday to Saturday, 9 to 8, and never on a holiday."),
    "no_account": ("Do my customers need an account?", "No. Your estimate or invoice opens from a link you send them."),
    # job profit, from NPS Solo
    "job_made": ("How do you work out what a job made me?", "What you billed, less the parts, anything you bought for that job, and your hours at the rate you set. Nobody sees it but you."),
    "reminder_when": ("When do the visit reminders go?", "The evening before, and again about two hours ahead when the visit is later in the day. For a Monday visit, they hear from you on Saturday evening: never on Sundays or holidays." if EVENING_REMINDER else "Usually the day before, and again about two hours ahead when the visit is later in the day. They go at decent hours: Monday to Saturday, 9 to 8, never on a holiday."),
    # signing up: the words follow SIGNUP_OPEN
    "get_started": ("How do I get started?", f"Pick a plan on the pricing page and sign up, no card needed. {TRIAL_START} Rather see it first? Book a free demo." if SIGNUP_OPEN else "With a free demo. We show you NPS, answer your questions and help you pick a plan. If it's a fit, we get you set up."),
    "sign_up_online": ("Can I sign up online?", "Yes. Pick a plan on the pricing page, with nothing to pay today. Or book a free demo first." if SIGNUP_OPEN else "It starts with a free demo online. If it's a fit, we get you set up from there."),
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
    """The hidden price data of one plan: a monthly and a yearly Offer. Never two plans in one entry."""
    p = PLANS[plan]
    after = f"First {TRIAL_DAYS} days free."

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
        offer("yearly", p["annual"], "ANN", f"{p['annual_line']}, paid up front: ten months' price for twelve, {ANNUAL_NOTE}. No setup fee. {after}"),
    ]


# ---------------------------------------------------------------- retired or unsold (the check script uses these)

# Never on a public page, except in the legacy clause of terms.html between <!-- legacy-plans:start --> and
# <!-- legacy-plans:end -->. The check script adds every unsold plan's price it reads from the app.
RETIRED_PRICES = (97, 297, 397, 3970)
RETIRED_NAMES = ("NPS Essentials", "The Peak System", "Peak System", "Base System", "NPS Team")
RETIRED_PAGES = ("work.html", "platform.html", "essentials.html")  # not on the site any more, whether or not the file is still in the folder


def shared_lines() -> list[str]:
    """Every customer-facing line of this file, for the self-test and the check script."""
    out = [PLAN_LINE, POSITIONING, PRICE_LINE, YEARLY_LINE, FOOTER_LINE, PRICE_NOTE, PLACE_LINE, PLACE_SHORT,
           PLACE_ANSWER, PRICES_LINE, FROM_LINE, TRIAL_START, TRIAL_WHEN, TRIAL_SMALL, TRIAL_CARD_NUMBER, TRIAL_CARD, TRIAL_EMAIL, TRIAL_NO_CARD,
           FIRST_EMAILS, WEBSITE_START, CANCEL_LINE, DEMO_LINE, FOLLOWUP_LINE, FOLLOWUP_LITE, NUMBER_LINE, NUMBER_EXIT_ANSWER,
           REMINDER_MENU, REMINDER_HEAD, REMINDER_LINE]
    out += list(POINTS)
    for p in PLANS.values():
        out += [p["fit"], p["tagline"], p["sentence"], p["summary"], *p["ticks"], *p["lines"]]
    for _, rows in COMPARE:
        out += [c for row in rows for c in row if isinstance(c, str)]
    for q, a in (*PAY_STEPS, *ANSWERS.values()):
        out += [q, a]
    return out


def self_test() -> list[str]:
    """Internal consistency; returns problems (empty when fine)."""
    problems = []
    if SOLD_WHERE not in SOLD_WHERE_VALUES:
        problems.append(f"SOLD_WHERE must be one of {SOLD_WHERE_VALUES}")
    if not SIGNUP_OPEN and SOLD_WHERE != "opening":
        problems.append('while SIGNUP_OPEN is False, SOLD_WHERE stays "opening": no page may say a place is open that nobody can sign up from')
    if SOLD_PLANS != ("lite", "solo", "complete"):
        problems.append("three plans are sold, in this order: lite, solo, complete")
    for key, want in (("lite", (69, 690)), ("solo", (147, 1470)), ("complete", (247, 2470))):
        p = PLANS[key]
        if (p["monthly"], p["annual"]) != want:
            problems.append(f"{key}: the price isn't {want}")
        if len(set(p["lines"])) != len(p["lines"]):
            problems.append(f"{key}: a plan line is listed twice")
        if {p["monthly"], p["annual"]} & set(RETIRED_PRICES):
            problems.append(f"{key}: a sold price is listed as retired")
        if len(p["ticks"]) != 4 or len(p["tagline"]) > 30:
            problems.append(f"{key}: the short card has four ticks and a tagline of at most 30 letters")
        if p["code"] in ("essentials", "solo", "team") or APP_SIGNUP_URL[key] != f"https://my.northernpeaksystems.ca/start?plan={p['code']}":
            problems.append(f"{key}: the sign-up link must open the app's /start page with that plan's new code, never an old one")
    if len({p["code"] for p in PLANS.values()}) != 3:
        problems.append("each plan needs its own sign-up code")
    if SOLO_LINES[0] != "Everything in NPS Lite" or COMPLETE_LINES[0] != "Everything in NPS Solo":
        problems.append("each plan starts with everything in the one before it")
    said = lambda key: " ".join((PLANS[key]["fit"], PLANS[key]["sentence"], PLANS[key]["summary"], *PLANS[key]["ticks"], *PLANS[key]["lines"])).lower()  # noqa: E731
    if hits := [w for w in ("number that", "business number", "missed", "miss ", "voicemail", "inbox", "by text", "website", "job made", "profit") if w in said("lite")]:
        problems.append(f"NPS Lite has no number, texting, website or job profit: {hits}")
    if "website" in said("solo").replace("website you already have", ""):
        problems.append("the website we build is in NPS Complete only")
    for _, rows in COMPARE:
        for row in rows:
            if len(row) != 4:
                problems.append(f"the comparison needs a name and three cells: {row}")
            if any(isinstance(c, str) and len(c) > 40 for c in row[1:]):
                problems.append(f"too long for a cell on a phone: {row}")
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
    closed = tuple({x for names in _PROVINCES["eight"] for x in names} - {x for names in _PROVINCES[SOLD_WHERE] for x in names})
    banned = ("integration", "guarantee", "automat", " ai ", "crm", "zapier", "every province", "one plan,", "every missed call", "check-in", "coming soon", "essentials", "both plans",
              "two plans", "save a card", "office line", "line goes live", "line is live")
    old_number = (" port ", "ported", "porting", " transfer", "own the number", "keep the number", "yours to keep",
                  "stays with us")
    for line in shared_lines():
        low = f" {line.lower()} "
        hits = [w for w in banned if w in low] + [w for w in old_number if w in low]
        if not BOOKS_ON and "quickbooks" in low:
            hits.append("quickbooks")
        if hits:
            problems.append(f"customer copy uses {hits}: {line!r}")
        if any(w in low for w in ("across canada", "anywhere in canada", "everywhere in canada")) and not (
                SOLD_WHERE == "canada_minus_quebec" and "except quebec" in low):
            problems.append(f"said of the whole country: {line!r}")
        if any(w in line for w in closed):
            problems.append(f"SOLD_WHERE is {SOLD_WHERE}, but a closed province is named: {line!r}")
        if not REACTIVATION_SOLD and "past customers" in low and ("remind" in low or "book again" in low):
            problems.append(f"reminders to past customers are off public pricing: {line!r}")
    return problems


# Names that are gone. They meant the $147 plan with a website, or "both plans": using one would print a wrong plan, so it stops the build.
_GONE = {
    "ESSENTIALS": "LITE, SOLO or COMPLETE", "MONTHLY_LINE": 'LITE["monthly_line"], FROM_LINE or PRICES_LINE', "ANNUAL_LINE": 'LITE["annual_line"]',
    "SOLO_MONTHLY_LINE": 'SOLO["monthly_line"] (now $147)', "SOLO_ANNUAL_LINE": 'SOLO["annual_line"]', "SOLO_LABEL": 'SOLO["label"]',
    "TRIAL_LINE": "TRIAL_START", "TRIAL_NUMBER": "TRIAL_WHEN (one trial each)", "PROVINCE_COUNT": "PLACE_SHORT", "PLACE_FULL": "PLACE_ANSWER",
    "PLACE_ELSEWHERE": "PLACE_ANSWER", "BOTH_PRICES_LINE": "PRICES_LINE", "MONTHLY_PRICE": 'LITE["monthly"]', "ANNUAL_PRICE": 'LITE["annual"]', "PLAN_KEY": "SOLD_PLANS",
    "PLAN_LABEL": 'LITE["label"], or name the plan you mean', "PLAN_LINES": "LITE_LINES", "TOP_STRIP": "TRIAL_SMALL", "WEBSITE_LINE": "COMPLETE_LINES",
}


def __getattr__(name: str):
    if name in _GONE:
        raise AttributeError(f"site_facts.{name} is gone (three plans now). Use {_GONE[name]}.")
    raise AttributeError(f"site_facts has no {name}")


if __name__ == "__main__":
    for plan in PLANS.values():
        print(f"{plan['label']}: {plan['monthly_line']} or {plan['annual_line']} ({ANNUAL_NOTE})")
        for line in plan["lines"]:
            print(f"  - {line}")
    print(f"Where: {SOLD_WHERE} ({PLACE_SHORT})")
    print(f"Sign-up: {'open' if SIGNUP_OPEN else 'closed'}   QuickBooks lines: {'on' if BOOKS_ON else 'off'}")
    print(f"Visit reminder: {'the evening before' if EVENING_REMINDER else 'usually the day before'}")
    print(f"Trial: {TRIAL_SMALL}")
    print(f"Prices: {PRICE_NOTE}")
    issues = self_test()
    for p in issues:
        print(f"FAIL {p}")
    print("self-test:", "FAIL" if issues else "ok")
    raise SystemExit(1 if issues else 0)
