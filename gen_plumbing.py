# -*- coding: utf-8 -*-
"""Generate the outcome-led trade landing pages: /trades/plumbing, /trades/hvac, /trades/electrical.

Run from the my-site directory:  python gen_plumbing.py
(The file keeps its original name; it started as the plumbing page on 2026-12-05 and became the
per-trade generator in the UX sweep, commit 5a, 2026-12-06. gen_trades.py now only writes /trades/.)

Each page is built in the HOMEPAGE design system: the page CSS is index.html's main <style> block,
read at build time, and the four demo scenes (missed call, estimate follow-up, Google review, past
customers) are the homepage's own cv-stage mockups, extracted from index.html at build time and
re-skinned for a fictional business per trade with count-asserted text replacements. The homepage
demo script is copied too, so the scenes animate the same way. Header, mobile menu and footer come
from index.html via sync_nav.apply_nav().

Copy rules (Matt, 2026-12-05): sell the outcome, not the mechanics. Every section answers "what do I
get?". No CASL, STOP, consent, data storage, keywords, pipelines, stages or workflows in the body;
compliance lives in ONE FAQ answer of two sentences that links /privacy. No trial, no guarantee, no
invented numbers or results. Trade-specific examples only (plumbing: burst pipes, water heaters,
drains, sump pumps; HVAC: furnaces, AC, heat pumps, maintenance; electrical: panels, EV chargers,
service calls, renovations). Facts (NPS Essentials, Matt's decisions 2026-12-22): every price, the plan
name, plan lines, the trial line and the setup answer come from site_facts.py; no setup fee, no
contract, cancel any time, CAD, no GST; new local number that rings straight through (the existing
number keeps working); no go-live time is promised; replies alert the owner's phone; the text can ask
whether the call is an emergency. Only "Book a free demo" (no sign-up link while
site_facts.APP_SIGNUP_URL is empty). Essentials has no online booking or invoices, so the copy and
the demo re-skins never claim them. Emergency wording: only gas smells point to the gas utility or 911 (plumbing, HVAC);
sparking, burning smells or downed lines point to the utility or 911 (electrical).

After running this: python gen_trades.py (the /trades index), python sync_nav.py,
python -c "import gen_locations as g; g.build_sitemap()", python gen_md.py.
"""
from __future__ import annotations
import html as H
import json
import re
from pathlib import Path
from sync_nav import apply_nav
import site_facts as F

ROOT = Path(__file__).parent
INDEX = ROOT / "index.html"
OUT_DIR = ROOT / "trades"
SITE = "https://northernpeaksystems.ca"

NOTE = "Demo content &bull; Not a real customer"

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
PILLAR_ICONS = {
    "capture": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.4 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "convert": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/><path d="m9 15 2 2 4-4"/>',
    "retain": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "book": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
}

# ---------------------------------------------------------------- shared copy (same on every trade page)

PILLARS = [
    ("capture", "Capture", "Every missed call texted back in seconds"),
    ("convert", "Convert", "Every quote followed up until they answer"),
    ("retain", "Retain", "Every finished job asks for a Google review"),
    ("book", "Repeat", "Past customers reminded to book again"),
]
GO_HOME_H2 = 'Finish the job, <span class="gold">go home.</span>'
GO_HOME_P = ("No callbacks from the truck. No quotes to chase at the kitchen table. Every call, text and quote is in one "
             "place when you want it, and handled when you don&rsquo;t.")
PRICE_LEDE = (f"No per-call fees. No setup fee. No contract. One flat price for everything in {F.PLAN_LABEL}, in Canadian "
              "dollars, with no GST added.")
PRICE_CHECKS = [F.APP_PLAN_LINES[0], F.APP_PLAN_LINES[1], F.APP_PLAN_LINES[2], F.APP_PLAN_LINES[4], F.WEBSITE_LINE]
PRICE_SUB = F.PLAN_SUMMARY
CTA_H2 = 'See it text you back <span class="gold">on your own phone.</span>'
CTA_P = "A free demo over Google Meet. We&rsquo;ll answer your questions and tell you straight if it fits your shop."
CTA_MINI = list(F.CTA_MINI)
BOOK = F.BOOK_LABEL  # every page button; the nav keeps its own "Book a Demo"
SIGNUP_SPOT = ("<!-- SIGN-UP SPOT: closed today. When site_facts.APP_SIGNUP_URL is set, a \"Sign up\" btn-gold to "
               "https://my.northernpeaksystems.ca/start?plan=essentials goes first, and the demo button becomes btn-line. -->")

FAQ_NUMBER = ("Do I need a new phone number?",
              "No. You keep your existing number. We add a local number that rings straight to your phone, and that&rsquo;s the "
              "one that texts people back when you miss a call. Put it on your website, your trucks and your Google listing.")
FAQ_LEGAL = ("Is this legal in Canada?",
             "Yes. Every text names your business and stops the moment the customer asks, and texts only go to people who have "
             "called or hired you; the details are in our <a href=\"../privacy.html\">privacy policy</a>.")
EMERGENCY_GAS = ("A text-back isn&rsquo;t a live answer, so the caller is waiting on you. The text can ask whether it&rsquo;s an "
                 "emergency, and their reply comes straight to your phone so you can call them back first. Anyone who smells gas "
                 "should call the gas utility or 911 before anything else.")
EMERGENCY_ELECTRICAL = ("A text-back isn&rsquo;t a live answer, so the caller is waiting on you. The text can ask whether it&rsquo;s an "
                        "emergency, and their reply comes straight to your phone so you can call them back first. Anyone who sees "
                        "sparking, smells burning or has a downed line should stay clear and call the utility or 911 before anything else.")


