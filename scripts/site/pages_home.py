# -*- coding: utf-8 -*-
"""The homepage. The words: 10-final-copy.md part 3, with the owner's own hero (December 29, 2026)."""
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
<p class="kind">{K.LEAF}Northern Peak Systems (NPS)<i> · </i><span>Field service software for Canadian trades</span></p>
<h1>Run your business <em>from the jobsite.</em></h1>
<p class="lede">Catch missed calls and follow up on quotes with <b>NPS&nbsp;Essentials</b>. Add estimates, scheduling and invoicing with <b>NPS&nbsp;Solo</b>.</p>
<div class="acts">{K.trial("home-hero")}<a class="btn btn-line" href="#pricing">Compare plans</a></div>
<ul class="ticks"><li>{K.MARK}14-day free trial</li><li>{K.MARK}No setup fee</li><li>{K.MARK}Cancel any time</li></ul>
{K.small_print(f'<b><span class="nb">Essentials {F.MONTHLY_LINE}</span> · <span class="nb">Solo {F.SOLO_MONTHLY_LINE}</span></b>')}
</div>
<div class="hero-app"><figure>{INBOX}
<div class="toast"><span>{K.OKAY}</span><p><b>Estimate approved</b>{E["customer"]} · {money("total")}</p></div><figcaption>Sample inbox</figcaption></figure></div></div></section>

{K.trades_strip("trades")}

