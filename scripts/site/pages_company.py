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
from pages_plans import MINI_SITE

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

_DEMO = '<a href="book.html">Book a free 15-minute demo</a> over Google Meet'
_FIRST = (("Pick a plan, $0 today.", "Choose NPS Essentials or NPS Solo. You confirm your email, create your password and save a card. "
           f"Nothing is charged. Want to see it first? {_DEMO} (a video call, on your phone or computer).")
          if F.SIGNUP_OPEN else
          ("See it first.", f"{_DEMO}. If it's a fit, we send you a sign-up link. You confirm your email, create your password and save "
           "a card. Nothing is charged."))
STEPS = [
    _FIRST,
    ("Tell us about the business.", "A short list, from your phone: your details, your hours, your services and your Google listing. "
     "For your website, send us your logo and photos."),
    ("We set it up with you.", "You say yes to your local business number. We set up the texts your customers get and build your website, "
     "then walk you through it and make your changes."),
    ("Your office line goes live.", "That's the local business number we set up for you. It rings your cell. Going live is day 1 of your 14 "
     "days. We email you that day, and again before your first charge. Cancel before the 14 days end and you pay nothing."),
    ("Try it with a friend's phone.", "Once your line is live, ask someone who has never called the new number to ring it, and don't pick "
     "up. You'll see the text they get and their reply on your phone."),
]


def how():
    e, s = F.ESSENTIALS, F.SOLO
    figures = [
        f'<div class="how-pick"><a href="essentials.html"><b>{e["label"]}</b><span>{F.MONTHLY_LINE}</span></a>'
        f'<a class="how-pick2" href="solo.html"><b>{s["label"]}</b><span>{F.SOLO_MONTHLY_LINE}</span></a></div>',
        f'<div class="how-list"><ul>{K.ul(["Your details", "Your hours", "Your services", "Your Google listing", "Your logo and photos"])}</ul>'
        f'<div>{K.SOLO}<p><b>On Solo, bring these too</b></p><ul>{K.ul(["Your price list", "Your GST number", "The email or mobile your customers send <span class='nb'>e-transfers</span> to"])}</ul>'
        '<p class="small">You can get estimates and invoices ready while we set you up. They go out once your office line is live.</p></div></div>',
        f'<figure class="how-site">{MINI_SITE}<figcaption class="small">{E["label_business"]}</figcaption></figure>',
        f'<div class="how-days" aria-hidden="true"><p><b>Day 1</b> of your 14 days</p><ul>{"<li></li>" * 14}</ul></div>',
        '<div class="how-try">' + K.bubbles([
            ("me", f"Hey, it's Mike with {E['plumbing']}. Sorry I missed your call. What can I help you with? Reply STOP to opt out."),
            ("them", "We want to add a bathroom in the basement. Can I send you a picture?")], E["label"]) + "</div>",
    ]
    rows = "".join(f'<li><i aria-hidden="true">{n}</i><div class="how-t"><h3>{a}</h3><p>{b}</p></div><div class="how-f">{f}</div></li>'
                   for n, ((a, b), f) in enumerate(zip(STEPS, figures), 1))
    steps = K.section("Five steps <em>to your line going live.</em>", f'<ol class="how-steps">{rows}</ol>', id="steps",
                      lede="You do the short list. We do the rest with you.")

    demo = K.section("What happens <em>on the free demo?</em>", '<ul class="how-demo">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in [
        ("See one job, step by step.", "A free 15-minute demo over Google Meet, from the first call to what the job left you."),
        ("Ask us anything.", "We tell you which plan fits, or if neither does. No pressure."),
        ("Nothing locks you in.", "No setup fee, no contract, and nothing charged until 14 days after your office line goes live."),
    ]) + f'</ul><div class="acts">{K.demo("how-demo", always=True)}</div>', tone="dark", id="demo")

    day_one = K.section("What do I have <em>on day one?</em>", '<div class="how-one"><div class="how-both">' + K.IN + K.also([
        ("New callers hear from you anyway", "One text, in your name, when you can't pick up."),
        ("The follow-ups go out for you", "Up to three texts in your name over 10 days, and they stop when your customer answers."),
        ("One tap when the job's done", "Your customer gets your Google link, later in the daytime."),
        ("Calls, texts and website messages in one list", "On your phone or computer."),
        ("A local number that rings your cell", "You keep the number you have."),
        ("A website built for you", "We build it, keep it running and make reasonable changes."),
        ("Our team is there after setup", "Reply to any of our emails."),
    ]) + "</div>" + K.tile("Estimates and invoices from your phone", "They say yes on theirs, and you see who still owes you.", tag=K.SOLO, tone="ink", cls="how-solo",
                           fig=K.shot("feat-owed", "Who still owes, in the app: Bev Lindqvist $844.20, 8 days late, and Marcus Bell $299.25, due today, each with a Got paid button")
                           + f'<figcaption class="small">{E["label"]}</figcaption>') + "</div>",
                        tone="grey", id="day-one", lede=f"NPS Essentials is {F.MONTHLY_LINE}. NPS Solo is {F.SOLO_MONTHLY_LINE}.")

    plain = K.section("Two plans. <em>No surprises.</em>", '<ul class="how-none">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in [
        ("No setup fee.", f"NPS Essentials is {F.MONTHLY_LINE}. NPS Solo is {F.SOLO_MONTHLY_LINE}."),
        ("No contract.", "Cancel any time. Stay because it works."),
        ("No charge today.", "Your 14 days start when your office line goes live. We handle the setup with you."),
        ("One team.", "The people who set you up are the people who answer your emails."),
    ]) + f"</ul>{COMPARE}{K.price_note()}", id="price")

    main = "\n".join(["", top("how-top", "You fill in a short list. <em>We do the setup.</em>",
                              "Pick a plan, with nothing to pay today, or book a free demo first. We set up your line and build your website with you.",
                              kind=f"How it starts with {NAME}", acts=K.trial("how-top") + K.demo("how-top"), small=F.TRIAL_SMALL,
                              photo="site/contractor", pos="50% 40%"),
                      steps, day_one, demo, plain,
                      K.close("Questions first? <em>Ask us.</em>", "Book a free demo, or read the short answers.", "how-close", img="hvac",
                              alt="A technician reading the gauges on a furnace", more=K.FAQ_LINK), ""])
    K.write("how", "How It Works: Pick a Plan, Setup, 14 Days Free",
            "Pick a plan with nothing to pay today, or see a free 15-minute demo first. We set up your line and build your website. Your 14 days start when your office line goes live.",
            main, ld=[K.ld_steps("How Northern Peak Systems gets your business live", STEPS)], sells=("essentials", "solo"), crumbs=[("How it starts", "how")])