def _faqs(people: str, emergency: str) -> list[tuple[str, str]]:
    return [
        FAQ_NUMBER,
        ("What happens when it&rsquo;s a real emergency?", emergency),
        FAQ_LEGAL,
        (F.SETUP_QUESTION, F.h(F.SETUP_ANSWER)),
        ("Does it work with my answering service?",
         f"Yes, plenty of {people} run both: the service takes the live calls and the text-back catches the ones it misses. "
         "Here&rsquo;s how the two compare: <a href=\"../compare/answering-service-vs-missed-call-text-back.html\">answering "
         "service vs missed-call text-back</a>."),
    ]


NEUTRAL_BG = ["background:linear-gradient(135deg,#243b55,#4b7bb0)", "background:linear-gradient(135deg,#2f4858,#5b8a9c)",
              "background:linear-gradient(135deg,#3b3f5c,#6d7fbf)", "background:linear-gradient(135deg,#4a3f35,#9a8161)",
              "background:linear-gradient(135deg,#2c5364,#5fa8a8)"]


def _reskin(t: dict) -> dict:
    """The homepage demo re-skins for one trade: (old homepage text, new text, expected count). The old strings are the
    homepage's Summit Yard & Landscape demo and are the same for every trade; only the new strings differ."""
    biz, d = t["biz"], t["demo"]
    return {
        "txd-mcr": [
            ("Summit Yard &amp; Landscape", biz, 5),
            ("Calgary, AB", "Edmonton, AB", 2),
            ("(403) 555-0187", "(780) 555-0142", 2),
            ('class="mcr-conv-av">SY<', f'class="mcr-conv-av">{t["av"]}<', 1),
            ("Hi! Thanks for reaching out to", "Hi! Thanks for calling", 2),
            ("Sorry we missed your call. Are you looking to get a quote?",
             "Sorry we missed you. Is this an emergency? Reply here and we&rsquo;ll call you right back.", 2),
            ("Yes, that would be great! When could someone come take a look?", d["reply"], 2),
            ("<b>Automated Text Sent</b>", "<b>Text Sent Back</b>", 1),
            ("<b>Opportunity Created</b>", "<b>Lead Captured</b>", 1),
            ("<span>Landscaping Estimate</span>", f"<span>{d['lead']} &bull; Wants someone today</span>", 1),
            ("Added to pipeline</em>", "Waiting for your call</em>", 1),
            ("<b>New Opportunity Added</b><span>Sarah Mitchell has been added to your pipeline.</span>",
             f"<b>New Lead Captured</b><span>Sarah Mitchell replied: {d['lead_lc']}, wants someone today. Call her back.</span>", 1),
        ],
        "txd-efu": [
            ('<b class="efu-h">Opportunities</b>', '<b class="efu-h">Quotes</b>', 1),
            ("<span>Contact / Project</span><span>Estimate</span>", "<span>Customer / Job</span><span>Quote</span>", 1),
            ("<span>Stage</span><span>Last Activity</span>", "<span>Status</span><span>Last Activity</span>", 1),
            ("<small>Backyard Landscaping</small></span><span class=\"efu-amt\">$8,400</span>",
             f"<small>{d['jobs'][0][0]}</small></span><span class=\"efu-amt\">{d['jobs'][0][1]}</span>", 1),
            ("<small>Deck &amp; Railing</small></span><span class=\"efu-amt\">$4,200</span>",
             f"<small>{d['jobs'][1][0]}</small></span><span class=\"efu-amt\">{d['jobs'][1][1]}</span>", 1),
            ("<small>Yard Renovation</small></span><span class=\"efu-amt\">$12,500</span>",
             f"<small>{d['jobs'][2][0]}</small></span><span class=\"efu-amt\">{d['jobs'][2][1]}</span>", 1),
            ("<small>Retaining Wall</small></span><span class=\"efu-amt\">$6,800</span>",
             f"<small>{d['jobs'][3][0]}</small></span><span class=\"efu-amt\">{d['jobs'][3][1]}</span>", 1),
            ("<small>Concrete Patio</small></span><span class=\"efu-amt\">$9,300</span>",
             f"<small>{d['jobs'][4][0]}</small></span><span class=\"efu-amt\">{d['jobs'][4][1]}</span>", 1),
            ("<span>New Estimate</span><b>8</b><em>$62,400</em>", f"<span>New Quote</span><b>8</b><em>{d['totals'][0]}</em>", 1),
            ("<span>Awaiting Response</span><b>6</b><em>$48,900</em>", f"<span>Awaiting Response</span><b>6</b><em>{d['totals'][1]}</em>", 1),
            ("<span>Follow-Up</span><b>4</b><em>$31,750</em>", f"<span>Follow-Up</span><b>4</b><em>{d['totals'][2]}</em>", 1),
            ("<span>Estimate Accepted</span><b>5</b><em>$72,200</em>", f"<span>Quote Accepted</span><b>5</b><em>{d['totals'][3]}</em>", 1),
            ("<span>Won</span><b>12</b><em>$186,300</em>", f"<span>Booked</span><b>12</b><em>{d['totals'][4]}</em>", 1),
            ("Hi Sarah! Just checking in on the landscaping estimate we sent over. Do you have any questions or is there anything "
             "else you&rsquo;d like us to adjust?",
             f"Hi Sarah! Just checking in on the {d['quote']} quote we sent over. Any questions, or anything you&rsquo;d like us to change?", 1),
            ("Hey! Sorry for the delay. The estimate looks good. Let&rsquo;s go ahead and book it.",
             "Sorry for the delay! The quote looks good. Let&rsquo;s book it.", 1),
            ("<b>Estimate Sent</b><small>Mon, Oct 12</small><p>Estimate emailed to Sarah Mitchell.</p>",
             f"<b>Quote Sent</b><small>Mon, Oct 12</small><p>{d['quote_cap']} quote sent to Sarah Mitchell.</p>", 1),
            ("<p>Friendly text reminder sent automatically.</p>", "<p>A friendly check-in text goes out.</p>", 1),
            ("<p>&ldquo;The estimate looks good. Let&rsquo;s go ahead and book it.&rdquo;</p>",
             "<p>&ldquo;The quote looks good. Let&rsquo;s book it.&rdquo;</p>", 1),
            ("<b>Estimate Accepted</b><small class=\"efu-ok\">Added to pipeline</small><p>Job moved to won and ready for scheduling.</p>",
             f"<b>Quote Accepted</b><small class=\"efu-ok\">Booked</small><p>{d['quote_cap']} booked for Thursday.</p>", 1),
            ("Estimate Accepted</em>", "Quote Accepted</em>", 1),
        ],
        "txd-rpx": [
            ("<b>Job Completed</b><span>Backyard Landscaping</span><small>Completed &bull; Jun 14</small>",
             f"<b>Job Completed</b><span>{d['paid_job']}</span><small>Completed &bull; Jun 14</small>", 1),
            ("Thanks again for choosing Summit Yard &amp; Landscape. If you have a moment, would you mind leaving us a quick review?",
             f"Thanks again for choosing {biz}. If you have a moment, would you mind leaving us a quick Google review?", 1),
            ("<b>Summit Yard &amp; Landscape</b><span class=\"rpx-rate\"><b>5.0</b><span class=\"rpx-stars\" aria-hidden=\"true\">"
             "&#9733;&#9733;&#9733;&#9733;&#9733;</span><em>(<span class=\"rpx-count\">127</span>)</em></span><small>Landscaping "
             "Contractor</small><small>Calgary, AB</small>",
             f"<b>{biz}</b><span class=\"rpx-rate\"><span class=\"rpx-stars\" aria-hidden=\"true\">&#9733;&#9733;&#9733;&#9733;&#9733;"
             f"</span></span><small>{d['category']}</small><small>Edmonton, AB</small>", 1),
            ("Amazing work! The team was professional, on time, and our backyard looks incredible. Highly recommend Summit Yard &amp; Landscape!",
             f"{d['review']} Highly recommend {biz}!", 1),
            ("<q>Amazing work! The team was professional, on time, and our backyard looks incredible.</q>",
             f"<q>{d['review']}</q>", 1),
            ("<span class=\"rpx-rate\"><b>5.0</b><span class=\"rpx-stars\" aria-hidden=\"true\">&#9733;&#9733;&#9733;&#9733;&#9733;</span>"
             "</span><small><b class=\"rpx-count\">127</b> Total Reviews</small>",
             "<span class=\"rpx-rate\"><span class=\"rpx-stars\" aria-hidden=\"true\">&#9733;&#9733;&#9733;&#9733;&#9733;</span></span>"
             "<small>New review posted</small>", 1),
            ("<div class=\"rpx-thumbs\"><i style=\"background-image:url(img/rpx-t1.webp)\"></i><i style=\"background-image:url(img/rpx-t2.webp)\">"
             "</i><i style=\"background-image:url(img/rpx-t3.webp)\"></i></div>", "", 1),
        ],
        "txd-rtx": [
            ("<b>Seasonal Reminder</b><small>Sent Mar 1 &bull; 120 past customers</small>",
             f"<b>{d['reminder']}</b><small>Sent {d['reminder_sent']} &bull; {d['reminder_to']}</small>", 1),
            ("Landscaping</span><span>", f"{d['done_job']}</span><span>", 1),
            ("$8,400</span><span>", f"{d['done_amt']}</span><span>", 1),
            ("Summit Yard &amp; Landscape", biz, 1),
            ("Hi Sarah! Just a quick check-in as spring is around the corner. Now is a great time to book your annual yard cleanup and get "
             "your lawn ready for the season.<br><br>Would you like us to put you down for a date in April?",
             d["reminder_text"], 1),
            ("Yes please! Can we do April 12th?", d["reminder_reply"], 1),
            ("<b>Spring Clean-Up</b><small>Mar 1 &bull; Sent", f"<b>{d['sched'][0][0]}</b><small>{d['sched'][0][1]} &bull; Sent", 1),
            ("<b>Fall Prep</b><small>Sep 1 &bull; Scheduled</small>", f"<b>{d['sched'][1][0]}</b><small>{d['sched'][1][1]} &bull; Scheduled</small>", 1),
            ("<b>Snow Removal</b><small>Oct 15 &bull; Scheduled</small>", f"<b>{d['sched'][2][0]}</b><small>{d['sched'][2][1]} &bull; Scheduled</small>", 1),
            ("Landscaping &bull; Jun 2025", f"{d['past'][0]} &bull; Jun 2025", 1),
            ("Deck &bull; May 2025", f"{d['past'][1]} &bull; May 2025", 1),
            ("Yard Renovation &bull; Apr 2025", f"{d['past'][2]} &bull; Apr 2025", 1),
            ("Retaining Wall &bull; Aug 2024", f"{d['past'][3]} &bull; Aug 2024", 1),
            ("Concrete Patio &bull; Jun 2024", f"{d['past'][4]} &bull; Jun 2024", 1),
            ("<small>Customer added to retention flow</small>", "<small>Customer added to the reminder list</small>", 1),
            ("<small>Spring cleanup reminder sent</small>", f"<small>{d['reminder_small']}</small>", 1),
            ("<small>Books annual service</small>", f"<small>{d['books_small']}</small>", 1),
            ("<small>Added to recurring reminder sequence</small>", "<small>Hears from you every season</small>", 1),
            ("background-image:url(img/rpx-yard.webp)", NEUTRAL_BG[0], 1),
            ("background-image:url(img/rpx-t1.webp)", NEUTRAL_BG[1], 1),
            ("background-image:url(img/rpx-t2.webp)", NEUTRAL_BG[2], 1),
            ("background-image:url(img/rpx-t3.webp)", NEUTRAL_BG[3], 1),
            ("background-image:url(img/wsx-house.webp)", NEUTRAL_BG[4], 1),
        ],
    }


