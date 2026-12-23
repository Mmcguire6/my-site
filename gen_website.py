# -*- coding: utf-8 -*-
"""Generate /features/website (Websites & SEO) on the lead-follow-up page structure (UX sweep 5b, 2026-12-06).

Run from the my-site directory:  python gen_website.py
Writes features/website.html. The page CSS is the main <style> block of features/lead-follow-up.html (the fp-* kit
the two rebuilt feature pages share), read at build time, plus the example-designs carousel kept verbatim from the
original page in website_carousel.py. Header, mobile menu and footer come from index.html via sync_nav.apply_nav().

Structure (same as lead-follow-up): hero with the laptop/phone mockup → problem band → example designs (carousel) →
how it works (four steps) → what's included → FAQ (answers copied from /faq) → photo CTA.
Facts (NPS Essentials, Matt's decisions 2026-12-22): the website is "a website built and looked after for you",
included in NPS Essentials (price and plan name from site_facts.py); there is no website-only plan. Matt builds and
looks after each website by hand, so nothing automatic, instant or picked from templates, no "unlimited edits", no
"local SEO" results and no build time. Ownership follows terms.html section 10: the domain and content are the
customer's; design, code and hosting are part of the subscription and the site comes down when the plan ends.
No invented numbers. Nothing is "free".

After running this: python sync_nav.py (the page is hand-maintained in gen_features.py's list: "custom": True).
"""
from __future__ import annotations
import html as H
import json
import re
from pathlib import Path
from sync_nav import apply_nav
import website_carousel as carousel
import site_facts as F

ROOT = Path(__file__).parent
STYLE_SOURCE = ROOT / "features" / "lead-follow-up.html"
OUT = ROOT / "features" / "website.html"
SITE = "https://northernpeaksystems.ca"
URL = f"{SITE}/features/website"

TITLE = "Websites & SEO | Northern Peak Systems"
DESC = (f"A website built and looked after for you, included in {F.PLAN_LABEL}: we build it with you, host it, keep it "
        f"working and make reasonable changes you ask for. {F.MONTHLY_LINE} or {F.ANNUAL_LINE}, with missed-call "
        "text-back, quote follow-up and review requests.")

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
CHEV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>')
ICON = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.9 2z"/>',
    "mobile": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "form": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    "build": '<path d="M14.7 6.3a4 4 0 0 0 5 5l-9.4 9.4a2.1 2.1 0 0 1-3-3l9.4-9.4z"/><path d="M15 4l5 5"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "rocket": '<path d="M5 15 3 21l6-2M14 4c3-1 6-1 7 0 1 1 1 4 0 7l-6 6-7-7z"/><circle cx="15" cy="9" r="1.5"/>',
    "pen": '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "edit": '<path d="M4 20h4l10-10-4-4L4 16z"/><path d="M13 7l4 4"/>',
    "map": '<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 17-5-5-8 8"/>',
    "headset": '<path d="M4 14v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/>',
}


def svg(name: str, w: str = "1.8") -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


# ---------------------------------------------------------------- copy

H1 = 'Get found. <span class="gold">Get the call.</span>'
SUB = ("A fast website for your trade, with every button, form and number set up to reach you. We build it with you, "
       f"then host it and look after it while you&rsquo;re subscribed, as part of {F.PLAN_LABEL}.")
PILLS = ["Built with you, for your trade", "Hosted and looked after for you", f"Included in {F.PLAN_LABEL}"]

PROBLEM_H2 = "Does your website bring in calls?"
PROBLEM_P = ("Most trades websites were built once and left alone. They look fine on a desktop, load slowly on a phone, and "
             "don&rsquo;t show up when a homeowner searches your trade and your town. Three things decide whether a site "
             "earns its keep.")
PROBLEM = [
    ("mobile", "Does it load fast on a phone?", "That&rsquo;s where your customers are when they need you. A slow page is a closed door."),
    ("phone", "Can they reach you in one tap?", "Click-to-call, a short form and your number on every page. No digging."),
    ("search", "Does it show up for your trade and your town?", "Your services and your service area on every page, the way people nearby search for what you do."),
]

DESIGNS_H2 = 'Websites that showcase <span class="gold">your best work.</span>'
DESIGNS_P = ("Concept designs for a dozen trades, showing the style and quality we build for home service businesses. "
             "These are examples, not client sites.")

STEPS = [
    ("pen", "Tell us about your business", "After you sign up, you send us your services, the area you serve, your logo and photos."),
    ("build", "We build it with you", "Built by hand around your trade and your brand."),
    ("eye", "You review, we adjust", "We walk you through it and make your changes before anything goes live."),
    ("rocket", "It goes live, and we look after it", "We host it, keep it working and make reasonable changes you ask for while you&rsquo;re subscribed."),
]

