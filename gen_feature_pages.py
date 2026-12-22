# -*- coding: utf-8 -*-
"""Generate the three remaining feature pages on the lead-follow-up structure (UX sweep 5b, 2026-12-06):
/features/crm-and-booking (Lead Management), /features/review-automation (Reputation Management),
/features/marketing-campaigns (Customer Retention).

Run from the my-site directory:  python gen_feature_pages.py
The page CSS is the main <style> block of features/lead-follow-up.html (the fp-* kit), read at build time, plus the
blocks kept verbatim from the original pages in feature_blocks.py (Lead Management app cards, Reputation step row).
Header, mobile menu and footer come from index.html via sync_nav.apply_nav().

Structure (same as lead-follow-up and /features/website): hero → problem band → how it works → product view → FAQ →
photo CTA. All copy comes from the previous versions of these pages and from /faq; no new claims, no numbers that
aren't already on the site (the BrightLocal 68% line keeps its source). "Smart" is a banned word, so the old
"Smart Booking" card was "Online Booking"; since NPS Essentials (the one plan sold, Matt's decisions 2026-12-22)
has no online booking or calendar, that card is swapped at build time for the monthly report (CRM_CARDS below) and
no page claims booking. Prices, the plan name and the setup answer come from site_facts.py; page buttons say
"Book a free demo". After running this: python sync_nav.py.
"""
from __future__ import annotations
import html as H
import json
import re
from pathlib import Path
from sync_nav import apply_nav
import feature_blocks as blocks
import site_facts as F

ROOT = Path(__file__).parent
STYLE_SOURCE = ROOT / "features" / "lead-follow-up.html"
SITE = "https://northernpeaksystems.ca"

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
CHEV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>')
ICON = {
    "inbox": '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.5 5.1 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.5-6.9A2 2 0 0 0 16.8 4H7.2a2 2 0 0 0-1.7 1.1z"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13"/><path d="M3 6h.01M3 12h.01M3 18h.01"/>',
    "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.9 2z"/>',
    "bolt": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
    "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    "send": '<path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/>',
    "pointer": '<path d="M4 4l7 16 2-7 7-2z"/><path d="M13 13l6 6"/>',
    "pen": '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "refresh": '<path d="M21 12a9 9 0 1 1-2.6-6.4"/><path d="M21 3v6h-6"/>',
    "bell": '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/>',
}


def svg(name: str, w: str = "1.8") -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


# ---------------------------------------------------------------- shared FAQ answers (copied from /faq and the trade pages)

FAQ_LAUNCH = (F.SETUP_QUESTION, F.h(F.SETUP_ANSWER))
FAQ_SUPPORT = ("What kind of support do I get?",
               "Direct support from the people who set up your line and build your website &mdash; no call centres, no "
               "ticket queues. Reply to any of our emails or call us, and we answer as soon as we can.")
# Matches privacy.html (version 2.0): where the data is kept, the providers outside Canada, deletion after 90 days.
FAQ_SECURE = ("Is my data and client information secure?",
              "Yes. Your messages and customer details are stored in Canada (Montr&eacute;al), never sold, and never shared "
              "with another business; some providers we use, such as our phone and email providers, are in the United "
              "States. We delete your account&rsquo;s data 90 days after your plan ends, apart from records we must keep. "
              "The details are in our <a href=\"../privacy.html\">privacy policy</a>.")
# The review reminders as the app sends them (Reviews: "Sent. Reminders follow in 3 and 7 days unless they open the
# link."), used in the FAQ below and swapped into the kept step row at build time.
REV_REMINDER_OLD = "A friendly reminder follows over the next few weeks."
REV_REMINDER = "Two friendly reminders follow, 3 and 7 days later, unless they&rsquo;ve already opened the link."
FAQ_NUMBER = ("Do I need a new phone number?",
              "No. You keep your existing number. We add a local number that rings straight to your phone, and that&rsquo;s the "
              "one that texts people back when you miss a call. Put it on your website, your trucks and your Google listing.")
FAQ_LEGAL = ("Is this legal in Canada?",
             "Yes. Every text names your business and stops the moment the customer asks, and texts only go to people who have "
             "called or hired you; the details are in our <a href=\"../privacy.html\">privacy policy</a>.")