def _script_reskin(t: dict) -> list[tuple[str, str, int]]:
    """The homepage demo script moves Sarah's quote between stage totals; keep the totals consistent with the trade figures.
    s = (await, fu, acc) at rest, then with Sarah's quote moved from awaiting to follow-up, then from follow-up to accepted."""
    s = t["demo"]["script"]
    return [
        ("n:{await:[6,'$48,900'],fu:[4,'$31,750'],acc:[5,'$72,200']}", f"n:{{await:[6,'{s[0][0]}'],fu:[4,'{s[0][1]}'],acc:[5,'{s[0][2]}']}}", 1),
        ("n:{await:[5,'$40,500'],fu:[5,'$40,150'],acc:[5,'$72,200']}", f"n:{{await:[5,'{s[1][0]}'],fu:[5,'{s[1][1]}'],acc:[5,'{s[1][2]}']}}", 1),
        ("n:{await:[5,'$40,500'],fu:[4,'$31,750'],acc:[6,'$80,600']}", f"n:{{await:[5,'{s[2][0]}'],fu:[4,'{s[2][1]}'],acc:[6,'{s[2][2]}']}}", 1),
        ("acc:{pill:'Estimate Accepted',cls:'green',act:'Accepted',when:'Just now'", "acc:{pill:'Quote Accepted',cls:'green',act:'Accepted',when:'Just now'", 1),
        ("await:{pill:'Awaiting Response',cls:'gold',act:'Estimate sent',when:'3 days ago'", "await:{pill:'Awaiting Response',cls:'gold',act:'Quote sent',when:'3 days ago'", 1),
    ]


