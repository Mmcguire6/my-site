# -*- coding: utf-8 -*-
"""Generate /trades/plumbing as an outcome-led landing page for Canadian owner-operator plumbers (2026-12-05).

Run from the my-site directory:  python gen_plumbing.py
Writes trades/plumbing.html in the HOMEPAGE design system: the page CSS is index.html's main <style>
block, read at build time, and the four demo scenes (missed call, estimate follow-up, Google review,
past customers) are the homepage's own cv-stage mockups, extracted from index.html at build time and
re-skinned for a fictional "Flow Right Plumbing" with count-asserted text replacements. The homepage
demo script is copied too, so the scenes animate the same way. Header, mobile menu and footer come
from index.html via sync_nav.apply_nav().

Copy rules (Matt, 2026-12-05): sell the outcome, not the mechanics. Every section answers "what do I
get?". No CASL, STOP, consent, data storage, keywords, pipelines, stages or workflows in the body;
compliance lives in ONE FAQ answer of two sentences that links /privacy. No trial, no guarantee, no
invented numbers or results. Plumbing examples only: burst pipes, water heaters, drains, sump pumps.
Facts: $297/month, no setup fee, no contract, cancel any time, CAD; new local number that rings
straight through (the existing number keeps working); live within 7-10 days of completing setup;
replies alert the owner's phone; the text can ask whether the call is an emergency.

hvac and electrical keep gen_trades.py; plumbing was removed from its TRADES list.
After running this: python sync_nav.py, python -c "import gen_locations as g; g.build_sitemap()",
python gen_md.py.
"""
from __future__ import annotations
import html as H
import json
import re
from pathlib import Path
from sync_nav import apply_nav

ROOT = Path(__file__).parent
INDEX = ROOT / "index.html"
OUT = ROOT / "trades" / "plumbing.html"
SITE = "https://northernpeaksystems.ca"
URL = f"{SITE}/trades/plumbing"

TITLE = "More Booked Jobs for Canadian Plumbers | The Peak System"
DESC = ("Miss the call, keep the customer. The Peak System texts back the calls you miss and follows up on the quotes "
        "you send, so customers wait for you instead of calling the next plumber. $297 a month, no contract.")
BIZ = "Flow Right Plumbing"
NOTE = "Demo content &bull; Not a real customer"

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
PILLAR_ICONS = {
    "capture": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.4 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "convert": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/><path d="m9 15 2 2 4-4"/>',
    "retain": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "book": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
}

# ---------------------------------------------------------------- copy

HERO_H1 = 'Miss the call. <span class="l2"><em>Keep the customer.</em></span>'
HERO_SUB = ("The Peak System texts back the calls you miss and follows up on the quotes you send, so customers wait for "
            "you instead of calling the next plumber.")
PILLARS = [
    ("capture", "Capture", "Every missed call texted back in seconds"),
    ("convert", "Convert", "Every quote followed up until they answer"),
    ("retain", "Retain", "Every finished job asks for a Google review"),
    ("book", "Book", "Homeowners pick a time on your calendar"),
]
BAND_JOBS = ["Burst pipes", "Water heaters", "Drains", "Sump pumps"]