FAQ_WHAT = (f"What is {F.PLAN_LABEL}?",
            "It&rsquo;s missed-call text-back, quote follow-up, review requests and reminders to past customers, plus a "
            f"website built and looked after for you, in one plan for {F.MONTHLY_LINE}. Most businesses run these as separate "
            "apps that don&rsquo;t talk to each other; with us they&rsquo;re all in one place.")

# The Lead Management cards, kept verbatim from the original page except the "Online Booking" card (NPS Essentials has
# no online booking or calendar), which becomes the monthly report, and the "Automated Texts" title.
_BOOKING_CARD = '''<div class="cbt-mock" aria-hidden="true">
                    <div class="cbt-cal">
                        <span class="d">Mon 15</span><span class="d">Tue 16</span><span class="d">Wed 17</span>
                        <span class="ev" style="background:#c2903c;grid-column:1;">Roof Estimate 9:00 AM</span>
                        <span class="ev" style="background:#1a73e8;grid-column:2;">Kitchen Reno 11:00 AM</span>
                        <span class="ev" style="background:#1e8e3e;grid-column:3;">Furnace Install 2:00 PM</span>
                    </div>
                </div>
                <div><b class="t">Online Booking</b><p>Sync your calendar, book jobs, send reminders &mdash; automatically.</p></div>'''
_REPORT_CARD = '''<div class="cbt-mock cbt-pipe" aria-hidden="true">
                    <span class="h">This month</span>
                    <div><i style="background:#d2a24c;"></i>Calls<u>42</u></div>
                    <div><i style="background:#1a73e8;"></i>Quotes sent<u>11</u></div>
                    <div><i style="background:#1e8e3e;"></i>New reviews<u>6</u></div>
                </div>
                <div><b class="t">Monthly Report</b><p>Your calls, quotes and reviews in one report, every month.</p></div>'''


def _swap(html: str, old: str, new: str) -> str:
    if html.count(old) != 1:
        raise RuntimeError(f"expected one {old[:60]!r} in feature_blocks")
    return html.replace(old, new)


CRM_CARDS = _swap(_swap(blocks.CRM_CARDS_HTML, _BOOKING_CARD, _REPORT_CARD),
                  '<b class="t">Automated Texts</b>', '<b class="t">Follow-Up Texts</b>')
# The app has no "pipeline" page: a lead's stage (New lead, Quote sent, Booked, Job done) shows in the inbox and the list.
CRM_CARDS = _swap(_swap(CRM_CARDS, '<span class="h">Pipeline</span>', '<span class="h">Leads</span>'),
                  'See every lead, stage and opportunity in one clean pipeline.', 'See every lead and where it stands, in one clean list.')
# The Lead Management picture was redrawn 2026-12-22 from the homepage's lead dashboard (the old render showed a calendar,
# appointments and card payments, which NPS Essentials doesn't have); its alt text says what the new one shows.
CRM_HERO_IMG = _swap(blocks.CRM_HERO_IMG,
                     'alt="Example Northern Peak Systems dashboard on laptop and phone, shown with demo data &mdash; new leads, appointments, '
                     'revenue, reviews, pipeline, today&rsquo;s schedule, and recent activity in one app"',
                     'alt="Example NPS Essentials dashboard and inbox, shown with demo data: new leads, quotes sent, booked work and reviews '
                     'this week, where each lead stands, recent activity and what needs you next"')
REV_NOTE = _swap(blocks.REV_NOTE_HTML, ">Book a Demo ", f">{F.BOOK_LABEL} ")
# There is no bulk review send: past customers come over with you, and the owner asks any of them from the Reviews page.
PAST_REVIEWS = ("Bring them with you, and you can send any of them the same friendly request from your Reviews page, so your "
                "profile gets a head start.")
REV_NOTE = _swap(REV_NOTE, "<p>We&rsquo;ll send them the same friendly request, so your profile gets a head start.</p>", f"<p>{PAST_REVIEWS}</p>")
REV_STEPS = _swap(blocks.REV_STEPS_HTML, REV_REMINDER_OLD, REV_REMINDER)
# Essentials sends a request when the owner taps "Job done" in the inbox, or picks a customer on the Reviews page.
REV_STEPS = _swap(REV_STEPS, "Finish the job, then enter your customer&rsquo;s name and number and hit send. That&rsquo;s all you do &mdash; the system takes it from there.",
                  "Finish the job and tap Job done, or pick the customer and hit send. That&rsquo;s all you do &mdash; we take it from there.")

