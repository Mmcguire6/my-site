# -*- coding: utf-8 -*-
"""NPS Essentials facts for the marketing site (Matt's decisions, 2026-12-22).

This is the one place on the site where a price, the plan name, the trial line, the sign-up link or the
book-a-demo link is written. Generators import it (python gen_x.py adds this folder to sys.path); hand-written
pages copy from it. scripts/check_site_facts.py checks every built page against it and checks it against the
app's catalogue in northern-peak/packages/core/src (entitlements.ts PLAN_CATALOG, billing.ts TRIAL_DAYS,
signup.ts SIGNUP_REASSURANCE, send-window.ts FOLLOWUP_OFFSETS_DAYS), so the website and the app can't drift apart.

    python -I site_facts.py                    print the facts and run the self-test
    python -I scripts/check_site_facts.py      check every built page (and the app catalogue, when found)

PRICE HIDDEN (Matt, 2026-12-29): the price below was taken off every public page by hand, because the plans are changing.
The generators still write it, so do not run any gen_*.py on this version of the site; the new site (branch new-website) replaces them.

The forced-404 rule for /site_facts.py in netlify.toml keeps this file off the public site.
"""
from __future__ import annotations

# ---------------------------------------------------------------- the plan (app: PLAN_CATALOG.essentials)

PLAN_KEY = "essentials"
PLAN_LABEL = "NPS Essentials"
CURRENCY = "CAD"
MONTHLY_CENTS = 14700
ANNUAL_MONTHS_CHARGED = 10  # yearly = ten months' price for twelve months ("two months free")
ANNUAL_CENTS = MONTHLY_CENTS * ANNUAL_MONTHS_CHARGED

MONTHLY_PRICE = MONTHLY_CENTS // 100  # 147
ANNUAL_PRICE = ANNUAL_CENTS // 100  # 1470
ANNUAL_SAVINGS = MONTHLY_PRICE * 12 - ANNUAL_PRICE  # 294, two months


def dollars(amount: int) -> str:
    """$147, $1,470 (the site's price format: no cents, comma thousands)."""
    return f"${amount:,}"


MONTHLY_PRICE_TEXT = dollars(MONTHLY_PRICE)  # "$147"
ANNUAL_PRICE_TEXT = dollars(ANNUAL_PRICE)  # "$1,470"
MONTHLY_LINE = f"{MONTHLY_PRICE_TEXT} a month"  # app: invitePriceLine(essentials, monthly)
ANNUAL_LINE = f"{ANNUAL_PRICE_TEXT} a year"  # app: invitePriceLine(essentials, annual)
ANNUAL_NOTE = "two months free"  # app: SIGNUP_ANNUAL_NOTE (the Monthly | Yearly toggle)

# Only Essentials is sold (Matt, 2026-12-22). Solo and Team exist in the app catalogue but are not offered or
# priced anywhere public; Base ($97) and Peak ($297) are legacy plans that existing subscribers keep.
SOLD_PLANS = (PLAN_KEY,)

# ---------------------------------------------------------------- what Essentials includes

# The first five mirror the app's sign-up plan page (PLAN_CATALOG.essentials.signupLines) word for word, except
# that the site spells "inquiries" (site style since 2026-12-06) where the app's draft says "enquiries".
# The check script fails if the app's lines change and these don't follow.
APP_PLAN_LINES = (
    "Missed calls get a text back",  # missed_call_textback
    "Quotes get followed up",  # estimate_followup
    "Happy customers get asked for a Google review",  # review_requests
    "Website inquiries come straight to your phone",  # web_capture
    "A monthly report on your calls, quotes and reviews",  # monthly_report
)
# Reminders to past customers (the app's "reactivation", its Get More Work page) are TEMPORARILY OFF public pricing
# (Matt, 2026-12-22): no plan line, pricing card, JSON-LD, llms.txt summary or FAQ may say Essentials includes them,
# no page may promise a date, and nothing says "coming soon". While this is False, check_site_facts.py fails on any
# such claim. The guide page features/marketing-campaigns.html stays, as advice that never says it's included.
REACTIVATION_SOLD = False
REACTIVATION_GUIDE_PAGE = "features/marketing-campaigns.html"
# App plan lines the site has already dropped and the app drops at its next merge. The check script reports these as
# a NOTE, not a failure, while the app still lists them; once the app has dropped them it asks for this to be emptied.
APP_LINES_PENDING_REMOVAL = ("Past customers reminded to book again",)  # app: entitlements.ts signupLines (reactivation)
# What else Essentials includes today. Each was checked against the app on 2026-12-22. No integrations: the app
# catalogue lists "integrations" but nothing is built, so the site never claims it.
SITE_PLAN_LINES = (
    "A dedicated local business number for calls and texts",  # every Essentials account gets one (onboarding: number step)
    "Every customer conversation in one inbox",  # inbox
    "This month's numbers whenever you want them",  # basic_reports (the Reports page, month to date)
    "Bring your past customers and open quotes with you",  # imports (More, then Import)
    "A website built and looked after for you",  # managed_website: Matt builds and looks after it by hand
)
PLAN_LINES = APP_PLAN_LINES + SITE_PLAN_LINES

