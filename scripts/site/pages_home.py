# -*- coding: utf-8 -*-
"""The homepage. The words are the owner's own (December 29, 2026: 9-owner-answers.md, "Homepage words")."""
import kit as K

F, E = K.F, K.E


def money(name):
    return F.cents(E[name])


def offer(plan):
    """The company's two offers, one entry each. Prices as on the pricing page."""
    p = F.PLANS[plan]

    def price(amount, unit):
        return {"@type": "UnitPriceSpecification", "price": str(amount), "priceCurrency": "CAD",
                "referenceQuantity": {"@type": "QuantitativeValue", "value": "1", "unitCode": unit}}

    return {"@type": "Offer", "name": p["label"], "price": str(p["monthly"]), "priceCurrency": "CAD", "url": K.SITE + "pricing",
            "priceSpecification": [price(p["monthly"], "MON"), price(p["annual"], "ANN")],
            "itemOffered": {"@type": "Service", "name": p["label"], "description": p["summary"]}}


ORG = {"@type": ["ProfessionalService", "LocalBusiness"], "@id": K.SITE + "#org", "name": F.BRAND, "url": K.SITE,
       "logo": K.SITE + "favicon.png", "image": K.SITE + "favicon.png", "description": F.POSITIONING, "email": F.EMAIL,
       "telephone": "+1-587-200-5649", "priceRange": "$$",
       "founder": {"@type": "Person", "name": "Matthew McGuire", "url": K.SITE + "about"},
       "makesOffer": [offer("essentials"), offer("solo")],
       "address": {"@type": "PostalAddress", "addressLocality": "Edmonton", "addressRegion": "AB", "addressCountry": "CA"},
       "areaServed": K.areas()}
WEBSITE = {"@type": "WebSite", "@id": K.SITE + "#website", "url": K.SITE, "name": F.BRAND, "publisher": {"@id": K.SITE + "#org"}}

INBOX = K.phone("app-inbox", "The inbox in the NPS app: a leaking hot water tank marked urgent, Ivy Chen saying Thursday works for her, and a missed call that was texted back")


def card(k: str, id: str, to: str, img: str, pos: str, head: str, words: str, ui: str) -> str:
    """One photo card: the whole card is the link. Two or three words on top, one short line, one piece of the app."""
    return (f'<a class="fc fc-{k}" id="{id}" href="{to}"><img src="img/site/{img}.webp" alt="" loading="lazy" style="object-position:{pos}">'
            f'<div class="fc-t"><h3>{head}</h3><p>{words}</p></div><div class="fc-u" aria-hidden="true">{ui}</div></a>')


