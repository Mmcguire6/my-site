# -*- coding: utf-8 -*-
"""Generate the comparison page (SEO Task 9, 2026-12-03): /compare/answering-service-vs-missed-call-text-back.

Run from the my-site directory:  python gen_compare.py
Writes compare/<slug>.html in the feature-page design language: the page CSS is the main <style>
block of features/missed-call-text-back.html, read at build time (same approach as gen_trades.py),
plus EXTRA_CSS for the comparison table. Header, mobile menu and footer come from index.html via
sync_nav.apply_nav().

The page answers the buyer question in its first two sentences, gives an honest trade-off, and says
plainly when an answering service is the better choice. Facts: confirmed product facts only (NPS
Essentials, Matt's decisions 2026-12-22: price and plan name from site_facts.py; no setup fee, no
contract, cancel any time; no go-live date is promised; text written during setup and changeable any
time; replies alert the owner's phone; the call and the texts sit together in the owner's inbox; there
is no online booking in Essentials; the demo is free and over Google Meet). The only statistic is Invoca's
27% unanswered-calls figure (May 2024), linked to its source. Answering-service pricing is described
as a model only (per-minute / per-call, minimums, surcharges, overage, notice) with no dollar figures.

TODO(Matt): add a sourced Canadian answering-service price range (source + year) to COST_FAQ once one
exists that isn't a vendor estimate. The page says "we don't quote a range here" until then.
TODO(Matt): confirm whether an "Is this an emergency?" reply triggers any priority alert beyond the
normal reply alert. The page only claims the normal reply alert (confirmed on both feature pages) and
says the wording is set up with the owner during setup.

After running this: python sync_nav.py (header + Markdown alternate link), python -c "import
gen_locations as g; g.build_sitemap()", then python gen_md.py (Markdown copy, llms.txt).
"""
from __future__ import annotations
import html as H
import json
import re
from pathlib import Path
from sync_nav import apply_nav
import site_facts as F

ROOT = Path(__file__).parent
OUT = ROOT / "compare"
SITE = "https://northernpeaksystems.ca"
STYLE_SOURCE = ROOT / "features" / "missed-call-text-back.html"
INVOCA = "https://invoca.com/blog/how-much-missed-sales-calls-cost-home-services-businesses"
INVOCA_LINK = f'<a href="{INVOCA}" target="_blank" rel="noopener">Invoca, 2024</a>'

SLUG = "answering-service-vs-missed-call-text-back"
TITLE = "Answering Service vs Missed-Call Text-Back for Trades"
H1 = 'Answering Service vs <span class="gold">Missed-Call Text-Back</span>'
DESC = ("A fair comparison for small trades businesses: what the caller experiences, cost model, after-hours and "
        "emergency calls, who owns the conversation, and when an answering service is the better choice.")
POSITIONING = ("Northern Peak Systems is a missed-call text-back and lead follow-up system for Canadian trades: it texts "
               "back every missed call and follows up on every lead and estimate until the customer replies.")

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
CHEV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>')

# ---------------------------------------------------------------- copy

QUESTION = "Answering service vs missed-call text-back: which is better for a small trades business?"

ANSWER = [
    # the two-sentence answer, with the one sourced fact
    ("For most owner-operators and one-to-three-truck shops, missed-call text-back is the better first buy: it replies to "
     "every missed call in seconds for a flat monthly fee, and about 1 in 4 (27%) of calls to home-service businesses go "
     f"unanswered ({INVOCA_LINK}), so there is a lot to catch. An answering service is the better choice when the caller "
     "needs a live voice right away: emergency dispatch around the clock, or commercial accounts whose contract requires a "
     "live answer."),
    # the honest trade-off (~110 words)
    ("The honest trade-off is a person versus speed and ownership. A live agent can calm a caller, ask scripted questions "
     "and page whoever is on call, which no text can do. In return you pay by the minute or by the call, the agent usually "
     "can&rsquo;t quote the job, and the conversation sits in the service&rsquo;s system until a message reaches you. "
     "Text-back costs the same whether you miss five calls or fifty, the caller can tell you what they need by text, "
     "and every text lands in your own inbox. But it is not a live answer: some callers won&rsquo;t "
     "text, and someone on your side still has to reply. Many shops run both."),
]

