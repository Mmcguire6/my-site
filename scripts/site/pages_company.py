# -*- coding: utf-8 -*-
"""how, faq, about, contact, book, 404, welcome, client, terms, privacy.

Only this group edits this file and css/company.css. See README.md for the pieces.
The words: 5-copy.md sections 6 to 11, with 11-build-changes.md and 10-final-copy.md on top.

terms.html and privacy.html keep their own words: legal() reads them out of the page itself, between the
<!-- words --> marks, and writes the same words back with today's menu, look and footer around them. To change a
legal word, change it in terms.html or privacy.html and build.
"""
import re

import kit as K

F, E = K.F, K.E
NAME = "Northern Peak Systems (NPS)"
ORG = {"@type": ["ProfessionalService", "LocalBusiness"], "@id": K.SITE + "#org", "name": F.BRAND, "url": K.SITE,
       "logo": K.SITE + "favicon.png", "email": F.EMAIL, "telephone": "+1-587-200-5649", "priceRange": "$$",
       "founder": {"@type": "Person", "name": "Matthew McGuire", "url": K.SITE + "about"},
       "address": {"@type": "PostalAddress", "addressLocality": "Edmonton", "addressRegion": "AB", "addressCountry": "CA"},
       "areaServed": K.areas()}
EMAIL_LINK = f'<a href="mailto:{F.EMAIL}">{F.EMAIL}</a>'
PHONE_LINK = f'<a class="nb" href="{F.PHONE_HREF}">{F.PHONE}</a>'
COMPARE = K.link(F.COMPARE_LABEL, F.PRICING_URL)


def top(cls, *a, **k):
    """The kit's page top with a class of ours, for the small differences in company.css."""
    return K.page_top(*a, **k).replace('class="sub', f'class="sub {cls}', 1)


# ---------------------------------------------------------------- how it starts
# Lite is steps 1 to 3. The number comes with NPS Solo and the website with NPS Complete, each when they want it.

_DEMO = '<a href="book.html">Book a free 15-minute demo</a>'
_FIELDS = ("Your email", "Your trade", "Your cell", "Your province")
_FIRST = (("Sign up. No card.", f"Four short answers and you're in the app. Rather see it first? {_DEMO} over Google Meet.")
          if F.SIGNUP_OPEN else
          ("See it first.", f"{_DEMO} over Google Meet. If you like it, we get you set up from there."))
STEPS = [
    _FIRST,
    ("Set it up in an evening.", "Add your prices, your logo and how your customers pay you. Then write your first estimate."),
    ("Send your first estimate.", f"{F.FIRST_EMAILS} Your customer opens the price and says yes on their phone."),
    ("Want your missed calls handled? Add a number.", "You get a local business number that rings your cell and texts back the new callers you miss. "
     "We get it working with you."),
    ("Want your website handled? We build it.", "Send us your logo and a few photos. We do the building, and nothing goes up until you've said yes."),
]
_TOP = (("Start with <em>your next estimate.</em>", "Sign up tonight and price your first job. Add a business number or a website when you want one.") if F.SIGNUP_OPEN else
        ("It starts with a free demo. <em>Then we get you set up.</em>", "See NPS on a job like yours. Then price your first one, and add a business number or a website when you want one."))
_DESC = (("Sign up with no card" if F.SIGNUP_OPEN else "See it on a free 15-minute demo")
         + " and price your first job in an evening. Add a business number with NPS Solo, or a website with NPS Complete, when you want one.")
STEP_TAGS = (K.EVERY, "", "", K.FROM_SOLO, K.COMPLETE)