INCLUDED_KICK = f"Included in {F.PLAN_LABEL} &middot; {F.MONTHLY_LINE}"
INCLUDED_H2 = "What comes with your website?"
INCLUDED = [
    ("pen", "Built for your business", "Built by hand around your brand and your trade, with you."),
    ("edit", "Changes when you ask", "We make reasonable changes you ask for while you&rsquo;re subscribed."),
    ("search", "Your trade and your town", "Your services and service area on every page, so nearby customers know you&rsquo;re the right call."),
    ("lock", "Hosting and SSL security", "Hosted and kept secure by us."),
    ("form", "Quote forms and click-to-call", F.h(F.APP_PLAN_LINES[3]) + "."),
    ("image", "Gallery and Google Maps", "Show off your work and help customers find you."),
]
INCLUDED_NOTE = (f"Your website comes with <b>{F.PLAN_LABEL}</b>: {F.MONTHLY_LINE}, or {F.ANNUAL_LINE}, together with "
                 "missed-call text-back, quote follow-up, review requests and a dedicated local business number. "
                 "<a href=\"../pricing.html\">See pricing</a>.")

# answers copied from /faq so the two never disagree
FAQS = [
    ("Do you do SEO?",
     "Every website we build lists your services, your service area and your number on every page, so search engines and "
     "customers can tell what you do and where. We don&rsquo;t promise rankings: nobody honest can. For the map results, "
     "your Google Business Profile matters most; here&rsquo;s <a href=\"../blog/why-isnt-my-business-on-google-maps.html\">why "
     "a business doesn&rsquo;t show up on Google Maps</a>."),
    ("What if I already have a website?",
     f"That&rsquo;s fine. We can build you a new one as part of {F.PLAN_LABEL}, or add a quote form to the site you&rsquo;ve "
     "got so its inquiries come straight to your phone. Book a free demo and we&rsquo;ll tell you straight which makes more "
     "sense."),
    (F.SETUP_QUESTION, F.h(F.SETUP_ANSWER)),
    ("Do I own my website?",
     "Your domain and everything you give us (logo, photos, wording) are yours. The website&rsquo;s design, code and hosting "
     "are part of your subscription, which is how there&rsquo;s no setup fee. If you leave, you keep your domain and your "
     "content; the website itself comes down when your plan ends."),
    ("What kind of support do I get?",
     "Direct support from the people who set up your line and build your website &mdash; no call centres, no ticket "
     "queues. Reply to any of our emails or call us, and we answer as soon as we can."),
]

CTA_H2 = 'Get a website that <span class="gold">brings in more work.</span>'
CTA_P = ("Book a free demo and we&rsquo;ll tell you straight whether to rebuild or build on what you&rsquo;ve got. Your "
         f"website comes with <a href=\"../pricing.html\">{F.PLAN_LABEL}</a>, {F.MONTHLY_LINE}.")

EXTRA_CSS = """
/* Websites & SEO on the lead-follow-up kit */
.ws-hero-art picture,.ws-hero-art img{display:block;width:100%;height:auto;}
.ws-hero-art img{border-radius:16px;box-shadow:0 30px 60px -30px rgba(0,0,0,0.5);}
.fp-bens .fp-tile svg{width:22px;height:22px;}
.fp-sec .wrap .ws-note{display:block;margin:clamp(26px,3vw,40px) auto 0;max-width:720px;text-align:center;font-size:15.5px;line-height:1.6;color:#3d382f;}
.ws-note a{color:var(--gold-deep);text-decoration:underline;text-underline-offset:3px;}
.ws-designs{background:#0a0a0c;color:#fff;}
.ws-designs .fp-head p{color:#cfc9bd;}
.ws-designs .cwt-stage{margin-top:clamp(28px,3vw,44px);}
.fp-p a{color:var(--gold);text-decoration:underline;text-underline-offset:3px;}
"""


def _style() -> str:
    src = STYLE_SOURCE.read_text(encoding="utf-8")
    return max(re.findall(r"<style>(.*?)</style>", src, re.S), key=len).strip()


def _plain(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _ld() -> str:
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": URL + "#service", "name": "Websites & SEO",
         "serviceType": "Website design and hosting for home service businesses",
         "description": _plain(DESC), "provider": {"@id": SITE + "/#org"},
         "areaServed": {"@type": "Country", "name": "Canada"}, "url": URL,
         "offers": F.ld_offers()},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": F.PLAN_LABEL, "item": SITE + "/platform"},
            {"@type": "ListItem", "position": 3, "name": "Websites & SEO", "item": URL}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in FAQS]}
    return (f'<script type="application/ld+json">\n{json.dumps(graph, ensure_ascii=False, indent=2)}\n</script>\n'
            f'<script type="application/ld+json">\n{json.dumps(faq, ensure_ascii=False, indent=2)}\n</script>')


