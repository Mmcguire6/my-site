# -*- coding: utf-8 -*-
"""Pricing, /essentials and /solo. The words: 10-final-copy.md parts 5 and 6, 11-build-changes.md part 3."""
import kit as K

F, E = K.F, K.E


# ---------------------------------------------------------------- pricing

def pricing():
    e, s = F.ESSENTIALS, F.SOLO
    Q = K.qa_items("keep_number", "who_answers", "quoting_software", "cards", "employees", "charged", "live", "cancel", "number_exit",
                   "move_plan", "website", "where", ids={"charged": "when-charged", "cancel": "cancel", "number_exit": "number-if-i-leave"})
    compare = K.table("NPS Essentials and NPS Solo side by side", ["NPS Essentials", "NPS Solo"], [
        ("", [("Monthly", f'<b>{e["monthly_text"]} CAD</b>', f'<b>{s["monthly_text"]} CAD</b>'),
              ("Yearly", f'<b>{e["annual_text"]} CAD</b>', f'<b>{s["annual_text"]} CAD</b>'),
              ("Best fit", e["fit"], s["fit"])]),
        ("In both plans", [("Website, local business number (your office line) and inbox", K.INCLUDED, K.INCLUDED),
                           ("Missed-call texts for new callers, quote follow-ups and review requests", K.INCLUDED, K.INCLUDED)]),
        ("In NPS Solo", [("Estimates", "Track quotes you send elsewhere", "Build it, send it, get a yes online"),
                         ("Schedule and job records", "Keep your own calendar", "Visits, reminders, notes and photos"),
                         ("Invoices and job costs", "Keep what you use now", "Send invoices, record payments and track job profit")])])
    main = f'''
<section class="top"><div class="wrap"><p class="kind">Pricing: {F.BOTH_PRICES_LINE}</p><h1>How do you handle quotes <em>and invoices today?</em></h1>
<p class="lede">Northern Peak Systems (NPS) has two plans. If you like your current system, NPS Essentials does the following up for you. If you'd rather do the quoting, scheduling and invoicing in the same place, choose NPS Solo. Both plans include a website we build and manage.</p></div></section>
<section class="up" id="plans" aria-label="The two plans"><div class="wrap"><div class="bill"><p>Pick a plan. Nothing to pay today.</p><div class="bill-in" id="bill" role="group" aria-label="Pay monthly or yearly" hidden><button type="button" data-iv="monthly" aria-pressed="true">Monthly</button><button type="button" data-iv="annual" aria-pressed="false">Yearly: pay for 10 months, get 12</button></div><p class="small" id="bill-note" role="status"></p></div>
<div class="plans">{K.plan_card("essentials", "pricing-card")}{K.plan_card("solo", "pricing-card")}</div>
<div class="unsure"><p><b>Not sure which one?</b> In 15 minutes we'll tell you which plan fits, or if neither does.</p>{K.demo("pricing-unsure", always=True)}</div>
<div class="under"><div>{K.points()}{K.price_note()}</div>{K.know()}</div></div></section>
<section class="sec grey" id="compare" aria-labelledby="h-cmp"><div class="wrap"><h2 id="h-cmp">Compare plans and pricing</h2>{compare}<p class="small">No setup fee. Pay yearly and get two months free.</p></div></section>
<section class="sec" aria-labelledby="h-pay"><div class="wrap"><h2 id="h-pay">When you pay</h2><ol class="pay-line">
<li><h3>Today: $0.</h3><p>You save a card when you sign up. Nothing is charged.</p></li>
<li><h3>Your office line goes live.</h3><p>That's the local business number we set up for you. It rings your cell. Going live is day 1 of your 14 days. We email you that day, and again before your first charge. With Solo, it's also when you can start sending estimates and invoices.</p></li>
<li><h3>After 14 days.</h3><p>We charge the card you saved: your plan's price, every month or once a year, until you cancel. Cancel before the 14 days end and you pay nothing.</p></li></ol></div></section>
{K.questions(Q, "Pricing questions", "grey")}
{K.close("See it on a job like yours.", "In 15 minutes over Google Meet, we'll show you both plans on a job you do often.", "pricing-close", alt="A tradesman beside his van, smiling at his phone",
         img="hero-van-m", acts=K.demo("pricing-close", "ink", always=True), small=K.link("See both plans again", "#plans"),
         more='<p class="small">Already a customer? You keep your current price and terms. To move to NPS Essentials or NPS Solo, reply to any of our emails.</p>')}
'''
    K.write("pricing", "Pricing: $147 or $247 CAD a Month | Northern Peak Systems",
            "NPS Essentials, $147 CAD a month: calls, quotes, reviews and a website. NPS Solo, $247 CAD: plus estimates, visits and invoices. No setup fee, no contract.",
            main, sells=("essentials", "solo"), faq=Q, crumbs=[("Pricing", "pricing")], current="pricing.html")


# ---------------------------------------------------------------- the tops and the last section of the two plan pages