def how():
    figures = [
        f'<div class="how-list"><ul>{K.ul(_FIELDS)}</ul><div><p><b>That\'s all we need to start.</b> The rest can wait until you need it.</p></div></div>',
        f'<div class="how-paper">{K.shot("est-clear", "The top of an estimate from Copperlark Plumbing, with the business name, its GST number and the prices of the job")}</div>',
        f'<div class="how-paper how-yes">{K.shot("feat-approve", f"What the customer sees: the total, and a button that says Approve version 1, {F.cents(E["total"])}")}</div>',
        '<div class="how-try">' + K.bubbles([
            ("me", f"Hey, it's Mike with {E['plumbing']}. Sorry I missed your call. What can I help you with?"),
            ("them", "We want to add a bathroom in the basement. Can I send you a picture?")]) + "</div>",
        f'<div class="how-site">{K.website_pic()}</div>',
    ]
    rows = "".join(f'<li><i aria-hidden="true">{n}</i><div class="how-t">{t}<h3>{a}</h3><p>{b}</p></div><div class="how-f">{f}</div></li>'
                   for n, ((a, b), t, f) in enumerate(zip(STEPS, STEP_TAGS, figures), 1))
    steps = K.section(f"Start {'tonight' if F.SIGNUP_OPEN else 'small'}. <em>Add the rest when you want it.</em>", f'<ol class="how-steps">{rows}</ol>', id="steps",
                      lede="With NPS Lite you're done after step three.")

    tonight = K.section("What you can do <em>the first evening</em>", '<div class="how-one"><div class="how-both">' + K.EVERY + K.also([
        ("Price a job", "From your own price list, with your logo on it."),
        ("Bring your customers with you", "Your open quotes too."),
        ("Fill your calendar", "Your day, your week or your month."),
        ("Open your first job", "Its address, notes and photos in one place."),
        ("Get an invoice ready", "Your e-transfer details are on it."),
        ("See your month", "What came in, and what's still coming."),
    ]) + K.link(*K.ALL_FEATS[::2]) + "</div>" + K.tile("Your week, on your phone", "Every visit, and who it's for.", tone="ink", cls="how-week",
                           fig=K.shot("feat-schedule", "The week in the app: Nadia Karim's kitchen faucet on Monday at 1:00, and Ivy Chen's basement bathroom on Tuesday at 9:00")) + "</div>",
                        tone="grey", id="day-one")

    days = K.section(f"Your first <em>{F.TRIAL_DAYS} days</em>", '<div class="how-free">'
        f'<div class="how-days" aria-hidden="true"><p><b>$0</b> on every plan</p><ul>{"<li></li>" * F.TRIAL_DAYS}</ul></div>'
        '<ul class="names">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in [
            ("Free, on every plan.", F.TRIAL_START),
            ("When do they start?", F.TRIAL_WHEN),
            ("Like it? Keep going.", f"{F.TRIAL_CARD} {F.TRIAL_EMAIL}"),
            ("Not for you? Do nothing.", F.TRIAL_NO_CARD),
        ]) + "</ul></div>", tone="dark", id="free-days")

    plain = K.section("Three plans. <em>No surprises.</em>", '<ul class="how-none">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in [
        ("No setup fee.", F.NAMES_PRICES_LINE),
        ("No contract.", "Cancel any time. Stay because it works."),
        ("One team.", "The people who help you start are the people who answer your emails."),
    ]) + f"</ul>{COMPARE}", id="price")

    demo = K.split("What happens <em>on the free demo?</em>", K.prose(
        "We take one job from the first call to what it left you, in 15 minutes over Google Meet.", "Ask us anything, and we'll show you which plan fits.")
        + f'<div class="acts">{K.demo("how-demo", "ink", always=True)}</div>', K.photo("site/card-quote", "A tradesperson and a customer reading the plans together"), tone="grey", id="demo", flip=True)

    main = "\n".join(["", top("how-top", *_TOP,
                              kind=f"How it starts with {NAME}", acts=K.trial("how-top") + K.demo("how-top"), small=F.TRIAL_SMALL,
                              pic=K.photo("site/trade-concrete")),
                      steps, tonight, days, plain, demo,
                      K.close("Questions first? <em>Ask us.</em>", "Book a free demo, or read the short answers.", "how-close", img="trade-landscaping",
                              more=K.FAQ_SHORT), ""])
    K.write("how", "How It Starts With Northern Peak Systems",
            _DESC,
            main, ld=[K.ld_steps("How a trades business starts with Northern Peak Systems", STEPS)], sells=F.SOLD_PLANS, crumbs=[("How it starts", "how")])


# ---------------------------------------------------------------- questions

def _q(question, answer, id=""):
    return (question, answer, id or K.slug(question))


def _shared(*keys, **ids):
    return [(q, a, i or K.slug(q)) for q, a, i in K.qa_items(*keys, ids=ids)]