def _aria(t: dict) -> dict:
    biz, d = t["biz"], t["demo"]
    return {
        "txd-mcr": f"Demo of a missed call: a call to {biz} is missed at 2:34 PM, a text goes back at 2:35 asking whether it is an "
                   f"emergency, the homeowner replies at 2:37 that {d['aria_reply']}, and at 2:38 the lead is "
                   "saved in your inbox, waiting for your call back.",
        "txd-efu": f"Demo of quote follow-up: Sarah Mitchell's {d['jobs'][0][1]} {d['quote']} quote is sent on Monday, October 12. Three days "
                   "later a check-in text goes out, she replies that the quote looks good, and the job is booked.",
        "txd-rpx": f"Demo of a review request: {d['aria_paid']} job is finished and a review request text goes to Sarah "
                   f"Mitchell. She taps Leave a Review, gives five stars on Google and posts it. The new review shows on the {biz} "
                   "Google profile.",
        "txd-rtx": f"Demo of repeat work: Sarah Mitchell's finished {d['done_job_lc']} job joins the reminder list. {d['aria_reminder']} "
                   f"Sarah replies asking for {d['aria_reply_date']}, and the next reminders are lined up. A "
                   "past-customers list shows who is active, reactivated or a repeat customer.",
    }


def _extra_css(slug: str) -> str:
    return f"""
/* plumbing landing page: centred copy block, demo photo slots without the landscaping imagery */
.pl-center{{max-width:820px;margin:0 auto;text-align:center;}}
.pl-center .lede{{margin-left:auto;margin-right:auto;}}
.pl-center .btn{{margin-top:26px;}}
.rpx-yard,.rtx-photo{{background:url(../img/hero-{slug}-m.webp) center/cover no-repeat !important;}}
.hv3-trades li svg{{width:16px;height:16px;}}
/* hero: the photo's dark cabinet covers only the left ~45%, so fade the left side so the headline never sits on the sink at wide widths */
.hero-v3 .hero-bg::after{{background:linear-gradient(90deg,var(--bg) 0%,rgba(10,10,12,0.92) 34%,rgba(10,10,12,0.45) 58%,rgba(10,10,12,0.08) 78%,rgba(10,10,12,0) 100%),linear-gradient(180deg,rgba(10,10,12,0.35) 0%,rgba(10,10,12,0.6) 60%,var(--bg) 100%);}}
.hv3-title{{font-size:clamp(40px,5.6vw,96px);}}
"""


# ---------------------------------------------------------------- the trades

