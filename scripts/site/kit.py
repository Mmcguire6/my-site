# -*- coding: utf-8 -*-
"""The shared pieces every page of the site is made from. Read README.md first; it shows each piece once.

Facts (prices, plans, provinces, trial words, shared answers) come from ../../site_facts.py and are never typed here
or in a page file. Addresses in a page file are written from the site's root ("features/estimates.html", "img/site/x.webp");
write() adds ../ on pages that sit in a folder.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent  # my-site
sys.path.insert(0, str(ROOT))
import site_facts as F  # noqa: E402

OUT = Path(os.environ.get("NPS_SITE_OUT") or ROOT)  # build.py --out DIR writes a trial copy somewhere else
SITE = F.SITE_URL + "/"
E = F.EXAMPLE
WARNINGS: list[str] = []

# Pages with a plain-text copy beside them (written by site_files.py); only these get the hidden link to it.
MD_PAGES = (
    "index", "pricing", "essentials", "solo", "how", "faq", "about", "contact", "locations", "features/missed-call-text-back",
    "features/lead-follow-up", "features/estimates", "features/crm-and-booking", "features/invoices", "trades/plumbing", "trades/hvac",
    "trades/electrical", "compare/answering-service-vs-missed-call-text-back", "blog/stop-losing-jobs-to-missed-calls",
    "blog/why-isnt-my-business-on-google-maps",
)

# ---------------------------------------------------------------- icons


def ic(d: str, w: float = 2) -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{d}</svg>')


CHEV = ic('<path d="m6 9 6 6 6-6"/>', 2.4)
BURGER = ic('<path d="M4 7h16M4 12h16M4 17h16"/>', 2.2)
X = ic('<path d="M5 5l14 14M19 5 5 19"/>', 2.2)
CHECK = ic('<path d="m4 12.5 5 5L20 6.5"/>', 2.4)
MARK = ic('<path d="m4 12.5 5 5L20 6.5"/>', 2.6)
NO = ic('<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>', 2)
PLUS = ic('<path d="M12 5v14M5 12h14"/>', 2.2)
BACK = ic('<path d="m15 5-7 7 7 7"/>', 2)
NEXT = ic('<path d="m9 5 7 7-7 7"/>', 2)
OKAY = ic('<circle cx="12" cy="12" r="9"/><path d="m8.5 12.3 2.5 2.5 4.7-5"/>', 2.2)
ARR = ic('<circle cx="12" cy="12" r="10"/><path d="M8 12h8M12.5 8.5 16 12l-3.5 3.5"/>', 1.7)
LOGIN = ic('<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><path d="m10 17 5-5-5-5"/><path d="M15 12H3"/>', 2.2)
LEAF = ('<svg class="leaf" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.6 9.9 5.7 7.4 '
        '4.500l1 5.400-3-2.800-.7 1.900-3.200-.500 1.200 3.200L1.200 12.600l5 4.300-.6 1.900 5.700-.8-.2 4.400h1.800l-.2-4.400 '
        '5.700.8-.6-1.900 5-4.300-1.500-.9 1.200-3.200-3.200.500-.7-1.900-3 2.800 1-5.400-2.500 1.200z"/></svg>')

IN = '<span class="in">In both plans</span>'  # the plan tags: on a step, a feature or a comparison, nowhere else
SOLO = '<span class="in in-solo">In NPS Solo</span>'

# ---------------------------------------------------------------- words into HTML


def esc(text: str) -> str:
    """Plain words into HTML (& < >)."""
    return html.escape(text, quote=False)


def attr(text: str) -> str:
    return html.escape(text, quote=True)


def plain(fragment: str) -> str:
    """HTML into plain words, for the hidden data."""
    return html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", "", fragment))).strip()


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", plain(text).lower()).strip("-")[:40].strip("-")


def with_name(title: str) -> str:
    """Adds " | Northern Peak Systems" when the whole stays within 65 characters."""
    full = f"{title} | {F.BRAND}"
    return full if len(full) <= 65 else title


# ---------------------------------------------------------------- buttons and links


def trial(loc: str, plan: str = "", look: str = "gold") -> str:
    """The gold button. To pricing#plans; with plan="essentials" or "solo" straight to sign-up (plan cards and the two
    plan pages only). While sign-up is closed it is the demo button instead. loc names the place for the click counter."""
    if not F.SIGNUP_OPEN:
        return demo(loc, look, always=True)
    return f'<a class="btn btn-{look}" href="{F.APP_SIGNUP_URL[plan] if plan else F.PRICING_URL}" data-cta-loc="{loc}">{F.TRIAL_LABEL}</a>'


def demo(loc: str, look: str = "line", always: bool = False) -> str:
    """The second button. It disappears while sign-up is closed, because the gold one is then the demo.
    always=True where the demo stands alone (no gold trial button beside it)."""
    if not F.SIGNUP_OPEN and not always:
        return ""
    return f'<a class="btn btn-{look}" href="{F.BOOK_PAGE}" data-cta-loc="{loc}">{F.DEMO_LABEL}</a>'


def link(words: str, to: str) -> str:
    return f'<a class="link" href="{to}">{words}</a>'


def small_print(extra: str = "") -> str:
    """The line that stands under every gold button."""
    return f'<p class="small">{esc(F.TRIAL_SMALL)}{" " + extra if extra else ""}</p>'


def both(loc: str, look: str = "gold", extra: str = "") -> str:
    """Trial and demo side by side, with the small line under them."""
    return f'<div class="acts">{trial(loc, look=look)}{demo(loc)}</div>{small_print(extra)}'


# ---------------------------------------------------------------- the menu, the phone menu and the footer

FEAT = [("Missed-call text-back", "NPS texts new callers back and sums up what they need.", "features/missed-call-text-back.html"),
        ("Quote follow-ups", "NPS checks in on your quotes, so you don't have to chase.", "features/lead-follow-up.html"),
        ("Google review requests", 'Tap "Job done" and your customer gets your Google link.', "features/review-automation.html"),
        ("Managed website", "We build it and look after it.", "features/website.html")]
SFEAT = [("Estimates and online approvals", "Your customer reads the price and says yes on their phone.", "features/estimates.html"),
         ("Scheduling and visit reminders", F.REMINDER_MENU, "features/crm-and-booking.html"),
         ("Invoices and payment tracking", "Send the invoice. See who still owes you.", "features/invoices.html"),
         ("Job profit", "What you billed, less your costs and your time.", "features/invoices.html#what-it-made")]
TRADES_MENU = [("Plumbing", "From the burst pipe to the paid invoice, with NPS Solo.", "trades/plumbing.html"),
               ("HVAC", "No heat gets marked urgent. The furnace quote gets followed up.", "trades/hvac.html"),
               ("Electrical", "With NPS Solo, they approve the panel upgrade on their phone.", "trades/electrical.html"),
               ("See all trades", "If your customers call you and you send the bill, it works for you too.", "trades/")]
GUIDES_MENU = [("How it starts", "A short list from you. We do the setup.", "how.html"),
               ("Articles", "Short reads for owners.", "blog/"),
               ("Questions", "Straight answers before you spend a dollar.", "faq.html"),
               ("Answering Service vs Text-Back", "A fair side-by-side for small trades businesses.",
                "compare/answering-service-vs-missed-call-text-back.html"),
               ("Where we work", f"Based in Edmonton, with both plans in {F.PROVINCE_COUNT}.", "locations.html")]
ABOUT_MENU = [("About us", "Who we are and why we built this.", "about.html"), ("Contact us", "Ask our team anything.", "contact.html")]
CITIES = [("Edmonton", "locations/edmonton.html"), ("St. Albert", "locations/st-albert.html"), ("Sherwood Park", "locations/sherwood-park.html"),
          ("Spruce Grove", "locations/spruce-grove.html"), ("Leduc", "locations/leduc.html")]


def _items(L) -> str:
    return "".join(f'<li><a href="{u}"><b>{html.escape(a)}</b><span>{esc(b)}</span></a></li>' for a, b, u in L)


def _links(L) -> str:
    return "".join(f'<li><a href="{u}">{html.escape(a)}</a></li>' for a, u in L)


def _names(L) -> list:
    return [(a, u) for a, _, u in L]


def _panel(name: str, inner: str) -> str:
    return f'<div class="dd"><button type="button" aria-expanded="false">{name} {CHEV}</button><div class="mega"><div class="wrap">{inner}</div></div></div>'


def _list_panel(head: str, text: str, L) -> str:
    return (f'<div class="mega-in mega-list"><div><p class="mega-h">{head}</p><p>{text}</p></div>'
            f'<ul>{_items(L)}</ul></div>')


def _whole(amount: int) -> str:
    return F.dollars(amount // 100)


_logo = 'class="brand-logo" width="1432" height="312"'
_row = lambda name, amount: f'<div class="app-row"><span>{name}</span><span>{F.cents(amount)}</span></div>'  # noqa: E731
PLANS_PANEL = f'''<div class="mega-in mega-plans">
<div>{IN}<ul>{_items(FEAT)}</ul><a class="link" href="essentials.html">Explore NPS Essentials, {F.MONTHLY_LINE}</a></div>
<div>{SOLO}<ul>{_items(SFEAT)}</ul><a class="link" href="solo.html">Explore NPS Solo, {F.SOLO_MONTHLY_LINE}</a></div>
<figure class="app app-card" aria-label="Example: a {_whole(E["billed"])} job with {_whole(E["left_after_costs"])} left after its costs. In NPS Solo." role="img" style="align-self:start"><div class="app-pad"><b style="font-size:16px">Job profit</b></div>
{_row("Invoiced, before tax", E["billed"])}{_row("Parts and permit", E["parts"])}{_row("Concrete, gravel and a saw blade", E["bought"])}{_row("Your time, 14 h", E["time"])}<div class="app-row" style="font-size:18px"><b>Left</b><b>{F.cents(E["left_after_costs"])}</b></div></figure></div>'''
HEADER = f'''<header class="nav" data-nosnippet>
<div class="wrap nav-inner">
<a href="/" class="brand" aria-label="Northern Peak Systems, home"><img src="img/nps-logo-white-notag.webp" alt="Northern Peak Systems" {_logo}></a>
<nav class="nav-links" aria-label="Main">
{_panel("What you get", PLANS_PANEL)}
{_panel("Trades", _list_panel("Built for the owner who still does the work.", "If you price the job, do the job and send the bill yourself, this was made for you.", TRADES_MENU))}
<a href="pricing.html">Pricing</a>
{_panel("Guides", _list_panel("Plain answers, no sales talk.", "Missed calls, quotes, Google Maps and websites.", GUIDES_MENU))}
{_panel("About us", _list_panel("Built for the businesses that build everything else.", F.POSITIONING, ABOUT_MENU))}
</nav>
<div class="nav-cta"><a class="plain" href="{F.APP_LOGIN_URL}">{LOGIN}Sign in</a><a class="btn btn-gold btn-sm" href="{F.BOOK_PAGE}" data-cta-loc="nav">{F.DEMO_LABEL}</a></div>
<a class="btn btn-gold btn-sm nav-start" href="{F.BOOK_PAGE}" data-cta-loc="nav">{F.DEMO_LABEL}</a>
<button class="burger" id="burger" type="button" aria-label="Open the menu" aria-expanded="false" aria-controls="mnav">{BURGER}</button>
</div>
</header>'''
MNAV = f'''<div class="mnav" id="mnav" role="dialog" aria-modal="true" aria-label="Menu" inert>
<div class="mnav-top"><img src="img/nps-logo-white-notag.webp" alt="" {_logo}><button class="burger" id="mclose" type="button" aria-label="Close the menu">{X}</button></div>
<nav aria-label="Menu">
{trial("mnav")}
{small_print()}
{demo("mnav")}
<h2>The plans</h2><ul>{_links([("NPS Essentials", "essentials.html"), ("NPS Solo", "solo.html"), ("Pricing", "pricing.html")])}</ul>
<h2>In both plans</h2><ul>{_links(_names(FEAT))}</ul>
<h2>In NPS Solo</h2><ul>{_links(_names(SFEAT))}</ul>
<h2>More</h2><ul>{_links([("Trades", "trades/"), ("How it starts", "how.html"), ("Guides", "blog/"), ("About us", "about.html"), ("Contact", "contact.html")])}<li><a class="signin" href="{F.APP_LOGIN_URL}">{LOGIN}Sign in</a></li></ul>
</nav></div>'''

# The click counter, on every page with the footer. The page's own places are named by data-cta-loc.
_e, _s = F.ESSENTIALS, F.SOLO
CLICKS = (HERE / "clicks.html").read_text(encoding="utf-8").strip()
for _k, _v in {"ESS_YEAR": _e["annual"], "ESS_MONTH": _e["monthly"], "SOLO_YEAR": _s["annual"], "SOLO_MONTH": _s["monthly"]}.items():
    CLICKS = CLICKS.replace(f"%{_k}%", str(_v))
# The visit counters (Google, Clarity), before </body> on every page.
COUNTERS = (HERE / "counters.html").read_text(encoding="utf-8").strip()

FOOT = f'''<footer class="foot"><div class="wrap">
<div class="foot-grid">
<div class="foot-brand"><img src="img/nps-logo-white-notag.webp" alt="Northern Peak Systems" {_logo} loading="lazy"><p class="foot-copy">{F.FOOTER_LINE}</p></div>
<nav aria-label="In both plans"><h2>In both plans</h2><ul>{_links([(f"NPS Essentials, {F.MONTHLY_LINE}", "essentials.html")] + _names(FEAT))}</ul></nav>
<nav aria-label="In NPS Solo"><h2>In NPS Solo</h2><ul>{_links([(f"NPS Solo, {F.SOLO_MONTHLY_LINE}", "solo.html")] + _names(SFEAT))}</ul></nav>
<nav aria-label="Company"><h2>Company</h2><ul>{_links([("About us", "about.html"), ("How it starts", "how.html"), ("Pricing", "pricing.html"), ("Guides", "blog/"), ("Contact", "contact.html")])}</ul></nav>
<nav aria-label="Help"><h2>Help</h2><ul>{_links([("Questions", "faq.html"), ("Where we work", "locations.html")])}<li><a href="{F.PHONE_HREF}"><span class="nb">Call {F.PHONE}</span></a></li>{_links([("Email us", "mailto:" + F.EMAIL), ("Sign in", F.APP_LOGIN_URL), (F.DEMO_LABEL, F.BOOK_PAGE)])}</ul></nav>
</div>
<div class="foot-end"><span>&copy; <span id="yr">2026</span> Northern Peak Systems. {F.BASED_LINE}</span><div><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div></div>
</div>
{CLICKS}
</footer>'''

# ---------------------------------------------------------------- pictures

BAR = '''<p class="bar" aria-hidden="true"><b>9:41</b><i></i><svg viewBox="0 0 46 12" fill="currentColor"><rect y="7" width="3" height="5" rx="1"/><rect x="4" y="5" width="3" height="7" rx="1"/><rect x="8" y="2.5" width="3" height="9.5" rx="1"/><rect x="12" width="3" height="12" rx="1"/><rect x="22" y="1" width="21" height="10.5" rx="3"/><rect x="44" y="4" width="1.8" height="4.5" rx=".9"/></svg></p>'''
EXAMPLE_LABEL = E["label"]


def website_pic(label: bool = True) -> str:
    """An example website we could build, on a laptop and a phone. One picture, see-through around the edges."""
    cap = '<figcaption class="small">Example, not a real business</figcaption>' if label else ""
    img = ('<img src="img/site/home-website.webp" alt="An example landscaping website on a laptop and on a phone: a stone patio with a fire pit, '
           'and a button to get a free estimate" loading="lazy">')
    return f'<figure class="site-pic">{img}{cap}</figure>' if label else img


def phone(img: str, alt: str, lazy: bool = False) -> str:
    """An app screen in a phone. The picture is img/site/<img>.webp, 720 x 1248."""
    return f'<div class="phone">{BAR}<img src="img/site/{img}.webp" alt="{attr(alt)}" width="720" height="1248"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}></div>'


def shot(img: str, alt: str, cls: str = "") -> str:
    """A piece of an app screen, on its own."""
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="img/site/{img}.webp" alt="{attr(alt)}" loading="lazy">'


def bubbles(L, label: str = "") -> str:
    """Still text messages. L: ("me", words) from the business, ("them", words) from the customer, ("when", words).
    Words are HTML. Copy a text from the app's own words (shots/app/words.md), never from memory."""
    cls = {"me": "msg me", "them": "msg", "when": "when"}
    cap = f'<figcaption class="small">{label}</figcaption>' if label else ""
    return f'<figure class="thread">{"".join(f"<p class={chr(34)}{cls[k]}{chr(34)}>{w}</p>" for k, w in L)}{cap}</figure>'