def topics():
    q = lambda key: _shared(key)[0]  # noqa: E731
    where = q("where")
    plans = [
        q("which_plan"),
        _q("What does Northern Peak Systems actually do?",
           "Northern Peak Systems (NPS) makes field service software for Canadian tradespeople who run their own businesses. You price the job, your customer says yes "
           "on their phone, you book the visit and you send the invoice. NPS Solo also texts back the new callers you miss, and with NPS Complete we build and look "
           f'after your website. {K.link(*K.ALL_FEATS[::2])}.'),
        _q("How much does it cost?", f'{F.PRICE_LINE} <a href="{F.PRICING_URL}">{F.COMPARE_LABEL}</a>.'),
        q("yearly"),
        _q("What do I get with NPS Lite?",
           "Estimates your customers approve online, your calendar, your jobs and their photos, invoices, and who still owes you. A quiet quote gets a follow-up, and "
           "once the job is paid your customer can get your Google review link. "
           ' It all goes by email. <a href="lite.html">See NPS Lite</a>.'),
        _q("What does NPS Solo add?",
           "A business number that texts back the new callers you miss and sums up what they need. Calls, texts and voicemail land in one inbox, your quotes and invoices "
           'can go by text, and you see what each job made you. <a href="solo.html">See NPS Solo</a>.'),
        _q("What does NPS Complete add?",
           "A website our team builds and looks after. Its requests come straight to your inbox, we make the changes for you, and we set everything up with you. "
           '<a href="complete.html">See NPS Complete</a>.'),
        _q("Can NPS Lite send texts?",
           "Everything from NPS Lite goes by email. The one exception is \u201cOn my way\u201d: it opens a text on your own phone with the words filled in, and you press send. "
           "Want your quotes and invoices to go by text? Take NPS Solo."),
        q("move_plan"),
        _q("Do I need a card to start?", ("No. You sign up with your email, your trade, your cell and your province, and you're in." if F.SIGNUP_OPEN else f"No. Your first {F.TRIAL_DAYS} days are free, with no card to get into the app.")
           + f" With NPS Solo and NPS Complete, {F.TRIAL_CARD_NUMBER[0].lower()}{F.TRIAL_CARD_NUMBER[1:]}"),
        *_shared("charged", charged="when-charged"),
        q("no_card"),
        (where[0], "We're based in Edmonton, Alberta. " + where[1], where[2]),
    ]
    quotes = [
        _q("How does my customer say yes?",
           'They open the estimate on their phone, tick the extras they want, and tap Approve. Their yes is on your first screen, ready to book. '
           '<a href="features/estimates.html">See an estimate</a>.'),
        q("no_account"), q("deposit"),
        _q("Can I put photos on an estimate?", "Yes. Add photos of the job, and pick the ones your customer sees."),
        _q("Can I change an estimate I've already sent?", "Yes. Your customer keeps the one they have until you send the new one."),
        q("quoting_software"),
        _q("Will you pester my customers?",
           "No. With NPS Lite, a quiet quote gets one follow-up and a paid job gets one review request. NPS Solo sends three follow-ups and two review reminders at most, "
           "and never at night, on Sundays or on holidays."),
        q("who_followups"), q("follow_stop"), q("replies"), q("reminder_when"),
    ]
    calls = [
        q("new_number"),
        _q("What is missed-call text-back?",
           "A text from your business to a new caller you couldn't answer, asking what they need. Their answer comes to your phone, so you know the job before you call back. "
           '<a href="features/missed-call-text-back.html">How the text-back works</a>.'),
        q("everyone_text"),
        _q("Will my family and suppliers get that text?", 'Not once you\'ve marked them. Add them to your list, or tap "Not a customer" once.'),
        q("emergency"),
        _q("Does somebody answer my calls for me?",
           "No, you do. Your phone rings, and when you can't pick up, new callers get a text from your business. Want a live person on every call? "
           '<a href="compare/answering-service-vs-missed-call-text-back.html">See how the two compare</a>.'),
        _q("Can they send me a photo of the problem?", "Yes. They text it to your business number, and it's in your inbox beside the call."),
        _q("Can I log a job without opening the app?", "Yes. Text your own business number, something like \u201cDone Sarah\u201d, and it's written down. You get a short text back that says what we saved."),
        q("live"),
        *_shared("number_exit_faq", number_exit_faq="number-if-i-leave"),
    ]
    job_made = q("job_made")
    paid = [
        q("how_paid"),
        _q("Can they pay by card?", "They pay you by e-transfer, cash or cheque, straight to you. Not by card through NPS."),
        q("who_paid"), q("unpaid"), q("when_invoice"), q("invoice_tax"),
        _q("I made a mistake on an invoice. Can I fix it?", "Yes. Fix it and send it again. Your customer's old link opens the right one, and the wrong one stays on your record."),
        _q("What do I give my bookkeeper?", "Two files you download: what you billed and what came in."),
        (job_made[0], f'{job_made[1]} It comes with NPS Solo. <a href="features/job-profit.html">See a job added up</a>.', job_made[2]),
    ]
    site = [
        q("website"), q("have_website"), q("website_start"),
        _q("Do I own my website?",
           "Your web address, logo, photos and words are yours, and they stay yours if you leave. The design and hosting are part of NPS Complete, so the website itself comes "
           "down when that plan ends."),
        _q("Do you do SEO?",
           "Every website we build says what you do, where you work and how to reach you, so people and Google can tell. "
           "For the map, your Google listing matters most. Here's "
           '<a href="blog/why-isnt-my-business-on-google-maps.html">why a business doesn\'t show up on Google Maps</a>.'),
    ]
    start = [
        q("get_started"), q("first_emails"), q("setup"), q("solo_setup"),
        _q("Can I bring my customers and quotes with me?", "Yes. Bring them in from a file the first evening, open quotes too. With NPS Complete, our team does it with you."),
        _q("What happens on the demo?",
           "It's free, and takes 15 minutes over Google Meet. We take a job like yours from the first call to what it left you, and show you "
           f'which plan fits. <a href="book.html">{F.DEMO_LABEL}</a>.'),
        _q("Do I have to install anything?", "No. It opens on your phone or computer, and you can put it on your phone's first screen."),
        q("employees"),
    ]
    leave = [
        q("support"), q("safe"),
        *_shared("cancel", cancel="cancel"),
        _q("What happens to my records if I leave?", "They're yours. For 90 days after your plan ends you can still read everything and download your records."),
        _q("Already a customer?", "You keep your current price and terms. To move to one of the three plans, reply to any of our emails."),
    ]
    return [("pricing", "The plans", "", plans), ("quotes", "Quotes and visits", f"{K.EVERY}", quotes),
            ("calls", "Calls and texts", f"{K.FROM_SOLO}", calls),
            ("getting-paid", "Getting paid", f"{K.EVERY}", paid), ("what-we-build", "Your website", f"{K.COMPLETE}", site),
            ("getting-started", "Starting and leaving", "", start + [None] + leave)]


def faq():
    groups, Q = topics(), []
    parts = []
    for i, name, note, items in groups:
        if None in items:  # the second half keeps the old address #ownership
            cut = items.index(None)
            body = K.qa(items[:cut]) + f'<div id="ownership">{K.qa(items[cut + 1:])}</div>'
            items = items[:cut] + items[cut + 1:]
        else:
            body = K.qa(items)
        Q += items
        parts.append(f'<section class="faq-g" id="{i}" aria-labelledby="h-{i}"><h2 id="h-{i}">{name}</h2>{f"<div class={chr(34)}faq-n{chr(34)}>{note}</div>" if note else ""}{body}</section>')
    jump = "".join(f'<li><a href="#{i}">{name}</a></li>' for i, name, _, _ in groups)
    main = "\n".join([
        "", top("faq-top", "Straight answers, <em>before you spend a dollar.</em>",
                'If yours isn\'t here, <a href="contact.html">ask us</a>. Our team answers.', kind=f"Questions about {NAME}", photo="site/hvac", pos="50% 50%"),
        f'<div class="faq"><div class="wrap faq-in"><nav class="faq-nav" aria-label="Topics"><p>Pick a topic, or read straight through.</p><ul>{jump}</ul></nav><div>{"".join(parts)}</div></div></div>',
        K.close("Didn't find it? <em>Ask us.</em>", "Send a message, or book a free demo. It costs nothing.", "faq-close", img="trade-roofing",
                acts=f'<a class="btn btn-ink" href="contact.html">Contact us</a>{K.demo("faq-close", always=True)}', small=COMPARE), ""])
    K.write("faq", K.with_name("FAQ: Plans, Prices, Calls and Invoices"),
            "Which plan you need, whether you need a card or a new number, how your customers pay you, and what happens if you leave. Short answers.",
            main, faq=Q, sells=F.SOLD_PLANS, crumbs=[("Questions", "faq")], scripts=FAQ_JS)