TRADES: list[dict] = [
    {
        "slug": "plumbing",
        "title": "More Booked Jobs for Canadian Plumbers | Northern Peak Systems",
        "desc": (f"Miss the call, keep the customer. {F.PLAN_LABEL} texts back the calls you miss and follows up on the quotes "
                 f"you send, so customers wait for you instead of calling the next plumber. {F.MONTHLY_LINE}, no contract."),
        "biz": "Flow Right Plumbing", "av": "FR",
        "eyebrow": "For Canadian plumbers", "band_label": "Built for <br>plumbing work like yours",
        "people": "plumbers", "ld_name": f"{F.PLAN_LABEL} for Plumbers", "audience": "Plumbing companies", "crumb": "Plumbers",
        "h1": 'Miss the call. <span class="l2"><em>Keep the customer.</em></span>',
        "sub": (f"{F.PLAN_LABEL} texts back the calls you miss and follows up on the quotes you send, so customers wait for "
                "you instead of calling the next plumber."),
        "band_jobs": ["Burst pipes", "Water heaters", "Drains", "Sump pumps"],
        "sections": [  # (id, light?, eyebrow, h2 html, paragraph html, stage id)
            ("missed-calls", True, "Missed calls", 'Every missed call <span class="gold">gets an answer.</span>',
             f"A homeowner with a burst pipe doesn&rsquo;t leave a voicemail. They call the next plumber. With {F.PLAN_LABEL} "
             "they hear from you in seconds, so they wait for your call instead.", "txd-mcr"),
            ("quotes", False, "Quotes", 'Forgotten quotes turn into <span class="gold">paid work.</span>',
             "The water heater quote you sent Tuesday doesn&rsquo;t go quiet. The customer hears from you until they say yes or no.",
             "txd-efu"),
            ("reviews", True, "Reviews", 'Your Google reviews <span class="gold">keep climbing.</span>',
             "Every finished job asks for a review. Drains, water heaters, sump pumps. You don&rsquo;t have to remember, and the "
             "next homeowner searching Google sees a plumber people trust.", "txd-rpx"),
            ("repeat-work", False, "Repeat work", 'Past customers <span class="gold">call you back.</span>',
             "The family whose sump pump you replaced last spring hears from you before the melt. Repeat work, without a sales call.",
             "txd-rtx"),
        ],
        "price_h2": f'{F.MONTHLY_LINE}. <span class="gold">One water heater job pays for months of it.</span>',
        "emergency": EMERGENCY_GAS,
        "demo": {
            "reply": "No hot water since this morning. Not an emergency, but can someone come today?",
            "lead": "No hot water", "lead_lc": "no hot water",
            "aria_reply": "they have had no hot water since the morning",
            "jobs": [("Water Heater Swap", "$2,100"), ("Sump Pump &amp; Pit", "$1,850"), ("Main Drain Repair", "$3,400"),
                     ("Bathroom Rough-In", "$4,600"), ("Water Heater Replacement", "$2,250")],
            "totals": ["$19,400", "$13,900", "$8,750", "$11,200", "$27,300"],
            "script": [("$13,900", "$8,750", "$11,200"), ("$11,800", "$10,850", "$11,200"), ("$11,800", "$8,750", "$13,300")],
            "quote": "water heater swap", "quote_cap": "Water heater swap",
            "paid_job": "Water heater swap", "aria_paid": "a water heater swap", "category": "Plumber",
            "review": "Fast, friendly and tidy. New water heater in by noon.",
            "reminder": "Spring Reminder", "reminder_sent": "Mar 1", "reminder_to": "Past sump pump customers",
            "done_job": "Sump pump", "done_job_lc": "sump pump", "done_amt": "$1,850",
            "reminder_text": ("Hi Sarah! Spring melt is a few weeks out. Want us to come check the sump pump we put in last spring before the water "
                              "comes?<br><br>We have mornings open the week of April 7."),
            "reminder_reply": "Yes please! Can we do April 9th?", "aria_reply_date": "April 9th",
            "aria_reminder": "A spring check-in text goes to past customers on March 1,",
            "sched": [("Sump Pump Check", "Mar 1"), ("Freeze-Up Reminder", "Oct 1"), ("Drain Clean Reminder", "Nov 15")],
            "past": ["Sump pump", "Water heater", "Drain cleaning", "Bathroom rough-in", "Burst pipe repair"],
            "reminder_small": "Sump pump check reminder sent", "books_small": "Books the check",
        },
    },
    {
        "slug": "hvac",
        "title": "More Booked Jobs for Canadian HVAC Companies | Northern Peak Systems",
        "desc": (f"The furnace quits at 2 a.m. and the homeowner still hears from you. {F.PLAN_LABEL} texts back the calls you miss "
                 "and follows up on the quotes you send, so customers wait for you instead of calling the next HVAC company. "
                 f"{F.MONTHLY_LINE}, no contract."),
        "biz": "Northstar Heating &amp; Cooling", "av": "NH",
        "eyebrow": "For Canadian HVAC companies", "band_label": "Built for <br>HVAC work like yours",
        "people": "HVAC companies", "ld_name": f"{F.PLAN_LABEL} for HVAC Companies", "audience": "HVAC companies", "crumb": "HVAC companies",
        "h1": 'The furnace quits at 2 a.m. <span class="l2"><em>They still hear from you.</em></span>',
        "sub": (f"{F.PLAN_LABEL} texts back the calls you miss and follows up on the quotes you send, so homeowners wait for "
                "you instead of calling the next HVAC company."),
        "band_jobs": ["Furnaces", "Air conditioning", "Heat pumps", "Maintenance plans"],
        "sections": [
            ("missed-calls", True, "Missed calls", 'Every missed call <span class="gold">gets an answer.</span>',
             "A homeowner with no heat in January doesn&rsquo;t leave a voicemail. They call the next HVAC company. With "
             f"{F.PLAN_LABEL} they hear from you in seconds, so they wait for your call instead.", "txd-mcr"),
            ("quotes", False, "Quotes", 'Forgotten quotes turn into <span class="gold">paid work.</span>',
             "The AC replacement quote you sent Tuesday doesn&rsquo;t go quiet. The customer hears from you until they say yes or no.",
             "txd-efu"),
            ("reviews", True, "Reviews", 'Your Google reviews <span class="gold">keep climbing.</span>',
             "Every finished job asks for a review. Furnaces, AC, heat pumps. You don&rsquo;t have to remember, and the next "
             "homeowner searching Google sees an HVAC company people trust.", "txd-rpx"),
            ("repeat-work", False, "Repeat work", 'Past customers <span class="gold">call you back.</span>',
             "The family whose furnace you installed last fall hears from you before the first frost. Repeat work, without a sales call.",
             "txd-rtx"),
        ],
        "price_h2": f'{F.MONTHLY_LINE}. <span class="gold">One AC install pays for months of it.</span>',
        "emergency": EMERGENCY_GAS,
        "demo": {
            "reply": "Furnace quit overnight and the house is at 12 degrees. Can someone come today?",
            "lead": "No heat", "lead_lc": "no heat",
            "aria_reply": "the furnace quit overnight and the house is at 12 degrees",
            "jobs": [("AC Replacement", "$6,800"), ("Furnace Replacement", "$5,900"), ("Heat Pump Install", "$9,400"),
                     ("Furnace Repair", "$640"), ("Duct Cleaning", "$480")],
            "totals": ["$38,200", "$29,800", "$18,600", "$24,900", "$61,300"],
            "script": [("$29,800", "$18,600", "$24,900"), ("$23,000", "$25,400", "$24,900"), ("$23,000", "$18,600", "$31,700")],
            "quote": "AC replacement", "quote_cap": "AC replacement",
            "paid_job": "AC install", "aria_paid": "an AC install", "category": "HVAC contractor",
            "review": "Cool air by dinner time. Clean, quick and fair.",
            "reminder": "Fall Reminder", "reminder_sent": "Sep 1", "reminder_to": "Past furnace customers",
            "done_job": "Furnace", "done_job_lc": "furnace", "done_amt": "$5,900",
            "reminder_text": ("Hi Sarah! First frost is a few weeks out. Want us to come tune up the furnace we put in last fall before the cold "
                              "comes?<br><br>We have mornings open the week of September 22."),
            "reminder_reply": "Yes please! Can we do September 24th?", "aria_reply_date": "September 24th",
            "aria_reminder": "A fall check-in text goes to past customers on September 1,",
            "sched": [("Furnace Tune-Up", "Sep 1"), ("Filter Reminder", "Nov 1"), ("AC Start-Up Reminder", "Apr 15")],
            "past": ["Furnace", "AC install", "Heat pump", "Duct cleaning", "Furnace repair"],
            "reminder_small": "Furnace tune-up reminder sent", "books_small": "Books the tune-up",
        },
    },
    {
        "slug": "electrical",
        "title": "More Booked Jobs for Canadian Electricians | Northern Peak Systems",
        "desc": (f"Miss the call, keep the job. {F.PLAN_LABEL} texts back the calls you miss and follows up on the quotes you send, "
                 f"so customers wait for you instead of calling the next electrician. {F.MONTHLY_LINE}, no contract."),
        "biz": "Bright Line Electric", "av": "BL",
        "eyebrow": "For Canadian electricians", "band_label": "Built for <br>electrical work like yours",
        "people": "electricians", "ld_name": f"{F.PLAN_LABEL} for Electricians", "audience": "Electrical contractors", "crumb": "Electricians",
        "h1": 'Miss the call. <span class="l2"><em>Keep the job.</em></span>',
        "sub": (f"{F.PLAN_LABEL} texts back the calls you miss and follows up on the quotes you send, so customers wait for "
                "you instead of calling the next electrician."),
        "band_jobs": ["Panel upgrades", "EV chargers", "Service calls", "Renovations"],
        "sections": [
            ("missed-calls", True, "Missed calls", 'Every missed call <span class="gold">gets an answer.</span>',
             "A homeowner with half the house dark doesn&rsquo;t leave a voicemail. They call the next electrician. With "
             f"{F.PLAN_LABEL} they hear from you in seconds, so they wait for your call instead.", "txd-mcr"),
            ("quotes", False, "Quotes", 'Forgotten quotes turn into <span class="gold">paid work.</span>',
             "The panel upgrade quote you sent Tuesday doesn&rsquo;t go quiet. The customer hears from you until they say yes or no.",
             "txd-efu"),
            ("reviews", True, "Reviews", 'Your Google reviews <span class="gold">keep climbing.</span>',
             "Every finished job asks for a review. Panels, EV chargers, service calls. You don&rsquo;t have to remember, and the "
             "next homeowner searching Google sees an electrician people trust.", "txd-rpx"),
            ("repeat-work", False, "Repeat work", 'Past customers <span class="gold">call you back.</span>',
             "The family whose EV charger you installed last spring hears from you when the annual check is due. Repeat work, "
             "without a sales call.", "txd-rtx"),
        ],
        "price_h2": f'{F.MONTHLY_LINE}. <span class="gold">One panel upgrade pays for months of it.</span>',
        "emergency": EMERGENCY_ELECTRICAL,
        "demo": {
            "reply": "Half the kitchen outlets are dead since last night. Not an emergency, but can someone come today?",
            "lead": "Dead outlets", "lead_lc": "dead outlets",
            "aria_reply": "half the kitchen outlets have been dead since last night",
            "jobs": [("Panel Upgrade", "$3,400"), ("EV Charger Install", "$1,900"), ("Lighting Retrofit", "$2,600"),
                     ("Hot Tub Circuit", "$1,250"), ("Basement Wiring", "$4,800")],
            "totals": ["$21,600", "$16,400", "$9,900", "$13,700", "$34,200"],
            "script": [("$16,400", "$9,900", "$13,700"), ("$13,000", "$13,300", "$13,700"), ("$13,000", "$9,900", "$17,100")],
            "quote": "panel upgrade", "quote_cap": "Panel upgrade",
            "paid_job": "Panel upgrade", "aria_paid": "a panel upgrade", "category": "Electrician",
            "review": "New panel in by noon, everything labelled.",
            "reminder": "Annual Reminder", "reminder_sent": "Mar 1", "reminder_to": "Past EV charger customers",
            "done_job": "EV charger", "done_job_lc": "EV charger", "done_amt": "$1,900",
            "reminder_text": ("Hi Sarah! It&rsquo;s been a year since we put in your EV charger. Want us to come do the annual check and make sure "
                              "it&rsquo;s running right?<br><br>We have mornings open the week of April 7."),
            "reminder_reply": "Yes please! Can we do April 9th?", "aria_reply_date": "April 9th",
            "aria_reminder": "An annual check-in text goes to past customers on March 1,",
            "sched": [("EV Charger Check", "Mar 1"), ("Panel Check Reminder", "Oct 1"), ("Outdoor Lighting Reminder", "Nov 15")],
            "past": ["EV charger", "Panel upgrade", "Lighting retrofit", "Hot tub circuit", "Basement wiring"],
            "reminder_small": "EV charger check reminder sent", "books_small": "Books the check",
        },
    },
]


