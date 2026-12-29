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

GST_WITHOUT = F.cents(E["total_without_valve"] - E["rough_in"] - E["permit"])
INBOX = K.phone("app-inbox", "The inbox in the NPS app: a leaking hot water tank marked urgent, Ivy Chen saying Thursday works for her, and a missed call that was texted back")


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
<div class="toast"><span>{K.OKAY}</span><p><b>Estimate approved</b>{E["customer"]} · {money("total")}</p></div><figcaption>Sample inbox</figcaption></figure></div></div></section>

{K.trades_strip("trades")}

<section class="sec grey" aria-labelledby="h-job"><div class="wrap">
<h2 id="h-job">From a missed call to a finished job</h2>
<p class="lede">See how NPS helps you handle a customer from their first phone call to their final invoice.</p>
<div class="tiles">
<article class="tile a pic" id="features"><img class="bg" src="img/site/contractor.webp" alt="" loading="lazy" width="960" height="640"><div class="t">{K.IN}<h3>You're under a sink. Your phone rings.</h3><p>NPS texts them back and asks about the job. Then it sums up what they need and where, as if you'd taken the call yourself. The conversation has already started, before they try the next name on the list.</p><a class="link" href="features/missed-call-text-back.html">See what your callers get</a></div>
<figure class="thread"><p class="msg me">Hey, it's Mike with Copperlark Plumbing. Sorry I missed your call. What can I help you with? Reply STOP to opt out.</p><p class="msg">We want to add a bathroom in the basement. Can I send you a picture?</p><p class="msg">6 Regency Dr, Sherwood Park</p><p class="when">What you see in NPS</p><img class="scr" src="img/site/home-call-summary.webp" alt="What Mike sees in the app. Missed call, new caller. Needs: a bathroom in the basement. Where: 6 Regency Dr, Sherwood Park. Urgent: they haven't said so." loading="lazy"></figure></article>
<article class="tile b gold" id="estimates"><div class="t">{K.SOLO}<h3>Send a quote they can approve on their phone</h3><p>They see the price, pick the extras and say yes. No printing, no phone tag.</p></div>
<figure><div class="app app-card"><div class="app-pad"><p class="q">Estimate from Copperlark Plumbing</p><p class="ttl">Basement bathroom rough-in</p></div>
<div class="app-row"><span>Rough-in: toilet, vanity and shower</span><span>{money("rough_in")}</span></div><div class="app-row"><span>Plumbing permit</span><span>{money("permit")}</span></div>
<label class="opt"><input type="checkbox" id="valve"><span>Backwater valve <span class="app-tag n">Optional</span></span><span>{money("valve")}</span></label>
<div class="app-row"><span class="q">GST 5%</span><span id="est-gst">{GST_WITHOUT}</span></div><div class="est-total"><span>Total</span><output id="est-total" for="valve">{money("total_without_valve")}</output></div>
<div class="est-yes"><span class="app-btn g">{K.CHECK}<span class="nb">Approve version 1 · <span id="est-ok">{money("total_without_valve")}</span></span></span></div></div></figure><div class="t end"><a class="link" href="features/estimates.html">See how they say yes</a></div></article>
<article class="tile c white" id="estimate-follow-up"><div class="t">{K.IN}<h3>No reply? NPS checks in.</h3><p>You send the quote and get back to work. NPS does the chasing, so you don't have to remember who's gone quiet. When they answer, you take it from there.</p><a class="link" href="features/lead-follow-up.html">See what the follow-ups say</a></div>
<figure class="thread"><p class="when">Ivy hasn't answered yet.</p><p class="msg me">Hi Ivy, Mike from Copperlark Plumbing here. Just making sure you got the quote. Any questions I can answer?</p><p class="msg">Got it, thanks. Can you still start mid-December?</p><p class="when">She's back, so the follow-ups stop.</p></figure></article>
<article class="tile d pic" id="lead-management"><img class="bg" src="img/site/hvac.webp" alt="" loading="lazy" width="960" height="640" style="object-position:40% 50%"><div class="t">{K.SOLO}<h3>Put the job on your calendar</h3><p>They get a reminder before you come, and one tap tells them you're on your way. That means fewer "are you still coming?" calls.</p><a class="link" href="features/crm-and-booking.html">See how a visit goes</a></div>
<figure><img class="scr" src="img/site/app-on-my-way.webp" alt="The On my way screen: 20 minutes is picked, and the text to Ivy is ready to send" loading="lazy"></figure></article>
<article class="tile e white" id="invoices"><div class="t">{K.SOLO}<h3>Send the invoice before you start the truck</h3><p>Spend fewer evenings on paperwork. Record a payment and see who still owes you.</p><a class="link" href="features/invoices.html">See how you get paid</a></div>
<figure><img class="scr" src="img/site/home-invoice.webp" alt="Invoice INV-0023 for Ivy Chen: $3,410.00 of $4,410.00 still to pay, due December 31, with a Send invoice button" loading="lazy"></figure></article>
<article class="tile f ink" id="profit"><div class="t">{K.SOLO}<h3>See what's left after job costs</h3><p class="big">{F.dollars(E["left_after_costs"] // 100)}</p><p>Enter your parts, other costs and hours. See what's left before tax, and which jobs are worth taking.</p><a class="link" href="features/invoices.html#what-it-made">See what goes into it</a></div>
<figure><img class="scr" src="img/site/app-profit.webp" alt="Job profit in the app: invoiced $4,200.00 before tax, parts $1,070.00, bought for this job $214.00, your time $910.00, left $2,006.00" loading="lazy"></figure></article>
<article class="tile g white" id="reputation"><div class="t">{K.IN}<h3>Make it easy to leave a Google review</h3><p>Tap "Job done." Your customer gets a photo of your crew with their name on it, then your Google review link. Send us the photo once and we set it up.</p><a class="link" href="features/review-automation.html">See what your customer gets</a></div>
<figure class="thread"><img class="msg-pic" src="img/site/home-crew-thanks.webp" alt="A photo of the crew, smiling, with the words Thanks, Ivy! across it" loading="lazy"><p class="msg me">Hi Ivy, thanks for choosing Copperlark Plumbing! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u> Anything not right? Reply here and I'll fix it.</p></figure></article>
</div>
<p class="small fine">One made-up job, not a real customer. {F.CALLERS_NOTE} The {F.dollars(E["left_after_costs"] // 100)} is what's left after the costs entered for this job. It doesn't account for business expenses you haven't included.</p>
</div></section>

<section class="sec" id="pricing" aria-labelledby="h-fit"><div class="wrap">
<h2 id="h-fit">Which plan fits the way you work?</h2>
<p class="lede">Both plans include a local business number, a customer inbox and a website we build and manage.</p>
{K.short_cards("home-pricing")}
{K.under_cards()}
</div></section>

{K.callbar()}

<section class="sec" id="websites" aria-labelledby="h-web"><div class="wrap site-grid">
<div><h2 id="h-web">Your website, built and managed for you.</h2><p class="lede"><b>Included with every plan.</b></p><p class="lede">We build your site and keep it up to date. When someone asks for a quote through your website, their request goes straight to your NPS inbox.</p><a class="link" href="features/website.html">See example websites</a></div>
{K.website_pic()}
</div></section>

<section class="sec grey" id="math" aria-labelledby="h-math"><div class="wrap math">
<div><h2 id="h-math">Would one more job cover your plan?</h2><p class="lede">Choose your plan and enter what you typically keep from a job after labour, materials and other direct costs.</p></div>
<form class="math-form" onsubmit="return false" novalidate><fieldset><legend class="f-lab">Your plan</legend><div class="pick"><label><input type="radio" name="mplan" value="{F.ESSENTIALS["monthly"]}" data-name="NPS Essentials" checked><span>NPS Essentials<br>{F.ESSENTIALS["monthly_text"]} CAD</span></label><label><input type="radio" name="mplan" value="{F.SOLO["monthly"]}" data-name="NPS Solo"><span>NPS Solo<br>{F.SOLO["monthly_text"]} CAD</span></label></div></fieldset>
<div><label class="f-lab" for="keep">What you keep from a typical job</label><div class="money"><span aria-hidden="true">$</span><input id="keep" type="text" inputmode="decimal" autocomplete="off" maxlength="9" aria-describedby="math-small"></div></div>
<output class="ans" id="ans" for="keep" aria-live="polite">Enter an amount to see the answer.</output><p class="small" id="math-small">This is arithmetic, not a promise of more work. Monthly price, before any sales tax.</p></form>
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