# Marks the topic you're reading in the list beside the questions.
FAQ_JS = '''<script>
(function(){
  var links=[].slice.call(document.querySelectorAll('.faq-nav a')),parts=links.map(function(a){return document.getElementById(a.hash.slice(1));}),wait;
  function mark(){wait=0;var on=0;parts.forEach(function(p,i){if(p.getBoundingClientRect().top<220)on=i;});
    links.forEach(function(a,i){if(i===on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');});}
  addEventListener('scroll',function(){if(!wait)wait=requestAnimationFrame(mark);},{passive:true});mark();
})();
</script>'''


# ---------------------------------------------------------------- about us

def about():
    lost = "".join(f"<li>{x}</li>" for x in ("The call you couldn't pick up.", "The quote that went quiet.", "The hour you forgot to bill.",
                                             "The invoice you meant to send on Sunday."))
    think = (f'<section class="sec ab-think" aria-labelledby="h-think"><div class="wrap"><div><p class="kind">What we think</p>'
             f'<h2 id="h-think">You did the work. <em>The money slips away between the call and the cheque.</em></h2></div><ul>{lost}</ul>'
             f'<div class="ab-so"><p class="h3">So we built three plans.</p><p>For the owner whose office is the truck and the phone in their pocket. {F.PLAN_LINE}</p>{COMPARE}</div></div></section>')

    rows = lambda L: "".join(f'<li><a href="{u}"><span><b>{n}</b><span>{K.esc(w)}</span></span>{K.ARR}</a></li>' for n, w, u in L)  # noqa: E731
    get = K.section("What you get", f'<div class="ab-get"><div class="ink"><h3>In every plan</h3><ul>{rows(K.EVERY_FEATS)}</ul></div>'
                    f'<div class="gold"><h3>From NPS Solo</h3><ul>{rows(K.SOLO_FEATS)}</ul></div>'
                    f'<div class="last"><h3>In NPS Complete</h3><ul>{rows(K.COMPLETE_FEATS)}</ul></div></div>{K.link(*K.ALL_FEATS[::2])}', id="what-you-get", tone="grey")

    starts = K.section("Five steps, <em>and you can stop at three.</em>",
                       '<ol class="ab-five">' + "".join(f'<li><i aria-hidden="true">{n}</i><h3>{a}</h3></li>' for n, (a, _) in enumerate(STEPS, 1)) + "</ol>"
                       + K.link("How it starts, step by step", "how.html"), id="how-it-starts")

    pic = lambda n, c: f'<div class="tile pic {c}" aria-hidden="true"><img class="bg" src="img/site/trade-{n}.webp" alt="" loading="lazy"></div>'  # noqa: E731
    believe = K.section("What we believe", '<div class="tiles ab-tiles">' + "".join([
        K.tile("Your phone should do the reminding.", "The quote, the review, the unpaid invoice. You have enough to remember.", cls="ab-a"),
        pic("roofing", "ab-p1"),
        K.tile("Your time belongs on the job.", "Paperwork should fit in the minute before you drive off.", tone="ink", cls="ab-b"),
        K.tile("You should know what a job made you.", "Busy and doing well aren't the same thing.", tag=K.FROM_SOLO, tone="gold", cls="ab-c",
               fig=K.shot("app-profit", "One job's sums in the app: invoiced $4,200.00 before tax, parts $1,070.00, bought for this job $214.00, your time $910.00, left $2,006.00")
               + f'<figcaption class="small">{E["label"]}</figcaption>'),
        pic("electrical", "ab-p2"),
        K.tile("Leaving should be easy.", "No contract. Your web address, your words, your photos and your customer list go with you.", cls="ab-e"),
    ]) + "</div>", tone="grey", id="what-we-believe")

    # "Why we built Northern Peak Systems" comes back here when the owner sends a photo of himself and three or four sentences of his own.

    main = "\n".join(["", top("ab-top", "You didn't start a trade <em>to do paperwork at night.</em>", f"{F.POSITIONING.removesuffix(F.PLAN_LINE)}{F.BASED_LINE}",
                              kind="About us", acts=K.trial("about-top") + K.demo("about-top"), small=F.TRIAL_SMALL, photo="site/electrician", pos="50% 34%"),
                      think, get, starts, believe,
                      K.close("See it on <em>a job like yours.</em>", "Book a free demo and we'll show you which plan fits.", "about-close", img="hero-van-m"), ""])
    page = {"@type": "AboutPage", "@id": K.SITE + "about", "url": K.SITE + "about", "name": "About Northern Peak Systems",
            "isPartOf": {"@id": K.SITE + "#org"}, "about": {"@id": K.SITE + "#org"}}
    K.write("about", "About Northern Peak Systems, Edmonton",
            "We're based in Edmonton. We built the office side of a small trade so it fits on the phone you already carry.",
            main, ld=[ORG, page], crumbs=[("About us", "about")])