# ---------------------------------------------------------------- extraction from index.html

def _balanced_div(src: str, start: int) -> str:
    """The <div ...>...</div> element starting at src[start], with nested divs balanced."""
    i, depth = start, 0
    for m in re.finditer(r"<div\b|</div>", src[start:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return src[start:start + m.end()]
    raise RuntimeError("unbalanced <div> in index.html")


def _stage(src: str, sid: str, aria: dict, reskin: dict) -> str:
    m = re.search(r'<div class="cv-stage [a-z]+-stage" id="%s"' % sid, src)
    if not m:
        raise RuntimeError(f"stage {sid} not found in index.html")
    block = _balanced_div(src, m.start())
    block = re.sub(r'aria-label="[^"]*"', 'aria-label="%s"' % H.escape(aria[sid], quote=True), block, count=1)
    for old, new, n in reskin[sid]:
        c = block.count(old)
        if c != n:
            raise RuntimeError(f"{sid}: expected {n} of {old[:70]!r}, found {c}")
        block = block.replace(old, new)
    text = re.sub(r"<[^>]+>", " ", block)
    leftovers = [w for w in ("Summit", "Landscap", "landscap", "backyard", "yard", "pipeline") if w in text]
    if leftovers:
        raise RuntimeError(f"{sid}: landscaping/mechanics text left over: {leftovers}")
    return block.replace('src="img/', 'src="../img/')


def _style(src: str) -> str:
    css = max(re.findall(r"<style>(.*?)</style>", src, re.S), key=len).strip()
    return css.replace("url('img/", "url('../img/").replace("url(img/", "url(../img/")


def _demo_script(src: str, script_reskin: list) -> str:
    m = re.search(r"<script>\n// demos:.*?</script>", src, re.S)
    if not m:
        raise RuntimeError("demo script not found in index.html")
    js = m.group(0)
    for old, new, n in script_reskin:
        c = js.count(old)
        if c != n:
            raise RuntimeError(f"script: expected {n} of {old[:60]!r}, found {c}")
        js = js.replace(old, new)
    return js


# ---------------------------------------------------------------- page

def _plain(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _ld(t: dict, url: str, faqs: list) -> str:
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": t["ld_name"],
         "serviceType": "Missed Call Text-Back and Estimate Follow-Up",
         "audience": {"@type": "Audience", "audienceType": t["audience"]},
         "description": _plain(t["desc"]), "provider": {"@id": SITE + "/#org"},
         "areaServed": {"@type": "Country", "name": "Canada"}, "url": url,
         "offers": F.ld_offers()},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Trades", "item": SITE + "/#trades"},
            {"@type": "ListItem", "position": 3, "name": t["crumb"], "item": url}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in faqs]}
    return (f'<script type="application/ld+json">\n{json.dumps(graph, ensure_ascii=False, indent=2)}\n</script>\n'
            f'<script type="application/ld+json">\n{json.dumps(faq, ensure_ascii=False, indent=2)}\n</script>')