HOW = [
    ("Answering service",
     "A live person at the service answers your line, usually from a script you provide. They take a message, answer basic "
     "questions, and on some plans page your on-call tech or book into a calendar you share. You get the message by text, "
     "email or a portal and call the customer back."),
    ("Missed-call text-back",
     "Your line rings through to you as it always has. If nobody answers, the caller gets an automatic text in seconds and "
     "the conversation continues by text on your phone or computer. The call and the texts sit together in your own "
     "inbox. That&rsquo;s <a href=\"../features/missed-call-text-back.html\">missed-call text-back</a>."),
]

TABLE_HEAD = ["", "Answering service", "Missed-call text-back", "Both together"]
TABLE = [
    ("What the caller experiences",
     "A person answers, takes their details and either answers the question, relays a message or pages someone.",
     "The call rings to you. If it&rsquo;s missed, a text arrives in seconds and the caller replies by text; the "
     "conversation then continues with you.",
     "A person on live calls; a text if the call rings out or the caller hangs up."),
    ("Who can book or quote the job",
     "The agent takes details and may book into a calendar you share. Quoting stays with you, after a callback.",
     "You do, by text or when you call back. The caller tells you what they need in their reply.",
     "Either way, booking and quoting stay with you."),
    ("After-hours coverage",
     "Usually offered, often as a separate plan or a surcharge.",
     "Automatic, 24 hours a day, at the same price at 2 a.m. as at 2 p.m.",
     "A live voice when you pay for it; the text-back whenever the live line is missed."),
    ("Emergency calls",
     "A live voice can triage and dispatch on the spot.",
     "Not a live answer. The caller is waiting on your reply, so the text can ask whether it&rsquo;s an emergency and the "
     "reply alerts your phone. Gas smells go to the gas utility or 911 either way.",
     "Live for true emergencies, text-back for everything else."),
    ("Monthly cost model",
     "Per-minute or per-call plans, usually with a monthly minimum; the bill rises with call volume.",
     f"{F.MONTHLY_LINE} flat in {F.PLAN_LABEL}, no per-call fees.",
     "The two added together."),
    ("Contract terms",
     "Varies by provider: check minimums, setup fees and the notice period.",
     "No contract, no setup fee, cancel any time.",
     "Each on its own terms."),
    ("Who owns the customer conversation",
     "The agent, relayed to you as a message. The transcript lives in the service&rsquo;s system.",
     "You. The call and the texts sit together in your own inbox.",
     "You own the text side; messages from the service have to be entered into your records."),
    ("Setup time",
     "Varies by provider; the service needs your script, FAQs and calendar access before it can go live.",
     "We set up your line and build your website with you; how long it takes depends on the phone companies&rsquo; "
     "checks on your new number.",
     "Both, in parallel."),
]

SERVICE_WINS = [
    ("Heavy emergency or after-hours volume.",
     "If a real share of your calls are emergencies and the caller needs a live voice this minute, a person on the line is "
     "worth paying for. A text, however fast, asks them to wait for you."),
    ("Commercial or property-management accounts.",
     "Some contracts promise a live answer within a set time. A text-back doesn&rsquo;t meet that term, so those accounts "
     "need a service or on-call staff."),
    ("Owners who never check texts.",
     "If you won&rsquo;t look at your phone until the end of the day, the caller&rsquo;s reply sits unanswered and "
     "you&rsquo;ve gained nothing. A service relays the message and can call you."),
    ("Customers who won&rsquo;t text back.",
     "Some callers will not reply to a text, and anyone calling from a landline can&rsquo;t. If that is most of your "
     "customer base, a live answer serves them better."),
]