def photo(img: str, alt: str = "", over: str = "", pos: str = "50% 50%") -> str:
    """A photo card, with something on top of it when given (bubbles, an app piece). The owner's trade pictures are 552
    wide: use them here, never across the whole page."""
    return f'<div class="photo{" over" if over else ""}"><img src="img/{img}.webp" alt="{attr(alt)}" loading="lazy" style="object-position:{pos}">{over}</div>'


def pair(img: str, screen: str, pos: str = "30% 50%") -> str:
    """A photo card with a phone standing in front of it: page_top(pic=K.pair("site/trade-plumbing", K.phone(...))). For the
    owner's trade pictures, which are too small to fill a page top. pos: keep the face left of the phone."""
    return f'<div class="pair"><img src="img/{img}.webp" alt="" width="552" height="345" style="object-position:{pos}">{screen}</div>'


def days(L, cls: str = "") -> str:
    """Large day numbers, ruled off from one another: Day 2 | Day 5 | Day 10. The words beside it say the same."""
    return f'<p class="days{" " + cls if cls else ""}" aria-hidden="true">' + "".join(f"<span>Day <b>{d}</b></span>" for d in L) + "</p>"


# ---------------------------------------------------------------- lists


def ul(L) -> str:
    """Rows with a tick."""
    return "".join(f"<li>{MARK}<span>{x}</span></li>" for x in L)