# The website promise, exactly as far as it goes. Nothing automatic, instant or picked from templates.
WEBSITE_LINE = "A website built and looked after for you"

# ---------------------------------------------------------------- the trial and billing

TRIAL_DAYS = 14  # app: billing.ts TRIAL_DAYS
TRIAL_LINE = f"No charge today. Your {TRIAL_DAYS} days start when your office line goes live."  # app: SIGNUP_REASSURANCE
TODAY_LINE = "Today: $0"  # app: cardStepSummary()[0]
CARD_LINE = (
    f"You save a card when you sign up. Nothing is charged until {TRIAL_DAYS} days after your office line goes live."
)
REMINDER_LINE = "We'll email you the day your line goes live, and again before your first charge."  # app: cardStepSummary
CANCEL_LINE = (  # app: cardStepSummary (OPEN_DECISIONS 42)
    "To cancel before you're charged: before go-live, reply to any of our emails; after go-live, use Settings, then Billing."
)
CANCEL_RULE = "No contract. Cancel any time: your plan runs to the end of the period you've paid for, then stops."
YEARLY_REFUND_RULE = "Yearly plans aren't refunded for unused months. A charge made by mistake, or twice, is refunded in full."
GST_LINE = (
    "No GST is charged. Northern Peak Systems isn't registered for GST, so the price you see is the full price, "
    "in Canadian dollars. If we register, you get 30 days' notice before tax is added."
)

# ---------------------------------------------------------------- quote follow-ups (app: send-window.ts)

# What the app does, exactly (Matt, 2026-12-22: "advertise three follow-ups over 10 days"): up to three texts after a
# quote is marked sent, 2, 5 and 10 days later at 10 a.m. inside the send window (FOLLOWUP_OFFSETS_DAYS), and the rest
# are cancelled when the customer replies, or the quote is marked won or lost (services jobs.ts cancelPendingForJob).
# Never "until the customer replies" or any other open-ended promise. The check script compares FOLLOWUP_DAYS with the app.
FOLLOWUP_DAYS = (2, 5, 10)
FOLLOWUP_COUNT = len(FOLLOWUP_DAYS)  # 3
FOLLOWUP_SPAN_DAYS = FOLLOWUP_DAYS[-1]  # 10
FOLLOWUP_SHORT = f"up to three follow-ups over {FOLLOWUP_SPAN_DAYS} days"
FOLLOWUP_LINE = f"Every quote gets {FOLLOWUP_SHORT}, and they stop as soon as the customer replies."

# The positioning sentence (site CLAUDE.md), reworded 2026-12-22 for decision 5: its old ending, "follows up on every lead
# and estimate until the customer replies", promised more than the app does.
POSITIONING = (
    "Northern Peak Systems is a missed-call text-back and lead follow-up system for Canadian trades: it texts back every "
    f"missed call and follows up on every estimate up to three times over {FOLLOWUP_SPAN_DAYS} days, stopping when the "
    "customer replies."
)

# ---------------------------------------------------------------- the free demo (book.html)

DEMO_MINUTES = 15
DEMO_LINE = f"A free {DEMO_MINUTES}-minute demo over Google Meet."  # never a phone call, never "we'll call you"

# ---------------------------------------------------------------- the business number