TEXTBACK_WINS = [
    ("Owner-operators and one-to-three-truck shops.",
     "You answer the phone yourself between jobs and miss calls because you&rsquo;re working, not because you&rsquo;re "
     "closed. A text-back catches those calls without a monthly bill that grows with volume. See how it runs for "
     "<a href=\"../trades/plumbing.html\">plumbing companies</a>."),
    ("Callers who hang up before voicemail.",
     "Many people won&rsquo;t leave a message, and they rarely call back once they&rsquo;ve reached the next company. A text "
     "in seconds gives them a reason to stay."),
    ("Keeping the conversation and the record in your hands.",
     "Every text and the original call sit together in your own inbox, so you&rsquo;re never waiting on "
     "a relayed message or reading someone else&rsquo;s notes."),
    ("Cost.",
     f"A flat {F.MONTHLY_LINE} covers text-back and the rest of {F.PLAN_LABEL}, with no per-call or per-minute fees. An "
     "answering service bills by usage, so a busy month costs more."),
]

BOTH = [
    ("Plenty of trades businesses run both. The answering service takes the live calls, especially after hours and "
     "emergencies, and the text-back is the safety net: when the service misses a call, the caller hangs up on hold, or "
     "everyone is busy, the text still goes out in seconds and the lead doesn&rsquo;t walk."),
    ("How the two share your number depends on how your calls are routed today, and it&rsquo;s one of the things we go "
     "through on the demo. If you&rsquo;re weighing the whole missed-call problem, not just this choice, start with our "
     "guide to <a href=\"../blog/stop-losing-jobs-to-missed-calls.html\">stopping lost jobs from missed calls</a>."),
]

NP_P = (f"{POSITIONING} Missed-call text-back is part of <a href=\"../pricing.html\">{F.PLAN_LABEL}</a> at {F.MONTHLY_LINE} "
        f"flat (or {F.ANNUAL_LINE}), with no contract and no setup fee; cancel any time. We&rsquo;re based in Edmonton, Alberta, "
        "and work with trades across Canada. The demo is free and happens over Google Meet.")

COST_FAQ = ("Most services bill by the minute or by the call, usually on top of a monthly minimum, with extras for after-hours "
            "or holiday coverage and an overage rate once you pass your plan. Published figures vary widely and come mostly "
            "from providers themselves, so we don&rsquo;t quote a range here. Get written quotes in Canadian dollars and ask "
            "every service for the same six things: the per-minute or per-call rate, the monthly minimum, any setup fee, "
            "after-hours or holiday surcharges, the overage rate, and the notice period to cancel.")

FAQS = [
    ("Is missed-call text-back better than an answering service?",
     "For most small trades businesses, yes, as the first thing to buy: it replies to every missed call in seconds, costs a "
     "flat monthly fee, and keeps the conversation on your own phone and customer record. An answering service is better "
     "when callers need a live voice right away, when a contract requires a live answer, or when your customers won&rsquo;t "
     "text. Many shops run both."),
    ("How much does an answering service cost in Canada?", COST_FAQ),
    ("Can I use both?",
     "Yes. The service answers the live calls and the text-back covers the ones it misses, so a caller who rings out or "
     "hangs up still gets a text in seconds. How the two share your number depends on how your calls are routed today, "
     "which is one of the things we go through on the demo."),
    ("Does missed-call text-back work for emergency calls?",
     "It is not a live answer, so for a true emergency the caller is waiting on your reply. The text can ask whether the "
     "call is an emergency, and the reply alerts your phone like any other reply, so you can call them straight back; we "
     "set that wording up with you during setup. One exception: anyone who smells gas should contact the gas utility or "
     "911 before anything else, and no text-back is the tool for that call."),
    ("What does the text-back message say?",
     "Whatever fits your business. A typical one reads: &ldquo;Hi, thanks for calling [your business], sorry we missed you. "
     "How can we help?&rdquo; We write it with you during setup so it sounds like you, and you can change it any time."),
]

PILLS = ["Written for 1&ndash;5 truck trades businesses", "Says when the answering service wins", "No vendor names, no made-up prices"]