def nots(L) -> str:
    """Rows with a minus sign."""
    return "".join(f"<li>{NO}<span>{x}</span></li>" for x in L)


def ticks(L) -> str:
    """The short points under a page's headline."""
    return f'<ul class="ticks">{"".join(f"<li>{MARK}<span>{x}</span></li>" for x in L)}</ul>'


def also(L) -> str:
    """Small items in two columns: (name, line)."""
    return '<ul class="also">' + "".join(f"<li>{MARK}<div><h3>{a}</h3><p>{b}</p></div></li>" for a, b in L) + "</ul>"


def names(L) -> str:
    """Names with a line each, ruled off from one another: (name, line)."""
    return '<ul class="names">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in L) + "</ul>"


def feats(L) -> str:
    """Cards with an app picture on top: (picture, name, line, address, link words). Two to four."""
    return f'<ul class="feats{"" if len(L) == 4 else f" n{len(L)}"}">' + "".join(
        f'<li class="feat"><figure>{pic}</figure><div><h3>{n}</h3><p>{line}</p><a class="link" href="{u}">{go}</a></div></li>'
        for pic, n, line, u, go in L) + "</ul>"


def steps(L) -> str:
    """Numbered steps: (heading, words). Three stand side by side; four or more run down the page on one line."""
    cls = "steps" if len(L) <= 3 else "steps down"
    return f'<ol class="{cls}">' + "".join(
        f'<li><i aria-hidden="true">{n}</i><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(L, 1)) + "</ol>"


def pic_steps(L) -> str:
    """One thing leading to the next, each with an app picture: (picture, heading, words)."""
    return '<ol class="chain">' + "".join(
        f'<li><figure>{pic}</figure><h3>{a}</h3>{f"<p>{b}</p>" if b else ""}</li>' for pic, a, b in L) + "</ol>"


def tile(head: str, words: str = "", *, fig: str = "", tag: str = "", go: str = "", tone: str = "white", cls: str = "", id: str = "") -> str:
    """One block of a mosaic. tone: white, gold, ink. Lay them out in your group's css (see .est-tiles)."""
    fig = fig if fig.startswith("<figure") or not fig else f"<figure>{fig}</figure>"
    return (f'<article class="tile {tone}{" " + cls if cls else ""}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="t">{tag}<h3>{head}</h3>'
            f'{f"<p>{words}</p>" if words else ""}{go}</div>{fig}</article>')


def _trade(name: str, to: str, img: str, pos: str = "50% 50%") -> str:
    return f'<li><a href="{to}"><img src="img/{img}.webp" alt="" loading="lazy" style="object-position:{pos}"><b>{name}</b>{ARR}</a></li>'


def trades_strip(id: str = "") -> str:
    """The dark strip of trade photos."""
    L = [("Plumbing", "trades/plumbing.html", "plumbing"), ("HVAC", "trades/hvac.html", "hvac"), ("Electrical", "trades/electrical.html", "electrical"),
         ("Roofing", "trades/", "roofing"), ("Landscaping", "trades/", "landscaping"), ("Painting", "trades/", "painting"),
         ("Concrete", "trades/", "concrete"), ("Carpentry", "trades/", "carpentry")]
    cards = "".join(_trade(n, u, "site/trade-" + i) for n, u, i in L) + _trade("See all trades", "trades/", "site/contractor", "50% 30%")
    return (f'<section class="tr"{f" id={chr(34)}{id}{chr(34)}" if id else ""} aria-label="Trades"><div class="tr-in"><button type="button" class="tr-go" data-go="-1" aria-label="Earlier trades" disabled>{BACK}</button><ul tabindex="-1">\n'
            f'{cards}\n</ul><button type="button" class="tr-go" data-go="1" aria-label="More trades">{NEXT}</button></div></section>')


# ---------------------------------------------------------------- sections


def section(head: str, body: str, *, tone: str = "", id: str = "", tag: str = "", lede: str = "", cls: str = "") -> str:
    """A plain section with a heading. tone: "" white, "grey", "gold", "dark". *Gold words* in a heading: <em>."""
    hid = "h-" + (id or slug(head))
    return (f'<section class="sec{" " + tone if tone else ""}{" " + cls if cls else ""}"{f" id={chr(34)}{id}{chr(34)}" if id else ""} aria-labelledby="{hid}"><div class="wrap">'
            f'{tag}<h2 id="{hid}">{head}</h2>{f"<p class={chr(34)}lede{chr(34)}>{lede}</p>" if lede else ""}{body}</div></section>')


def split(head: str, words: str, pic: str, *, tone: str = "", id: str = "", tag: str = "", flip: bool = False, cls: str = "") -> str:
    """Words on one side, a picture on the other. words is HTML under the heading; flip puts the picture first."""
    hid = "h-" + (id or slug(head))
    return (f'<section class="sec{" " + tone if tone else ""}{" " + cls if cls else ""}"{f" id={chr(34)}{id}{chr(34)}" if id else ""} aria-labelledby="{hid}"><div class="wrap split{" flip" if flip else ""}">'
            f'<div class="split-txt">{tag}<h2 id="{hid}">{head}</h2>{words}</div><div class="split-pic">{pic}</div></div></section>')


def prose(*paras: str) -> str:
    """Running text at a readable width."""
    return '<div class="prose">' + "".join(p if p.lstrip().startswith("<") and not re.match(r"\s*<(a|b|em|i|strong|span)\b", p) else f"<p>{p}</p>" for p in paras) + "</div>"


def page_top(h1: str, lede: str, *, kind: str = "", plan: str = "", points=(), acts: str = "", small: str = "", fine: str = "",
             pic: str = "", label: str = "", photo: str = "", pos: str = "50% 50%") -> str:
    """The dark top of an ordinary page, smaller than the homepage's. The breadcrumb goes in by itself (write(crumbs=...)).

    plan: "solo" or "both" prints the plan line, which also explains the letters NPS.
    pic:  phone(...), pair(...) or shot(...) on the right; label is the line under it.
    photo: a picture behind the right half, e.g. "site/hvac" (960 wide or more). On a phone it stands behind the app's phone.
    On a phone the picture comes straight after the buttons and their small line; the points and the plan line follow it."""
    who = {"": "", "solo": "In NPS Solo, from Northern Peak Systems (NPS)", "both": "In both plans from Northern Peak Systems (NPS)"}[plan]
    band = f' band" style="--ph:url(/img/{photo}.webp);--pp:{pos}' if photo and 'class="phone' in pic else ""
    fig = f'<figure class="sub-pic{band}">{pic}{f"<figcaption>{label}</figcaption>" if label else ""}</figure>' if pic else ""
    bg = f'<div class="sub-bg"><img src="img/{photo}.webp" alt="" style="object-position:{pos}" fetchpriority="high"></div>' if photo else ""
    return (f'<section class="sub{" with-pic" if pic else ""}{" with-photo" if photo else ""}">{bg}<div class="wrap sub-in"><div class="sub-txt"><!--crumbs-->'
            f'{f"<p class={chr(34)}kind{chr(34)}>{kind}</p>" if kind else ""}<h1>{h1}</h1><p class="lede">{lede}</p>'
            f'{ticks(points) if points else ""}{f"<div class={chr(34)}acts{chr(34)}>{acts}</div>" if acts else ""}'
            f'{f"<p class={chr(34)}small{chr(34)}>{small}</p>" if small else ""}{f"<p class={chr(34)}small fineprint{chr(34)}>{fine}</p>" if fine else ""}'
            f'{f"<p class={chr(34)}who-plan{chr(34)}>{who}</p>" if who else ""}</div>{fig}</div></section>')


def close(head: str, lede: str, loc: str, *, img: str = "electrician", alt: str = "", plan: str = "", acts: str = "", small: str = "", more: str = "", id: str = "") -> str:
    """The gold last section with a photo. Every page ends on it. Both buttons and the small line unless acts is given.
    img: electrician, contractor, hvac or hero-van-m fill their half; a trade-... picture stands in it as a card.
    Don't end a page on the photo it opened with."""
    size = {"electrician": (960, 1443), "contractor": (960, 640), "hvac": (960, 640), "hero-van-m": (1223, 793)}.get(img, (552, 345))
    look = {"hero-van-m": "van"}.get(img, "card" if img.startswith("trade-") else "")
    look = f' class="{look}"' if look else ""
    acts = acts or trial(loc, plan, "ink") + demo(loc)
    small = (small if small.startswith("<") else f'<p class="small">{small}</p>') if small else small_print()
    return (f'<section class="close"{f" id={chr(34)}{id}{chr(34)}" if id else ""} aria-labelledby="h-close"><div class="close-txt"><div><h2 id="h-close">{head}</h2><p class="lede">{lede}</p>'
            f'<div class="acts">{acts}</div>{small}{more}</div></div><img{look} src="img/site/{img}.webp" alt="{attr(alt)}" loading="lazy" width="{size[0]}" height="{size[1]}"></section>')


FAQ_LINK = '<a class="link" href="faq.html">Questions first? Read the short answers.</a>'
FAQ_SHORT = '<a class="link" href="faq.html">Read the short answers</a>'  # where the heading already says "Questions first?"


def callbar() -> str:
    return (f'<section class="callbar"><div class="wrap"><div><p><b>Rather call?</b></p><p class="small">A computer voice may answer and take a message. The call may be recorded.</p></div>'
            f'<a class="btn btn-ink" href="{F.PHONE_HREF}">{F.PHONE}</a></div></section>')


# ---------------------------------------------------------------- plan cards and prices


def points() -> str:
    return '<ul class="points">' + "".join(f"<li>{p}</li>" for p in F.POINTS) + "</ul>"


def price_note() -> str:
    return f'<p class="small">{F.PRICE_NOTE}</p>'


def place() -> str:
    return f'<p class="small">{F.PLACE_LINE}</p>'


def know(extra=(), white: bool = False, h: str = 'h2 class="h3"') -> str:
    """What you should know first: what the plans don't do."""
    return f'<div class="know{" white" if white else ""}"><{h}>What you should know first</{h.split()[0]}><ul>{nots(list(F.KNOW_FIRST) + list(extra))}</ul></div>'


def plan_card(plan: str, loc: str, h: str = "h2") -> str:
    """One plan's full card: every line, the sign-up button for that plan, the small line and where it's sold."""
    p = F.PLANS[plan]
    li = ul(p["lines"]).replace("<span>Everything in NPS Essentials</span>", "<span><b>Everything in NPS Essentials</b></span>")
    extra = f'<p class="small">{F.SOLO_LINES_NOTE}</p>' if plan == "solo" else ""
    m, y = p["monthly_text"], p["annual_text"]
    return f'''<article class="plan full {plan}" data-plan data-m="{m}" data-y="{y}"><header><{h} class="plan-n">{p["label"]}</{h}><p>{p["fit"]}</p></header><div><p class="plan-price"><span data-amt>{m}</span> <small><span data-per>CAD a month</span><br><span data-alt>or {y} CAD a year: {F.ANNUAL_NOTE}</span></small></p><h3 class="inc">What's included</h3><ul>{li}</ul>{extra}{trial(loc, plan)}<p class="small">{F.TRIAL_SMALL}</p>{place()}</div></article>'''


def _month(p) -> str:
    return (f'<p class="plan-price"><span>{p["monthly_text"]}<i>/month</i></span> <small>CAD, or<br>{p["annual_text"]} CAD a year</small></p>')


def short_cards(loc: str) -> str:
    """Both plans, short: the pair on the homepage. For trade and city pages too; put under_cards() below them."""
    e, s = F.ESSENTIALS, F.SOLO
    return f'''<div class="plans">
<article class="plan"><header><h3>{e["label"]}</h3><p>Keep quoting the way you do now.</p></header><div>{_month(e)}<p>Write quotes and invoices in the tools you already use. Mark a quote as sent in NPS to start automatic follow-ups.</p><ul>{ul(["Missed calls texted back and summed up", "Quotes followed up for you", "Google review requests after the job"])}</ul>{trial(loc)}<a class="link" href="essentials.html">Explore Essentials</a></div></article>
<article class="plan solo"><header><h3>{s["label"]}</h3><p>Quote, schedule and invoice in NPS.</p></header><div>{_month(s)}<p>Everything in Essentials, plus the tools to build a quote, book the work and send the invoice from your phone.</p><ul>{ul(["Quotes your customer approves online", "Your schedule, with visit reminders", "Invoices, and who still owes you", "What each job made you"])}</ul>{trial(loc)}<a class="link" href="solo.html">Explore Solo</a></div></article>
</div>'''


def under_cards() -> str:
    """The small lines and the "what you should know first" box that belong under both cards."""
    return (f'<div class="under"><div>{small_print("With Solo, going live is also when you can start sending estimates and invoices.")}{price_note()}{place()}'
            f'<a class="link" href="pricing.html">See everything in each plan</a></div>\n{know(h="h3")}</div>')


def plans_section(loc: str, head: str = "Which plan fits the way you work?", id: str = "pricing", tone: str = "") -> str:
    """The whole price section in one call."""
    return section(head, f"\n{short_cards(loc)}\n{under_cards()}\n", id=id, tone=tone)


# ---------------------------------------------------------------- comparison table

INCLUDED = f'<span class="yes">{MARK}Included</span>'


def table(caption: str, heads, groups, cls: str = "cmp") -> str:
    """A table that turns into stacked blocks on a phone. heads: the column names after the first.
    groups: (group name or "", [(row name, cell, cell, ...), ...]). The last column's head is gold."""
    short = [plain(h).replace("NPS ", "") for h in heads]
    body = ""
    for name, rows in groups:
        g = f'<tr class="grp"><th colspan="{len(heads) + 1}" scope="colgroup">{name}</th></tr>' if name else ""
        r = "".join(f'<tr><th scope="row">{row[0]}</th>' + "".join(f'<td data-p="{attr(s)}">{c}</td>' for s, c in zip(short, row[1:])) + "</tr>" for row in rows)
        body += f"\n<tbody>{g}{r}</tbody>"
    extra = "" if len(heads) == 2 else f" cols{len(heads)}"
    head = "".join(f'<th scope="col">{h}</th>' for h in heads)
    return f'<table class="{cls}{extra}"><caption class="vh">{caption}</caption><thead><tr><td></td>{head}</tr></thead>{body}</table>'


# ---------------------------------------------------------------- questions

_ANSWER_LINKS = (("Leave your email", "contact.html"), ("Section 9 of our Terms of Service", "terms.html#number"),
                 ("our privacy policy", "privacy.html"), ("Book a free demo", "book.html"))


def qa_items(*keys, ids=None) -> list:
    """Shared answers from site_facts.ANSWERS as (question, answer in HTML, id). ids={"charged": "when-charged"}."""
    out = []
    for k in keys:
        q, a = F.ANSWERS[k]
        a = esc(a)
        for words, to in _ANSWER_LINKS:
            a = a.replace(words, f'<a href="{to}">{words}</a>', 1)
        out.append((q, a, (ids or {}).get(k, "")))
    return out


def qa(Q, h: str = "h3") -> str:
    """The question list. Q: (question, answer in HTML, id or ""). Give the same Q to write(faq=Q) for the hidden data."""
    return '<div class="qa">' + "".join(
        f'<details{f" id={chr(34)}{i}{chr(34)}" if i else ""}><summary><{h}>{q}</{h}>{PLUS}</summary><div><p>{a}</p></div></details>' for q, a, i in Q) + "</div>"


def questions(Q, head: str = "Questions", tone: str = "", more: bool = True) -> str:
    """The questions section: heading left, list right."""
    go = '<a class="link" href="faq.html">More on the questions page</a>' if more else ""
    return f'<section class="sec{" " + tone if tone else ""}" id="faq" aria-labelledby="h-q"><div class="wrap qa-grid"><div><h2 id="h-q">{head}</h2>{go}</div>{qa(Q)}</div></section>'


# ---------------------------------------------------------------- places and trades


def facts(L) -> str:
    """Local facts, each with its source: (heading, words, source name, source address)."""
    return '<ul class="facts">' + "".join(
        f'<li><h3>{a}</h3><p>{b}</p>{f"<p class={chr(34)}small{chr(34)}>Source: <a href={chr(34)}{u}{chr(34)}>{s}</a></p>" if s else ""}</li>' for a, b, s, u in L) + "</ul>"


def chips(L) -> str:
    """Short links in a row: (name, address)."""
    return f'<ul class="chips">{_links(L)}</ul>'


def cities(but: str = "") -> str:
    """Links to the five city pages, without the one you're on."""
    return chips([c for c in CITIES if c[0] != but])


def cards(L, cls: str = "") -> str:
    """Photo cards that lead somewhere: (photo, name, line, address, link words). For trades and guides."""
    return f'<ul class="cards{" " + cls if cls else ""}">' + "".join(
        f'<li class="card">{f"<img src={chr(34)}img/{i}.webp{chr(34)} alt={chr(34)}{chr(34)} loading={chr(34)}lazy{chr(34)}>" if i else ""}<div><h3>{n}</h3><p>{line}</p><a class="link" href="{u}">{go}</a></div></li>'
        for i, n, line, u, go in L) + "</ul>"


# ---------------------------------------------------------------- articles and legal pages


def article(h1: str, body: str, *, kind: str = "", meta=(), lede: str = "", side: str = "", toc: str = "On this page") -> str:
    """An article or a legal page: a dark top, the contents beside the text, the text at a readable width.
    body is HTML with <h2> headings; each gets an id (an id already there is kept) and a line in the contents.
    meta: short pieces shown under the headline ("Updated December 22, 2026", "9 min read")."""
    seen: dict[str, int] = {}
    entries = []

    def one(m):
        attrs, inner = m.group(1), m.group(2)
        got = re.search(r'\bid="([^"]+)"', attrs)
        i = got.group(1) if got else slug(inner)
        if not got:
            seen[i] = seen.get(i, 0) + 1
            i = i if seen[i] == 1 else f"{i}-{seen[i]}"
            attrs += f' id="{i}"'
        entries.append((plain(inner), "#" + i))
        return f"<h2{attrs}>{inner}</h2>"

    body = re.sub(r"<h2\b([^>]*)>(.*?)</h2>", one, body, flags=re.S)
    contents = f'<details class="toc" open><summary>{toc}</summary><ol>{"".join(f"<li><a href={chr(34)}{u}{chr(34)}>{esc(t)}</a></li>" for t, u in entries)}</ol></details>' if toc and len(entries) > 2 else ""
    info = f'<p class="meta">{"".join(f"<span>{x}</span>" for x in meta)}</p>' if meta else ""
    return (f'<section class="sub art-top"><div class="wrap sub-in"><div class="sub-txt"><!--crumbs-->{f"<p class={chr(34)}kind{chr(34)}>{kind}</p>" if kind else ""}<h1>{h1}</h1>'
            f'{f"<p class={chr(34)}lede{chr(34)}>{lede}</p>" if lede else ""}{info}</div></div></section>'
            f'<div class="art"><div class="wrap art-in{"" if contents or side else " solo-col"}">{f"<aside>{contents}{side}</aside>" if contents or side else ""}<article class="prose">{body}</article></div></div>')


# ---------------------------------------------------------------- the hidden data Google reads


def graph(*nodes) -> dict:
    return {"@context": "https://schema.org", "@graph": [n for n in nodes if n]}


def areas() -> list:
    return [{"@type": "AdministrativeArea", "name": p} for p in F.OPEN_PROVINCES]


def service(plan: str, page: str, *, name: str = "", service_type: str = "", description: str = "") -> dict:
    """One plan as a Service with its own two prices. Never put both plans in one: use sells=("essentials", "solo")."""
    p = F.PLANS[plan]
    return {"@type": "Service", "@id": f"{SITE}{page}#{plan}", "name": name or p["label"], "serviceType": service_type or p["service_type"],
            "description": description or p["summary"], "provider": {"@id": SITE + "#org"}, "areaServed": areas(), "url": SITE + page,
            "offers": F.ld_offers(plan, page)}


def ld_faq(Q) -> dict:
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a, _ in Q]}