def page_html() -> str:
    pills = "\n".join(f"                <li>{CHECK}{p}</li>" for p in PILLS)
    problem = "\n".join(
        f'            <li><span class="fp-tile">{svg(ic)}</span><div><b>{b}</b><p>{p}</p></div></li>' for ic, b, p in PROBLEM)
    steps = "\n".join(
        f'            <li><span class="fp-step-ic">{svg(ic, "1.9")}</span><b>{b}</b><p>{p}</p></li>' for ic, b, p in STEPS)
    included = "\n".join(
        f'            <li><span class="fp-tile">{svg(ic)}</span><div><b>{b}</b><p>{p}</p></div></li>' for ic, b, p in INCLUDED)
    faqs = "\n".join(f'            <details><summary>{q}{CHEV}</summary><p>{a}</p></details>' for q, a in FAQS)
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
{_style()}
{carousel.CSS}
{EXTRA_CSS.strip()}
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
            <span class="fp-kick">Websites &amp; SEO</span>
            <h1 class="fp-h1" id="fp-title">{H1}</h1>
            <p class="fp-sub">{SUB}</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold" data-cta-loc="feature-hero">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-ink" data-cta-loc="feature-hero">See pricing</a></div>
            <ul class="fp-pills">
{pills}
            </ul>
            <p class="fp-note">Example design &bull; Not a client site</p>
        </div>
        <div class="fp-fit ws-hero-art">
            <picture>
                <source media="(max-width: 900px)" srcset="../img/custom-webs-hero-mock-m.webp 760w, ../img/custom-webs-hero-mock.webp 960w" sizes="(max-width: 900px) 92vw" width="960" height="760">
                <img src="../img/custom-webs-hero-mock.webp" srcset="../img/custom-webs-hero-mock-m.webp 760w, ../img/custom-webs-hero-mock.webp 960w" sizes="(max-width: 900px) 92vw, 52vw" alt="An example contractor website design shown in a browser window (example, not a client site)" fetchpriority="high" decoding="async" width="960" height="760">
            </picture>
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="problem">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">The problem</span>
            <h2 class="fp-h2">{PROBLEM_H2}</h2>
            <p>{PROBLEM_P}</p>
        </div>
        <ul class="fp-bens">
{problem}
        </ul>
    </div>
</section>

<section class="ws-designs fp-sec reveal" id="designs">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick">Example designs for trades</span>
            <h2 class="fp-h2">{DESIGNS_H2}</h2>
            <p>{DESIGNS_P}</p>
        </div>
{carousel.HTML}
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="how-it-works">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">How it works</span>
            <h2 class="fp-h2">From setup list to live site in four steps.</h2>
            <p>No technical work on your side. You tell us about the business; we do the rest.</p>
        </div>
        <ol class="fp-steps">
{steps}
        </ol>
    </div>
</section>

<section class="fp-cream fp-sec fp-sec-tight reveal" id="included">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">{INCLUDED_KICK}</span>
            <h2 class="fp-h2">{INCLUDED_H2}</h2>
        </div>
        <ul class="fp-bens">
{included}
        </ul>
        <p class="ws-note">{INCLUDED_NOTE}</p>
    </div>
</section>

<section class="fp-dark fp-sec reveal" id="faq">
    <div class="wrap fp-faq">
        <div>
            <span class="fp-kick">Frequently asked questions</span>
            <h2 class="fp-h2">Got questions? <span class="gold">We&rsquo;ve got answers.</span></h2>
            <p class="fp-p">The short version on websites, SEO and ownership. For everything else, see <a href="../faq.html">the FAQ</a>.</p>
        </div>
        <div class="fp-faq-list">
{faqs}
        </div>
    </div>
</section>

<section class="fp-cta reveal" style="--cta-img:url(../img/custom-website-finalsection-bg.webp)">
    <div class="wrap">
        <div class="fp-cta-copy">
            <span class="fp-kick">Ready to get started?</span>
            <h2 class="fp-h2">{CTA_H2}</h2>
            <p class="fp-p">{CTA_P}</p>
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
{carousel.JS}
</script>
</body>
</html>
"""


def main() -> None:
    html = apply_nav(page_html(), depth=1)
    body = re.sub(r"<[^>]+>", " ", html[html.find("<main"):html.find("</main>")])
    for w in ("built free", "free website", "Summit", "unlimited edits", "local SEO", "integration", "$97"):
        if w.lower() in body.lower():
            raise RuntimeError(f"forbidden copy on the page: {w!r}")
    if "Book a Free Demo" in body:  # the button label is site_facts.BOOK_LABEL ("Book a free demo")
        raise RuntimeError("forbidden button label on the page: 'Book a Free Demo'")
    OUT.write_bytes(html.encode("utf-8"))
    print("wrote", OUT.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