# ---------------------------------------------------------------- the pages

RETENTION_PHONE = """<div class="rt-stage" role="img" aria-label="Demo of a seasonal reminder: a text goes to past customers asking whether to book them in again this year, and two example replies land in the inbox.">
  <div class="fp-ph fp-ph-light rt-phone">
    <div class="fp-scr fp-scr-light">
      <i class="fp-island"></i>
      <div class="fp-status"><span>9:41</span><span class="fp-sb"><i class="fp-batt"></i></span></div>
      <div class="fp-ihead"><span class="fp-iback" aria-hidden="true">&lsaquo;</span><i>YB</i><b>Your Business</b><small>Seasonal campaign &middot; sent</small></div>
      <div class="fp-thread fp-ithread rt-thread">
        <div class="fp-b fp-b-in show">Hi Mike! Spring spots are filling up &mdash; want us to book you in again this year?</div>
        <p class="fp-t show">Mon 9:02 AM</p>
        <div class="fp-b fp-b-out show">Yes &mdash; book me in</div>
        <p class="fp-t fp-t-r show">Mon 9:40 AM</p>
        <div class="fp-b fp-b-in show">Great, you&rsquo;re on the list. We&rsquo;ll confirm a date this week.</div>
        <p class="fp-t show">Mon 9:41 AM</p>
      </div>
    </div>
  </div>
</div>"""

# One campaign under way, as the app's Get more work page reports it (Contacted, Replies, Booked against a target that
# stops the texting). The app sends past-customer texts when the owner asks; nothing is scheduled ahead or emailed.
RETENTION_LIST = """<div class="rt-list" role="img" aria-label="Demo of one campaign under way: 18 of 40 planned past customers texted so far, a few each day; 6 replies in the inbox; 3 of 5 jobs booked, and the texting stops at 5.">
  <div class="rt-row"><span class="rt-dot rt-on"></span><div><b>Contacted</b><small>18 of 40 planned &middot; a few each day</small></div><em>Under way</em></div>
  <div class="rt-row"><span class="rt-dot rt-on"></span><div><b>Replies</b><small>In your inbox as leads</small></div><em>6</em></div>
  <div class="rt-row"><span class="rt-dot"></span><div><b>Booked</b><small>Stops when you hit the target</small></div><em>3 of 5</em></div>
  <div class="rt-replies"><div class="rt-krow"><span>Mike T.</span><b>&ldquo;Yes &mdash; book me in&rdquo;</b></div><div class="rt-krow"><span>Dana W.</span><b>&ldquo;Anything open next week?&rdquo;</b></div><span class="rt-badge">{bell} Alerts sent to your phone</span></div>
</div>""".replace("{bell}", svg("bell", "2"))