def ld_crumbs(L) -> dict:
    trail = [("Home", "")] + list(L)
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": SITE + u} for n, (a, u) in enumerate(trail, 1)]}


def ld_steps(name: str, L) -> dict:
    """The how page's steps, word for word as printed: (heading, words)."""
    return {"@type": "HowTo", "name": name, "step": [{"@type": "HowToStep", "position": n, "name": plain(a), "text": plain(b)} for n, (a, b) in enumerate(L, 1)]}


def ld_post(title: str, desc: str, page: str, published: str, modified: str = "") -> dict:
    org = {"@type": "Organization", "@id": SITE + "#org", "name": F.BRAND, "url": SITE}
    return {"@type": "BlogPosting", "headline": title, "description": desc, "datePublished": published, "dateModified": modified or published,
            "author": org, "publisher": org, "mainEntityOfPage": SITE + page, "image": SITE + "img/og-image.jpg", "inLanguage": "en-CA"}


def crumbs_html(L) -> str:
    last = len(L) - 1
    rows = "".join(f'<li aria-current="page"><span>{esc(a)}</span></li>' if n == last else f'<li><a href="{_file(u)}">{esc(a)}</a></li>' for n, (a, u) in enumerate(L))
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li>{rows}</ol></nav>'


def _file(address: str) -> str:
    return address if address.endswith("/") or address.endswith(".html") else address + ".html"


