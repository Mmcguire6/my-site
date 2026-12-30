# -*- coding: utf-8 -*-
"""Pricing and the three plan pages: /pricing, /lite, /solo, /complete. Their own look: css/plan-pages.css (pp-).

Facts, prices and free-day rules come from site_facts.py. The emails in the Lite pictures (img/site/lite-*.webp) are the app's own
customer emails (packages/core/src/emails.ts), made with the site's example job.
"""
import kit as K

F, E = K.F, K.E
MIKE, SHOP = E["owner"], E["plumbing"]


# ---------------------------------------------------------------- pricing

def pricing():
    Q = K.qa_items("charged", "no_card", "cancel", "move_plan", "keep_number", "employees", "where", ids={"charged": "when-charged", "cancel": "cancel"})
    pay = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in F.PAY_STEPS)
    main = f'''
<section class="top pp-top"><div class="wrap"><p class="kind">Pricing: {F.PRICES_LINE}</p><h1>Which plan fits <em>the way you work?</em></h1>
<p class="lede">Three plans from Northern Peak Systems (NPS). Each one has everything in the plan before it.</p></div></section>
<section class="up" id="plans" aria-label="The three plans"><div class="wrap"><div class="bill"><p>{"Pick a plan. Nothing to pay today." if F.SIGNUP_OPEN else f"Your first {F.TRIAL_DAYS} days are free on every plan."}</p><div class="bill-in" id="bill" role="group" aria-label="Pay monthly or yearly" hidden><button type="button" data-iv="monthly" aria-pressed="true">Monthly</button><button type="button" data-iv="annual" aria-pressed="false">Yearly: two months free</button></div><p class="small" id="bill-note" role="status"></p></div>
{K.plan_cards("pricing-card")}
<div class="unsure"><p><b>Not sure which one?</b> {"In 15 minutes we'll show you which plan fits." if F.SIGNUP_OPEN else "See them line by line, or bring it to the demo."}</p>{K.demo("pricing-unsure") or '<a class="btn btn-line" href="#compare">Compare plans</a>'}</div></div></section>
{K.section("Compare plans and pricing", K.compare() + '<p class="small">No setup fee. Yearly is one payment up front, and you get two months free.</p>', id="compare", tone="grey")}
{K.section("When you pay", f'<ol class="pay-line">{pay}</ol>', id="when-you-pay")}
{K.questions(Q, "Pricing questions", "grey")}
{K.close("See it on a job like yours.", "In 15 minutes over Google Meet, we'll show you all three plans on a job you do often.", "pricing-close", alt="A tradesman beside his van, smiling at his phone",
         img="hero-van-m", more=K.link("See the plans again", "#plans"))}
'''
    p = F.PLANS
    K.write("pricing", f'Pricing: {F.PRICES_LINE} | Northern Peak Systems',
            f'NPS Lite, {p["lite"]["monthly_text"]} CAD a month: quote, book and get paid. NPS Solo, {p["solo"]["monthly_text"]} CAD: win the calls you miss. '
            f'NPS Complete, {p["complete"]["monthly_text"]} CAD: website handled.',
            main, sells=F.SOLD_PLANS, faq=Q, crumbs=[("Pricing", "pricing")], current="pricing.html")


# ---------------------------------------------------------------- pieces the plan pages share

def kind(plan):
    p = F.PLANS[plan]
    return f'{p["label"]}, from Northern Peak Systems (NPS)&nbsp;&middot; <span class="nb">{p["monthly_line"]}</span>'


def acts(plan, place):
    return K.trial(f"{plan}-{place}", plan) + K.demo(f"{plan}-{place}")


def hero(plan, photo, pos, h1, lede, picture, cls=""):
    """The top with a photo behind the app's phone (or, on Complete, behind the example website)."""
    return f'''<section class="hero duo{cls}"><div class="hero-bg"><img src="img/site/{photo}.webp" alt="" style="object-position:{pos}" fetchpriority="high"></div><div class="hero-in"><div class="hero-txt"><p class="kind pp-kind">{kind(plan)}</p><h1>{h1}</h1><p class="lede">{lede}</p><div class="acts">{acts(plan, "hero")}</div>{K.small_print(plan=plan)}</div><div class="hero-app" style="--ph:url(/img/site/{photo}.webp);--pp:{pos}"><figure>{picture}</figure></div></div></section>'''


def price(plan, ask, go, to):
    """The plan's own card with everything in it, the four points, and the way on."""
    return (f'<section class="sec grey" id="plan" aria-label="The price"><div class="wrap one-plan">{K.plan_card(plan, plan + "-card", open=True)}'
            f'<div>{K.points()}<a class="cross" href="{to}"><b>{ask}</b><span>{go} {K.ARR}</span></a></div></div></section>')