PAGES = [
    {
        "slug": "crm-and-booking", "cta_loc": "feature",
        "title": "Lead Management | Northern Peak Systems",
        "desc": ("Every call, text and form in one inbox, with every lead and quote followed up until the customer replies. "
                 f"Part of {F.PLAN_LABEL}, {F.MONTHLY_LINE}."),
        "kick": "Lead Management", "ld_name": "Lead Management", "ld_type": "Lead management and one inbox for home service businesses",
        "h1": 'Every lead, call&nbsp;and text <span class="gold">in one app.</span>',
        "sub": "Leads, calls, texts, quotes, reviews and follow-ups run from one app &mdash; so nothing slips through the cracks.",
        "pills": ["All-in-one platform", "No more tool-hopping", "Built for home service businesses"],
        "hero_art": CRM_HERO_IMG, "hero_note": "Example dashboard &bull; Demo data",
        "problem_kick": "Why it matters", "problem_h2": "How do I keep track of every lead?",
        "problem_p": ("Every call, text and form lands in one list in the app, so there&rsquo;s no more chasing leads across texts, "
                      "voicemail and email. Juggling missed calls, website forms and a phone full of texts? They all come to one "
                      "place, so you stay focused on the work."),
        "problem": [("inbox", "Calls, texts and forms in one inbox", "Every way a customer reaches you lands in the same place."),
                    ("list", "Every lead has a next step", "See every lead, stage and opportunity in one clean list."),
                    ("users", "Bring your customers with you", "Your past customers and open quotes come with you, so the list starts full.")],
        "how_h2": "How leads get into your list.", "how_p": "From the first call to the review after the job, every step is in the app.",
        "steps": [("phone", "Someone reaches out", "Call, text, form, or message comes in."),
                  ("bolt", "Captured instantly", "Added to your list without lifting a finger."),
                  ("refresh", "Followed up", "Follow-up texts handle the chase until they reply."),
                  ("star", "Job done. Review earned.", "Keep your list full with happy customers.")],
        "product_kick": "One app. All the tools.", "product_h2": "What can I do in the app?",
        "product_p": "Example screens with demo data.", "product_html": CRM_CARDS, "product_dark": False, "product_cls": "cbt",
        "faqs": [FAQ_WHAT, FAQ_SECURE, FAQ_NUMBER, FAQ_LAUNCH, FAQ_SUPPORT],
        "faq_p": "The short version on the app and your data. For everything else, see <a href=\"../faq.html\">the FAQ</a>.",
        "cta_img": "../img/crm-booking-hero-bg.webp", "cta_kick": "Everything in one place",
        "cta_h2": 'See your leads <span class="gold">in one place.</span>',
        "cta_p": f"See how everything comes together in {F.PLAN_LABEL}. Book a free demo. Lead management is <a href=\"../pricing.html\">included in {F.PLAN_LABEL} at {F.MONTHLY_LINE}</a>.",
        "extra_css": blocks.CRM_CSS + "\n.cbt-grid{margin-top:clamp(28px,3vw,44px);}@media (min-width:1001px){.cbt .cbt-grid{grid-template-columns:repeat(2,1fr);}}",
    },
    {
        "slug": "review-automation", "cta_loc": "feature",
        "title": "Reputation Management | Northern Peak Systems",
        "desc": ("After every job, each customer gets the same friendly text with your Google review link, plus a reminder. More "
                 f"reviews, more trust. Part of {F.PLAN_LABEL}, {F.MONTHLY_LINE}."),
        "kick": "Reputation Management", "ld_name": "Reputation Management", "ld_type": "Google review requests for home service businesses",
        "h1": 'More reviews. <span class="gold">More trust.</span>',
        "sub": "Every completed job is another opportunity to build trust. Each customer gets a friendly text with your Google review link, automatically.",
        "pills": ["One request after every job", "Same request for everyone", "A friendly reminder if they forget"],
        "hero_art": blocks.REV_HERO_PICTURE, "hero_note": "Demo content &bull; Not real customer reviews",
        "problem_kick": "Why it matters", "problem_h2": "More reviews mean more calls.",
        "problem_p": ("A homeowner comparing three companies on Google picks the one people trust. Recent reviews are how they decide, "
                      "and most customers only leave one when they&rsquo;re asked."),
        "problem": [("users", "Customers trust reviews", "68% of consumers say they&rsquo;ll only use a business rated four stars or higher (<a href=\"https://www.brightlocal.com/research/local-consumer-review-survey/\" rel=\"noopener\" target=\"_blank\">BrightLocal, 2026</a>). Strong reviews show you&rsquo;re reliable."),
                    ("search", "Better visibility in Google", "A steady stream of recent reviews is one of the signals Google uses for local results, helping more nearby customers find you."),
                    ("trend", "More clicks, more calls", "Better visibility and strong reviews can mean more website visits, calls, quote requests, and messages.")],
        "how_h2": "One request after every job.", "how_p": "No chasing, no awkward asks. You start it with one tap &mdash; the reminders follow on their own.",
        "steps": None,  # the original four-step row with its mini mockups (feature_blocks.REV_STEPS_HTML), reminder line swapped
        "how_html": REV_STEPS + "\n" + REV_NOTE, "how_cls": " rvf",
        "product_kick": None,
        "faqs": [("Do customers have to leave a review?",
                  "No. Every customer gets the same request and the same Google link &mdash; no filtering, no screening. Anyone who&rsquo;d rather share feedback privately can simply reply to the text, and it comes straight to you."),
                 ("What if they forget?",
                  "Plenty of customers mean to leave a review &mdash; they just forget. " + REV_REMINDER),
                 ("What about my past customers?",
                  "If you already have a list of past customers, bring it with you. " + PAST_REVIEWS.replace("Bring them with you, and you", "You")),
                 FAQ_LEGAL, FAQ_LAUNCH],
        "faq_p": "The short version on review requests. For everything else, see <a href=\"../faq.html\">the FAQ</a>.",
        "cta_img": "../img/5star-bottomcta-bg.webp", "cta_kick": "Reviews on every job",
        "cta_h2": 'Build trust after <span class="gold">every job.</span>',
        "cta_p": f"Every customer gets asked, every time, automatically &mdash; so your Google profile keeps showing future customers why they can trust you. Review requests are <a href=\"../pricing.html\">included in {F.PLAN_LABEL} at {F.MONTHLY_LINE}</a>.",
        "extra_css": blocks.REV_CSS + "\n.rvf-row{margin-top:clamp(28px,3vw,44px);}\n.rvf-note{margin-top:clamp(24px,3vw,40px);}",
    },
    {
        "slug": "marketing-campaigns", "cta_loc": "feature",
        "title": "Customer Retention | Northern Peak Systems",
        # Copy follows the app's Get more work page (2026-12-22): the owner picks the work, when they have room, who hears
        # (past customers, quotes that never booked, or both; one town or all) and how many jobs; the text is written for
        # them, with one optional line of their own; texts go out a few at a time and stop at the target. Texted only.
        "desc": ("Tell your past customers you&rsquo;ve got room: we text the right ones, a few at a time, and stop when "
                 f"you&rsquo;re full. Part of {F.PLAN_LABEL}, {F.MONTHLY_LINE}."),
        "kick": "Customer Retention", "ld_name": "Customer Retention", "ld_type": "Past-customer reactivation campaigns for home service businesses",
        "h1": 'Your past customers are your <span class="gold">cheapest leads.</span>',
        "sub": "Tell your past customers you&rsquo;ve got room. We text the right ones, a few at a time, and stop when you&rsquo;re full.",
        "pills": ["You pick the work and the timing", "Texts written for you", "Replies land in your inbox"],
        "hero_art": RETENTION_PHONE, "hero_note": "Demo content &bull; Not a real customer",
        "problem_kick": "Why it matters", "problem_h2": "How do I get more repeat work from past customers?",
        "problem_p": ("Stay in touch with them. When you have room, pick the work you want and when you can do it, and the "
                      "customers who had that work done before hear from you first. Every past customer is a warm lead for "
                      "repeat work, but only if you stay in touch."),
        "problem": [("pen", "Written for you", "Pick the work you want and the text is written for you. Add a line of your own if you like."),
                    ("pointer", "You choose who hears", "Past customers, people who got a quote and never booked, or both, in every town or just one."),
                    ("bell", "Replies come to you", "Every response lands in your inbox and pings your phone, ready to book.")],
        "how_h2": "Ready whenever you want work.", "how_p": "We walk you through it during setup. After that, it&rsquo;s there whenever you have room.",
        "steps": [("send", "Say what you want", "The work you want, when you have room, and how many jobs you&rsquo;re after."),
                  ("pointer", "Tap Text my customers", "We text the right ones, a few at a time, and stop once that many jobs are booked."),
                  ("msg", "The replies come to you", "Every response lands in your inbox and pings your phone &mdash; ready to book.")],
        "product_kick": "Your campaign", "product_h2": "One campaign, and it stops when you&rsquo;re full.",
        "product_p": "Example campaign with demo data.", "product_html": RETENTION_LIST, "product_dark": True,
        "faqs": [("I don&rsquo;t have a customer list. Does this still help?",
                  "It gets more useful as your list grows. Every call and website inquiry adds a customer to your list from day "
                  "one, and we can bring over the customers you already have."),
                 ("Is this compliant with Canadian anti-spam rules?",
                  "We set campaigns up to message your own customers: every text names your business and links to its mailing address, and "
                  "anyone who replies STOP isn&rsquo;t texted again. We&rsquo;ll flag anything that wouldn&rsquo;t fly under CASL."),
                 ("Can I write the text myself?",
                  "You can add a line of your own, one short sentence with no links or deals, and the rest of the text is "
                  "written for you."),
                 FAQ_LAUNCH, FAQ_SUPPORT],
        "faq_p": "The short version on campaigns and your list. For everything else, see <a href=\"../faq.html\">the FAQ</a>.",
        "cta_img": "../img/custom-website-finalsection-bg.webp", "cta_kick": "Repeat work, without a sales call",
        "cta_h2": 'Turn your customer list <span class="gold">into repeat work.</span>',
        "cta_p": f"Book a free demo and we&rsquo;ll sketch your first campaign together. Reminders to past customers are <a href=\"../pricing.html\">included in {F.PLAN_LABEL} at {F.MONTHLY_LINE}</a>.",
        "extra_css": """
.rt-stage{position:relative;width:250px;height:520px;margin:0 auto;}
.rt-phone{left:0;top:0;}
.rt-thread,.rt-thread > *{opacity:1!important;transform:none!important;visibility:visible!important;}
.rt-list{max-width:560px;margin:clamp(28px,3vw,44px) auto 0;padding:18px 20px;border:1px solid rgba(255,255,255,0.1);border-radius:16px;background:#121216;font-size:14px;}
.rt-row{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid rgba(255,255,255,0.08);}
.rt-row b{display:block;color:#fff;font-weight:700;}
.rt-row small{display:block;color:#a9a49a;font-size:12.5px;margin-top:2px;}
.rt-row em{margin-left:auto;font-style:normal;font-size:12px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#d2a24c;}
.rt-dot{width:10px;height:10px;border-radius:50%;border:2px solid #d2a24c;flex:none;}
.rt-on{background:#d2a24c;}
.rt-replies{padding-top:14px;display:flex;flex-direction:column;gap:8px;}
.rt-krow{display:flex;justify-content:space-between;gap:12px;color:#cfc9bd;}
.rt-krow b{color:#fff;font-weight:600;}
.rt-badge{display:inline-flex;align-items:center;gap:8px;margin-top:6px;padding:7px 12px;border-radius:999px;background:rgba(210,162,76,0.14);color:#e6be6e;font-size:12.5px;font-weight:700;}
.rt-badge svg{width:14px;height:14px;}
""",
    },
]