# Matt's final number decision (2026-12-22, northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md), following
# Stone Systems' approach: every customer gets a dedicated local business number as part of the subscription, and keeps
# their existing phone number with their current carrier. Nothing is moved (ported) in, no ownership, transfer or
# port-out is advertised or promised, and there is no forwarding after the plan ends. Marketing copy stays positive and
# non-technical; the disclosures live in terms.html section 9 (Matt's wording, verbatim) and in onboarding.
NUMBER_LINE = "Get a dedicated local business number for calls and texts, while keeping your existing phone number."  # Matt's example
# Onboarding's optional forwarding help (decision 4), in customer words: offered, never promised to work on every phone.
NUMBER_FORWARD_LINE = (
    "If you like, we can help you forward missed calls from your existing number to your business number, so those "
    "callers get a text back too."
)
# The FAQ answer to "Do I need a new phone number?" (trades pages, feature pages, faq.html).
NUMBER_QUESTION = "Do I need a new phone number?"
NUMBER_ANSWER = (
    "You get a dedicated local business number for calls and texts, and you keep your existing phone number. Calls to "
    "the business number ring straight through to you, and it texts people back when you miss a call. Put it on your "
    "website, your trucks and your Google listing. " + NUMBER_FORWARD_LINE
)
# The short answer to "What happens to my business number if I leave?" (pricing.html, faq.html): positive, and it
# points to the Terms instead of explaining number policy in marketing copy.
NUMBER_EXIT_QUESTION = "What happens to my business number if I leave?"
NUMBER_EXIT_ANSWER = (
    "Your business number comes with your NPS Essentials subscription, and your existing phone number stays with your "
    "current provider the whole time. Section 9 of our Terms of Service explains how the business number works when a "
    "subscription ends."
)
# Terms of Service section 9, Matt's text word for word: terms.html's <h2 id="number"> reads exactly
# TERMS_NUMBER_HEADING (no closing full stop, unlike the page's other headings, because Matt's text has none) and the
# section holds these three paragraphs and nothing else.
TERMS_NUMBER_HEADING = "9. Your business number"
TERMS_NUMBER_SECTION = (
    "NPS Essentials includes a dedicated local business phone number for calling and texting. This number is provided "
    "as part of your subscription through our telecommunications provider.",
    "Any existing phone number you have remains with your current provider.",
    "Access to your NPS business number ends when your subscription ends, subject to applicable law and carrier "
    "requirements.",
)
# Decision 6 (Matt, 2026-12-22): cancel before your line goes live and the card is removed; nothing is ever charged.
CARD_REMOVED_LINE = "Cancel before your line goes live and nothing is ever charged: we remove the card you saved."

# ---------------------------------------------------------------- links

BOOK_URL = "/book"  # the free demo (book.html); the only call to action while the public sign-up is closed
BOOK_URL_ABSOLUTE = "https://northernpeaksystems.ca/book"  # the app's BOOK_A_CALL_URL, in every environment
BOOK_LABEL = "Book a free demo"

APP_HOST = "my.northernpeaksystems.ca"  # the NPS app in production
APP_URL = f"https://{APP_HOST}"
# Empty = the public sign-up is closed (today): no page links to the app's /start. When Matt opens the public
# switch, set this to APP_SIGNUP_URL_WHEN_OPEN, add the Sign up buttons at the marked spots, and point the
# /start/* redirect in netlify.toml at it.
APP_SIGNUP_URL = ""
APP_SIGNUP_URL_WHEN_OPEN = f"{APP_URL}/start?plan={PLAN_KEY}"
# The "Sign in" link in the header, phone menu and footer (Matt, 2026-12-26: nobody uses the old GoHighLevel login at
# app.northernpeaksystems.ca any more, so no page links to it).
APP_LOGIN_URL = f"{APP_URL}/login"

# ---------------------------------------------------------------- shared page copy (SITE-5, 2026-12-22)

# Lines the generators put on their pages, worded exactly as SITE-3 wrote them on index.html and pricing.html, so
# every page says the same thing. Plain text: pass through h() for HTML.