# ---------------------------------------------------------------- contact

PICKS = [("I want to quote, book and get paid", F.LITE["label"]), ("I miss calls while I work", F.SOLO["label"]),
         ("I want my website handled too", F.COMPLETE["label"]), ("Not sure yet", "")]


def contact():
    # The field names (bot-field, name, email, firm, plan, message) are the ones netlify/functions/contact.js reads.
    picks = "".join(f'<label><input type="radio" name="plan" value="{f"{p} ({w})" if p else w}"><span><b>{w}</b>{f"<span>{p}</span>" if p else ""}</span></label>' for w, p in PICKS)
    field = lambda i, label, inner, err="": (f'<div class="con-f"><label for="cf-{i}">{label}</label>{inner}'  # noqa: E731
                                             f'{f"<p class={chr(34)}con-e{chr(34)} id={chr(34)}cf-{i}-e{chr(34)} hidden>{err}</p>" if err else ""}</div>')
    form = f'''<div class="con-card" id="note">
<div id="cf-ask"><h2>Send a note.</h2><p>Your trade, and what you'd like off your plate. A line or two is plenty.</p>
<div class="con-bad" id="cf-bad" role="group" aria-labelledby="cf-bad-h" tabindex="-1" hidden><h3 id="cf-bad-h">That didn't send.</h3><p>Something went wrong sending the message. What you typed is still here, so you can try again. Or <a id="cf-mail" href="mailto:{F.EMAIL}">email it to us</a> at <span class="nb">{F.EMAIL}</span> or call {PHONE_LINK}.</p></div>
<noscript><p class="con-bad">This form needs JavaScript. Please email {EMAIL_LINK} or call {PHONE_LINK}.</p></noscript>
<form method="POST" id="cf-form">
<p class="con-hp" aria-hidden="true"><label>Don't fill this out: <input type="text" name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div class="con-two">{field("name", "Name", '<input type="text" id="cf-name" name="name" required autocomplete="name">', "Please add your name.")}
{field("email", "Email", '<input type="email" id="cf-email" name="email" required autocomplete="email" inputmode="email">', "Please check your email address, so we can write back.")}</div>
{field("firm", 'Business or company <span>(if you like)</span>', '<input type="text" id="cf-firm" name="firm" autocomplete="organization">')}
<fieldset class="con-pick"><legend>Which one sounds like you?</legend>{picks}</fieldset>
{field("message", "What can we help with?", '<textarea id="cf-message" name="message" rows="4" required></textarea>', "Please write a line or two.")}
<button type="submit" class="btn btn-gold" id="cf-send">Send message</button>
<p class="small" id="cf-slow" hidden>Still sending. Please keep this page open.</p>
<p class="small">Or call {PHONE_LINK} or email {EMAIL_LINK}.</p>
</form></div>
<div class="con-got" id="cf-got" hidden><span>{K.CHECK}</span><h2 id="cf-got-h" tabindex="-1">Got it.</h2><p class="lede">Thanks, we got it. Our team will write back as soon as we can<span id="cf-to"></span>.</p>
<h3>While you wait</h3><p>See one job, step by step, in a free 15-minute demo over Google Meet. Or look at the three plans.</p>
<div class="acts">{K.demo("contact-sent", "gold", always=True)}<a class="btn btn-line" href="{F.PRICING_URL}">{F.COMPARE_LABEL}</a></div>
<button type="button" class="con-again" id="cf-again">Send another note</button></div>
<p class="vh" id="cf-say" role="status"></p></div>'''
    head = (f'<section class="sub con-top"><div class="wrap"><!--crumbs--><div class="con-in"><div class="con-txt"><p class="kind">Contact us at {NAME}</p>'
            "<h1>Tell us <em>what's eating your evenings.</em></h1>"
            "<p class=\"lede\">Calls you can't answer, quotes that go quiet, invoices you haven't sent. Tell us how you do it now, and we'll show you what NPS can take off your plate.</p>"
            f'{K.ticks(["A free 15-minute demo if you want one", "Our team answers"])}<img src="img/site/trade-carpentry.webp" alt="A carpenter nailing a frame together" loading="lazy"></div>{form}</div></div></section>')

    after = K.section("What happens next", K.steps([
        ("We write back.", "Our team reads your note and answers by email, with a question or two if we need them."),
        ("You see one job, step by step.", "A free 15-minute demo over Google Meet."),
        ("You pick a plan.", f"{F.PRICES_LINE}. The first {F.TRIAL_DAYS} days are free{', and you don' + chr(39) + 't need a card' if F.SIGNUP_OPEN else ''}."),
    ]))
    main = "\n".join(["", head, after,
                      K.trialbar("contact-close"), ""])
    page = {"@type": "ContactPage", "@id": K.SITE + "contact", "url": K.SITE + "contact", "name": "Contact Northern Peak Systems", "about": {"@id": K.SITE + "#org"}}
    K.write("contact", "Contact Northern Peak Systems",
            "Tell us what's eating your evenings: calls, quotes, invoices, or all three. Our team writes back and shows you what we can take off your plate.",
            main, ld=[ORG, page], crumbs=[("Contact", "contact")], scripts=CONTACT_JS)