EXTRA_CSS_ALL = """
/* feature pages on the lead-follow-up kit */
.fh-art picture,.fh-art img{display:block;width:100%;height:auto;}
.fh-art img{border-radius:16px;}
.fp-bens .fp-tile svg{width:22px;height:22px;}
.fp-bens p a,.fp-p a,.fp-head p a{color:var(--gold-deep);text-decoration:underline;text-underline-offset:3px;}
.fp-dark .fp-p a,.fp-cta .fp-p a{color:var(--gold);}
.fp-product-dark{background:#0a0a0c;color:#fff;}
.fp-product-dark .fp-head p{color:#cfc9bd;}
"""


def _style() -> str:
    src = STYLE_SOURCE.read_text(encoding="utf-8")
    return max(re.findall(r"<style>(.*?)</style>", src, re.S), key=len).strip()


def _plain(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _ld(p: dict, url: str) -> str:
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": p["ld_name"], "serviceType": p["ld_type"],
         "description": _plain(p["desc"]), "provider": {"@id": SITE + "/#org"},
         "areaServed": {"@type": "Country", "name": "Canada"}, "url": url,
         "offers": F.ld_offers()},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": F.PLAN_LABEL, "item": SITE + "/platform"},
            {"@type": "ListItem", "position": 3, "name": p["ld_name"], "item": url}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in p["faqs"]]}
    return (f'<script type="application/ld+json">\n{json.dumps(graph, ensure_ascii=False, indent=2)}\n</script>\n'
            f'<script type="application/ld+json">\n{json.dumps(faq, ensure_ascii=False, indent=2)}\n</script>')


