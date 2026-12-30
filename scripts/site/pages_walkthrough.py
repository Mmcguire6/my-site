# -*- coding: utf-8 -*-
"""how-it-works: one bathroom job from the first call to the Google review, a step at a time, with the plan on each step.

The homepage says what NPS does in ten seconds (its six photo cards); this page shows how, in about two minutes.
The step headings are the owner's own (9-owner-answers.md, "Homepage words").
"""
import kit as K
from pages_home import mail

F, E = K.F, K.E
PAGE = "how-it-works"


def money(name):
    return F.cents(E[name])


GST_WITHOUT = F.cents(E["total_without_valve"] - E["rough_in"] - E["permit"])
CALL = '''<figure class="thread"><p class="msg me">Hey, it's Mike with Copperlark Plumbing. Sorry I missed your call. What can I help you with?</p><p class="msg">We want to add a bathroom in the basement. Can I send you a picture?</p><p class="msg">6 Regency Dr, Sherwood Park</p><p class="when">What you see in NPS</p><img class="scr" src="img/site/home-call-summary.webp" alt="What Mike sees in the app. Missed call, new caller. Needs: a bathroom in the basement. Where: 6 Regency Dr, Sherwood Park. Urgent: they haven't said so." loading="lazy"></figure>'''
QUOTE = f'''<figure><div class="app app-card"><div class="app-pad"><p class="q">Estimate from Copperlark Plumbing</p><p class="ttl">Basement bathroom rough-in</p></div>
<div class="app-row"><span>Rough-in: toilet, vanity and shower</span><span>{money("rough_in")}</span></div><div class="app-row"><span>Plumbing permit</span><span>{money("permit")}</span></div>
<label class="opt"><input type="checkbox" id="valve"><span>Backwater valve <span class="app-tag n">Optional</span></span><span>{money("valve")}</span></label>
<div class="app-row"><span class="q">GST 5%</span><span id="est-gst">{GST_WITHOUT}</span></div><div class="est-total"><span>Total</span><output id="est-total" for="valve">{money("total_without_valve")}</output></div>
<div class="est-yes"><span class="app-btn g">{K.CHECK}<span class="nb">Approve version 1 · <span id="est-ok">{money("total_without_valve")}</span></span></span></div></div></figure>'''
FOLLOW = K.photo("site/card-follow", "A couple looking over the quote together at home", pos="50% 30%",
                 over=mail("Hi Ivy, Mike from Copperlark Plumbing here. Just making sure you got the quote. Any questions I can answer?"))
VISIT = ('<figure class="walk-week"><img class="scr" src="img/site/feat-schedule.webp" alt="Mike\'s week in the app: Nadia Karim on Monday, Ivy Chen on Tuesday, confirmed" loading="lazy">'
         + mail("Hi Ivy, a reminder of your visit: <b>Tue Dec 15 between 9 and 10</b>, at 6 Regency Dr.") + "</figure>")
BILL = '<figure><img class="scr" src="img/site/home-invoice.webp" alt="Invoice INV-0023 for Ivy Chen: $3,410.00 of $4,410.00 still to pay, due December 31, with a Send invoice button" loading="lazy"></figure>'
LEFT = '<figure><img class="scr" src="img/site/app-profit.webp" alt="Job profit in the app: invoiced $4,200.00 before tax, parts $1,070.00, bought for this job $214.00, your time $910.00, left $2,006.00" loading="lazy"></figure>'
REVIEW = K.photo("site/crew-van", "The crew in uniform beside their van", pos="30% 40%",
                 over=mail("Hi Ivy, thanks for choosing Copperlark Plumbing! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u>"))
SITE = f'<figure>{K.website_pic(label=False)}</figure>'
EVE = "the evening before" if F.EVENING_REMINDER else "before you come"

STEPS = [  # heading, words, how the plans differ, picture, look, plan, link words, link
    ("You're under a sink. Your phone rings.", "NPS texts her back and asks about the job. Then it sums up what she needs and where, as if you'd taken the call yourself.",
     "On NPS Lite, you take the call and start at step 2.", CALL, "dark", K.FROM_SOLO, "More on missed calls", "features/missed-call-text-back.html"),
    ("Send a quote they can approve on their phone", "She sees the price, picks the extras and says yes. Try the backwater valve.",
     "It goes by email. From NPS Solo, by text too.", QUOTE, "gold", K.EVERY, "More on quotes", "features/estimates.html"),
    ("No reply? NPS checks in.", "Ivy gets busy and the quote sits there. NPS does the chasing, so you don't have to remember.",
     "One email on NPS Lite. Up to three, by text or email, from NPS Solo.", FOLLOW, "pic", K.EVERY, "More on follow-ups", "features/lead-follow-up.html"),
    ("Put the job on your calendar", f"Ivy gets a reminder {EVE}. On the day, a couple of taps tell her you're on your way.",
     "", VISIT, "dark", K.EVERY, "More on visits", "features/crm-and-booking.html"),
    ("Send the invoice before you start the truck", "What she's already paid is taken off. Send it from the driveway and keep your evening.",
     "", BILL, "gold", K.EVERY, "More on invoices", "features/invoices.html"),
    ("See what's left after job costs", "Parts, other costs and your hours, taken off what you billed. Now you know if bathrooms are worth taking.",
     "", LEFT, "dark", K.FROM_SOLO, "More on job costs", "features/job-profit.html"),
    ("Make it easy to leave a Google review", "Ivy has paid, so your Google link goes out to her. The next Ivy reads what she wrote.",
     "From NPS Solo, she gets a photo of your crew with her name on it too.", REVIEW, "pic", K.EVERY, "More on reviews", "features/review-automation.html"),
    ("The next Ivy looks you up", "She finds a website that looks as good as your work, and asks for a price. We built it, and we look after it.",
     "", SITE, "dark", K.COMPLETE, "See example websites", "features/website.html"),
]


def build() -> None:
    top = f'''<section class="sub walk-top"><div class="wrap sub-in"><div class="sub-txt"><!--crumbs--><p class="kind">How it works</p><h1>One bathroom job, <em>from first call to Google review.</em></h1><p class="lede">Ivy wants a bathroom in her basement. Here's how Northern Peak Systems (NPS) helps Mike win the job, do it and get paid, with the plan on each step.</p></div></div></section>'''
    li = [f'<li><div class="walk-t"><i aria-hidden="true">{n}</i>{tag}<h2>{head}</h2><p>{words}</p>{note and f'<p class="walk-n">{note}</p>'}{K.link(more, to)}</div><div class="walk-p {look}">{pic}</div></li>'
                 for n, (head, words, note, pic, look, tag, more, to) in enumerate(STEPS, 1)]
    part = lambda some, start: f'<section class="sec"><div class="wrap"><ol class="walk" start="{start}">{"".join(some)}</ol></div></section>'
    main = "\n".join(["", top, part(li[:4], 1), K.trialbar("walk-band"), part(li[4:], 5),
                      K.close("Now picture it on your next job", "Bring a job you do often. In 15 minutes over Google Meet, we'll show you what your customer sees and what lands on your phone.", "walk-close", img="hero-van-m", more=K.link(F.COMPARE_LABEL, F.PRICING_URL)), ""])
    K.write(PAGE, K.with_name("How It Works: One Job, Step by Step"),
            "Follow one bathroom job from the first call to the Google review, a step at a time. See what comes with NPS Lite, NPS Solo and NPS Complete.",
            main, crumbs=[("How it works", PAGE)])
