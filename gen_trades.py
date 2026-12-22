# -*- coding: utf-8 -*-
"""Generate the per-trade pages (SEO Task 8, 2026-12-01): /trades/hvac and /trades/electrical.
/trades/plumbing moved to gen_plumbing.py on 2026-12-05 (outcome-led landing page in the homepage design system).

Run from the my-site directory:  python gen_trades.py
Writes trades/<slug>.html in the feature-page design language. The page CSS is the main <style>
block of features/missed-call-text-back.html, read at build time, so the trade pages share the
feature pages' look (fp-* classes) without a second copy of the stylesheet. The header, mobile
menu and footer come from index.html via sync_nav.apply_nav().

Every page answers "what happens when a <trade> company misses a call" in its first 100 words,
shows ONE example timeline labelled as an example (never a real customer), says plainly what to do
in a real emergency, and links the missed-calls post, both feature pages, /pricing and /faq once.
Facts: confirmed product facts only (new local number that rings straight through, text written
during setup and changeable any time, replies from the app; the price, plan name and trial line come
from site_facts.py (NPS Essentials, Matt's decisions 2026-12-22); no setup fee, no contract, cancel
any time; no go-live time is promised; the sales call is a free demo over Google Meet, and "Book a
free demo" is the only page button while the public sign-up is closed).
The only statistic is Invoca's 27% unanswered-calls figure, linked to its source.

After running this: python sync_nav.py (header + Markdown alternate link), python gen_md.py
(Markdown copies, llms.txt), and python -c "import gen_locations as g; g.build_sitemap()".
"""
from __future__ import annotations
import html as H
import json
import re
from pathlib import Path
from sync_nav import apply_nav
import site_facts as F

ROOT = Path(__file__).parent
OUT = ROOT / "trades"
SITE = "https://northernpeaksystems.ca"
STYLE_SOURCE = ROOT / "features" / "missed-call-text-back.html"
INVOCA = "https://invoca.com/blog/how-much-missed-sales-calls-cost-home-services-businesses"

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
CHEV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>')
ICONS = {  # fp-step-ic glyphs: phone, message, reply, calendar
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.4 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "reply": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M9 15.5l2 2 4-4"/>',
}
WARN = '<path d="M12 9v4M12 17h.01M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>'

# Shared wording (confirmed facts), so every trade page says it the same way.
NUMBER = ("We set you up with a new local business number that rings straight through to your phone, so nothing "
          "changes in how you answer. Missed calls to that number get the automatic text-back. You put the new number "
          "on your website, Google Business Profile and trucks; your existing number keeps working.")
TEXT_WRITTEN = "We write the text with you during setup, and you can change it any time."
REPLIES = ("The first text is automatic. After that you, your dispatcher or anyone on the crew can reply from the app "
           "on a phone or a computer.")
COST = (f"Missed-call text-back is part of <a href=\"../pricing.html\">{F.PLAN_LABEL}</a> at {F.MONTHLY_LINE} (or "
        f"{F.ANNUAL_LINE}), in Canadian dollars with no GST added, no setup fee and no contract (cancel any time). That "
        "includes quote follow-up, review requests and reminders to past customers, plus a website built and looked "
        "after for you.")
ANYTHING_ELSE = ("Setup time, what happens on the demo, and what you keep if you leave are all in "
                 "<a href=\"../faq.html\">the FAQ</a>.")
CTA_H2 = 'See it on your own business <span class="gold">in a free demo.</span>'
CTA_P = "Book a free demo and we&rsquo;ll answer your questions and tell you straight if it fits your {biz}. "
PLAN = (f"{F.PLAN_LABEL} is {F.MONTHLY_LINE}, or {F.ANNUAL_LINE}: {F.h(F.PLAN_SUMMARY[0].lower() + F.PLAN_SUMMARY[1:])} "
        f"In Canadian dollars with no GST added, no setup fee, no per-call fees, no contract. {F.TRIAL_LINE}")

TRADES: list[dict] = []  # hvac, plumbing and electrical come from gen_plumbing.py (UX sweep 5a, 2026-12-06); this file writes /trades/