def whole(head, items, words, to):
    """The gold band: everything from the plan before this one."""
    return (f'<section class="nine" aria-labelledby="h-nine"><div class="wrap"><h2 id="h-nine">{head}</h2><ul>{K.ul(items)}</ul>'
            f'<a class="link" href="{to}">{words}</a></div></section>')


def last(plan, img):
    return K.close("See it on a job like yours", "Bring a job you do often. In 15 minutes over Google Meet, we'll show you what your customer sees and what lands on your phone.",
                   plan + "-close", plan=plan, img=img, more=K.FAQ_LINK)


def side(L):
    """The owner's side of it, as tiles of different sizes: (picture, name, line, address, link words). The third is gold, the fourth dark."""
    return '<div class="tiles">' + "".join(K.tile(h, p, fig=pic, go=K.link(words, to), tone=tone, cls=f"pp-s{n}")
                                           for n, (tone, (pic, h, p, to, words)) in enumerate(zip(("grey-t", "grey-t", "gold", "ink"), L), 1)) + "</div>"


# ---------------------------------------------------------------- NPS Lite: the whole job, by email

def lite():
    Q = [*K.qa_items("first_emails", "replies"),
         ("Can I still text my customers?", 'Yes, from your own phone. Tap "On my way" and your text app opens with the words filled in. If you\'d like NPS to send the texts for you, that\'s NPS Solo.', ""),
         *K.qa_items("follow_stop", "who_followups", "how_paid", "no_account", "have_website", "move_plan")]
    mails = "".join(f"<li><figure>{K.shot(img, alt)}</figure><h3>{h}</h3><p>{p}</p></li>" for img, alt, h, p in (
        ("lite-mail-estimate", f"The email Ivy gets from {SHOP}: Your estimate is ready, {F.cents(E['total_without_valve'])}, with a button to view it", "Your price", "They open it, tick the extras they want and say yes."),
        ("lite-mail-reminder", "The email Ivy gets the evening before: a reminder of your visit, Tuesday December 15 between 9 and 10", "The day you're coming", F.REMINDER_LINE.replace("Your customer gets", "They get")),
        ("lite-mail-invoice", f"The email Ivy gets when the job is done: Your invoice is ready, {F.cents(E['left_to_pay'])}, with a button to view it", "Your bill", "With how to pay you: e-transfer, cheque or cash.")))
    main = f'''
{hero("lite", "card-costs", "0% 30%", "Run the whole job <em>from your phone.</em>",
      "For the owner who keeps it all on paper, or in the notes on their phone. Price it, book it and bill it in one place. Your customer gets everything by email.",
      K.phone("lite-phone", f"The email a customer opens on their phone: Your estimate is ready, Ivy, {F.cents(E['total_without_valve'])}, and a button to view it"), " pp-lite")}
{K.section("What your customer <em>opens</em>", f'<ul class="pp-mails">{mails}</ul>', tone="grey", id="emails", lede="A proper email with your name at the top. When they write back, it comes to your own email.")}
{K.section("Out of your head. <em>On your phone.</em>", side([
    (K.shot("feat-approve", f"The end of an estimate on the customer's phone: {F.cents(E['total'])} in total, with a button to approve it, one to ask for changes and one to decline"),
     "They say yes online", "No printing, no signing in the driveway.", "features/estimates.html", "How they say yes"),
    (K.shot("feat-schedule", "The week in the app: Nadia Karim on Monday, Ivy Chen on Tuesday, confirmed"),
     "Your week, on one screen", "Every visit and job, with its notes and photos.", "features/crm-and-booking.html", "How a visit goes"),
    (K.shot("feat-owed", "Who still owes: three customers, the oldest first, each with a Got paid button"),
     "Who still owes you", 'Oldest first. Tap "Got paid" when the money lands.', "features/invoices.html", "How you get paid"),
    (K.shot("lite-month", "This month in the app: what was invoiced, what was received and what is still owed"),
     "Your month, added up", "What you billed, what came in and what's still coming.", "features/", "Everything NPS does")]), id="your-side", cls="pp-side")}
{K.split("You do the work. <em>NPS follows up.</em>",
         K.names([("The quote went quiet?", "NPS checks in, so you don't have to chase."),
                  ("The invoice is still owed?", "They get a polite reminder, and you skip that call."),
                  ("Job done and paid?", "Your customer gets your Google review link.")]),
         K.photo("site/card-follow", over=f'<figure class="pp-mail">{K.shot("lite-mail-nudge", "The email Ivy gets about her invoice: a friendly reminder that this invoice is due today")}</figure>', pos="50% 0"),
         tone="dark", id="follow-up", cls="pp-follow")}
{K.section("Start with your next quote", K.steps([
    ("Add your prices.", "Once. After that you pick them from your list."),
    ("Add your customers.", "From a file, or one at a time as the work comes in."),
    ("Send the quote.", "Price it standing there, and send it before you drive off.")]), id="start")}
{price("lite", "Miss calls while you work?", "See NPS Solo", "solo.html")}
{K.questions(Q)}
{last("lite", "electrician")}
'''
    K.write("lite", "NPS Lite: Quotes, Scheduling and Invoices for Trades",
            f'Quote, book and get paid from your phone, and your customer gets everything by email. {F.LITE["monthly_line"]}. {F.TRIAL_SMALL}',
            main, sells=("lite",), faq=Q, crumbs=[("NPS Lite", "lite")])