# The price card's one-line summary of what Essentials includes (index.html #pricing).
PLAN_SUMMARY = (
    "Missed calls texted back, quotes followed up, review requests, website inquiries to your phone, and a website "
    "built and looked after for you."
)
PRICE_NOTE = "In CAD, no GST added · No setup fee · No contract"  # under a price card (index.html #pricing)
YEARLY_LINE = f"Prefer yearly? {ANNUAL_LINE}, {ANNUAL_NOTE}."  # beside a monthly price card (index.html #pricing)
CTA_MINI = ("No charge today", "We handle the setup", f"{TRIAL_DAYS} days from go-live")  # index.html final call to action
ONE_PLAN_LINE = f"One plan, {MONTHLY_LINE}, no contract."  # pricing.html final call to action
TERMS_LINE = "No setup fee, no contract, cancel any time."
# FAQ answers, word for word as on index.html.
SETUP_QUESTION = "How long does setup take?"
SETUP_ANSWER = (
    "After you sign up, you fill in a short setup list, then we set up your line and build your website with you "
    f"and walk you through it. {TRIAL_LINE.split('. ', 1)[1]} You never pay for setup time."
)
CHARGED_QUESTION = "When am I charged?"
CHARGED_ANSWER = (
    f"Not when you sign up. You save a card, and nothing is charged until {TRIAL_DAYS} days after your office line "
    "goes live. We email you the day your line goes live, and again before your first charge."
)
# The website answer, word for word as on pricing.html ("What about my website?").
WEBSITE_ANSWER = (
    f"{PLAN_LABEL} includes a website built and looked after for you. We build it with you after you sign up, and "
    "its inquiries come straight to your phone. Already have a website? We'll build you "
    "a new one as part of NPS Essentials. Your current one stays up until you've seen the new one and said yes, and "
    "you keep your web address. If you leave, you keep your domain and the content you gave us; the "
    "website itself comes down when your plan ends."
)


def h(text: str) -> str:
    """Plain text -> HTML text in the site's style (curly apostrophes, &middot;)."""
    import html as _html

    return _html.escape(text, quote=False).replace("'", "&rsquo;").replace("·", "&middot;")


def ld_offers() -> list[dict]:
    """The two JSON-LD Offers, exactly as on pricing.html (monthly 147, yearly 1470, CAD)."""
    def offer(name: str, price: int, unit: str, description: str) -> dict:
        return {
            "@type": "Offer",
            "name": f"{PLAN_LABEL}, {name}",
            "price": str(price),
            "priceCurrency": CURRENCY,
            "priceSpecification": {
                "@type": "UnitPriceSpecification", "price": str(price), "priceCurrency": CURRENCY,
                "referenceQuantity": {"@type": "QuantitativeValue", "value": "1", "unitCode": unit},
            },
            "description": description,
        }

    after = f"Nothing is charged until {TRIAL_DAYS} days after your office line goes live."
    return [
        offer("monthly", MONTHLY_PRICE, "MON",
              f"{MONTHLY_LINE}, month to month. No setup fee, no contract, no GST. {after}"),
        offer("yearly", ANNUAL_PRICE, "ANN",
              f"{ANNUAL_LINE}: ten months' price for twelve, {ANNUAL_NOTE}. No setup fee, no GST. {after}"),
    ]

# ---------------------------------------------------------------- retired or unsold (the check script uses these)

# Prices that must never appear on a public page (the legacy clause in terms.html is the one exception, marked
# <!-- legacy-plans:start --> ... <!-- legacy-plans:end -->). The check script also adds every unsold plan's
# price it reads from the app catalogue.
RETIRED_PRICES = (97, 297, 247, 2470, 397, 3970)
RETIRED_NAMES = ("The Peak System", "Peak System", "Base System", "NPS Solo", "NPS Team")