EXTRA_CSS = """
.fp-p a,.fp-lede a,.fp-sub a{color:var(--gold);text-decoration:underline;text-underline-offset:3px;}
/* trade pages: copy-only hero, 2x2 benefit grid, emergency list */
.tp-hero .fp-hero-grid{grid-template-columns:minmax(0,1fr);max-width:960px;}
.tp-hero .fp-sub{max-width:44em;}
.fp-bens.tp-four{grid-template-columns:repeat(2,minmax(0,1fr));}
.tp-wrong .fp-head p{max-width:860px;}
.tp-emerg{list-style:none;display:grid;gap:14px;max-width:860px;margin:clamp(26px,3vw,40px) auto 0;text-align:left;}
.tp-emerg li{display:flex;gap:14px;align-items:flex-start;padding:16px 18px;border:1px solid rgba(210,162,76,0.4);border-radius:14px;background:rgba(210,162,76,0.07);font-size:15.5px;line-height:1.55;color:#e9e5dc;}
.tp-emerg svg{flex:none;width:22px;height:22px;margin-top:2px;color:var(--gold-2);}
@media(max-width:760px){.fp-bens.tp-four{grid-template-columns:minmax(0,1fr);}}
"""


def _plain(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _style() -> str:
    src = STYLE_SOURCE.read_text(encoding="utf-8")
    m = re.search(r"<style>(.*?)</style>", src, re.S)
    if not m:
        raise RuntimeError("feature page stylesheet not found")
    return m.group(1).strip()


def _ld(t: dict, url: str) -> str:
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": t["service"], "serviceType": "Missed Call Text-Back",
         "audience": {"@type": "Audience", "audienceType": t["trade"]},
         "description": _plain(t["desc"]), "provider": {"@id": SITE + "/#org"},
         "areaServed": {"@type": "Country", "name": "Canada"}, "url": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Trades", "item": SITE + "/#trades"},
            {"@type": "ListItem", "position": 3, "name": t["title"], "item": url}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in t["faqs"]]}
    return (f'<script type="application/ld+json">\n{json.dumps(graph, ensure_ascii=False, indent=2)}\n</script>\n'
            f'<script type="application/ld+json">\n{json.dumps(faq, ensure_ascii=False, indent=2)}\n</script>')