# ---------------------------------------------------------------- NPS Solo: the calls you miss, and what each job made you

IN_LITE = ["Estimates they approve online", "Add-ons and photos", "Your schedule and visit reminders", "Jobs, notes and photos",
           "Invoices and receipts", "Reminders for unpaid invoices", "Quote follow-ups", "Google review requests", "This month's money"]


def solo():
    Q = K.qa_items("new_number", "who_answers", "everyone_text", "live", "number_exit", "solo_setup", "job_made", "website")
    tiles = '<div class="tiles pp-tiles">' + "".join([
        K.tile("New callers you miss get a text back", "It's in your name, and it asks what they need.", tone="gold", cls="pp-t-text",
               fig=K.bubbles([("me", f"Hey, it's {MIKE} with {SHOP}. Sorry I missed your call. What can I help you with?"),
                              ("them", "We want to add a bathroom in the basement. Can I send you a picture?")])),
        K.tile("You know the job before you call back", "What they need, where, and if it can't wait.", cls="pp-t-know",
               fig=K.shot("home-call-summary", "A missed call summed up: they want to add a bathroom in the basement, at 6 Regency Drive in Sherwood Park, and it isn't urgent", "scr")),
        K.tile("One inbox for everyone", "Calls, texts and voicemails. Whoever is waiting on you stays at the top.", cls="pp-t-inbox",
               fig=K.shot("solo-inbox", "The inbox in the app: a leaking hot water tank marked urgent, Ivy Chen saying Thursday works for her, a missed call, and Marcus Bell who sent an e-transfer", "scr")),
        K.tile("Quotes, visits and invoices by text", "They see it right away, and answer right there.", tone="ink", cls="pp-t-by",
               fig=K.bubbles([("when", F.REMINDER_WHEN), ("me", f"Hi Ivy, reminder from {SHOP}: we're coming Tue Dec 15 between 9 and 10 at 6 Regency Dr, Sherwood Park, AB. Reply C to confirm, or text us if anything has changed."), ("them", "C"),
                              ("when", "On the day"), ("me", f"Hi Ivy, {MIKE} from {SHOP} is on the way, about 20 minutes out. See you shortly.")])),
    ]) + "</div>"
    main = f'''
{hero("solo", "electrician", "50% 38%", "The job you're on <em>shouldn't cost you the next one.</em>",
      "For the owner who can't pick up with both hands in a panel. New callers you miss get a text back. And when the job's done, you see what it made you.",
      K.phone("app-missed-call", "The NPS app on a phone: a missed call from a new caller who wants to add a bathroom in the basement, with Call back and Text back buttons"))}
{K.section("Win the calls <em>you miss</em>", tiles, tone="grey", id="calls")}
{K.split("Know what each job <em>made you</em>",
         '<p class="lede">What you billed, less your parts, what you bought and your hours. Soon you know which jobs are worth taking.</p>' + K.link("What goes into it", "features/job-profit.html"),
         f'<figure class="pp-made">{K.shot("app-profit", "What the job left: invoiced $4,200 before tax, less parts $1,070, bought for this job $214 and 14 hours of your time at $910, leaves $2,006", "scr")}<figcaption class="small">{E["label"]}</figcaption></figure>',
         tone="dark", id="job-profit")}
<section class="sec" aria-labelledby="h-also"><div class="wrap"><h2 id="h-also">The little things <em>add up too</em></h2><div class="also-grid pics">{K.also([
    ("On my way, in one tap", "They get a text from your business number."),
    ("Log a job by text", "Text your business number what you finished, and it's written down."),
    ("Mum calls? Just Mum.", 'Tap "Not a customer" and she never gets a text.'),
    ("Keep the website you have", "Its requests can reach your phone too."),
    ("A few more tries", "Up to three follow-ups on a quote, and two reminders for a review."),
    ("Your month in one email", "Calls, quotes, jobs and reviews, on the 1st.")])}<div class="duo-pics" aria-hidden="true"><img src="img/site/trade-hvac.webp" alt="" loading="lazy" width="552" height="345"><img src="img/site/trade-concrete.webp" alt="" loading="lazy" width="552" height="345"></div></div></div></section>
{whole("Everything in NPS Lite <em>is here too</em>", IN_LITE, "Explore NPS Lite", "lite.html")}
{price("solo", "Want your website handled too?", "See NPS Complete", "complete.html")}
{K.questions(Q)}
{last("solo", "trade-carpentry")}
'''
    K.write("solo", "NPS Solo: Missed Calls Texted Back, and What Each Job Made",
            f'With NPS Solo, new callers you miss get a text back, and you see what each job made you. Everything in NPS Lite too. {F.SOLO["monthly_line"]}.',
            main, sells=("solo",), faq=Q, crumbs=[("NPS Solo", "solo")])