def _section(src: str, aria: dict, reskin: dict, sid: str, light: bool, eyebrow: str, h2: str, p: str, stage: str) -> str:
    cls = "light sec reveal" if light else "sec reveal cv-dark"
    return f"""<section class="{cls}" id="{sid}">
    <div class="wrap cv-wrap">
        <div class="cv-grid">
            <div class="cv-copy">
                <span class="eyebrow cv-eyebrow">{eyebrow}</span>
                <h2 class="h-lg cv-title">{h2}</h2>
                <p class="lede">{p}</p>
                <p class="cv-note">{NOTE}</p>
            </div>
            <div class="cv-visual">
                <div class="cv-fit">
                    {_stage(src, stage, aria, reskin)}
                </div>
            </div>
        </div>
    </div>
</section>
"""


def page_html(t: dict) -> str:
    src = INDEX.read_text(encoding="utf-8")
    slug = t["slug"]
    url = f"{SITE}/trades/{slug}"
    faqs = _faqs(t["people"], t["emergency"])
    aria, reskin = _aria(t), _reskin(t)
    pillars = "\n".join(
        f'                <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{PILLAR_ICONS[ic]}</svg><div><b>{b}</b><span>{s}</span></div></li>'
        for ic, b, s in PILLARS)
    band = "\n".join(f"                <li>{CHECK}{j}</li>" for j in t["band_jobs"])
    sections = "\n".join(_section(src, aria, reskin, *s) for s in t["sections"])
    checks = "\n".join(f"                    <li>{CHECK}{F.h(c)}</li>" for c in PRICE_CHECKS)
    faq_html = "\n".join(f"                <details>\n                    <summary>{q}</summary>\n                    <p>{a}</p>\n                </details>"
                         for q, a in faqs)
    mini = "\n".join(f"            <span>{CHECK}{m}</span>" for m in CTA_MINI)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="../favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png?v=3">
<link rel="apple-touch-icon" href="../apple-touch-icon.png?v=3">

<title>{t['title']}</title>
<meta name="description" content="{H.escape(t['desc'], quote=True)}">

<meta property="og:type" content="website">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{H.escape(t['desc'], quote=True)}">
<meta property="og:site_name" content="Northern Peak Systems">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">

{_ld(t, url, faqs)}

<style>
{_style(src)}
{_extra_css(slug).strip()}
</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CR8009ZP6T"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-CR8009ZP6T');</script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","wh3e6pv2u4");</script>
</head>
<body>

<header class="nav" data-nosnippet></header>
<div class="mnav" id="mnav"></div>