SECTIONS = [  # (id, light?, eyebrow, h2 html, paragraph html, stage id or None)
    ("missed-calls", True, "Missed calls", 'Every missed call <span class="gold">gets an answer.</span>',
     "A homeowner with a burst pipe doesn&rsquo;t leave a voicemail. They call the next plumber. With The Peak System "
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
]

GO_HOME_H2 = 'Finish the job, <span class="gold">go home.</span>'
GO_HOME_P = ("No callbacks from the truck. No quotes to chase at the kitchen table. Every call, text and booking is in one "
             "place when you want it, and handled when you don&rsquo;t.")

PRICE_H2 = '$297 a month. <span class="gold">One water heater job pays for months of it.</span>'
PRICE_LEDE = "No per-call fees. No setup fee. No contract. One flat price for the whole system, in Canadian dollars."
PRICE_CHECKS = ["Missed calls texted back in seconds", "Quotes followed up until they answer",
                "A review request after every job", "Past customers hear from you again",
                "Your website, hosted and cared for"]
PRICE_SUB = "Missed-call text-back, estimate follow-up, review requests and past-customer reactivation, plus the website."

FAQS = [
    ("Do I need a new phone number?",
     "No. You keep your existing number. We add a local number that rings straight to your phone, and that&rsquo;s the "
     "one that texts people back when you miss a call. Put it on your website, your trucks and your Google listing."),
    ("What happens when it&rsquo;s a real emergency?",
     "A text-back isn&rsquo;t a live answer, so the caller is waiting on you. The text can ask whether it&rsquo;s an "
     "emergency, and their reply comes straight to your phone so you can call them back first. Anyone who smells gas "
     "should call the gas utility or 911 before anything else."),
    ("Is this legal in Canada?",
     "Yes. Every text names your business and stops the moment the customer asks, and texts only go to people who have "
     "called or hired you; the details are in our <a href=\"../privacy.html\">privacy policy</a>."),
    ("How long until I&rsquo;m live?",
     "Most plumbers are live within 7&ndash;10 days of completing setup. You fill in one form, we build the website and "
     "set everything up, then walk you through it on a short call."),
    ("Does it work with my answering service?",
     "Yes, plenty of plumbers run both: the service takes the live calls and the text-back catches the ones it misses. "
     "Here&rsquo;s how the two compare: <a href=\"../compare/answering-service-vs-missed-call-text-back.html\">answering "
     "service vs missed-call text-back</a>."),
]

CTA_H2 = 'See it text you back <span class="gold">on your own phone.</span>'
CTA_P = "A free demo over Google Meet. We&rsquo;ll answer your questions and tell you straight if it fits your shop."
CTA_MINI = ["Subscribe online in minutes", "We handle the setup", "Live 7&ndash;10 days after setup"]

# ---------------------------------------------------------------- demo re-skins (old, new, expected count)

ARIA = {
    "txd-mcr": f"Demo of a missed call: a call to {BIZ} is missed at 2:34 PM, a text goes back at 2:35 asking whether it is an "
               "emergency, the homeowner replies at 2:37 that they have had no hot water since the morning, and at 2:38 the lead is "
               "saved in your inbox, waiting for your call back.",
    "txd-efu": f"Demo of quote follow-up: Sarah Mitchell's $2,100 water heater swap quote is sent on Monday, October 12. Three days "
               "later a check-in text goes out, she replies that the quote looks good, and the job is booked.",
    "txd-rpx": f"Demo of a review request: a water heater swap invoice is paid and a review request text goes to Sarah "
               f"Mitchell. She taps Leave a Review, gives five stars on Google and posts it. The new review shows on the {BIZ} "
               "Google profile.",
    "txd-rtx": f"Demo of repeat work: Sarah Mitchell's finished sump pump job joins the reminder list. A spring check-in text goes "
               "to past customers on March 1, Sarah replies asking for April 9th, and the next reminders are lined up. A "
               "past-customers list shows who is active, reactivated or a repeat customer.",
}
NEUTRAL_BG = ["background:linear-gradient(135deg,#243b55,#4b7bb0)", "background:linear-gradient(135deg,#2f4858,#5b8a9c)",
              "background:linear-gradient(135deg,#3b3f5c,#6d7fbf)", "background:linear-gradient(135deg,#4a3f35,#9a8161)",
              "background:linear-gradient(135deg,#2c5364,#5fa8a8)"]
RESKIN = {
    "txd-mcr": [
        ("Summit Yard &amp; Landscape", BIZ, 5),
        ("Calgary, AB", "Edmonton, AB", 2),
        ("(403) 555-0187", "(780) 555-0142", 2),
        ('class="mcr-conv-av">SY<', 'class="mcr-conv-av">FR<', 1),
        ("Hi! Thanks for reaching out to", "Hi! Thanks for calling", 2),
        ("Sorry we missed your call. Are you looking to get a quote?",
         "Sorry we missed you. Is this an emergency? Reply here and we&rsquo;ll call you right back.", 2),
        ("Yes, that would be great! When could someone come take a look?",
         "No hot water since this morning. Not an emergency, but can someone come today?", 2),
        ("<b>Automated Text Sent</b>", "<b>Text Sent Back</b>", 1),
        ("<b>Opportunity Created</b>", "<b>Lead Captured</b>", 1),
        ("<span>Landscaping Estimate</span>", "<span>No hot water &bull; Wants someone today</span>", 1),
        ("Added to pipeline</em>", "Waiting for your call</em>", 1),
        ("<b>New Opportunity Added</b><span>Sarah Mitchell has been added to your pipeline.</span>",
         "<b>New Lead Captured</b><span>Sarah Mitchell replied: no hot water, wants someone today. Call her back.</span>", 1),
    ],
    "txd-efu": [
        ('<b class="efu-h">Opportunities</b>', '<b class="efu-h">Quotes</b>', 1),
        ("<span>Contact / Project</span><span>Estimate</span>", "<span>Customer / Job</span><span>Quote</span>", 1),
        ("<span>Stage</span><span>Last Activity</span>", "<span>Status</span><span>Last Activity</span>", 1),
        ("<small>Backyard Landscaping</small></span><span class=\"efu-amt\">$8,400</span>",
         "<small>Water Heater Swap</small></span><span class=\"efu-amt\">$2,100</span>", 1),
        ("<small>Deck &amp; Railing</small></span><span class=\"efu-amt\">$4,200</span>",
         "<small>Sump Pump &amp; Pit</small></span><span class=\"efu-amt\">$1,850</span>", 1),
        ("<small>Yard Renovation</small></span><span class=\"efu-amt\">$12,500</span>",
         "<small>Main Drain Repair</small></span><span class=\"efu-amt\">$3,400</span>", 1),
        ("<small>Retaining Wall</small></span><span class=\"efu-amt\">$6,800</span>",
         "<small>Bathroom Rough-In</small></span><span class=\"efu-amt\">$4,600</span>", 1),
        ("<small>Concrete Patio</small></span><span class=\"efu-amt\">$9,300</span>",
         "<small>Water Heater Replacement</small></span><span class=\"efu-amt\">$2,250</span>", 1),
        ("<span>New Estimate</span><b>8</b><em>$62,400</em>", "<span>New Quote</span><b>8</b><em>$19,400</em>", 1),
        ("<span>Awaiting Response</span><b>6</b><em>$48,900</em>", "<span>Awaiting Response</span><b>6</b><em>$13,900</em>", 1),
        ("<span>Follow-Up</span><b>4</b><em>$31,750</em>", "<span>Follow-Up</span><b>4</b><em>$8,750</em>", 1),
        ("<span>Estimate Accepted</span><b>5</b><em>$72,200</em>", "<span>Quote Accepted</span><b>5</b><em>$11,200</em>", 1),
        ("<span>Won</span><b>12</b><em>$186,300</em>", "<span>Booked</span><b>12</b><em>$27,300</em>", 1),
        ("Hi Sarah! Just checking in on the landscaping estimate we sent over. Do you have any questions or is there anything "
         "else you&rsquo;d like us to adjust?",
         "Hi Sarah! Just checking in on the water heater swap quote we sent over. Any questions, or anything you&rsquo;d like us to change?", 1),
        ("Hey! Sorry for the delay. The estimate looks good. Let&rsquo;s go ahead and book it.",
         "Sorry for the delay! The quote looks good. Let&rsquo;s book it.", 1),
        ("<b>Estimate Sent</b><small>Mon, Oct 12</small><p>Estimate emailed to Sarah Mitchell.</p>",
         "<b>Quote Sent</b><small>Mon, Oct 12</small><p>Water heater swap quote sent to Sarah Mitchell.</p>", 1),
        ("<p>Friendly text reminder sent automatically.</p>", "<p>A friendly check-in text goes out.</p>", 1),
        ("<p>&ldquo;The estimate looks good. Let&rsquo;s go ahead and book it.&rdquo;</p>",
         "<p>&ldquo;The quote looks good. Let&rsquo;s book it.&rdquo;</p>", 1),
        ("<b>Estimate Accepted</b><small class=\"efu-ok\">Added to pipeline</small><p>Job moved to won and ready for scheduling.</p>",
         "<b>Quote Accepted</b><small class=\"efu-ok\">Booked</small><p>Water heater swap booked for Thursday.</p>", 1),
        ("Estimate Accepted</em>", "Quote Accepted</em>", 1),
    ],
    "txd-rpx": [
        ("<b>Job Completed</b><span>Backyard Landscaping</span><small>Completed &bull; Jun 14</small>",
         "<b>Invoice Paid</b><span>Water heater swap</span><small>Paid &bull; Jun 14</small>", 1),
        ("Thanks again for choosing Summit Yard &amp; Landscape. If you have a moment, would you mind leaving us a quick review?",
         f"Thanks for choosing {BIZ}, and for settling the invoice so quickly. If you have a moment, would you mind leaving us a quick Google review?", 1),
        ("<b>Summit Yard &amp; Landscape</b><span class=\"rpx-rate\"><b>5.0</b><span class=\"rpx-stars\" aria-hidden=\"true\">"
         "&#9733;&#9733;&#9733;&#9733;&#9733;</span><em>(<span class=\"rpx-count\">127</span>)</em></span><small>Landscaping "
         "Contractor</small><small>Calgary, AB</small>",
         f"<b>{BIZ}</b><span class=\"rpx-rate\"><span class=\"rpx-stars\" aria-hidden=\"true\">&#9733;&#9733;&#9733;&#9733;&#9733;"
         "</span></span><small>Plumber</small><small>Edmonton, AB</small>", 1),
        ("Amazing work! The team was professional, on time, and our backyard looks incredible. Highly recommend Summit Yard &amp; Landscape!",
         f"Fast, friendly and tidy. New water heater in by noon. Highly recommend {BIZ}!", 1),
        ("<q>Amazing work! The team was professional, on time, and our backyard looks incredible.</q>",
         "<q>Fast, friendly and tidy. New water heater in by noon.</q>", 1),
        ("<span class=\"rpx-rate\"><b>5.0</b><span class=\"rpx-stars\" aria-hidden=\"true\">&#9733;&#9733;&#9733;&#9733;&#9733;</span>"
         "</span><small><b class=\"rpx-count\">127</b> Total Reviews</small>",
         "<span class=\"rpx-rate\"><span class=\"rpx-stars\" aria-hidden=\"true\">&#9733;&#9733;&#9733;&#9733;&#9733;</span></span>"
         "<small>New review posted</small>", 1),
        ("<div class=\"rpx-thumbs\"><i style=\"background-image:url(img/rpx-t1.webp)\"></i><i style=\"background-image:url(img/rpx-t2.webp)\">"
         "</i><i style=\"background-image:url(img/rpx-t3.webp)\"></i></div>", "", 1),
    ],
    "txd-rtx": [
        ("<b>Seasonal Reminder</b><small>Sent Mar 1 &bull; 120 past customers</small>",
         "<b>Spring Reminder</b><small>Sent Mar 1 &bull; Past sump pump customers</small>", 1),
        ("Landscaping</span><span>", "Sump pump</span><span>", 1),
        ("$8,400</span><span>", "$1,850</span><span>", 1),
        ("Summit Yard &amp; Landscape", BIZ, 1),
        ("Hi Sarah! Just a quick check-in as spring is around the corner. Now is a great time to book your annual yard cleanup and get "
         "your lawn ready for the season.<br><br>Would you like us to put you down for a date in April?",
         "Hi Sarah! Spring melt is a few weeks out. Want us to come check the sump pump we put in last spring before the water "
         "comes?<br><br>We have mornings open the week of April 7.", 1),
        ("Yes please! Can we do April 12th?", "Yes please! Can we do April 9th?", 1),
        ("<b>Spring Clean-Up</b><small>Mar 1 &bull; Sent", "<b>Sump Pump Check</b><small>Mar 1 &bull; Sent", 1),
        ("<b>Fall Prep</b><small>Sep 1 &bull; Scheduled</small>", "<b>Freeze-Up Reminder</b><small>Oct 1 &bull; Scheduled</small>", 1),
        ("<b>Snow Removal</b><small>Oct 15 &bull; Scheduled</small>", "<b>Drain Clean Reminder</b><small>Nov 15 &bull; Scheduled</small>", 1),
        ("Landscaping &bull; Jun 2025", "Sump pump &bull; Jun 2025", 1),
        ("Deck &bull; May 2025", "Water heater &bull; May 2025", 1),
        ("Yard Renovation &bull; Apr 2025", "Drain cleaning &bull; Apr 2025", 1),
        ("Retaining Wall &bull; Aug 2024", "Bathroom rough-in &bull; Aug 2024", 1),
        ("Concrete Patio &bull; Jun 2024", "Burst pipe repair &bull; Jun 2024", 1),
        ("<small>Customer added to retention flow</small>", "<small>Customer added to the reminder list</small>", 1),
        ("<small>Spring cleanup reminder sent</small>", "<small>Sump pump check reminder sent</small>", 1),
        ("<small>Books annual service</small>", "<small>Books the check</small>", 1),
        ("<small>Added to recurring reminder sequence</small>", "<small>Hears from you every season</small>", 1),
        ("background-image:url(img/rpx-yard.webp)", NEUTRAL_BG[0], 1),
        ("background-image:url(img/rpx-t1.webp)", NEUTRAL_BG[1], 1),
        ("background-image:url(img/rpx-t2.webp)", NEUTRAL_BG[2], 1),
        ("background-image:url(img/rpx-t3.webp)", NEUTRAL_BG[3], 1),
        ("background-image:url(img/wsx-house.webp)", NEUTRAL_BG[4], 1),
    ],
}
# the homepage demo script moves Sarah's quote between stage totals; keep the totals consistent with the plumbing figures
SCRIPT_RESKIN = [
    ("n:{await:[6,'$48,900'],fu:[4,'$31,750'],acc:[5,'$72,200']}", "n:{await:[6,'$13,900'],fu:[4,'$8,750'],acc:[5,'$11,200']}", 1),
    ("n:{await:[5,'$40,500'],fu:[5,'$40,150'],acc:[5,'$72,200']}", "n:{await:[5,'$11,800'],fu:[5,'$10,850'],acc:[5,'$11,200']}", 1),
    ("n:{await:[5,'$40,500'],fu:[4,'$31,750'],acc:[6,'$80,600']}", "n:{await:[5,'$11,800'],fu:[4,'$8,750'],acc:[6,'$13,300']}", 1),
    ("acc:{pill:'Estimate Accepted',cls:'green',act:'Accepted',when:'Just now'", "acc:{pill:'Quote Accepted',cls:'green',act:'Accepted',when:'Just now'", 1),
    ("await:{pill:'Awaiting Response',cls:'gold',act:'Estimate sent',when:'3 days ago'", "await:{pill:'Awaiting Response',cls:'gold',act:'Quote sent',when:'3 days ago'", 1),
]

EXTRA_CSS = """
/* plumbing landing page: centred copy block, demo photo slots without the landscaping imagery */
.pl-center{max-width:820px;margin:0 auto;text-align:center;}
.pl-center .lede{margin-left:auto;margin-right:auto;}
.pl-center .btn{margin-top:26px;}
.rpx-yard,.rtx-photo{background:url(../img/hero-plumbing-m.webp) center/cover no-repeat !important;}
.hv3-trades li svg{width:16px;height:16px;}
/* hero: the photo's dark cabinet covers only the left ~45%, so fade the left side so the headline never sits on the sink at wide widths */
.hero-v3 .hero-bg::after{background:linear-gradient(90deg,var(--bg) 0%,rgba(10,10,12,0.92) 34%,rgba(10,10,12,0.45) 58%,rgba(10,10,12,0.08) 78%,rgba(10,10,12,0) 100%),linear-gradient(180deg,rgba(10,10,12,0.35) 0%,rgba(10,10,12,0.6) 60%,var(--bg) 100%);}
.hv3-title{font-size:clamp(40px,5.6vw,96px);}
"""


# ---------------------------------------------------------------- extraction from index.html

def _balanced_div(src: str, start: int) -> str:
    """The <div ...>...</div> element starting at src[start], with nested divs balanced."""
    i, depth = start, 0
    for m in re.finditer(r"<div\b|</div>", src[start:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return src[start:start + m.end()]
    raise RuntimeError("unbalanced <div> in index.html")


def _stage(src: str, sid: str) -> str:
    m = re.search(r'<div class="cv-stage [a-z]+-stage" id="%s"' % sid, src)
    if not m:
        raise RuntimeError(f"stage {sid} not found in index.html")
    block = _balanced_div(src, m.start())
    block = re.sub(r'aria-label="[^"]*"', 'aria-label="%s"' % H.escape(ARIA[sid], quote=True), block, count=1)
    for old, new, n in RESKIN[sid]:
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


def _demo_script(src: str) -> str:
    m = re.search(r"<script>\n// demos:.*?</script>", src, re.S)
    if not m:
        raise RuntimeError("demo script not found in index.html")
    js = m.group(0)
    for old, new, n in SCRIPT_RESKIN:
        c = js.count(old)
        if c != n:
            raise RuntimeError(f"script: expected {n} of {old[:60]!r}, found {c}")
        js = js.replace(old, new)
    return js


# ---------------------------------------------------------------- page

def _plain(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _ld() -> str:
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": URL + "#service", "name": "The Peak System for Plumbers",
         "serviceType": "Missed Call Text-Back and Estimate Follow-Up",
         "audience": {"@type": "Audience", "audienceType": "Plumbing companies"},
         "description": _plain(DESC), "provider": {"@id": SITE + "/#org"},
         "areaServed": {"@type": "Country", "name": "Canada"}, "url": URL,
         "offers": {"@type": "Offer", "price": "297", "priceCurrency": "CAD",
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": "297", "priceCurrency": "CAD",
                                           "unitText": "month"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Trades", "item": SITE + "/#trades"},
            {"@type": "ListItem", "position": 3, "name": "Plumbers", "item": URL}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in FAQS]}
    return (f'<script type="application/ld+json">\n{json.dumps(graph, ensure_ascii=False, indent=2)}\n</script>\n'
            f'<script type="application/ld+json">\n{json.dumps(faq, ensure_ascii=False, indent=2)}\n</script>')


def _section(src: str, sid: str, light: bool, eyebrow: str, h2: str, p: str, stage: str) -> str:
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
                    {_stage(src, stage)}
                </div>
            </div>
        </div>
    </div>
</section>
"""


def page_html() -> str:
    src = INDEX.read_text(encoding="utf-8")
    pillars = "\n".join(
        f'                <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{PILLAR_ICONS[ic]}</svg><div><b>{b}</b><span>{s}</span></div></li>'
        for ic, b, s in PILLARS)
    band = "\n".join(f"                <li>{CHECK}{j}</li>" for j in BAND_JOBS)
    sections = "\n".join(_section(src, *s) for s in SECTIONS)
    checks = "\n".join(f"                    <li>{CHECK}{c}</li>" for c in PRICE_CHECKS)
    faqs = "\n".join(f"                <details>\n                    <summary>{q}</summary>\n                    <p>{a}</p>\n                </details>"
                     for q, a in FAQS)
    mini = "\n".join(f"            <span>{CHECK}{m}</span>" for m in CTA_MINI)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="../favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png?v=3">
<link rel="apple-touch-icon" href="../apple-touch-icon.png?v=3">

<title>{TITLE}</title>
<meta name="description" content="{H.escape(DESC, quote=True)}">

<meta property="og:type" content="website">
<link rel="canonical" href="{URL}">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{H.escape(DESC, quote=True)}">
<meta property="og:site_name" content="Northern Peak Systems">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">

{_ld()}

<style>
{_style(src)}
{EXTRA_CSS.strip()}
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
        <img src="../img/hero-plumbing.webp" srcset="../img/hero-plumbing-m.webp 960w, ../img/hero-plumbing.webp 1774w" sizes="100vw" alt="" fetchpriority="high" decoding="async" width="1774" height="887">
    </div>
    <div class="wrap">
        <div class="hv3-copy">
            <span class="eyebrow hv3-eyebrow">For Canadian plumbers</span>
            <h1 class="hv3-title">{HERO_H1}</h1>
            <p class="hv3-sub">{HERO_SUB}</p>
            <div class="hv3-actions">
                <a href="../book.html" class="btn btn-gold btn-tc" data-cta-loc="plumbing-hero">Book a Free Demo <span class="arr">&rarr;</span></a>
                <a href="../pricing.html#plans" class="btn btn-line btn-tc" data-cta-loc="plumbing-hero">See pricing</a>
            </div>
            <ul class="hv3-pillars">
{pillars}
            </ul>
        </div>
    </div>
    <div class="hv3-band">
        <div class="wrap hv3-band-inner">
            <p class="hv3-band-label">Built for <br>plumbing work like yours</p>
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
            <a href="../book.html" class="btn btn-gold" data-cta-loc="plumbing-go-home">Book a Free Demo <span class="arr">&rarr;</span></a>
        </div>
    </div>
</section>

<section class="sec reveal glow" id="pricing">
    <div class="wrap">
        <div class="price-grid">
            <div>
                <span class="eyebrow">Pricing</span>
                <h2 class="h-lg">{PRICE_H2}</h2>
                <p class="lede">{PRICE_LEDE}</p>
                <ul class="price-checks">
{checks}
                </ul>
                <p style="margin-top:22px;font-size:13.5px;color:var(--mist);">Just need the website? <b style="color:var(--white);font-weight:600;">$97/month</b>, website only. <a href="../pricing.html" style="color:var(--gold);">See pricing &rarr;</a></p>
            </div>
            <div class="price-card">
                <span class="plabel">The Peak System</span>
                <div class="price-num"><b>$297</b><span>/month</span></div>
                <p class="price-sub">{PRICE_SUB}</p>
                <a href="/api/checkout?plan=peak" class="btn btn-gold" data-cta-loc="plumbing-pricing">Get Started <span class="arr">&rarr;</span></a>
                <a href="../book.html" class="btn btn-line" data-cta-loc="plumbing-pricing">Book a Free Demo</a>
                <p class="pnote">Billed monthly in CAD &middot; No setup fee &middot; No contract</p>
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
{faqs}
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
            <a href="../book.html" class="btn btn-gold" data-cta-loc="plumbing-final">Book a Free Demo <span class="arr">&rarr;</span></a>
            <a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="plumbing-final">See pricing</a>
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
{_demo_script(src)}
</body>
</html>
"""


def main() -> None:
    html = apply_nav(page_html(), depth=1)
    body = html[html.find("<main"):html.find("</main>")]
    body_text = re.sub(r"<[^>]+>", " ", re.sub(r'aria-label="[^"]*"', "", body))
    faq_free = body_text[: body_text.find("Straight answers.")]  # everything above the FAQ
    banned = [w for w in ("CASL", "STOP", "DND", "consent", "data storage", "keyword", "pipeline", "workflow", "stage")
              if re.search(r"\b%s" % w, faq_free)]
    if banned:
        raise RuntimeError(f"banned mechanics words in the page body: {banned}")
    OUT.write_bytes(html.encode("utf-8"))
    print("wrote", OUT.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