# ---------------------------------------------------------------- NPS Complete: it's all handled, website included

IN_SOLO = ["A local business number", "New callers texted back", "Missed calls summed up", "One inbox for calls and texts", "Quotes and invoices by text",
           "What each job made you", "Estimates, visits and invoices", "Quote follow-ups", "Google review requests"]


def complete():
    Q = [*K.qa_items("have_website", "website_start"),
         ("What if something changes?", "Tell us and we change it for you: a new service, a new town, new photos of your work.", ""),
         ("Is my web address mine?", "Yes. Your web address, your logo, your photos and your words are always yours. The design and hosting are part of your plan, so the website itself comes down if you leave.", ""),
         *K.qa_items("live", "setup", "cancel")]
    window = (f'<figure class="pp-site"><div class="pp-win"><img src="img/site/web-bolt.webp" alt="An example plumbing website our team built: bright blue and yellow, with a phone number and a button to ask for a quote" loading="lazy"></div>'
              f'<img class="pp-ph" src="img/site/web-bolt-phone.webp" alt="" loading="lazy"><figcaption class="small">{E["label_business"]}</figcaption></figure>')
    main = f'''
{hero("complete", "cta-mountains", "100% 50%", "It's all handled. <em>Website included.</em>",
      "For the owner who'd rather be on the job than at a desk. Our team builds your website, looks after it and sets everything up with you.",
      K.website_pic(label=False), " pp-site-top")}
{K.split("A website you never <em>have to think about</em>",
         K.names([("Built around your work.", "Your services, your towns and your photos."),
                  ("Up when you say yes.", "You see it first, and we change what you'd like changed."),
                  ("Looked after from there.", "Something new? Tell us, and it's changed for you.")]) + K.link("See example websites", "features/website.html"),
         window, tone="grey", id="website")}
{K.section("We set it up <em>with you</em>", K.steps([
    ("Your business number.", "We get it working with you. It rings the cell you already carry."),
    ("Your customers.", "Send us your list and your open quotes, and we bring them in with you."),
    ("Your new website.", "Tell us about your work and send a few photos. We do the building.")]), id="setup")}
{K.split("They ask on your website. <em>It's on your phone.</em>",
         '<p class="lede">Ivy fills in your form at 9:40 in the evening. It lands in the same inbox as your calls and texts, so nobody gets forgotten.</p>' + K.link("How the website works", "features/website.html"),
         K.photo("site/card-follow", over=f'<div class="app app-card pp-ask"><p class="mail-h"><b>New request from your website</b></p><p>&ldquo;We&rsquo;d like a bathroom in the basement. Could somebody have a look?&rdquo;</p><p class="small">{E["customer"]} &middot; 9:40 PM</p></div>', pos="50% 0"),
         tone="dark", id="requests", cls="pp-follow pp-request")}
{whole("Everything in NPS Solo <em>is here too</em>", IN_SOLO, "Explore NPS Solo", "solo.html")}
{price("complete", "Want to see one first?", "See example websites", "features/website.html")}
{K.questions(Q)}
{last("complete", "trade-landscaping")}
'''
    K.write("complete", "NPS Complete: Your Website, Calls and Invoices Handled",
            f'NPS Complete is everything in NPS Solo, plus a website our team builds and looks after for you, set up with you. {F.COMPLETE["monthly_line"]}.',
            main, sells=("complete",), faq=Q, crumbs=[("NPS Complete", "complete")])


def build():
    pricing()
    lite()
    solo()
    complete()