def hero(plan, photo, pos, h1, lede, extra, fine, picture):
    p = F.PLANS[plan]
    kind = f'{p["label"]} · {p["monthly_line"]}' if plan == "essentials" else f'{p["label"]}, from Northern Peak Systems (NPS) · {p["monthly_line"]}'
    return f'''<section class="hero duo"><div class="hero-bg"><img src="img/site/{photo}.webp" alt="" style="object-position:{pos}" fetchpriority="high"></div><div class="hero-in"><div class="hero-txt"><p class="kind">{kind}</p><h1>{h1}</h1>{lede}<div class="acts">{K.trial(plan + "-hero", plan)}{K.demo(plan + "-hero")}</div>{K.small_print(extra)}<p class="small fineprint">{fine}</p></div><div class="hero-app" style="--ph:url(/img/site/{photo}.webp);--pp:{pos}"><figure>{picture}<figcaption>{K.EXAMPLE_LABEL}</figcaption></figure></div></div></section>'''


def last(plan):
    return K.close("See it on a job like yours", "Bring an example of a job you do often. In 15 minutes over Google Meet (a video call, on your phone or computer), we'll show you what the customer sees, what lands on your phone and how each plan handles the work.",
                   plan + "-close", plan=plan, img="hero-van-m" if plan == "essentials" else "electrician", more=K.FAQ_LINK)


MINI_SITE = f'''<div class="browser"><div class="browser-bar"><i>copperlark.example</i></div><div class="cl"><div class="cl-nav"><b>{E["plumbing"]}</b><span>{E["phone"]}</span></div><div class="cl-hero"><div><strong>Plumbing done right in Sherwood Park.</strong><span>Ask Mike about a job</span></div><img src="img/site/trade-plumbing.webp" alt="" loading="lazy"></div></div></div>'''


# ---------------------------------------------------------------- essentials

FOR = ["It's you and your truck. If you have a few trucks and one person runs the phone, NPS Essentials can still work.",
       "Your work comes in by phone call, by text and from your website.", "You price the job, do the job and send the bill yourself."]
NOT = ["You need a live person to answer and dispatch every emergency call around the clock. A text-back isn't a live answer, so an answering service fits better.",
       "You run a crew where several people need their own login. There's one login, for you.",
       "You want to bulk-text bought or scraped contact lists. We don't do that.",
       "You want customers to pay by card. They pay you by e-transfer, cash or cheque."]


def essentials():
    Q = K.qa_items("new_number", "everyone_text", "quoting_software", "live")
    four = "".join(f'<li><img src="img/site/trade-{t}.webp" alt="" loading="lazy" width="552" height="345"></li>' for t in ("landscaping", "roofing", "painting", "hvac"))
    main = f'''
{hero("essentials", "electrician", "50% 38%", "The job you're on <em>shouldn't cost you the next one.</em>",
      "<p class='lede'>When a new caller can't reach you, Northern Peak Systems (NPS) texts them back. See the reply alongside your website inquiries, keep track of open quotes and ask for Google reviews when the work is done.</p><p class='lede two'>Keep writing quotes and invoices the way you do today.</p>",
      "", F.CALLERS_NOTE, K.phone("app-ess-call", "The NPS app on a phone: a missed call from a new caller who wants to add a bathroom in the basement, with Call back and Text back buttons"))}
<section class="sec grey" aria-labelledby="h-does"><div class="wrap"><h2 id="h-does">What it does for you</h2>
{K.feats([(K.shot("feat-missed", "The conversation after a missed call: the caller wants a bathroom in the basement and has sent an address"), *K.FEAT[0], "How the text-back works"),
          (K.shot("feat-follow", "A quote follow-up text to Ivy, and Ivy asking whether the work can still start mid-December"), *K.FEAT[1], "What the follow-ups say"),
          (K.shot("feat-review", "The text that thanks Ivy and asks for a Google review"), *K.FEAT[2], "What your customer gets"),
          (MINI_SITE, *K.FEAT[3], "See example websites")])}
<p class="small">Examples from the app, not real customers.</p></div></section>
<section class="sec" aria-labelledby="h-also"><div class="wrap"><h2 id="h-also">Also included</h2><div class="also-grid">{K.also([("Local business number", "It rings your cell. You keep the number you have."), ("Customer inbox", "Calls, texts, voicemails and website messages, together."), ("Customers and history", "Everything with one customer, in one place."), ("Customer and quote imports", "We bring in your list and your open quotes with you."), ("Monthly reports", "Calls, quotes, jobs and reviews, on the 1st.")])}<figure class="month">{K.shot("feat-month", "The month so far in the app: 4 missed calls caught, 4 new leads, 6 jobs finished")}<figcaption class="small">{E["label_business"]}</figcaption></figure></div></div></section>
<section class="first" aria-labelledby="h-first"><div class="wrap"><div><h2 id="h-first">See who's waiting on you, <em>first thing.</em></h2><p class="lede">Whoever is waiting on you stays at the top until you answer.</p></div><figure>{K.phone("app-ess-inbox", "The inbox in NPS Essentials: a leaking hot water tank marked urgent is at the top, then Ivy Chen, then a missed call", lazy=True)}<figcaption>Sample inbox</figcaption></figure></div></section>
<section class="sec" aria-labelledby="h-who"><div class="wrap"><h2 id="h-who">Who it's for, and who it isn't</h2>
<ul class="four" aria-hidden="true">{four}</ul>
<div class="who"><div><h3>It's for you if</h3><ul>{K.ul(FOR)}</ul></div><div><h3>It isn't for you if</h3><ul>{K.nots(NOT)}</ul></div></div></div></section>
<section class="sec grey" id="plan" aria-label="The price"><div class="wrap one-plan">{K.plan_card("essentials", "essentials-card")}<div>{K.points()}{K.price_note()}<a class="cross" href="solo.html"><b>Want to quote and invoice here too?</b><span>See NPS Solo {K.ARR}</span></a></div></div></section>
{K.questions(Q)}
{last("essentials")}
'''
    K.write("essentials", "NPS Essentials: Missed-Call Text-Back and Quote Follow-Up",
            "When a new caller can't reach you, they get a text back. Track open quotes, ask for Google reviews and get a website we build and manage. $147 CAD a month.",
            main, sells=("essentials",), faq=Q, crumbs=[("NPS Essentials", "essentials")])