EXTRA_CSS = """
.fp-cream .btn-line{color:#15140f;border-color:rgba(21,20,15,0.55);}
.fp-p a,.fp-lede a,.fp-sub a{color:var(--gold);text-decoration:underline;text-underline-offset:3px;}
/* comparison page: copy-only hero, answer block, 2-up cards, side-by-side table */
.cp-hero .fp-hero-grid{grid-template-columns:minmax(0,1fr);max-width:960px;}
.cp-hero .fp-sub{max-width:44em;}
.cp-answer{max-width:860px;margin:0 auto;text-align:left;}
.cp-answer p{margin-top:18px;font-size:clamp(16px,1.25vw,18px);line-height:1.65;color:#3d382f;}
.cp-answer p:first-of-type{font-size:clamp(17px,1.35vw,20px);color:var(--ink);}
.fp-bens.cp-two{grid-template-columns:repeat(2,minmax(0,1fr));}
.cp-scroll{overflow-x:auto;margin-top:clamp(28px,3vw,44px);-webkit-overflow-scrolling:touch;}
.cp-table{width:100%;min-width:780px;border-collapse:separate;border-spacing:0;font-size:15px;line-height:1.55;color:#cfc9bd;text-align:left;}
.cp-table th,.cp-table td{padding:16px 18px;vertical-align:top;border-bottom:1px solid rgba(255,255,255,0.08);}
.cp-table thead th{font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold-2);border-bottom:1px solid rgba(210,162,76,0.4);}
.cp-table tbody th{font-weight:700;color:#f2efe9;width:17%;}
.cp-table td.cp-hot{background:rgba(210,162,76,0.06);}
.cp-both .fp-p{max-width:46em;margin-left:auto;margin-right:auto;}
.cp-np{max-width:860px;margin:0 auto;text-align:center;}
.cp-np p{margin-top:18px;font-size:clamp(16px,1.25vw,18px);line-height:1.65;color:#3d382f;}
.cp-np .fp-actions{justify-content:center;}
@media(max-width:760px){.fp-bens.cp-two{grid-template-columns:minmax(0,1fr);}}
"""


def _plain(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _style() -> str:
    src = STYLE_SOURCE.read_text(encoding="utf-8")
    m = re.search(r"<style>(.*?)</style>", src, re.S)
    if not m:
        raise RuntimeError("feature page stylesheet not found")
    return m.group(1).strip()


def _ld(url: str) -> str:
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": TITLE, "description": DESC,
         "inLanguage": "en-CA", "isPartOf": {"@type": "WebSite", "url": SITE + "/", "name": "Northern Peak Systems"},
         "about": [{"@type": "Thing", "name": "Telephone answering service"},
                   {"@type": "Service", "name": "Missed-Call Text-Back", "provider": {"@id": SITE + "/#org"}}],
         "publisher": {"@id": SITE + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Missed-call text-back", "item": SITE + "/features/missed-call-text-back"},
            {"@type": "ListItem", "position": 3, "name": _plain(H1), "item": url}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in FAQS]}
    return (f'<script type="application/ld+json">\n{json.dumps(graph, ensure_ascii=False, indent=2)}\n</script>\n'
            f'<script type="application/ld+json">\n{json.dumps(faq, ensure_ascii=False, indent=2)}\n</script>')


def _cards(items: list[tuple[str, str]]) -> str:
    return "\n".join(f'                <li><span class="fp-tile">{CHECK}</span><div><b>{b}</b><p>{p}</p></div></li>' for b, p in items)


def _table() -> str:
    head = "".join(f"<th scope=\"col\">{h}</th>" for h in TABLE_HEAD)
    rows = "\n".join(
        f'                <tr><th scope="row">{r}</th><td>{a}</td><td class="cp-hot">{b}</td><td>{c}</td></tr>'
        for r, a, b, c in TABLE)
    return f'                <thead><tr>{head}</tr></thead>\n                <tbody>\n{rows}\n                </tbody>'


def page_html() -> str:
    url = f"{SITE}/compare/{SLUG}"
    answer = "\n".join(f"            <p>{p}</p>" for p in ANSWER)
    both = "\n".join(f'            <p class="fp-p">{p}</p>' for p in BOTH)
    faqs = "\n".join(f'                <details><summary>{q}{CHEV}</summary><p>{a}</p></details>' for q, a in FAQS)
    pills = "\n".join(f'                <li>{CHECK}{p}</li>' for p in PILLS)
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
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{H.escape(DESC, quote=True)}">
<meta property="og:site_name" content="Northern Peak Systems">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">