def page_html(t: dict) -> str:
    url = f"{SITE}/trades/{t['slug']}"
    title = f"{t['title']} | Northern Peak Systems"
    steps = "\n".join(
        f'                <li><span class="fp-step-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[ic]}</svg></span><b>{lab}</b><p>{txt}</p></li>'
        for ic, lab, txt in t["steps"])
    after = "\n".join(
        f'                <li><span class="fp-tile">{CHECK}</span><div><b>{b}</b><p>{p}</p></div></li>' for b, p in t["after"])
    emerg = "\n".join(
        f'            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{WARN}</svg><span>{e}</span></li>' for e in t["emergency"])
    faqs = "\n".join(f'                <details><summary>{q}{CHEV}</summary><p>{a}</p></details>' for q, a in t["faqs"])
    pills = "\n".join(f'                <li>{CHECK}{p}</li>' for p in t["pills"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="../favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png?v=3">
<link rel="apple-touch-icon" href="../apple-touch-icon.png?v=3">

<title>{title}</title>
<meta name="description" content="{H.escape(t['desc'], quote=True)}">

<meta property="og:type" content="website">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{H.escape(t['desc'], quote=True)}">
<meta property="og:site_name" content="Northern Peak Systems">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">

{_ld(t, url)}

<style>
{_style()}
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
<section class="fp-hero tp-hero" style="--hero-img:url(../img/missed-call-hero-bg.webp)" aria-labelledby="fp-title">
    <div class="wrap fp-hero-grid">
        <div class="fp-hero-copy">
            <span class="fp-kick">{t['kick']}</span>
            <h1 class="fp-h1" id="fp-title">{t['h1']}</h1>
            <p class="fp-sub">{t['lede']}</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold" data-cta-loc="trade-hero">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="trade-hero">See pricing</a></div>
            <ul class="fp-pills">
{pills}
            </ul>
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="example">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">A typical call</span>
            <h2 class="fp-h2">{t['example_h2']}</h2>
            <p>{t['example_p']}</p>
        </div>
        <ol class="fp-steps">
{steps}
        </ol>
        <p class="fp-cap">{t['example_cap']}</p>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="after" style="padding-top:0">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">Beyond the first text</span>
            <h2 class="fp-h2">{t['after_h2']}</h2>
        </div>
        <ul class="fp-bens tp-four">
{after}
        </ul>
    </div>
</section>

<section class="fp-dark fp-sec reveal tp-wrong" id="emergencies">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick">Straight talk</span>
            <h2 class="fp-h2">{t['wrong_h2']}</h2>
            <p class="fp-p" style="margin-left:auto;margin-right:auto">{t['wrong_p']}</p>
        </div>
        <ul class="tp-emerg">
{emerg}
        </ul>
    </div>
</section>

<section class="fp-dark fp-sec reveal" id="faq" style="padding-top:0">
    <div class="wrap fp-faq">
        <div>
            <span class="fp-kick">Frequently asked questions</span>
            <h2 class="fp-h2">Questions <span class="gold">{t['trade']} ask.</span></h2>
            <p class="fp-p">How the text-back works, in detail: <a href="../features/missed-call-text-back.html">Missed-Call Text-Back &rarr;</a></p>
        </div>
        <div class="fp-faq-list">
{faqs}
        </div>
    </div>
</section>

<section class="fp-cta reveal" style="--cta-img:url(../img/custom-website-finalsection-bg.webp)">
    <div class="wrap">
        <div class="fp-cta-copy">
            <span class="fp-kick">{t['cta_kick']}</span>
            <h2 class="fp-h2">{CTA_H2}</h2>
            <p class="fp-p">{t['cta_p']}</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold fp-btn" data-cta-loc="trade-cta">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line fp-btn" data-cta-loc="trade-cta">See pricing</a></div>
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


# ---------------------------------------------------------------- /trades index (UX sweep commit 3, 2026-12-06)
INDEX_TITLE = "Trades We Work With | Northern Peak Systems"
INDEX_DESC = ("Missed-call text-back, estimate follow-up and websites for plumbers, HVAC companies, electricians and other "
              "Canadian trades that run the business from a phone. Pick your trade or book a free demo.")
INDEX_CARDS = [
    ("plumbing", "Plumbers", "plumbing", "Burst pipes, water heaters, drains and sump pumps. Miss the call, keep the customer."),
    ("hvac", "HVAC companies", "HVAC", "Furnace-out calls in January, AC quotes in July. Every missed call texted back, every quote followed up."),
    ("electrical", "Electricians", "electrical", "Panel upgrades, EV chargers and service calls. The caller hears from you in seconds."),
]
INDEX_CHIPS = ["Roofers", "Carpenters &amp; builders", "Landscaping", "Concrete", "Handyman services", "Painting",
               "Pest control", "Fencing", "Pressure washing", "Tree services", "Windows &amp; doors"]
INDEX_CSS = """
.ti-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:8px;}
.ti-card{display:flex;flex-direction:column;gap:10px;background:#fff;border:1px solid #e8e2d4;border-radius:16px;padding:26px 24px;color:inherit;text-decoration:none;transition:transform .2s,border-color .2s,box-shadow .2s;}
.ti-card:hover{transform:translateY(-3px);border-color:#d2a24c;box-shadow:0 18px 40px -24px rgba(0,0,0,0.35);}
.ti-card b{font-family:var(--display);font-size:21px;font-weight:800;color:#16140f;}
.ti-card p{font-size:15px;line-height:1.6;color:#3d382f;margin:0;}
.ti-card span{margin-top:auto;font-weight:700;color:#a97c33;}
.ti-chips{list-style:none;display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 0;padding:0;}
.ti-chips li{padding:9px 14px;border:1px solid rgba(255,255,255,0.14);border-radius:999px;font-size:14px;color:#cfc9bd;}
@media (max-width:860px){.ti-grid{grid-template-columns:1fr;}}
"""


def index_html() -> str:
    url = f"{SITE}/trades/"
    cards = "\n".join(
        f'            <a class="ti-card" href="{slug}.html"><b>{label}</b><p>{text}</p><span>See the {short} page &rarr;</span></a>'
        for slug, label, short, text in INDEX_CARDS)
    chips = "\n".join(f"                <li>{c}</li>" for c in INDEX_CHIPS)
    items = ",\n".join(
        f'      {{"@type": "ListItem", "position": {i + 1}, "name": "{label}", "url": "{SITE}/trades/{slug}"}}'
        for i, (slug, label, _s, _t) in enumerate(INDEX_CARDS))
    ld = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "Trades we work with",
  "url": "{url}",
  "description": "{INDEX_DESC}",
  "isPartOf": {{"@type": "WebSite", "url": "{SITE}/"}},
  "publisher": {{"@id": "{SITE}/#org"}},
  "mainEntity": {{"@type": "ItemList", "itemListElement": [
{items}
  ]}}
}}
</script>"""
    pills = "\n".join(f'                <li>{CHECK}{p}</li>' for p in
                      ["Missed calls texted back in seconds", "Quotes followed up until they answer", F.h(F.ONE_PLAN_LINE.rstrip("."))])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="../favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png?v=3">
<link rel="apple-touch-icon" href="../apple-touch-icon.png?v=3">

<title>{INDEX_TITLE}</title>
<meta name="description" content="{INDEX_DESC}">

<meta property="og:type" content="website">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{INDEX_TITLE}">
<meta property="og:description" content="{INDEX_DESC}">
<meta property="og:site_name" content="Northern Peak Systems">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">

{ld}

<style>
{_style()}
{EXTRA_CSS.strip()}
{INDEX_CSS.strip()}
</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CR8009ZP6T"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-CR8009ZP6T');</script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","wh3e6pv2u4");</script>
</head>
<body>

<header class="nav" data-nosnippet></header>
<div class="mnav" id="mnav"></div>

<main>
<section class="fp-hero tp-hero" style="--hero-img:url(../img/missed-call-hero-bg.webp)" aria-labelledby="fp-title">
    <div class="wrap fp-hero-grid">
        <div class="fp-hero-copy">
            <span class="fp-kick">Who it&rsquo;s for</span>
            <h1 class="fp-h1" id="fp-title">Built for the trades that run <span class="gold">from a phone.</span></h1>
            <p class="fp-sub">Plumbers, HVAC companies, electricians and every other trade where the owner answers the phone between jobs. Pick your trade below, or book a free demo and we&rsquo;ll show you how it fits your work.</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold" data-cta-loc="trades-hero">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="trades-hero">See pricing</a></div>
            <ul class="fp-pills">
{pills}
            </ul>
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="trades">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">Pages for your trade</span>
            <h2 class="fp-h2">Three trades, written for the work you actually do.</h2>
            <p>Each page walks through a typical missed call for that trade, what the text says, and what happens after.</p>
        </div>
        <div class="ti-grid">
{cards}
        </div>
    </div>
</section>

<section class="fp-dark fp-sec reveal" id="other-trades">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick">Don&rsquo;t see your trade?</span>
            <h2 class="fp-h2">If your customers call, text or search, <span class="gold">it works for you too.</span></h2>
            <p class="fp-p" style="margin-left:auto;margin-right:auto">{F.PLAN_LABEL} doesn&rsquo;t care what&rsquo;s on the truck. If you run the business from your own phone and lose work when you can&rsquo;t answer, the missed-call text-back, estimate follow-up, review requests and website work the same way.</p>
            <ul class="ti-chips" style="justify-content:center">
{chips}
            </ul>
        </div>
    </div>
</section>

<section class="fp-cta reveal" style="--cta-img:url(../img/custom-website-finalsection-bg.webp)">
    <div class="wrap">
        <div class="fp-cta-copy">
            <span class="fp-kick">Next step</span>
            <h2 class="fp-h2">{CTA_H2}</h2>
            <p class="fp-p">Book a free demo and we&rsquo;ll answer your questions and tell you straight if it fits your business.</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold fp-btn" data-cta-loc="trades-cta">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line fp-btn" data-cta-loc="trades-cta">See pricing</a></div>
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


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for t in TRADES:
        html = apply_nav(page_html(t), depth=1)
        path = OUT / f"{t['slug']}.html"
        path.write_bytes(html.encode("utf-8"))
        print("wrote", path.relative_to(ROOT).as_posix())
    path = OUT / "index.html"
    path.write_bytes(apply_nav(index_html(), depth=1).encode("utf-8"))
    print("wrote", path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