<section class="sec grey" aria-labelledby="h-job"><div class="wrap">
<h2 id="h-job">One bathroom job, step by step</h2>
<div class="tiles">
<article class="tile a pic" id="features"><img class="bg" src="img/site/contractor.webp" alt="" loading="lazy" width="960" height="640"><div class="t">{K.IN}<h3>A new customer calls while you're working</h3><p>You can't pick up. NPS texts the caller back and asks what they need.</p><a class="link" href="features/missed-call-text-back.html">See what your callers get</a></div>
<figure class="thread"><p class="msg me">Hey, it's Mike with Copperlark Plumbing. Sorry I missed your call. What can I help you with? Reply STOP to opt out.</p><p class="msg">We want to add a bathroom in the basement. Can I send you a picture?</p></figure></article>
<article class="tile b gold" id="estimates"><div class="t">{K.SOLO}<h3>Give them a quote they can approve on their phone</h3></div>
<figure><div class="app app-card"><div class="app-pad"><p class="q">Estimate from Copperlark Plumbing</p><p class="ttl">Basement bathroom rough-in</p></div>
<div class="app-row"><span>Rough-in: toilet, vanity and shower</span><span>{money("rough_in")}</span></div><div class="app-row"><span>Plumbing permit</span><span>{money("permit")}</span></div>
<label class="opt"><input type="checkbox" id="valve"><span>Backwater valve <span class="app-tag n">Optional</span></span><span>{money("valve")}</span></label>
<div class="app-row"><span class="q">GST 5%</span><span id="est-gst">{GST_WITHOUT}</span></div><div class="est-total"><span>Total</span><output id="est-total" for="valve">{money("total_without_valve")}</output></div>
<div class="est-yes"><span class="app-btn g">{K.CHECK}<span class="nb">Approve version 1 · <span id="est-ok">{money("total_without_valve")}</span></span></span></div></div></figure><div class="t end"><a class="link" href="features/estimates.html">See how they say yes</a></div></article>
<article class="tile c white" id="estimate-follow-up"><div class="t">{K.IN}<h3>Follow up while the quote is still fresh</h3><p>Not everyone answers right away. NPS checks in by text up to three times, on days 2, 5 and 10. When your customer texts back, the follow-ups stop and you take over.</p><a class="link" href="features/lead-follow-up.html">See what the follow-ups say</a></div>
{K.days(F.FOLLOWUP_DAYS)}
<figure class="thread"><p class="when">Day 2. Ivy hasn't answered yet.</p><p class="msg me">Hi Ivy, Mike from Copperlark Plumbing here. Just making sure you got the quote. Any questions I can answer?</p></figure></article>
<article class="tile d pic" id="lead-management"><img class="bg" src="img/site/hvac.webp" alt="" loading="lazy" width="960" height="640" style="object-position:40% 50%"><div class="t">{K.SOLO}<h3>Put the approved work on your schedule</h3><p>When you're heading over, tap "On my way" to let them know.</p><a class="link" href="features/crm-and-booking.html">See how a visit goes</a></div>
<figure><img class="scr" src="img/site/app-on-my-way.webp" alt="The On my way screen: 20 minutes is picked, and the text to Ivy is ready to send" loading="lazy"></figure></article>
<article class="tile e white" id="invoices"><div class="t">{K.SOLO}<h3>Send the invoice before you start the truck</h3><p>Record a deposit or payment you've received and see the balance.</p><a class="link" href="features/invoices.html">See how you get paid</a></div>
<figure><img class="scr" src="img/site/home-invoice.webp" alt="Invoice INV-0023 for Ivy Chen: $3,410.00 of $4,410.00 still to pay, due December 31, with a Send invoice button" loading="lazy"></figure></article>
<article class="tile f ink" id="profit"><div class="t">{K.SOLO}<h3>See what the job earned after costs</h3><p class="big">{F.dollars(E["left_after_costs"] // 100)}</p><p>Enter your parts, other costs and hours, and see what's left before tax.</p><a class="link" href="features/invoices.html#what-it-made">See what goes into it</a></div>
<figure><img class="scr" src="img/site/app-profit.webp" alt="Job profit in the app: invoiced $4,200.00 before tax, parts $1,070.00, bought for this job $214.00, your time $910.00, left $2,006.00" loading="lazy"></figure></article>
<article class="tile g white" id="reputation"><div class="t">{K.IN}<h3>Ask for the Google review without the awkward part</h3><p>Tap "Job done" and NPS texts your customer your Google review link.</p><a class="link" href="features/review-automation.html">See what your customer gets</a></div>
<figure class="thread"><p class="msg me">Hi Ivy, thanks for choosing Copperlark Plumbing! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u> Anything not right? Reply here and I'll fix it.</p></figure></article>
</div>
<p class="small fine">One made-up job, not a real customer. {F.CALLERS_NOTE} The {F.dollars(E["left_after_costs"] // 100)} is what's left after the costs entered for this job. It doesn't account for business expenses you haven't included.</p>
</div></section>

<section class="nums" aria-labelledby="h-num"><div class="wrap"><h2 id="h-num">Two plans. Two prices.</h2>
<ul><li><strong>$0</strong><span>charged today, and no setup fee</span></li><li><strong>{F.TRIAL_DAYS} days</strong><span>free, from the day your office line goes live</span></li><li><strong>0</strong><span>contracts. Cancel any time</span></li></ul></div></section>

<section class="sec" id="pricing" aria-labelledby="h-fit"><div class="wrap">
<h2 id="h-fit">Which plan fits the way you work?</h2>
{K.short_cards("home-pricing")}
{K.under_cards()}
</div></section>

{K.callbar()}

<section class="sec" id="websites" aria-labelledby="h-web"><div class="wrap site-grid">
<div>{K.IN}<h2 id="h-web">A website you don't have to look after</h2><p class="lede">We build your website, keep it running and send new inquiries straight to your phone. Already have a site? It stays up until you've seen the new one and approved the switch.</p><a class="link" href="features/website.html">See example websites</a></div>
<figure class="site-pic"><div role="img" aria-label="Example website for a made-up plumbing business, and the alert the owner gets when somebody fills in its form"><div class="browser"><div class="browser-bar"><i>copperlark.example</i></div><div class="cl"><div class="cl-nav"><b>Copperlark Plumbing</b><span>(780) 555-0142</span></div><div class="cl-hero"><div><strong>Plumbing done right in Sherwood Park.</strong><p>Tell us what's wrong. Mike will get back to you himself.</p><span>Ask Mike about a job</span></div><img src="img/trades/plumbers.webp" alt="" width="480" height="600" loading="lazy"></div></div></div>
<div class="app app-card app-pad ask"><p class="q">New website inquiry</p><b class="ttl">Rosa Diaz</b><p>Kitchen tap won't shut off</p><div class="app-btns"><span class="app-btn g">Call back</span><span class="app-btn">Text back</span></div></div></div><figcaption class="small">Example, not a real business</figcaption></figure>
</div></section>

<section class="sec grey" id="math" aria-labelledby="h-math"><div class="wrap math">
<div><h2 id="h-math">How many extra jobs would cover your plan?</h2><p class="lede">Pick a plan. Put in what's left from a usual job after parts and other costs. We'll show how many of those pay for a month.</p></div>
<form class="math-form" onsubmit="return false" novalidate><fieldset><legend class="f-lab">Your plan</legend><div class="pick"><label><input type="radio" name="mplan" value="{F.ESSENTIALS["monthly"]}" data-name="NPS Essentials" checked><span>NPS Essentials<br>{F.ESSENTIALS["monthly_text"]} CAD</span></label><label><input type="radio" name="mplan" value="{F.SOLO["monthly"]}" data-name="NPS Solo"><span>NPS Solo<br>{F.SOLO["monthly_text"]} CAD</span></label></div></fieldset>
<div><label class="f-lab" for="keep">What's left from a usual job</label><div class="money"><span aria-hidden="true">$</span><input id="keep" type="text" inputmode="decimal" autocomplete="off" maxlength="9" aria-describedby="math-small"></div></div>
<output class="ans" id="ans" for="keep" aria-live="polite">Enter an amount to see the answer.</output><p class="small" id="math-small">This is arithmetic, not a promise of more work. Monthly price, before any sales tax.</p></form>
</div></section>

<section class="sec" id="working-with-us" aria-labelledby="h-set"><div class="wrap"><h2 id="h-set">We'll set it up with you</h2>
<ol class="steps"><li><i aria-hidden="true">1</i><div><h3>Show us how you work.</h3><p>Once you've picked a plan, tell us where your calls go, how you quote and what you never get around to.</p></div></li><li><i aria-hidden="true">2</i><div><h3>Bring your customers and open quotes.</h3><p>We bring them in with you, set up your local business number and start on your website.</p></div></li><li><i aria-hidden="true">3</i><div><h3>Try it with a friend's phone.</h3><p>Once your line is live, ask someone who has never called the new number to ring it, and don't pick up. You'll see the text they get and their reply on your phone.</p></div></li></ol>
<a class="link" href="how.html">How it starts, step by step</a></div></section>

<section class="close" id="faq" aria-labelledby="h-close"><div class="close-txt"><div><h2 id="h-close">See it on a job like yours</h2><p class="lede">Bring an example of a job you do often. In 15 minutes over Google Meet (a video call, on your phone or computer), we'll show you what the customer sees and what lands on your phone.</p>
<div class="acts">{K.trial("home-close", look="ink")}{K.demo("home-close")}</div>{K.small_print()}<a class="link" href="faq.html">Questions first? Read the short answers.</a></div></div><img src="img/site/electrician.webp" alt="An electrician working on a panel" loading="lazy" width="960" height="1443"></section>
'''
    K.write("index", "Field Service Software for Canadian Trades | Northern Peak Systems",
            "Manage missed calls and quote follow-ups with NPS Essentials. Choose NPS Solo for estimates, scheduling and invoicing. Both plans include a managed website.",
            main, ld=K.graph(ORG, WEBSITE),
            preload='<link rel="preload" as="image" href="img/site/hero-van.webp" media="(min-width:960px)">\n<link rel="preload" as="image" href="img/site/hero-van-m.webp" media="(max-width:959px)">\n')