# ---------------------------------------------------------------- questions

def _q(question, answer, id=""):
    return (question, answer, id or K.slug(question))


def _shared(*keys, **ids):
    return [(q, a, i or K.slug(q)) for q, a, i in K.qa_items(*keys, ids=ids)]


def topics():
    e, s = F.ESSENTIALS, F.SOLO
    q = lambda key: _shared(key)[0]  # noqa: E731
    where = q("where")
    demo_end = "If you want it, you pick a plan on our website." if F.SIGNUP_OPEN else "If you want it, we send you a sign-up link."
    plans = [
        q("which_plan"),
        _q("What does Northern Peak Systems actually do?",
           "Northern Peak Systems (NPS) makes field service software for Canadian tradespeople who run their own businesses. When a new caller can't reach you, "
           "they get a text from your business. Your quotes get followed up, happy customers get asked for a Google review, and we build and look after your "
           "website. With NPS Solo your customers also approve estimates online, you book the visits, send the invoices, and see who still owes you."),
        _q("How much does it cost?",
           f"NPS Essentials is {F.MONTHLY_LINE}, or {F.ANNUAL_LINE}. NPS Solo is {F.SOLO_MONTHLY_LINE}, or {F.SOLO_ANNUAL_LINE}. Yearly gives you two months "
           f'free on either. No setup fee, no contract. {F.PRICE_NOTE} <a href="{F.PRICING_URL}">{F.COMPARE_LABEL}</a>.'),
        _q("What do I get with NPS Essentials?",
           "New callers you miss get a text back, quotes get followed up, happy customers get asked for a Google review, and website inquiries come straight to "
           "your phone. You also get a monthly report, a dedicated local business number, every customer conversation in one inbox, help bringing your past "
           'customers and open quotes with you, and a website built and looked after for you. <a href="essentials.html">Explore Essentials</a>.'),
        _q("What does NPS Solo add?",
           "Estimates your customers approve online. Your schedule, with your customer told before each visit. Every job from first call to paid. Invoices, "
           "deposits and receipts, and a record of who has paid. Reminders for invoices still owed. And what each job made you. "
           '<a href="solo.html">Explore Solo</a>.'),
        q("move_plan"),
        *_shared("charged", charged="when-charged"),
        _q("Is there a big upfront cost?",
           "No. There's no setup fee and nothing to pay for building your website. You pay the plan's price, monthly or yearly, starting 14 days after your "
           "office line goes live."),
        q("yearly"),
        _q("Are there long-term contracts?", "No. Pay monthly or yearly, and cancel any time. Your plan runs to the end of what you've paid for, then stops."),
        q("sales_tax"),
        (where[0], "We're based in Edmonton, Alberta. " + where[1], where[2]),
    ]
    calls = [
        _q("What is missed-call text-back?",
           "It's a text that goes from your business to a new caller you couldn't answer, asking what they need. It goes at any hour, and their answer comes to "
           "your phone, so you know what the job is before you call back. They also hear a voicemail greeting in your business's name. "
           '<a href="features/missed-call-text-back.html">How the text-back works</a>.'),
        q("everyone_text"),
        _q("Will my family and suppliers get that text?", 'No, once you\'ve marked them. Add them to your list, or tap "Not a customer" once.'),
        q("emergency"),
        _q("Does somebody answer my calls for me?",
           "No. Your phone rings, and you answer when you can. If you need a live person on every call, an answering service fits better, and we say so on our "
           '<a href="compare/answering-service-vs-missed-call-text-back.html">comparison page</a>.'),
        _q("Will you pester my customers?",
           "No. A quote gets three follow-ups at most, and a review request gets two reminders at most. With NPS Solo they also hear about their visits, and get "
           "up to three reminders for an unpaid invoice if you turn those on. Quote follow-ups, review requests and invoice reminders never go at night, on "
           "Sundays or on holidays. One STOP ends them, unless they text START."),
        q("stop"),
        q("new_number"),
        *_shared("number_exit_faq", number_exit_faq="number-if-i-leave"),
    ]
    paid = [
        q("how_paid"),
        _q("Can they pay by card?", "Not through us. They pay you by e-transfer, cash or cheque."),
        q("deposit"), q("who_paid"), q("unpaid"), q("when_invoice"), q("reminder_when"), q("invoice_tax"), q("job_made"),
        _q("What do I give my bookkeeper?", "Two files you download: what you billed and what came in."),
        _q("I made a mistake on an invoice. Can I fix it?",
           "Yes. Fix it and send it again. Your customer's old link opens the right one, and the wrong one stays on your record."),
        q("no_account"),
    ]
    site = [
        _q("Do you do SEO?",
           "Every website we build says what you do, where you work and how to reach you, so people and Google can tell. We don't promise where you'll show up: "
           "nobody honest can. For the map, your Google listing matters most. Here's "
           '<a href="blog/why-isnt-my-business-on-google-maps.html">why a business doesn\'t show up on Google Maps</a>.'),
        q("website"),
        _q("Do I own my website?",
           "Your web address and everything you give us (logo, photos, words) are yours. The website's design and hosting come with your plan, which is how there's "
           "no setup fee. If you leave, you keep your web address and your content, and the website itself comes down when your plan ends."),
    ]
    start = [
        _q("What happens on the demo?",
           "It's free, and takes 15 minutes over Google Meet. We take a job like yours from the first call to what it left you, answer your questions, and tell "
           f'you which plan fits, or if neither does. {demo_end} <a href="book.html">{F.DEMO_LABEL}</a>.'),
        _q("Is the demo really free?", "Yes. It costs nothing, and you don't have to buy anything."),
        q("get_started"), q("sign_up_online"), q("setup"), q("solo_setup"),
        _q("Do I have to install anything?", "No. It opens on your phone or computer, and we show you how to put it on your phone's first screen."),
        _q("Can my helper have a login?", "No. Each account has one login, and it's yours."),
    ]
    leave = [
        q("support"), q("safe"), q("legal"),
        _q("What if I want to cancel?",
           "Cancel any time; there's no contract and no cancellation fee. Before your line goes live, reply to any of our emails: you won't be charged, and we "
           "remove the card you saved. After it goes live, cancel in your account under Settings, then Billing. Your plan runs to the end of the period you've "
           "paid for, then stops. You keep your web address and the words and photos you gave us, and you can download your customer list.", "cancel"),
        _q("What happens to my invoices if I leave?",
           "With NPS Solo, you can download a list of your invoices and payments for 30 days after your plan ends. Save a copy of any invoice you want to keep "
           "before then."),
        _q("Already a customer?",
           f'You keep your current price and terms. To move to {e["label"]} or {s["label"]}, reply to any of our emails.'),
    ]
    return [("pricing", "The plans", "", plans), ("calls", "Calls and texts", "", calls),
            ("getting-paid", "Getting paid", f'{K.SOLO}<p>These are about NPS Solo.</p>', paid), ("what-we-build", "Your website", "", site),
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
        K.close("Didn't find it? <em>Ask us.</em>", "Send a message, or book a free demo. It costs nothing.", "faq-close", img="contractor",
                acts=f'<a class="btn btn-ink" href="contact.html">Contact us</a>{K.demo("faq-close", always=True)}', small=COMPARE), ""])
    K.write("faq", K.with_name("FAQ: Plans, Prices, Calls and Invoices"),
            "Which plan you need, when you're charged, who gets a text, how your customers pay you, and what happens if you leave. Short answers.",
            main, faq=Q, sells=("essentials", "solo"), crumbs=[("Questions", "faq")], scripts=FAQ_JS)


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
             f'<div class="ab-so"><p class="h3">So we built two plans.</p><p>{F.PLAN_LINE}</p>{COMPARE}</div></div></section>')

    rows = lambda L: "".join(f'<li><a href="{u}"><span><b>{n}</b><span>{K.esc(w)}</span></span>{K.ARR}</a></li>' for n, w, u in L)  # noqa: E731
    get = K.section("What you get", f'<div class="ab-get"><div class="ink"><h3>In both plans</h3><ul>{rows(K.FEAT)}</ul></div>'
                    f'<div class="gold"><h3>In NPS Solo</h3><ul>{rows(K.SFEAT)}</ul></div></div>', id="what-you-get", tone="grey")

    starts = K.section("Five steps, <em>and we do the hard ones.</em>",
                       '<ol class="ab-five">' + "".join(f'<li><i aria-hidden="true">{n}</i><h3>{a}</h3></li>' for n, (a, _) in enumerate(STEPS, 1)) + "</ol>"
                       + K.link("How it starts, step by step", "how.html"), id="how-it-starts")

    pic = lambda n, c: f'<div class="tile pic {c}" aria-hidden="true"><img class="bg" src="img/site/trade-{n}.webp" alt="" loading="lazy"></div>'  # noqa: E731
    believe = K.section("What we believe", '<div class="tiles ab-tiles">' + "".join([
        K.tile("Your phone should do the reminding.", "The quote, the review, the unpaid invoice. You have enough to remember.", cls="ab-a"),
        pic("roofing", "ab-p1"),
        K.tile("Your time belongs on the job.", "Paperwork should fit in the minute before you drive off.", tone="ink", cls="ab-b"),
        K.tile("You should know what a job made you.", "Busy and doing well aren't the same thing.", tag=K.SOLO, tone="gold", cls="ab-c",
               fig=K.shot("app-profit", "One job's sums in the app: invoiced $4,200.00 before tax, parts $1,070.00, bought for this job $214.00, your time $910.00, left $2,006.00")
               + f'<figcaption class="small">{E["label"]}</figcaption>'),
        K.tile("We say what it doesn't do.", "No card payments, one login, nobody answering your calls for you. It's printed beside the price.", cls="ab-d"),
        pic("electrical", "ab-p2"),
        K.tile("Leaving should be easy.", "No contract. Your web address, your words, your photos and your customer list go with you.", cls="ab-e"),
    ]) + "</div>", tone="grey", id="what-we-believe")

    why = K.split("Why we built <em>Northern Peak Systems.</em>",
                  "<p class='lede'>We build for the owner whose office is the truck and the phone in their pocket. Plumbers first.</p>"
                  '<blockquote class="ab-quote"><p>"If it isn\'t a fit, we\'ll tell you."</p><footer>Northern Peak Systems</footer></blockquote>',
                  K.photo("site/trade-plumbing", "Gloved hands tightening a copper pipe with a red wrench"), tone="dark", id="why", cls="ab-why")

    main = "\n".join(["", top("ab-top", "You didn't start a trade <em>to do paperwork at night.</em>", f"{F.POSITIONING} {F.BASED_LINE}",
                              kind="About us", acts=K.trial("about-top") + K.demo("about-top"), small=F.TRIAL_SMALL, photo="site/electrician", pos="50% 34%"),
                      think, get, starts, why, believe,
                      K.close("See if it fits. <em>If it doesn't, we'll say so.</em>", "Book a free demo and we'll tell you straight if it fits your business.",
                              "about-close", img="contractor", more=K.ticks(["No obligation", "No setup fee", "No contract"]).replace("ticks", "ticks ab-ticks")), ""])
    page = {"@type": "AboutPage", "@id": K.SITE + "about", "url": K.SITE + "about", "name": "About Northern Peak Systems",
            "isPartOf": {"@id": K.SITE + "#org"}, "about": {"@id": K.SITE + "#org"}}
    K.write("about", "About Northern Peak Systems, Edmonton",
            "We're based in Edmonton. We built the office side of a small trade so it fits on the phone you already carry.",
            main, ld=[ORG, page], crumbs=[("About us", "about")])