def _how(p: dict) -> str:
    if p.get("how_html"):
        return p["how_html"]
    steps = "\n".join(f'            <li><span class="fp-step-ic">{svg(ic, "1.9")}</span><b>{b}</b><p>{t}</p></li>' for ic, b, t in p["steps"])
    return f'        <ol class="fp-steps">\n{steps}\n        </ol>'


def _product(p: dict) -> str:
    if not p.get("product_kick"):
        return ""
    cls = ("fp-product-dark fp-sec reveal" if p.get("product_dark") else "fp-cream fp-sec fp-sec-tight reveal") + (" " + p["product_cls"] if p.get("product_cls") else "")
    kick_cls = "fp-kick" if p.get("product_dark") else "fp-kick fp-kick-c"
    return f"""<section class="{cls}" id="product">
    <div class="wrap">
        <div class="fp-head">
            <span class="{kick_cls}">{p['product_kick']}</span>
            <h2 class="fp-h2">{p['product_h2']}</h2>
            <p>{p['product_p']}</p>
        </div>
{p['product_html']}
    </div>
</section>
"""


def page_html(p: dict) -> str:
    url = f"{SITE}/features/{p['slug']}"
    pills = "\n".join(f"                <li>{CHECK}{x}</li>" for x in p["pills"])
    problem = "\n".join(f'            <li><span class="fp-tile">{svg(ic)}</span><div><b>{b}</b><p>{t}</p></div></li>' for ic, b, t in p["problem"])
    faqs = "\n".join(f'            <details><summary>{q}{CHEV}</summary><p>{a}</p></details>' for q, a in p["faqs"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="../favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png?v=3">
<link rel="apple-touch-icon" href="../apple-touch-icon.png?v=3">

<title>{p['title']}</title>
<meta name="description" content="{H.escape(_plain(p['desc']), quote=True)}">

<meta property="og:type" content="website">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{H.escape(_plain(p['desc']), quote=True)}">
<meta property="og:site_name" content="Northern Peak Systems">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">

{_ld(p, url)}

<style>
{_style()}
{EXTRA_CSS_ALL.strip()}
{p['extra_css'].strip()}
</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CR8009ZP6T"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-CR8009ZP6T');</script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","wh3e6pv2u4");</script>
</head>
<body>

<header class="nav" data-nosnippet></header>
<div class="mnav" id="mnav"></div>

<main id="main">
<section class="fp-hero fp-hero-light" aria-labelledby="fp-title">
    <div class="wrap fp-hero-grid">
        <div class="fp-hero-copy">
            <span class="fp-kick">{p['kick']}</span>
            <h1 class="fp-h1" id="fp-title">{p['h1']}</h1>
            <p class="fp-sub">{p['sub']}</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold" data-cta-loc="feature-hero">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-ink" data-cta-loc="feature-hero">See pricing</a></div>
            <ul class="fp-pills">
{pills}
            </ul>
            <p class="fp-note">{p['hero_note']}</p>
        </div>
        <div class="fp-fit fh-art">
{p['hero_art']}
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="why">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">{p['problem_kick']}</span>
            <h2 class="fp-h2">{p['problem_h2']}</h2>
            <p>{p['problem_p']}</p>
        </div>
        <ul class="fp-bens">
{problem}
        </ul>
    </div>
</section>

<section class="fp-cream fp-sec fp-sec-tight reveal{p.get("how_cls", "")}" id="how-it-works">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">How it works</span>
            <h2 class="fp-h2">{p['how_h2']}</h2>
            <p>{p['how_p']}</p>
        </div>
{_how(p)}
    </div>
</section>

{_product(p)}
<section class="fp-dark fp-sec reveal" id="faq">
    <div class="wrap fp-faq">
        <div>
            <span class="fp-kick">Frequently asked questions</span>
            <h2 class="fp-h2">Got questions? <span class="gold">We&rsquo;ve got answers.</span></h2>
            <p class="fp-p">{p['faq_p']}</p>
        </div>
        <div class="fp-faq-list">
{faqs}
        </div>
    </div>
</section>

<section class="fp-cta reveal" style="--cta-img:url({p['cta_img']})">
    <div class="wrap">
        <div class="fp-cta-copy">
            <span class="fp-kick">{p['cta_kick']}</span>
            <h2 class="fp-h2">{p['cta_h2']}</h2>
            <p class="fp-p">{p['cta_p']}</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold fp-btn" data-cta-loc="feature-cta">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line fp-btn" data-cta-loc="feature-cta">See pricing</a></div>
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
</body>
</html>
"""


def main(only: str | None = None) -> None:
    for p in PAGES:
        if only and p["slug"] != only:
            continue
        html = apply_nav(page_html(p), depth=1)
        body = re.sub(r"<[^>]+>", " ", html[html.find("<main"):html.find("</main>")])
        for w in ("built free", "free website", "Summit", "smart", "AI-powered", "autopilot"):
            if re.search(r"\b" + re.escape(w) + r"\b", body, re.I if w != "smart" else 0):
                raise RuntimeError(f"{p['slug']}: forbidden copy on the page: {w!r}")
        if "Book a Free Demo" in body:
            raise RuntimeError(f"{p['slug']}: forbidden button label 'Book a Free Demo'")
        out = ROOT / "features" / f"{p['slug']}.html"
        out.write_bytes(html.encode("utf-8"))
        print("wrote", out.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