<main>
<section class="hero hero-v3">
    <div class="hero-bg" aria-hidden="true">
        <img src="../img/hero-{slug}.webp" srcset="../img/hero-{slug}-m.webp 960w, ../img/hero-{slug}.webp 1774w" sizes="100vw" alt="" fetchpriority="high" decoding="async" width="1774" height="887">
    </div>
    <div class="wrap">
        <div class="hv3-copy">
            <span class="eyebrow hv3-eyebrow">{t['eyebrow']}</span>
            <h1 class="hv3-title">{t['h1']}</h1>
            <p class="hv3-sub">{t['sub']}</p>
            <div class="hv3-actions">
                <a href="../book.html" class="btn btn-gold" data-cta-loc="{slug}-hero">{BOOK} <span class="arr">&rarr;</span></a>
                <a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="{slug}-hero">See pricing</a>
            </div>
            <ul class="hv3-pillars">
{pillars}
            </ul>
        </div>
    </div>
    <div class="hv3-band">
        <div class="wrap hv3-band-inner">
            <p class="hv3-band-label">{t['band_label']}</p>
            <ul class="hv3-trades">
{band}
            </ul>
            <p class="hv3-band-tag">One flat monthly price.<br>No setup fee.</p>
        </div>
    </div>
</section>

{sections}
<section class="light sec reveal" id="go-home">
    <div class="wrap">
        <div class="pl-center">
            <span class="eyebrow">Your evenings</span>
            <h2 class="h-lg">{GO_HOME_H2}</h2>
            <p class="lede">{GO_HOME_P}</p>
            <a href="../book.html" class="btn btn-gold" data-cta-loc="{slug}-go-home">{BOOK} <span class="arr">&rarr;</span></a>
        </div>
    </div>
</section>

<section class="sec reveal glow" id="pricing">
    <div class="wrap">
        <div class="price-grid">
            <div>
                <span class="eyebrow">Pricing</span>
                <h2 class="h-lg">{t['price_h2']}</h2>
                <p class="lede">{PRICE_LEDE}</p>
                <ul class="price-checks">
{checks}
                </ul>
                <p style="margin-top:22px;font-size:13.5px;color:var(--mist);">Prefer yearly? <b style="color:var(--white);font-weight:600;">{F.ANNUAL_LINE}</b>, {F.ANNUAL_NOTE}. <a href="../pricing.html#plans" style="color:var(--gold);">See&nbsp;pricing&nbsp;&rarr;</a></p>
            </div>
            <div class="price-card">
                <span class="plabel">{F.PLAN_LABEL}</span>
                <div class="price-num"><b>{F.MONTHLY_PRICE_TEXT}</b><span>/month</span></div>
                <p class="price-sub">{F.h(PRICE_SUB)}</p>
                <p class="ptrial"><b>{F.TRIAL_LINE.split('. ', 1)[0]}.</b> {F.TRIAL_LINE.split('. ', 1)[1]}</p>
                {SIGNUP_SPOT}
                <a href="../book.html" class="btn btn-gold" data-cta-loc="{slug}-pricing">{BOOK} <span class="arr">&rarr;</span></a>
                <a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="{slug}-pricing">See pricing</a>
                <p class="pnote">{F.h(F.PRICE_NOTE)}</p>
            </div>
        </div>
    </div>
</section>

<section class="light sec reveal" id="faq">
    <div class="wrap">
        <div class="faq-grid">
            <div>
                <span class="eyebrow">Questions?</span>
                <h2 class="h-lg">Straight answers.</h2>
                <p class="lede">More in <a href="../faq.html">our FAQ</a>.</p>
            </div>
            <div class="faq-list">
{faq_html}
            </div>
        </div>
    </div>
</section>

<section class="fcta reveal">
    <div class="wrap">
        <span class="eyebrow">The next step</span>
        <h2>{CTA_H2}</h2>
        <p>{CTA_P}</p>
        <div class="fcta-actions">
            <a href="../book.html" class="btn btn-gold" data-cta-loc="{slug}-final">{BOOK} <span class="arr">&rarr;</span></a>
            <a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="{slug}-final">See pricing</a>
        </div>
        <div class="fcta-mini">
{mini}
        </div>
    </div>
</section>
</main>

<footer class="foot"></footer>

<script>
document.getElementById('yr').textContent=new Date().getFullYear();
var burger=document.getElementById('burger'),mnav=document.getElementById('mnav'),mclose=document.getElementById('mclose');
function openM(){{mnav.classList.add('open');mnav.removeAttribute('inert');burger.setAttribute('aria-expanded','true');document.body.style.overflow='hidden';}}
function closeM(){{mnav.classList.remove('open');mnav.setAttribute('inert','');burger.setAttribute('aria-expanded','false');document.body.style.overflow='';}}
burger.addEventListener('click',openM);
mclose.addEventListener('click',closeM);
mnav.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',closeM);}});
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{threshold:0.12}});
document.querySelectorAll('.reveal').forEach(function(el){{io.observe(el);}});
</script>
{_demo_script(src, _script_reskin(t))}
</body>
</html>
"""


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    for t in TRADES:
        html = apply_nav(page_html(t), depth=1)
        body = html[html.find("<main"):html.find("</main>")]
        body_text = re.sub(r"<[^>]+>", " ", re.sub(r'aria-label="[^"]*"', "", body))
        faq_free = body_text[: body_text.find("Straight answers.")]  # everything above the FAQ
        banned = [w for w in ("CASL", "STOP", "DND", "consent", "data storage", "keyword", "pipeline", "workflow", "stage")
                  if re.search(r"\b%s" % w, faq_free)]
        if banned:
            raise RuntimeError(f"{t['slug']}: banned mechanics words in the page body: {banned}")
        out = OUT_DIR / f"{t['slug']}.html"
        out.write_bytes(html.encode("utf-8"))
        print("wrote", out.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