CONTACT_JS = '''<script>
/* The contact form. One note at a time; what was typed stays until the server says it has it. */
(function(){
  var d=document,$=function(i){return d.getElementById('cf-'+i);},form=$('form'),busy=false;
  if(!form)return;
  form.noValidate=true; // our own words beside each field, instead of the browser's
  var fields=[['name',function(v){return !!v;}],['email',function(v){return /^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v);}],['message',function(v){return !!v;}]];
  function check(f){var el=$(f[0]),ok=f[1](el.value.trim()),e=$(f[0]+'-e');e.hidden=ok;
    if(ok){el.removeAttribute('aria-invalid');el.removeAttribute('aria-describedby');}else{el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',e.id);}return ok;}
  fields.forEach(function(f){$(f[0]).addEventListener('input',function(){if(this.getAttribute('aria-invalid'))check(f);});});
  function show(el,focus){el.hidden=false;(focus||el).focus({preventScroll:true});d.getElementById('note').scrollIntoView({block:'start'});}
  function working(on){busy=on;$('send').setAttribute('aria-disabled',on?'true':'false');$('send').textContent=on?'Sending\\u2026':'Send message';if(!on)$('slow').hidden=true;}

  form.addEventListener('submit',function(e){
    e.preventDefault();
    if(busy)return;
    var wrong=fields.filter(function(f){return !check(f);});
    if(wrong.length){$(wrong[0][0]).focus();return;}
    var note={};new FormData(form).forEach(function(v,k){note[k]=typeof v==='string'?v.trim():v;});
    $('bad').hidden=true;working(true);$('say').textContent='Sending\\u2026';
    var stop=new AbortController(),slow=setTimeout(function(){$('slow').hidden=false;$('say').textContent=$('slow').textContent;},6000),end=setTimeout(function(){stop.abort();},45000);
    fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(note),signal:stop.signal})
      .then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(b){if(!b||b.ok!==true)throw 0;})
      .then(function(){
        form.reset();$('to').textContent=', to '+note.email;$('ask').hidden=true;show($('got'),$('got-h'));
        $('say').textContent='Thanks, we got it. Our team will write back as soon as we can.';
        try{if(window.gtag)gtag('event','contact_form_submit',{event_category:'engagement'});}catch(x){}
      })
      .catch(function(){
        $('mail').href='mailto:'+$('mail').getAttribute('href').slice(7).split('?')[0]+'?subject='+encodeURIComponent('A note from '+note.name)+'&body='+encodeURIComponent([note.message,'',note.name,note.firm,note.plan].filter(function(x,i){return x||i===1;}).join('\\n'));
        $('say').textContent='';show($('bad'));
      })
      .then(function(){clearTimeout(slow);clearTimeout(end);working(false);});
  });
  $('again').addEventListener('click',function(){$('got').hidden=true;$('ask').hidden=false;$('say').textContent='';$('name').focus();});
})();
</script>'''


# ---------------------------------------------------------------- the booking page

CALENDAR = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ1l09zPosJ5Zry7brSZ4AF6qehqrf4snm9THhNQYBX0-z4g1Ezl4qLZ0fmw1lNZkzyxh57HhyAf?gv=true"
CALENDAR_PAGE = "https://calendar.app.google/g9QhCJ7utWMFAknr7"


def book():
    main = f'''
<section class="sub bk-top"><div class="wrap sub-in"><div class="sub-txt"><!--crumbs--><h1>Book a free demo. <em>15 minutes, on a job like yours.</em></h1>
<p class="lede">Pick a time. Think of a job you did last month, and we'll take one like it from the first call to what it left you. Then we'll show you which plan fits.</p>
{K.ticks(["15 minutes over Google Meet", f"You leave with a price: {F.PRICES_LINE}"])}</div></div></section>
<section class="bk" aria-label="Pick a time"><div class="wrap"><div class="bk-card">
<p class="bk-alt">Calendar not loading? <a href="{CALENDAR_PAGE}" target="_blank" rel="noopener">Open the booking page directly</a>, or <a href="contact.html">send a message instead</a>.</p>
<div class="bk-frame"><iframe src="{CALENDAR}" title="Pick a time for a free demo with Northern Peak Systems"></iframe></div>
</div><p class="bk-more">{K.FAQ_LINK}</p></div></section>
{K.trialbar("book-band", "Ready to start?", "Skip the demo.") if F.SIGNUP_OPEN else ""}
'''
    page = {"@type": "WebPage", "@id": K.SITE + "book", "url": K.SITE + "book", "name": "Book a free demo", "description": F.DEMO_LINE, "about": {"@id": K.SITE + "#org"}}
    K.write("book", K.with_name("Book a Free 15-Minute Demo"),
            "Pick a time. In 15 minutes over Google Meet we take a job like yours from the first call to what it left you, and show you which plan fits.",
            main, ld=[ORG, page], crumbs=[("Book a free demo", "book")])


# ---------------------------------------------------------------- 404

def lost():
    main = f'''
<section class="sub nf"><div class="wrap nf-in"><div><p class="nf-n" aria-hidden="true">404</p><h1>Lost in <em>the woods.</em></h1>
<p class="lede">That page isn't here. It may have moved. Let's get you back on the path.</p>
<div class="acts"><a class="btn btn-gold" href="/">Back to home</a>{K.demo("404", always=True)}</div>
<ul class="nf-l">{"".join(f'<li><a href="{u}">{n}</a></li>' for n, u in (("Everything you get", K.ALL_FEATS[2]), (F.COMPARE_LABEL, F.PRICING_URL), ("Questions", "faq.html"), ("Contact us", "contact.html")))}</ul></div>
<img src="img/site/trade-landscaping.webp" alt="A landscaper in ear protection trimming a tall hedge" width="552" height="345"></div></section>
'''
    K.write("404", K.with_name("404 · Page Not Found"), f"That page isn't here. {F.FOOTER_LINE}", main, robots="noindex", any_depth=True)