# ---------------------------------------------------------------- contact

PICKS = [("I quote and invoice my own way", "NPS Essentials"), ("I want to do it all in NPS", "NPS Solo"), ("Not sure yet", "")]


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
<h3>While you wait</h3><p>See one job, step by step, in a free 15-minute demo over Google Meet. Or look at the two plans.</p>
<div class="acts">{K.demo("contact-sent", "gold", always=True)}<a class="btn btn-line" href="{F.PRICING_URL}">{F.COMPARE_LABEL}</a></div>
<button type="button" class="con-again" id="cf-again">Send another note</button></div>
<p class="vh" id="cf-say" role="status"></p></div>'''
    head = (f'<section class="sub con-top"><div class="wrap"><!--crumbs--><div class="con-in"><div class="con-txt"><p class="kind">Contact us at {NAME}</p>'
            "<h1>Tell us <em>what's eating your evenings.</em></h1>"
            "<p class=\"lede\">Calls you can't answer, quotes that go quiet, invoices you haven't sent. Tell us how you do it now, and we'll tell you straight if we can help.</p>"
            f'{K.ticks(["No obligation", "A free 15-minute demo if you want one", "Our team answers as soon as we can"])}<img src="img/site/trade-carpentry.webp" alt="A carpenter nailing a frame together" loading="lazy"></div>{form}</div></div></section>')

    after = K.section("What happens next", K.steps([
        ("We write back.", "Our team reads your note and answers by email, with a question or two if we need them."),
        ("You see one job, step by step.", "A free 15-minute demo over Google Meet, if you want it."),
        ("You pick a plan, or you don't.", f"{F.BOTH_PRICES_LINE}, no setup fee. {F.TRIAL_LINE}"),
    ]))
    phone = K.ic('<path d="M22 16.900v3a2 2 0 0 1-2.200 2 19.800 19.800 0 0 1-8.600-3.100 19.500 19.500 0 0 1-6-6A19.800 19.800 0 0 1 2.100 4.200 2 2 0 0 1 4.100 2h3a2 2 0 0 1 2 1.700c.1.900.400 1.800.700 2.700a2 2 0 0 1-.500 2.100L8 9.800a16 16 0 0 0 6 6l1.300-1.300a2 2 0 0 1 2.100-.400c.900.300 1.800.600 2.700.700a2 2 0 0 1 1.700 2z"/>', 1.8)
    mail = K.ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.500 6.500 12 13l8.500-6.500"/>', 1.8)
    ways = K.section("Rather call or email?", f'<div class="con-ways"><a class="ink" href="{F.PHONE_HREF}">{phone}<span>Phone</span><b>{F.PHONE}</b><small>A computer voice may answer and take a message. The call may be recorded.</small></a>'
                     f'<a href="mailto:{F.EMAIL}">{mail}<span>Email</span><b>{F.EMAIL.replace("@", "<wbr>@")}</b></a></div>', tone="grey", lede="Either one works.", id="call-or-email")

    main = "\n".join(["", head, after, ways,
                      K.close("Ready to see it? <em>Book a free demo.</em>", "We'll take a job like yours from the first call to the end.", "contact-close",
                              acts=K.demo("contact-close", "ink", always=True), small=COMPARE), ""])
    page = {"@type": "ContactPage", "@id": K.SITE + "contact", "url": K.SITE + "contact", "name": "Contact Northern Peak Systems", "about": {"@id": K.SITE + "#org"}}
    K.write("contact", "Contact Northern Peak Systems",
            "Tell us what's eating your evenings: calls, quotes, invoices, or all three. Our team writes back and tells you straight if we can help.",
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
<p class="lede">Pick a time. Think of a job you did last month, and we'll take one like it from the first call to what it left you. Then we'll tell you which plan fits, or if neither does.</p>
{K.ticks(["15 minutes over Google Meet", "No pressure, no obligation", f"You leave with a price: {F.BOTH_PRICES_LINE}"])}</div></div></section>
<section class="bk" aria-label="Pick a time"><div class="wrap"><div class="bk-card">
<p class="bk-alt">Calendar not loading? <a href="{CALENDAR_PAGE}" target="_blank" rel="noopener">Open the booking page directly</a>, or <a href="contact.html">send a message instead</a>.</p>
<div class="bk-frame"><iframe src="{CALENDAR}" title="Pick a time for a free demo with Northern Peak Systems"></iframe></div>
</div><p class="bk-more">{K.FAQ_LINK}</p></div></section>
{K.callbar()}
'''
    page = {"@type": "WebPage", "@id": K.SITE + "book", "url": K.SITE + "book", "name": "Book a free demo", "description": F.DEMO_LINE, "about": {"@id": K.SITE + "#org"}}
    K.write("book", K.with_name("Book a Free 15-Minute Demo"),
            "Pick a time. In 15 minutes over Google Meet we take a job like yours from the first call to what it left you, and tell you which plan fits.",
            main, ld=[ORG, page], crumbs=[("Book a free demo", "book")])