{_ld(url)}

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
<section class="fp-hero cp-hero" style="--hero-img:url(../img/missed-call-hero-bg.webp)" aria-labelledby="fp-title">
    <div class="wrap fp-hero-grid">
        <div class="fp-hero-copy">
            <span class="fp-kick">Compare</span>
            <h1 class="fp-h1" id="fp-title">{H1}</h1>
            <p class="fp-sub">A fair comparison for small trades businesses: what the caller experiences, who can book the job, after-hours and emergency calls, the cost model, and who owns the conversation. Including when the answering service is the better choice.</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold" data-cta-loc="compare-hero">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line" data-cta-loc="compare-hero">See pricing</a></div>
            <ul class="fp-pills">
{pills}
            </ul>
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="answer">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">The short answer</span>
            <h2 class="fp-h2">{QUESTION}</h2>
        </div>
        <div class="cp-answer">
{answer}
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="how" style="padding-top:0">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">The two options</span>
            <h2 class="fp-h2">How each one works.</h2>
        </div>
        <ul class="fp-bens cp-two">
{_cards(HOW)}
        </ul>
    </div>
</section>

<section class="fp-dark fp-sec reveal" id="side-by-side">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick">Side by side</span>
            <h2 class="fp-h2">Side by side: <span class="gold">what you actually get.</span></h2>
            </div>
        <div class="cp-scroll">
            <table class="cp-table">
{_table()}
            </table>
        </div>
        <p class="fp-cap">The middle column is {F.PLAN_LABEL}&rsquo; text-back; the answering-service column describes how those services generally work, not any one provider.</p>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="answering-service-wins">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">Straight talk</span>
            <h2 class="fp-h2">When an answering service is the better choice.</h2>
        </div>
        <ul class="fp-bens cp-two">
{_cards(SERVICE_WINS)}
        </ul>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="text-back-wins" style="padding-top:0">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick fp-kick-c">The other side</span>
            <h2 class="fp-h2">When missed-call text-back is the better choice.</h2>
        </div>
        <ul class="fp-bens cp-two">
{_cards(TEXTBACK_WINS)}
        </ul>
    </div>
</section>

<section class="fp-dark fp-sec reveal cp-both" id="both">
    <div class="wrap">
        <div class="fp-head">
            <span class="fp-kick">The third option</span>
            <h2 class="fp-h2">Using <span class="gold">both.</span></h2>
{both}
        </div>
    </div>
</section>

<section class="fp-cream fp-sec reveal" id="northern-peak">
    <div class="wrap">
        <div class="cp-np">
            <span class="fp-kick fp-kick-c">Northern Peak Systems</span>
            <h2 class="fp-h2">What Northern Peak does.</h2>
            <p>{NP_P}</p>
            <div class="fp-actions"><a href="../book.html" class="btn btn-gold fp-btn" data-cta-loc="compare-cta">{F.BOOK_LABEL} <span class="arr">&rarr;</span></a><a href="../pricing.html#plans" class="btn btn-line fp-btn" data-cta-loc="compare-cta">See pricing</a></div>
        </div>
    </div>
</section>

<section class="fp-dark fp-sec reveal" id="faq">
    <div class="wrap fp-faq">
        <div>
            <span class="fp-kick">Frequently asked questions</span>
            <h2 class="fp-h2">Questions about <span class="gold">the two options.</span></h2>
            <p class="fp-p">Pricing, contracts and setup time for {F.PLAN_LABEL} are in <a href="../faq.html">the FAQ</a>.</p>
        </div>
        <div class="fp-faq-list">
{faqs}
        </div>
    </div>
</section>
<!-- TODO(Matt): add a sourced Canadian answering-service price range (source + year) to the cost FAQ. -->
<!-- TODO(Matt): confirm whether an "Is this an emergency?" reply triggers any priority alert beyond the normal reply alert. -->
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
    html = apply_nav(page_html(), depth=1)
    path = OUT / f"{SLUG}.html"
    path.write_bytes(html.encode("utf-8"))
    print("wrote", path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