# ---------------------------------------------------------------- writing files


def put(path: Path, text: str) -> bool:
    """Writes the whole file in one move, so a half-written page is never served and two builds can run at once."""
    data = text.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file() and path.read_bytes() == data:
        return False
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_bytes(data)
    for n in range(40):
        try:
            os.replace(tmp, path)
            return True
        except PermissionError:  # Windows: somebody is reading it this instant
            time.sleep(0.05 * (n + 1))
    tmp.unlink(missing_ok=True)
    raise PermissionError(f"could not replace {path}")


CSS_FIRST, CSS_LAST = ("base", "plans", "kit"), ("foot",)
CSS_GROUPS = ("estimates", "features-a", "features-b", "company", "local-blog")


def build_css() -> None:
    """Joins css/*.css into the site's one stylesheet. Runs after every group; repeats if a part changed meanwhile."""
    def joined():
        return "".join((HERE / "css" / f"{n}.css").read_text(encoding="utf-8") for n in CSS_FIRST + CSS_GROUPS + CSS_LAST)
    for _ in range(5):
        css = joined()
        put(OUT / "css" / "site.css", css)
        if joined() == css and (OUT / "css" / "site.css").read_text(encoding="utf-8") == css:
            return


_TAGS = re.compile(r"(<(script|style|textarea)\b.*?</\2>|<[^>]+>)", re.S)