# ---------------------------------------------------------------- 404

def lost():
    main = f'''
<section class="sub nf"><div class="wrap nf-in"><div><p class="nf-n" aria-hidden="true">404</p><h1>Lost in <em>the woods.</em></h1>
<p class="lede">That page isn't here. It may have moved. Let's get you back on the path.</p>
<div class="acts"><a class="btn btn-gold" href="/">Back to home</a>{K.demo("404", always=True)}</div>
<ul class="nf-l">{"".join(f'<li><a href="{u}">{n}</a></li>' for n, u in ((F.COMPARE_LABEL, F.PRICING_URL), ("Pricing", "pricing.html"), ("Questions", "faq.html"), ("Contact us", "contact.html")))}</ul></div>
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
    script = CLIENT_JS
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
      <h1>You&rsquo;re in<span data-name></span>. <em>We take it from here.</em></h1>
      <p class="lede">Thanks for subscribing to <b data-plan>Northern Peak Systems</b>. Your receipt is on its way from Stripe, our payment processor.</p>
      <dl class="cu-plan">
        <div><dt>Your plan</dt><dd data-plan>&nbsp;</dd></div>
        <div><dt>Price</dt><dd><span data-amount></span> <small>CAD / month</small></dd></div>
      </dl>
      <h2>What happens next</h2>
      <ol class="steps down">
        {li(1, "Watch your inbox", "We email you a short setup list as soon as we can: a few questions about your business and a place to share your logo and photos. If your plan comes with a login, those details come by email too.")}
        {li(2, "We build", "Our team builds your website and sets up your line. No technical work on your side.")}
        {li(3, "Review and launch", "We walk you through everything, make your changes, and go live.")}
      </ol>
      <div class="acts">{sign_in}</div>
      <p class="small">Use this once your sign-in details arrive.</p>
      {ask("Questions in the meantime? Email")} Replies come straight to our team.</p>
    </div>

    <!-- bank payment still clearing -->
    <div data-state="pending" hidden>
      <p class="kind">Payment processing</p>
      <h1>Almost there.</h1>
      <p class="lede">Your bank is still clearing the payment. That can take a day or two. As soon as it clears we email your confirmation and your setup list. Nothing else to do right now.</p>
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
      <p class="lede">If Stripe emailed you a receipt, your subscription went through and your welcome email is on its way. Try again in a minute, or get in touch and we&rsquo;ll check for you.</p>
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
    $('[data-amount]').textContent=amount!=null?'$'+String(Math.round(amount)):'';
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