# ---------------------------------------------------------------- solo

NINE = ["Missed-call text-back", "Quote follow-ups", "Google review requests", "Managed website", "Local business number", "Customer inbox",
        "Customers and history", "Customer and quote imports", "Monthly reports"]


def solo():
    Q = K.qa_items("how_paid", "who_paid", "unpaid", "when_invoice", "job_made", "no_account", "invoice_tax")
    main = f'''
{hero("solo", "contractor", "50% 30%", "Send the invoice <em>before you start the truck.</em>",
      "<p class='lede'>Start with the customer's message. Build an estimate, get it approved online and put the job on your schedule. When the work is done, send the invoice and see what's still owing. Everything in NPS Essentials is included.</p>",
      "Going live is also when you can start sending estimates and invoices.", "Your customers pay you by e-transfer, cash or cheque. They can't pay by card through NPS.",
      K.phone("app-send-invoice", "Invoice INV-0023 for Ivy Chen in the NPS app: $4,410.00, with $3,410.00 still to pay and a Send invoice button"))}
<section class="sec grey" aria-labelledby="h-does"><div class="wrap"><h2 id="h-does">What NPS Solo adds</h2>
{K.feats([(K.shot("feat-approve", "The end of an estimate on the customer's phone: $4,410.00 in total, with a button to approve it, one to ask for changes and one to decline"), *K.SFEAT[0], "How they say yes"),
          (K.shot("feat-schedule", "The week in the app: Nadia Karim on Monday, Ivy Chen on Tuesday, confirmed"), *K.SFEAT[1], "How a visit goes"),
          (K.shot("feat-owed", "Who still owes: three customers, the oldest first, each with a Got paid button"), *K.SFEAT[2], "How you get paid"),
          (K.shot("feat-profit", "The Job profit card: invoiced $4,200 before tax, parts $1,070, bought for it $214, your time $910, left $2,006"), *K.SFEAT[3], "What goes into it")])}
<p class="small">Examples from the app, not real customers.</p></div></section>
<section class="sec" aria-labelledby="h-also"><div class="wrap"><h2 id="h-also">Also in NPS Solo</h2><div class="also-grid pics">{K.also([("Price book", "Your own list, with your own prices."), ("Job notes and photos", "They stay with the job and the address."), ("Always know what's next", "Each job shows the one thing to do now."), ("A receipt in one tap", "For all of it or part of it."), ("Two files for your bookkeeper", "What you billed and what came in.")])}<div class="duo-pics" aria-hidden="true"><img src="img/site/trade-carpentry.webp" alt="" loading="lazy" width="552" height="345"><img src="img/site/trade-concrete.webp" alt="" loading="lazy" width="552" height="345"></div></div></div></section>
<section class="nine" aria-labelledby="h-nine"><div class="wrap"><h2 id="h-nine">Everything in NPS Essentials <em>is here too</em></h2><ul>{K.ul(NINE)}</ul><a class="link" href="essentials.html">Explore Essentials</a></div></section>
<section class="sec grey" id="plan" aria-label="The price"><div class="wrap one-plan">{K.plan_card("solo", "solo-card")}<div>{K.know([F.KNOW_FIRST_SOLO], white=True)}{K.points()}{K.price_note()}</div></div></section>
{K.questions(Q)}
{last("solo")}
'''
    K.write("solo", "NPS Solo: Estimates, Scheduling and Invoicing for Trades",
            "NPS Solo: estimates your customers approve online, your schedule, your invoices and what each job made you. Everything in NPS Essentials too. $247 CAD a month.",
            main, sells=("solo",), faq=Q, crumbs=[("NPS Solo", "solo")])


def build():
    pricing()
    essentials()
    solo()