# ---------------------------------------------------------------- terms and privacy: the look only
# The words are never written here: they are read out of terms.html and privacy.html and put back as they were.
# Privacy section 8 is id="how-long", with an <a name="keep"> for old links: id="keep" is the calculator in js/site.js.

def _between(src, name):
    m = re.search(rf"<!-- {name}:start -->\s*(.*?)\s*<!-- {name}:end -->", src, re.S)
    if not m or not m.group(1):
        raise ValueError(f"the <!-- {name}:start --> ... <!-- {name}:end --> words are missing: nothing was written")
    return re.sub(r'<span class="nb">(.*?)</span>', r"\1", m.group(1))  # write() puts these round "follow-ups" again


def _marked(name, words, gap="\n"):
    return f"<!-- {name}:start -->{gap}{words}{gap}<!-- {name}:end -->"


def legal(page, h1, title, desc):
    src = (K.ROOT / f"{page}.html").read_text(encoding="utf-8")
    contents = f'<details class="toc" open><summary>On this page</summary><ol>\n{_marked("contents", _between(src, "contents"))}\n</ol></details>'
    main = K.article(h1, "\n" + _marked("words", _between(src, "words")) + "\n", kind="Legal", meta=(_marked("version", _between(src, "version"), ""),), side=contents, toc="")
    K.write(page, title, desc, main.replace('class="art"', 'class="art legal"'), robots="noindex")


# ---------------------------------------------------------------- after a payment: older customers and old links

def welcome():
    # Older Stripe addresses point here. It only passes people on, with the ?session_id= they came with.
    K.put(K.OUT / "welcome.html", '''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Northern Peak Systems</title>
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<!-- Older Stripe success URLs pointed here; the post-checkout page is client.html. The query (?session_id=) is carried over. -->
<script>location.replace('/client.html' + location.search + location.hash);</script>
<noscript><meta http-equiv="refresh" content="0;url=/client.html"></noscript>
<style>body{margin:0;padding:48px 20px;background:#111617;color:#fff;font:16px/1.6 Inter,system-ui,sans-serif;text-align:center;}a{color:#fec557;}</style>
</head>
<body>
<p>One moment&hellip; <a href="/client.html">Continue</a></p>
</body>
</html>
''')
    print("  welcome.html")