def _keep_together(body: str) -> str:
    """follow-ups and e-transfer never break over two lines. Only words on the page, never inside a tag."""
    out, i = [], 0
    fix = lambda t: re.sub(r'(?<![\w"])(follow-ups|e-transfer)(?![\w-])', r'<span class="nb">\1</span>', t)  # noqa: E731
    for m in _TAGS.finditer(body):
        out += [fix(body[i:m.start()]), m.group()]
        i = m.end()
    return "".join(out + [fix(body[i:])])


def _rebase(page: str, up: str) -> str:
    """Addresses written from the site's root, made right for a page in a folder (../) or for any depth (/)."""
    def fix(u: str) -> str:
        return u if re.match(r"(?:[a-z][a-z0-9+.-]*:|/|#|\?|$)", u, re.I) else up + u

    def tag(m):
        t = m.group()
        if t.startswith(("<script", "<style")) and not re.match(r"<script[^>]*\bsrc=", t):
            return t
        t = re.sub(r'(\s(?:href|src|poster|action)=")([^"]*)"', lambda a: a.group(1) + fix(a.group(2)) + '"', t)
        return re.sub(r'(\ssrcset=")([^"]*)"', lambda a: a.group(1) + ", ".join(fix(x.strip()) for x in a.group(2).split(",")) + '"', t)
    return _TAGS.sub(tag, page) if up else page