def build():
    main = f'''
<section class="hero"><picture class="hero-bg"><source media="(max-width:959px)" srcset="img/site/hero-van-m.webp" width="1223" height="793"><img src="img/site/hero-van.webp" alt="A tradesman beside his open van at the end of the day, smiling at his phone" width="1983" height="793" fetchpriority="high"></picture>
<div class="hero-in"><div class="hero-txt">
<p class="kind">{K.LEAF}Built for Canadian trades</p>
<h1>Run your business <em>from the jobsite.</em></h1>
<p class="lede">Everything you need to win more work, manage your jobs and grow your trades business.</p>
<div class="acts">{K.trial("home-hero")}<a class="btn btn-line" href="#pricing">Compare plans</a></div>
<ul class="ticks"><li>{K.MARK}14-day free trial</li><li>{K.MARK}No setup fee</li><li>{K.MARK}Cancel any time</li></ul>
<p class="small"><b><span class="nb">Essentials {F.MONTHLY_LINE}</span> · <span class="nb">Solo {F.SOLO_MONTHLY_LINE}</span></b></p>
</div>
<div class="hero-app"><figure>{INBOX}
<div class="toast"><span>{K.OKAY}</span><p><b>Estimate approved</b>{E["customer"]} · {money("total")}</p></div></figure></div></div></section>

{K.trades_strip("trades")}

<section class="sec grey" aria-labelledby="h-job"><div class="wrap">
<h2 id="h-job">From a missed call to a finished job</h2>
<p class="lede">See how NPS keeps customers in the loop while you're on the tools.</p>
<p class="fc-h">Included in both plans</p>
<div class="fcs">
{card("a", "features", "features/missed-call-text-back.html", "card-calls", "50% 50%", "Recover missed calls", "NPS texts new callers back when you can't pick up.",
      '<p class="msg me">Hey, it\'s Mike with Copperlark Plumbing. Sorry I missed your call. What can I help you with?</p><p class="msg">We want to add a bathroom in the basement.</p><img class="scr" src="img/site/home-call-summary.webp" alt="" loading="lazy">')}
{card("b", "estimate-follow-up", "features/lead-follow-up.html", "card-follow", "50% 30%", "Follow up on quotes", "NPS checks in for you, and stops when they reply.",
      '<p class="msg me">Just making sure you got the quote. Any questions I can answer?</p><p class="msg">Got it, thanks. Can you still start mid-December?</p>')}
{card("c", "reputation", "features/review-automation.html", "crew-van", "30% 30%", "Ask for reviews", "Send your Google review link while the job is still fresh.",
      '<p class="msg me">Thanks, Ivy! If you have 30 seconds, a quick Google review would really help: <u>your Google review link</u></p>')}
</div>
<p class="fc-h">Added with NPS Solo</p>
<div class="fcs solo">
{card("d", "estimates", "features/estimates.html", "card-quote", "70% 40%", "Quote and book jobs", "Send a quote for approval, then put the job on your calendar.",
      f'<div class="app app-card"><p class="row"><span>Basement bathroom rough-in</span><b>{money("total")}</b></p><p class="ok">{K.OKAY}Approved by {E["customer"]}</p><p class="row"><span>On your calendar</span><b>Tue, Dec 15</b></p></div>')}
{card("e", "invoices", "features/invoices.html", "card-invoice", "50% 30%", "Invoice on site", "Send the invoice before you start the truck.",
      f'<div class="app app-card"><p class="row"><span>Invoice INV-0023</span><span>{E["customer"]}</span></p><p class="row sum"><span>Still to pay</span><b>{money("left_to_pay")}</b></p><span class="app-btn g">Send invoice</span></div>')}
{card("f", "profit", "features/invoices.html#what-it-made", "card-costs", "30% 30%", "Track job costs", "Compare what you billed with the job costs you recorded.",
      f'<div class="app app-card"><p class="row"><span>Billed</span><span>{money("billed")}</span></p><p class="row"><span>Job costs</span><span>{F.cents(E["parts"] + E["bought"] + E["time"])}</span></p><p class="row sum"><span>Left</span><b>{money("left_after_costs")}</b></p></div>')}
</div>
<p class="fc-go"><a class="btn btn-ink" href="how-it-works.html">See a job step by step <span aria-hidden="true">&rarr;</span></a></p>
</div></section>

<section class="sec" id="pricing" aria-labelledby="h-fit"><div class="wrap">
<h2 id="h-fit">Which plan fits the way you work?</h2>
<p class="lede">Both plans include a local business number, a customer inbox and a website we build and manage.</p>
{K.short_cards("home-pricing")}
{K.under_cards()}
</div></section>

{K.trialbar("home-band")}

<section class="sec" id="websites" aria-labelledby="h-web"><div class="wrap site-grid">
<div><h2 id="h-web">Your website, built and managed for you.</h2><p class="lede"><b>Included with every plan.</b></p><p class="lede">We build your site and keep it up to date. When someone asks for a quote through your website, their request goes straight to your NPS inbox.</p><a class="link" href="features/website.html">See example websites</a></div>
{K.website_pic()}
</div></section>

<section class="sec grey" id="math" aria-labelledby="h-math"><div class="wrap math">
<div><h2 id="h-math">Would one more job cover your plan?</h2><p class="lede">Choose your plan and enter what you typically keep from a job after labour, materials and other direct costs.</p></div>
<form class="math-form" onsubmit="return false" novalidate><fieldset><legend class="f-lab">Your plan</legend><div class="pick"><label><input type="radio" name="mplan" value="{F.ESSENTIALS["monthly"]}" data-name="NPS Essentials" checked><span>NPS Essentials<br>{F.ESSENTIALS["monthly_text"]} CAD</span></label><label><input type="radio" name="mplan" value="{F.SOLO["monthly"]}" data-name="NPS Solo"><span>NPS Solo<br>{F.SOLO["monthly_text"]} CAD</span></label></div></fieldset>
<div><label class="f-lab" for="keep">What you keep from a typical job</label><div class="money"><span aria-hidden="true">$</span><input id="keep" type="text" inputmode="decimal" autocomplete="off" maxlength="9"></div></div>
<output class="ans" id="ans" for="keep" aria-live="polite">Enter an amount to see the answer.</output></form>
</div></section>

<section class="sec" id="working-with-us" aria-labelledby="h-set"><div class="wrap"><h2 id="h-set">We'll set it up with you</h2>
<ol class="steps"><li><i aria-hidden="true">01</i><div><h3>Tell us where your calls go.</h3><p>We'll help set up your local business number and choose which phone rings.</p></div></li><li><i aria-hidden="true">02</i><div><h3>Bring your customers and open quotes.</h3><p>We'll help you import your contacts and choose which quotes need a follow-up.</p></div></li><li><i aria-hidden="true">03</i><div><h3>See it work on your phone.</h3><p>We'll test a missed call together so you can see the text your customer gets and where their reply lands.</p></div></li></ol>
<a class="link" href="how.html">How it starts, step by step</a></div></section>

<section class="close" id="faq" aria-labelledby="h-close"><div class="close-txt"><div><h2 id="h-close">See it on a job like yours</h2><p class="lede">Bring an example of a job you do often. In 15 minutes over Google Meet (a video call, on your phone or computer), we'll show you what the customer sees and what lands on your phone.</p>
<div class="acts">{K.trial("home-close", look="ink")}{K.demo("home-close")}</div>{K.small_print()}<a class="link" href="faq.html">Questions first? Read the short answers.</a></div></div><img src="img/site/electrician.webp" alt="An electrician working on a panel" loading="lazy" width="960" height="1443"></section>
'''
    K.write("index", "Field Service Software for Canadian Trades | Northern Peak Systems",
            "Field service software built for the person who does the work and runs the business. Win more work, manage your jobs and send the invoice from your phone.",
            main, ld=K.graph(ORG, WEBSITE),
            preload='<link rel="preload" as="image" href="img/site/hero-van.webp" media="(min-width:960px)">\n<link rel="preload" as="image" href="img/site/hero-van-m.webp" media="(max-width:959px)">\n')