def client():
    """The page after a payment. Its script, the /api/client call and every data-... name are the old page's, unchanged."""
    def ask(more=""):
        return f'<p class="cu-help">{more or "Email"} {EMAIL_LINK} or call {PHONE_LINK}.'

    sign_in = f'<a class="btn btn-gold" href="{F.APP_LOGIN_URL}">Sign in</a>'
    li = lambda n, a, b: f'<li><i aria-hidden="true">{n}</i><div><h3>{a}</h3><p>{b}</p></div></li>'  # noqa: E731
    script = CLIENT_JS.replace("%YEARLY%", ",".join(str(p["annual"]) for p in F.PLANS.values()))
    K.put(K.OUT / "client.html", f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>You're in | Northern Peak Systems</title>
<meta name="description" content="Your Northern Peak Systems subscription is confirmed. Here's what happens next.">
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<link rel="icon" href="favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=3">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=3">
<meta name="theme-color" content="#111617">
<link rel="stylesheet" href="css/site.css">
{K.COUNTERS}
</head>
<body class="cu">

<header class="cu-top"><a href="/"><img src="img/nps-logo-white-notag.webp" alt="Northern Peak Systems" width="1432" height="312"></a></header>

<main>
  <div class="cu-card" id="card" aria-live="polite">

    <!-- confirming the payment with Stripe -->
    <div data-state="loading">
      <div class="cu-boot"><div class="cu-spin" aria-hidden="true"></div><p role="status">Confirming your payment&hellip;</p></div>
    </div>

    <!-- paid -->
    <div data-state="ok" hidden>
      <p class="kind">Subscription confirmed</p>
      <h1>You&rsquo;re all set<span data-name></span>. <em>Back to work.</em></h1>
      <p class="lede">Thanks for subscribing to <b data-plan>Northern Peak Systems</b>. Your receipt is on its way from Stripe, our payment processor.</p>
      <dl class="cu-plan">
        <div><dt>Your plan</dt><dd data-plan>&nbsp;</dd></div>
        <div><dt>Price</dt><dd><span data-amount></span> <small>CAD / <span data-per>month</span></small></dd></div>
      </dl>
      <h2>What happens next</h2>
      <ol class="steps down">
        {li(1, "Carry on where you left off", "Your customers, your quotes and your jobs are all where you left them.")}
        {li(2, "Want a business number?", "With NPS Solo and NPS Complete, we get it working with you, and it rings the cell you already carry.")}
        {li(3, "Waiting for your website?", "With NPS Complete, we email you for your logo and photos, then build it with you. Nothing goes up until you've said yes.")}
      </ol>
      <div class="acts">{sign_in}</div>
      {ask("Questions in the meantime? Email")} Replies come straight to our team.</p>
    </div>

    <!-- bank payment still clearing -->
    <div data-state="pending" hidden>
      <p class="kind">Payment processing</p>
      <h1>Almost there.</h1>
      <p class="lede">Your bank is still clearing the payment. That can take a day or two. As soon as it clears, we email you. Nothing else to do right now.</p>
      {ask("Questions? Email")}</p>
    </div>

    <!-- no session, an old link, an expired or unpaid session -->
    <div data-state="noaccess" hidden>
      <p class="kind">Northern Peak Systems</p>
      <h1>Looking for your <em>account?</em></h1>
      <p class="lede">Sign in below. For anything else, reply to any of our emails.</p>
      <div class="acts">{sign_in}</div>
      <ul class="names">
        <li><h2 class="h3">Already a client?</h2><p>Sign in with your email and password.</p></li>
        <li><h2 class="h3">Setup, billing or your website</h2><p>Reply to any email from us, or use the contact details below. Our team answers.</p></li>
      </ul>
      {ask()} Not a customer yet? <a href="book.html">Book a free demo</a> or <a href="pricing.html#plans">see pricing</a>.</p>
    </div>

    <!-- payment didn't go through -->
    <div data-state="unpaid" hidden>
      <p class="kind">Payment not completed</p>
      <h1>Your payment didn&rsquo;t go through.</h1>
      <p class="lede">No subscription was started and nothing was charged. You can try again with another card, or talk to us first.</p>
      <div class="acts"><a class="btn btn-gold" href="pricing.html#plans">Back to pricing</a><a class="btn btn-line" href="book.html">Book a free demo</a></div>
      {ask()}</p>
    </div>

    <!-- we couldn't reach the server -->
    <div data-state="unavailable" hidden>
      <p class="kind">One moment</p>
      <h1>We couldn&rsquo;t confirm your payment just now.</h1>
      <p class="lede">If Stripe emailed you a receipt, your payment went through. Try again in a minute, or get in touch and we&rsquo;ll check for you.</p>
      <div class="acts"><button type="button" class="btn btn-gold" data-retry>Try again</button></div>
      {ask()}</p>
    </div>

  </div>
</main>

<footer class="cu-foot"><a href="/">Home</a><a href="pricing.html">Pricing</a><a href="terms.html">Terms</a><a href="privacy.html">Privacy</a></footer>

{script}
</body>
</html>
''')
    print("  client.html")


CLIENT_JS = r"""<script>
(function(){
  'use strict';
  var API='/api/client';
  function $(s,r){return (r||document).querySelector(s);}
  function all(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));}
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function ss(k,v){try{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v);}catch(e){return null;}}
  function show(state){all('[data-state]').forEach(function(el){el.hidden=el.getAttribute('data-state')!==state;});
    var h=$('[data-state="'+state+'"] h1');if(h){h.setAttribute('tabindex','-1');try{h.focus({preventScroll:true});}catch(e){}}}
  function ev(name,params){try{if(typeof gtag==='function')gtag('event',name,params||{});}catch(e){}}

  function call(body){
    return fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
      .then(function(r){return r.json().catch(function(){return {};}).then(function(b){return {status:r.status,body:b};});});
  }

  function paid(c,amount){
    var first=String(c.name||'').trim().split(/\s+/)[0]||'';
    $('[data-name]').textContent=first?', '+first:'';
    all('[data-plan]').forEach(function(el){el.textContent=c.plan_label||'Northern Peak Systems';});
    $('[data-amount]').textContent=amount!=null?'$'+Math.round(amount).toLocaleString('en-CA'):'';
    $('[data-per]').textContent=[%YEARLY%].indexOf(Math.round(amount))<0?'month':'year';
    show('ok');
  }

  function verify(sid,tries){
    call({action:'verify',session_id:sid}).then(function(r){
      if(r.status===202&&tries<6){setTimeout(function(){verify(sid,tries+1);},2500);return;}
      if(r.status===202){show('pending');return;}
      if(r.status===200&&r.body.status==='ok'){
        var c=r.body.customer||{};
        history.replaceState(null,'',location.pathname); // keep the session id out of history and screenshots
        paid(c,r.body.amount);
        if(!ss('nps_purchase_'+sid)){ss('nps_purchase_'+sid,'1');
          ev('purchase',{transaction_id:sid,value:r.body.amount,currency:r.body.currency||'CAD',items:[{item_id:c.plan,item_name:c.plan_label,price:r.body.amount,quantity:1}]});}
        return;
      }
      if(r.status===402){show('unpaid');return;}
      if(r.status===400||r.status===410){show('noaccess');return;}
      show('unavailable');
    }).catch(function(){show('unavailable');});
  }

  var q=new URLSearchParams(location.search),sid=q.get('session_id');
  $('[data-retry]').addEventListener('click',function(){show('loading');verify(sid,0);});
  if(sid)verify(sid,0);
  else show('noaccess');
})();
</script>"""


def build():
    how()
    faq()
    about()
    contact()
    book()
    lost()
    welcome()
    client()
    legal("terms", "Terms of <em>Service.</em>", "Terms of Service | Northern Peak Systems",
          "The terms for NPS Essentials and for using northernpeaksystems.ca: signing up, your 14 days, billing, cancelling, your business number, your website and your data.")
    legal("privacy", "Privacy <em>Policy.</em>", "Privacy Policy | Northern Peak Systems", "How Northern Peak Systems handles personal information for NPS Essentials and this website: what we collect, why, where it's stored, how long we keep it, and your rights.")