def _webp_size(file: Path):
    """Width and height out of a webp file's first bytes."""
    try:
        with file.open("rb") as f:
            b = f.read(30)
    except OSError:
        return None
    n = lambda a, z: int.from_bytes(b[a:z], "little")
    if b[8:12] != b"WEBP":
        return None
    if b[12:16] == b"VP8X":
        return n(24, 27) + 1, n(27, 30) + 1
    if b[12:16] == b"VP8L":
        return (n(21, 25) & 0x3FFF) + 1, (n(21, 25) >> 14 & 0x3FFF) + 1
    return n(26, 28) & 0x3FFF, n(28, 30) & 0x3FFF


def _sized(page: str) -> str:
    """Gives every picture its size, so the page doesn't jump while pictures load (and an address with #... lands right)."""
    def one(m):
        if " width=" in m.group():
            return m.group()
        size = _webp_size(ROOT / m.group(1))
        return f'{m.group()[:-1]} width="{size[0]}" height="{size[1]}">' if size else m.group()
    return re.sub(r'<img\b[^>]*?\ssrc="(img/[^"]+\.webp)"[^>]*>', one, page)


def write(path: str, title: str, desc: str, main: str, *, ld=(), crumbs=(), faq=(), sells=(), current: str = "", preload: str = "",
          robots: str = "", kind: str = "website", scripts: str = "", any_depth: bool = False, chrome: bool = True) -> None:
    """Writes one page.

    path     "features/estimates", "trades/index", "about": no .html.
    title    the whole <title>; with_name("...") adds the company when it fits.
    main     everything inside <main>.
    crumbs   [("NPS Solo", "solo"), ("Estimates and online approvals", "features/estimates")]: the line above the headline
             and its hidden data, from one list. The last is this page.
    faq      the same list given to qa() or questions(): the hidden question data.
    sells    ("essentials", "solo"): one hidden price entry for each plan. Or service(...) dicts in ld.
    ld       more hidden data, or one whole dict of your own.
    current  a menu address to mark as the page you're on ("pricing.html").
    robots   "noindex" for pages Google should leave out.
    kind     og:type; "article" for posts.
    scripts  a page's own <script>, before the shared one.
    any_depth  for 404.html, which is shown at any address: every address starts with /.
    chrome   False leaves out the menu and footer (sign-up hand-off pages)."""
    page_url = "" if path == "index" else re.sub(r"(^|/)index$", r"\1", path)
    url = SITE + page_url
    if isinstance(ld, dict):
        data = ld
    else:
        nodes = [service(p, page_url) for p in sells] + list(ld) + ([ld_faq(faq)] if faq else []) + ([ld_crumbs(crumbs)] if crumbs else [])
        data = graph(*nodes) if nodes else None
    main = main.replace("<!--crumbs-->", crumbs_html(crumbs) if crumbs else "")
    head = [
        "<!DOCTYPE html>", '<html lang="en-CA">', "<head>", '<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">', f"<title>{attr(title)}</title>",
        f'<meta name="description" content="{attr(desc)}">']
    if robots:
        head.append(f'<meta name="robots" content="{robots}">')
    head += ['<link rel="icon" href="favicon.ico?v=3" sizes="any">', '<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=3">',
             '<link rel="apple-touch-icon" href="apple-touch-icon.png?v=3">', '<meta name="theme-color" content="#111617">']
    if "noindex" not in robots:
        head.append(f'<link rel="canonical" href="{url}">')
    if path in MD_PAGES:
        head.append(f'<link rel="alternate" type="text/markdown" href="{SITE}{path}.md">')
    head += [f'<meta property="og:type" content="{kind}">', f'<meta property="og:url" content="{url}">', f'<meta property="og:title" content="{attr(title)}">',
             f'<meta property="og:description" content="{attr(desc)}">', '<meta property="og:site_name" content="Northern Peak Systems">',
             f'<meta property="og:image" content="{SITE}img/og-image.jpg">', '<meta property="og:image:width" content="1200">',
             '<meta property="og:image:height" content="630">', '<meta name="twitter:card" content="summary_large_image">',
             f'<meta name="twitter:image" content="{SITE}img/og-image.jpg">',
             '<link rel="preload" href="/fonts/barlow-condensed-700-normal.woff2" as="font" type="font/woff2" crossorigin>',
             preload + '<link rel="stylesheet" href="css/site.css">']
    if data:
        head += ['<script type="application/ld+json">', json.dumps(data, indent=2, ensure_ascii=False).replace("</", "<\\/"), "</script>"]
    body = ["</head>", "<body>", '<a class="skip" href="#main">Skip to the page</a>'] + ([HEADER, MNAV] if chrome else [])
    body += [f'<main id="main">{_keep_together(main)}</main>'] + ([FOOT] if chrome else []) + [COUNTERS] + ([scripts] if scripts else [])
    body += ['<script src="js/site.js" defer></script>', "</body>", "</html>", ""]
    page = "\n".join(head + body)
    if current:
        page = page.replace(f'<a href="{current}">', f'<a href="{current}" aria-current="page">')
    page = _sized(page)
    page = _rebase(page, "/" if any_depth else "../" * path.count("/"))
    _look_over(path, title, desc, page, faq)
    put(OUT / f"{path}.html", page)
    print(f"  {path}.html")