def self_test() -> list[str]:
    """Internal consistency; returns problems (empty when fine)."""
    problems = []
    if ANNUAL_CENTS != MONTHLY_CENTS * ANNUAL_MONTHS_CHARGED:
        problems.append("annual price is not ten months' price")
    if ANNUAL_SAVINGS != MONTHLY_PRICE * 2:
        problems.append("yearly saving is not two months")
    if MONTHLY_PRICE in RETIRED_PRICES or ANNUAL_PRICE in RETIRED_PRICES:
        problems.append("a sold price is listed as retired")
    if len(set(PLAN_LINES)) != len(PLAN_LINES):
        problems.append("a plan line is listed twice")
    if APP_SIGNUP_URL and not APP_SIGNUP_URL.startswith(APP_URL + "/start"):
        problems.append("APP_SIGNUP_URL must be the app's /start page")
    if "app.northernpeaksystems.ca" in APP_URL:
        problems.append("the NPS app must not use app.northernpeaksystems.ca (GoHighLevel's client login)")
    banned = ("integration", "guarantee", "system", "automat", " ai ", "crm")
    shared = (PLAN_SUMMARY, PRICE_NOTE, YEARLY_LINE, ONE_PLAN_LINE, TERMS_LINE, SETUP_ANSWER, CHARGED_ANSWER,
              WEBSITE_ANSWER, FOLLOWUP_LINE, DEMO_LINE, NUMBER_LINE, NUMBER_FORWARD_LINE, NUMBER_ANSWER,
              NUMBER_EXIT_ANSWER, CARD_REMOVED_LINE) + CTA_MINI
    if TRIAL_LINE.split('. ', 1)[1] not in SETUP_ANSWER:
        problems.append("SETUP_ANSWER doesn't carry the approved trial line")
    if FOLLOWUP_COUNT != 3 or list(FOLLOWUP_DAYS) != sorted(FOLLOWUP_DAYS):
        problems.append("FOLLOWUP_DAYS must be three ascending day offsets (the wording says 'up to three')")
    if "until" in POSITIONING or f"{FOLLOWUP_SPAN_DAYS} days" not in POSITIONING:
        problems.append("POSITIONING must state the follow-up limit, never an open-ended 'until'")
    if f"{DEMO_MINUTES}-minute" not in DEMO_LINE or "Google Meet" not in DEMO_LINE:
        problems.append("DEMO_LINE must say the demo is 15 minutes over Google Meet")
    if not REACTIVATION_SOLD:
        for line in PLAN_LINES + (PLAN_SUMMARY, SETUP_ANSWER, WEBSITE_ANSWER):
            low = line.lower()
            if "remind" in low or "reactivat" in low or "book again" in low:
                problems.append(f"reminders to past customers are off public pricing (REACTIVATION_SOLD): {line!r}")
    if set(APP_LINES_PENDING_REMOVAL) & set(PLAN_LINES):
        problems.append("a line pending removal from the app is still a site plan line")
    old_number = ("30 days", "stays with", "release", "port", "transfer", "own the number", "keep the number", "yours to keep")
    for line in (NUMBER_LINE, NUMBER_FORWARD_LINE, NUMBER_ANSWER, NUMBER_EXIT_ANSWER) + TERMS_NUMBER_SECTION:
        low = line.lower().replace("stays with your current provider", "")
        hits = [w for w in old_number if w in low]
        if hits:
            problems.append(f"old business-number wording {hits} (Matt's decision, 2026-12-22): {line!r}")
    for line in PLAN_LINES + (TRIAL_LINE, CARD_LINE, CANCEL_LINE, GST_LINE) + shared:
        low = f" {line.lower()} "
        hits = [w for w in banned if w in low.replace("northern peak systems", "")]
        if hits:
            problems.append(f"customer copy uses {hits}: {line!r}")
    return problems


if __name__ == "__main__":
    print(f"{PLAN_LABEL}: {MONTHLY_LINE} or {ANNUAL_LINE} ({ANNUAL_NOTE}), {CURRENCY}")
    print(f"Trial: {TRIAL_LINE}")
    print(f"Follow-ups: {FOLLOWUP_LINE} (days {FOLLOWUP_DAYS})")
    print(f"Demo: {DEMO_LINE}")
    print(f"Reminders to past customers sold: {REACTIVATION_SOLD}")
    print("Plan lines:")
    for line in PLAN_LINES:
        print(f"  - {line}")
    print(f"App: {APP_URL}  sign-up: {APP_SIGNUP_URL or 'closed'}  book: {BOOK_URL} ({BOOK_LABEL})")
    issues = self_test()
    for p in issues:
        print(f"FAIL {p}")
    print("self-test:", "FAIL" if issues else "ok")
    raise SystemExit(1 if issues else 0)