def _warn(path: str, words: str) -> None:
    if f"{path}: {words}" not in WARNINGS:
        WARNINGS.append(f"{path}: {words}")


def _look_over(path: str, title: str, desc: str, page: str, faq) -> None:
    """Small mistakes that are easy to miss, said out loud. They don't stop the build."""
    def warn(s):
        _warn(path, s)

    if len(title) > 70:
        warn(f"the title has {len(title)} characters (aim for 65)")
    if len(desc) > 170:
        warn(f"the description has {len(desc)} characters (aim for 155)")
    if page.count("<h1") != 1:
        warn(f"{page.count('<h1')} headlines (<h1>), there should be one")
    ids = re.findall(r'\sid="([^"]+)"', page)
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        warn(f'the id "{i}" stands twice')
    for q, _, _ in faq:
        if q not in page:
            warn(f"hidden question not on the page: {plain(q)}")
    _LINKS.append((path, page, ids))


_LINKS: list = []


def check_links() -> None:
    """Run by build.py once everything asked for is written."""
    for path, page, ids in _LINKS:
        folder = (ROOT / f"{path}.html").parent
        for m in re.finditer(r'<(\w+)\b[^>]*?\s(?:href|src)="([^"]*)"', _TAGS.sub(lambda t: "" if t.group().startswith("<script") else t.group(), page)):
            to = html.unescape(m.group(2)).split("?")[0]
            file, _, spot = to.partition("#")
            if re.match(r"[a-z][a-z0-9+.-]*:|//", to, re.I):
                continue
            if not file:
                if spot and spot not in ids:
                    _warn(path, f"#{spot} leads nowhere on this page")
                continue
            target = (ROOT / file.lstrip("/") if file.startswith("/") else folder / file).resolve()
            target = target / "index.html" if file.endswith("/") else target
            if not target.is_file() and not (OUT / target.relative_to(ROOT)).is_file():
                _warn(path, f"leads to a file that isn't there yet: {target.relative_to(ROOT).as_posix()}")
