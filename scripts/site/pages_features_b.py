# -*- coding: utf-8 -*-
"""Schedule, invoices, job profit, repeat work guide, the comparison and the trades pages.

Only this group edits this file and css/features-b.css. See README.md for the pieces.
The words: 16-three-plans-brief.md and 17-whats-new-inventory.md (D:/np-wt/setup/website), over 5-copy.md, 10-final-copy.md and 11-build-changes.md.
"""
import kit as K

F, E = K.F, K.E
MIKE = E["owner"]
IVY = "Ivy"
ALL = (K.ALL_FEATS[0], K.ALL_FEATS[2])  # the crumb above every feature page: "Everything NPS does"
LABEL = E["label"]


def build():
    crm()
    invoices()
    job_profit()
    repeat_work()
    compare()
    trades()
    for t in TRADES:
        trade(t)


# ---------------------------------------------------------------- pieces of this group


def with_photo(tile: str, img: str, pos: str = "50% 50%") -> str:
    """A photo behind a tile made with tone="pic"."""
    return tile.replace('<div class="t">', f'<img class="bg" src="img/site/{img}.webp" alt="" loading="lazy" style="object-position:{pos}"><div class="t">', 1)


def on_the_way(name: str) -> str:
    return f"Hi {IVY}, {MIKE} from {name} is on the way, about 20 minutes out. See you shortly."


def job_bill(job: str, rows, left: str, note: str) -> str:
    """What one job left, large. rows: (name, amount)."""
    lines = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    return (f'<figure class="trd-bill"><table><caption>{job}</caption><tbody>{lines}</tbody>'
            f'<tfoot><tr><th scope="row">Left</th><td>{left}</td></tr></tfoot></table><figcaption>{note}</figcaption></figure>')


def whole(amount: int) -> str:
    return F.dollars(amount // 100)


def bathroom_bill(note: str) -> str:
    return job_bill(E["job"], [("Billed, before tax", whole(E["billed"])), ("Parts and permit", whole(E["parts"])),
                               ("Concrete, gravel and a saw blade", whole(E["bought"])), ("Your time, 14 hours at $65", whole(E["time"]))],
                    whole(E["left_after_costs"]), note)


def reminder_mail(key: str) -> str:
    """The app's own visit reminder, as the customer reads it (rendered from packages/core/src/emails.ts)."""
    return K.shot(f"visit-mail-{key}", f"The email Ivy gets from {E[key]}: a reminder of your visit, Tue Dec 15 between 9 and 10, at 6 Regency Dr, Sherwood Park", "fb-mail")


# ---------------------------------------------------------------- features/crm-and-booking.html


def crm():
    page = "features/crm-and-booking"
    here = [ALL, ("Scheduling and visit reminders", page)]
    Q = [("Which plan is this in?", "Your schedule, your jobs and the visit reminders are in every plan. NPS Lite sends them by email. With NPS Solo, they can go by text too.", ""),
         *K.qa_items("reminder_when"),
         ("Can I bring my customers with me?", "Yes. Bring in your customers and your open quotes from a file. With NPS Complete, our team does it with you.", ""),
         ("What if I'm waiting on a part?", 'Tap "Waiting on a part" and the job waits with you. Tap again when it\'s here, and you pick the next visit.', ""),
         *K.qa_items("safe", "setup", "support")]

    top = K.page_top(
        "They know you're coming. <em>You know what's next.</em>",
        "Book the visit and your customer gets a reminder before you come. The photos, the hours and the gate code are on your phone when you get there.",
        kind="Scheduling and jobs", plan="every", points=["Told before each visit", "One page for each job", "One calendar, yours"],
        acts=K.trial("schedule-top") + K.demo("schedule-top"), small=F.TRIAL_SMALL,
        pic=K.pair("site/trade-painting", K.phone("phone-week", "Mike's week in the app: a faucet replacement on Monday and Ivy Chen's bathroom rough-in on Tuesday, confirmed")))

    told = K.section("Nobody waits at home <em>wondering where you are.</em>", '<div class="tiles crm-told">' + "".join([
        with_photo(K.tile(F.REMINDER_HEAD, "By email with NPS Lite. By text too, from NPS Solo.",
                          fig=reminder_mail("plumbing"), tone="pic", cls="crm-t-eve"), "electrician", "50% 38%"),
        K.tile("Tell them you're on the way in a couple of taps.", "From your own phone with NPS Lite. From your business number with NPS Solo.", tone="gold", cls="crm-t-way",
               fig=K.shot("app-on-my-way", "The On my way screen with 20 minutes picked, the text Ivy will get, and a button to send it", "scr")),
        K.tile('"Between 9 and 10."', "They see the window. Your real plan stays with you.", cls="crm-t-window",
               fig=K.shot("crm-window", "The visit on the job page: Tuesday, December 15, 9:00 AM to 4:00 PM. Customer told between 9 and 10", "scr")),
    ]) + "</div>", tone="grey", id="why",
        lede="Your customer hears from you before you come, and again when you're on the way.")

    flow = "".join(f'<li><i aria-hidden="true">{n}</i><h3>{w}</h3></li>' for n, w in enumerate(
        ("They say yes", "You pick a day, and they're told", "You do the work", "You send the invoice"), 1))
    week = K.section("Your week <em>in front of you.</em>",
                     '<figure class="crm-week"><picture><source media="(max-width:759px)" srcset="img/site/feat-schedule.webp" width="750" height="840">'
                     '<img src="img/site/crm-week-wide.webp" alt="The week of December 14 in the app: a job on Monday afternoon, Ivy Chen on Tuesday and Wednesday, and one on Thursday" loading="lazy"></picture>'
                     f'</figure><ol class="crm-flow">{flow}</ol>', id="how-it-works",
                     lede="See your day, your week or your month, and get a warning before you book two visits at once.")

    job = K.section("Always know <em>what's next.</em>",
                    '<div class="crm-job"><figure class="crm-job-pic">'
                    + K.phone("phone-job", "Ivy Chen's job in the app: basement bathroom rough-in, in progress, with two visits and one gold button that says Visit done", lazy=True)
                    + K.shot("crm-note", "A note on the job: Side door is open. Inspector comes Wednesday at 1, before we pour.", "crm-note")
                    + "</figure>"
                    + K.names([("The one thing to do now.", "Each job shows it: book it, finish it, bill it."),
                               ("The photos, the notes, the gate code.", "They stay with the job and the address, for next time too."),
                               ("Tap the address.", "Directions, right to the driveway."),
                               ("Big job?", "Add as many visits as it takes."),
                               ("Running late?", "Move the visit, and see the message before it goes.")]) + "</div>",
                    tone="dark", id="product")

    everyone = K.split("Every customer on one phone",
                       K.names([("The whole story, by customer", "Calls, texts, voicemails and photos, beside their estimates, visits and invoices."),
                                ("They confirm with one letter", "They text back C, and the visit says confirmed."),
                                ("Log the job from the truck", "Text your business number what you finished, and it's written down."),
                                ("See who's waiting on you", "They stay at the top until you answer.")]),
                       f'<figure class="crm-inbox">{K.shot("crm-inbox", "The inbox: every customer in one list, with what happened last and which ones are missed calls")}</figure>',
                       tone="gold", tag=K.FROM_SOLO, flip=True, cls="crm-all")

    last = K.close("Show us your week. <em>We'll put it on one page.</em>",
                   f"Book a free demo and see a job go from a yes to a finished invoice. It's in every plan, from {F.LITE['monthly_line']}.",
                   "schedule-close", img="hvac", more=K.FAQ_LINK)
    K.write(page, K.with_name("Job Scheduling for Plumbers & Trades"),
            f"Your customer is told before each visit, and you always know what's next on a job. Schedule, jobs, notes and photos in every plan, from {F.LITE['monthly_line']}.",
            "\n".join(["", top, told, week, job, everyone, K.questions(Q), last, ""]), sells=F.SOLD_PLANS, faq=Q, crumbs=here)


# ---------------------------------------------------------------- features/invoices.html


def invoices():
    page = "features/invoices"
    here = [ALL, ("Invoices and payment tracking", page)]
    left = F.cents(E["left_to_pay"])
    Q = [("Which plan is this in?", "Every plan. NPS Lite sends your invoices, receipts and reminders by email. With NPS Solo, they can go by text too, and you see what each job made you.", ""),
         *K.qa_items("how_paid", "unpaid", "when_invoice"),
         ("Can I take part of the money now?", "Yes. Record what they gave you, and they're asked only for what's left.", ""),
         ("Can the invoice go to somebody else?", "Yes. Put in the email of their office or their bookkeeper, and it goes there.", ""),
         *K.qa_items("invoice_tax", "quoting_software")]

    top = K.page_top(
        "They see what they owe <em>and how to pay you.</em>",
        "The job is done and the numbers are already there. Look it over and tap Send. Your customer sees what they owe and how to pay you.",
        kind="Invoices and receipts", plan="every",
        points=["<span>By e-transfer, cash or cheque</span>", "The money goes straight to you", "We take nothing off your invoices"],
        acts=K.trial("invoices-top") + K.demo("invoices-top"), small=F.TRIAL_SMALL,
        pic=K.shot("home-invoice", f"Invoice INV-0023 for Ivy Chen in the app: {left} of {F.cents(E['total'])} still to pay, due December 31, with a Send invoice button"))

    writes = K.split("The bill writes itself <em>from the job</em>",
                     K.names([("What you quoted, plus what you added", "The work you did on site is already on it."),
                              ("What they've already paid comes off by itself", "Record it once, and they're asked only for what's left."),
                              ("Your logo, your tax number, the tax added up", "Put them in once. They're on every invoice."),
                              ("Done but not billed", "Finished jobs still waiting for an invoice are on your first screen.")]),
                     f'<figure class="inv-paper">{K.shot("invoices-bill", f"The invoice line by line: rough-in, permit and backwater valve, GST $210.00, total {F.cents(E["total"])}, a $1,000.00 e-transfer taken off, balance due {left}")}</figure>', cls="inv-writes")

    how = K.split("They see how to pay you",
                  K.prose("Your e-transfer address, with a button to copy it. Who to make the cheque to. Or cash, in person.",
                          "Due now, or in 7, 15 or 30 days. You pick, and the money goes straight to you."),
                  f'<figure class="inv-card">{K.shot("invoices-how-to-pay", f"How to pay the {left} still owing: e-transfer, with two buttons that copy the details, a cheque, or cash in person")}</figure>', tone="gold", flip=True)

    owes = K.section("See who still owes you",
                     '<div class="inv-owes"><div class="inv-owes-txt">'
                     + K.prose("Oldest first, with what each one owes.", 'When the money lands, tap "Got paid", for all of it or part of it.', "The receipt is one more tap.")
                     + "</div><figure>" + K.shot("invoices-owed", "Four customers who still owe money, the oldest on top, each with a Got paid button") + "</figure><figure class=\"inv-got\">"
                     + K.shot("invoices-got-paid", "The Got paid screen: $3,410.00, by e-transfer, today, with a button to record it") + "</figure></div>",
                     tone="grey", cls="inv-owed")

    remind = K.split("The reminder goes out, <em>so you don't have to make that call</em>",
                     K.prose("Nobody likes that call. Turn reminders on, and a customer who hasn't paid gets a polite one, in your name.",
                             "Mark it paid, and they stop."),
                     f'<figure class="inv-bell">{K.shot("lite-mail-nudge", f"The email Ivy gets from Copperlark Plumbing: a friendly reminder that invoice INV-0023 is due today, with {left} left to pay")}</figure>',
                     tone="dark")

    month = ('<div class="sec"><div class="wrap inv-pair">'
             + panel("inv-in", "this-month", "", "What came in. <em>What's still coming.</em>", "What you billed, what was paid and what you're owed, whenever you look.",
                     f'<figure>{K.shot("month-money", "December in the app: $8,090.25 invoiced, $6,783.00 received and $3,192.00 owed")}</figure>')
             + panel("inv-left", "", K.FROM_SOLO, "And what the job left you.", "What you billed, less the parts, what you bought and your time.",
                     f'<figure>{K.shot("profit-left", "Job profit in the app: $4,200.00 invoiced before tax, less $1,070.00 parts, $214.00 bought for the job and $910.00 of time. Left: $2,006.00")}</figure>'
                     + K.link("See job profit", "features/job-profit.html")) + "</div></div>")

    books = ('<section class="sec grey" aria-label="Your records"><div class="wrap inv-two"><div class="inv-files"><div><h2>Two files for your bookkeeper</h2>'
             '<p class="lede">One for what you billed, one for what came in. Download them and send them on. No shoebox.</p>'
             + ("<p><b>Use QuickBooks?</b> With NPS Solo and NPS Complete, your invoices and the payments you record go there too, so nobody types them twice.</p>" if F.BOOKS_ON else "") + "</div>"
             f'<figure>{K.shot("invoice-files", "For your bookkeeper, in the app: pick this month, last month or a year, then download Invoices or Payments and refunds")}</figure></div>'
             '<div class="inv-wrong"><h2>Easy to put right</h2>'
             + K.names([("Wrong amount?", "Fix it, and your customer's old link opens the right one."),
                        ("Want to take a bit off?", "Do it on the invoice, and they see the new balance."),
                        ("Shouldn't have gone out?", "Cancel it. It stays in your records, so no number is missing.")]) + "</div></div></section>")

    last = K.close("Bring your last invoice. <em>We'll send it again in front of you.</em>",
                   f"On a free 15-minute demo we make one like it, up to the receipt. Invoices are in every plan, from {F.LITE['monthly_line']}.", "invoices-close", img="electrician", more=K.FAQ_LINK)
    K.write(page, K.with_name("Invoicing for Plumbers & Trades in Canada"),
            f"Send the invoice before you start the truck. Paid by e-transfer, cash or cheque, and you see who still owes you. In every plan, from {F.LITE['monthly_line']}.",
            "\n".join(["", top, writes, how, owes, remind, month, books, K.questions(Q), last, ""]), sells=F.SOLD_PLANS, faq=Q, crumbs=here)


# ---------------------------------------------------------------- features/job-profit.html


def job_profit():
    page = "features/job-profit"
    here = [ALL, ("Job profit", page)]
    Q = [*K.qa_items("job_made"),
         ("Which plan is it in?", f"NPS Solo, {F.SOLO['monthly_line']}, and NPS Complete, {F.COMPLETE['monthly_line']}.", ""),
         ("Do I have to count my own time?", 'No. Tap "Don\'t count my time" and it\'s left out.', ""),
         ("Can I see it before I've sent the invoice?", "Yes. Until then it uses the price on the job.", ""),
         ("What if a job lost money?", "It says so, and by how much, so the next one is priced right.", ""),
         ("Does my customer see any of this?", "No. It's never on an estimate, an invoice or anything else they get.", "")]

    top = K.page_top(
        "Busy is one thing. <em>Know what you made.</em>",
        "What you billed, less the parts, what you bought and your hours. See what the job left you before you price the next one.",
        kind="Job profit", plan="solo", points=["Job by job", "The whole month", "Only you see it"],
        acts=K.trial("profit-top") + K.demo("profit-top"), small=F.TRIAL_SMALL,
        pic=K.photo("site/card-costs", over=f'<div class="jp-left">{K.shot("profit-left", "Job profit in the app: $4,200.00 invoiced before tax, $1,070.00 parts, $214.00 bought for the job, $910.00 for 14 hours. Left: $2,006.00")}</div>', pos="30% 0%"))

    adds = K.split("What goes in, <em>and what's left</em>",
                   K.names([("What you billed", "Before tax, straight from the invoice."),
                            ("The parts", "Keep the cost beside your price, and it's already there."),
                            ("What you bought for it", "The concrete, the rental, the permit. Add it with the slip in your hand."),
                            ("Your hours", "From your visits, at what an hour of your time costs you.")]),
                   K.photo("site/trade-concrete", pos="40% 40%"), id="what-goes-in", cls="jp-adds fa-tall", tone="dark", flip=True)

    missing = K.split("Something missing? <em>It says so.</em>",
                      K.prose("A part with no cost. Hours you didn't write down. It tells you which, and one tap fixes it.",
                              "No guessing, so the number you see is one you can trust."),
                      f'<figure class="jp-missing">{K.shot("profit-missing", "Job profit while the work is going on: the hours on this job are not recorded, so what is left is not shown, with a button that says Add the hours")}</figure>',
                      id="whats-missing")

    month = K.split("Which jobs <em>are worth taking?</em>",
                    K.prose("The bathroom or the water softener? The hose bib or the faucet? See what each one left you, and know what to say yes to next time."),
                    f'<figure class="jp-list">{K.shot("profit-jobs", "Six finished jobs with what each one left: a bathroom rough-in $2,006.00, a water softener $641.00, a sump pump $357.00, and three small ones")}<figcaption class="small">Example month</figcaption></figure>',
                    tone="grey", id="the-month")

    plans = K.plans_section("profit-plans", tone="grey")
    last = K.close("Think of your last job. <em>What did it leave you?</em>", "Bring the numbers to a free 15-minute demo, and we'll work it out together.",
                   "profit-close", img="contractor", more=K.FAQ_LINK)
    K.write(page, K.with_name("Job Profit for Plumbers & Trades"),
            f"See what each job left you: what you billed, less the parts, what you bought and your hours. In NPS Solo, {F.SOLO['monthly_line']}, and NPS Complete.",
            "\n".join(["", top, month, adds, missing, plans, K.questions(Q), last, ""]), sells=("solo", "complete"), faq=Q, crumbs=here)


# ---------------------------------------------------------------- features/marketing-campaigns.html, a guide


def repeat_work():
    page = "features/marketing-campaigns"
    here = [("Guides", "blog/"), ("Repeat work from past customers", page)]
    ask = f"Hi {IVY}, it's {E['plumbing']}. Spring melt is a few weeks out. Want us to check the sump pump we put in last year?"
    Q = [("How often should I check in with past customers?", "When the work comes due: before the season for seasonal work, or about a year after an install for an annual check. Reaching out with a reason gives the customer something easy to say yes to.", ""),
         ("What should the text say?", f'Keep it short: who you are, why you\'re reaching out now, and a simple question they can answer with a yes. For example: "{ask}"', ""),
         ("Does Northern Peak do this for me?", "No, these are texts you send yourself. NPS keeps your customer list and what you did for each one in one place, so you know who to call.", "")]
    top = K.page_top(
        "Your past customers are <em>your cheapest leads.</em>",
        "They already know your work and trust your name. Here's how to stay in touch, so they call you first when they need the work done again.",
        kind="Repeat work, a guide from Northern Peak Systems (NPS)", points=["Keep one clean list", "Check in when the work is due", "Make it easy to reply"],
        acts=K.trial("repeat-top") + K.demo("repeat-top"), small=F.TRIAL_SMALL,
        pic=K.photo("site/trade-landscaping", over=K.bubbles([
            ("me", f"Hi {IVY}! Spring spots are filling up. Want us to book you in again this year?"), ("them", "Yes, book me in"),
            ("me", "Great, you're on the list. We'll confirm a date this week.")])))
    why = K.split("How do I get more repeat work <em>from past customers?</em>",
                  K.prose("Stay in touch with them. A past customer already knows your work, so a short, friendly text at the right time gives them an easy reason to book again.",
                          "Every past customer is a warm lead for repeat work, but only if you stay in touch."),
                  K.names([("Keep one clean list", "Who you worked for, what you did and when. Without the date of the last job, you can't time it."),
                           ("Check in when the work is due", "Seasonal work makes it easy: a furnace tune-up before the cold, a sump pump check before the melt, an annual check a year after an install."),
                           ("Make it easy to reply", "One short text that names your business and asks a yes-or-no question. Then answer the replies quickly.")]), id="why")
    jobs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in (
        ("Ivy Chen", "Basement bathroom", "Dec 16"), ("Olena Petryk", "Water softener", "Dec 8"), ("Bev Lindqvist", "Sump pump", "Dec 2")))
    habits = K.section("Three habits <em>that bring work back.</em>", '<div class="tiles rep-tiles">' + "".join([
        K.tile("Keep the list", "Write down every finished job: who it was for, what you did, and the date.", cls="rep-t-list",
               fig=f'<table class="rep-list"><caption class="vh">An example list of finished jobs</caption><thead><tr><th scope="col">Who</th><th scope="col">What</th><th scope="col">When</th></tr></thead><tbody>{jobs}</tbody></table>'),
        with_photo(K.tile("Time it", "Reach out when the work comes due, with a reason to book, not at random.", tone="pic", cls="rep-t-time"), "trade-hvac", "60% 40%"),
        K.tile("Keep it personal", "Say who you are and why you're writing now, and ask one question they can answer with a yes.", tone="gold", cls="rep-t-ask",
               fig=K.bubbles([("me", ask)])),
    ]) + "</div>", tone="grey", id="how-it-works", lede="None of them need a marketing budget, and all of them start with the customers you already have.")
    last = K.close("And when somebody new calls? <em>They hear from you.</em>", f"With NPS Solo, {F.SOLO['monthly_line']}, new callers you miss get a text back. Your quotes get followed up in every plan.",
                   "repeat-close", img="contractor", more=K.link("See the missed-call text", "features/missed-call-text-back.html"))
    K.write(page, "Repeat Work From Past Customers: A Guide for Trades | Northern Peak Systems",
            "How trades win repeat work from past customers: keep one clean list, check in when the work comes due, and make it easy to reply. A plain-English guide.",
            "\n".join(["", top, why, habits, K.questions(Q), last, ""]), faq=Q, crumbs=here)


# ---------------------------------------------------------------- compare/answering-service-vs-missed-call-text-back.html

INVOCA = "https://invoca.com/blog/how-much-missed-sales-calls-cost-home-services-businesses"


def compare():
    page = "compare/answering-service-vs-missed-call-text-back"
    here = [("Guides", "blog/"), ("Answering service vs text-back", page)]
    hello = f"Hey, it's {MIKE} with {E['plumbing']}. Sorry I missed your call. What can I help you with?"
    Q = [("Is missed-call text-back better than an answering service?", "If you answer your own phone, start with text-back: a flat price, and the answer comes to your own phone. An answering service is better when callers need a live voice right away, or when a contract requires one. You can use both.", ""),
         ("How much does an answering service cost in Canada?", "Most bill by the minute or by the call, usually on top of a monthly minimum. Get written quotes in Canadian dollars and ask every service for the same six things: the per-minute or per-call rate, the monthly minimum, any setup fee, after-hours or holiday surcharges, the overage rate, and the notice period to cancel.", ""),
         ("Can I use both?", "Yes. The service takes the live calls, and a new caller it misses can still get your text.", ""),
         ("Does missed-call text-back work for emergency calls?", "If they write that there's a flood or no heat, it reaches you marked urgent, and we tell you again after 10 minutes if you haven't looked. If your callers need a live voice around the clock, an answering service fits better.", ""),
         ("What does the text-back message say?", f'It says who you are and asks what they need: "{hello}" We change the words for you if you\'d say it another way.', "")]

    top = K.page_top("Answering service vs <em><span class=\"nb\">missed-call</span> <span class=\"nb\">text-back</span></em>",
                     "A fair comparison for small trades businesses: what your caller gets, who books the job, and what it costs.",
                     kind="Compare", plan="solo", points=["Written for owners who answer their own phone"],
                     acts=K.trial("compare-top") + K.demo("compare-top"), small=F.TRIAL_SMALL,
                     pic=K.photo("site/trade-electrical", over=K.bubbles([("me", hello), ("them", "Half the kitchen outlets are dead since last night. Not an emergency, but can someone come today?")]).replace(E["plumbing"], E["electrical"])))
    answer = K.section("Which is better for a small trades business?",
                       '<div class="vs-answer"><div>'
                       + K.prose("If you answer your own phone and miss calls because you're working, start with missed-call text-back. A new caller gets a text asking what they need, for a flat monthly price.",
                                 "An answering service is the better choice when the caller needs a live voice right away: emergencies around the clock, or commercial accounts whose contract requires a live answer.",
                                 "<strong>The honest trade-off is a person against a text.</strong> A person can calm a caller, ask questions and page whoever is on call. No text can. In return you pay by the minute or by the call, and the person usually can't price the job.",
                                 "A text costs the same whether you miss five calls or fifty, and the answer comes to your own phone. You can use both.")
                       + f'</div><p class="vs-27"><b>27%</b> of calls to home services businesses go unanswered <a href="{INVOCA}">Invoca, 2024</a></p></div>', id="answer")
    how = K.section("How each one works", '<div class="vs-two"><article><h3>Answering service</h3>'
                    "<p>A live person at the service answers your line, usually from a script you provide. They take a message, answer basic questions, and on some plans page your on-call tech or book into a calendar you share. You get the message by text, email or a portal and call the customer back.</p></article>"
                    '<article class="vs-ours"><h3>Missed-call text-back</h3><p>Your business number rings your own cell. If you can\'t pick up, the caller hears your voicemail greeting, and a new caller gets a text asking what they need. Their answer comes to your phone. That\'s '
                    '<a href="features/missed-call-text-back.html">missed-call text-back</a>.</p></article></div>', tone="grey", id="how")
    rows = [("What the caller experiences", "A person answers, takes their details and either answers the question, relays a message or pages someone.", "Your phone rings. If you miss it, they hear your greeting, and a new caller gets a text and can write back.", "A person on live calls. A text for a new caller the service misses."),
            ("Who can book or quote the job", "The agent takes details and may book into a calendar you share. Quoting stays with you, after a callback.", "You do, by text or when you call back. The caller tells you what they need in their reply.", "Either way, booking and quoting stay with you."),
            ("After-hours coverage", "Usually offered, often as a separate plan or a surcharge.", "New callers get the text at any hour, at the same price at 2 a.m. as at 2 p.m.", "A live voice when you pay for it. The text for a new caller when nobody answers."),
            ("Emergency calls", "A live voice can triage and dispatch on the spot.", '"Burst pipe" or "no heat" reaches you marked urgent, and we tell you again after 10 minutes if you haven\'t looked. You call them back.', "Live for true emergencies, text-back for everything else."),
            ("Monthly cost model", "Per-minute or per-call plans, usually with a monthly minimum; the bill rises with call volume.", f"One flat price: {F.SOLO['monthly_line']} with NPS Solo. No per-call fees.", "The two added together."),
            ("Contract", "Depends on the service.", "No contract, no setup fee, cancel any time.", "None with NPS."),
            ("Who owns the customer conversation", "The agent, relayed to you as a message. The transcript lives in the service's system.", "You do. The call and the texts stay together on your phone.", "You own the text side; messages from the service have to be entered into your records."),
            ("Setup time", "Varies by provider; the service needs your script, FAQs and calendar access before it can go live.", "You're in the app the minute you sign up, and we get your business number working with you." if F.SIGNUP_OPEN else "We show you the app on a free demo, and get your business number working with you.", "Both, in parallel.")]
    side = K.section("Side by side: <em>what you actually get</em>",
                     K.table("An answering service, missed-call text-back, and both together", ["Answering service", "Missed-call text-back", "Both together"], [("", rows)], cls="cmp vs-table"), id="side-by-side")
    service = K.section("When an answering service <em>is the better choice</em>", K.names([
        ("Heavy emergency or after-hours volume.", "If a real share of your calls are emergencies and the caller needs a live voice this minute, a person on the line is worth paying for."),
        ("Commercial or property-management accounts.", "Some contracts promise a live answer within a set time, so those accounts need a service or on-call staff.")]),
        tone="dark", id="answering-service-wins", cls="vs-service")
    ours = K.split("When <span class=\"nb\">missed-call</span> text-back <em>is the better choice</em>", K.names([
        ("You answer your own phone.", 'You miss calls because you\'re working, not because you\'re closed. The price doesn\'t grow when you\'re busy. See how it runs for <a href="trades/plumbing.html">plumbing companies</a>.'),
        ("Callers who won't leave a message.", "Some people would rather write. A text gives them a way to."),
        ("Keeping the conversation and the record in your hands.", "Every text and the original call sit together on your phone, so you're never waiting on a relayed message or reading someone else's notes."),
        ("Cost.", f"{F.SOLO['monthly_line']} covers the text-back and the rest of NPS Solo: estimates, your schedule, invoices, quote follow-ups and review requests. An answering service bills by use, so a busy month costs more.")]),
        f'<figure class="vs-card">{K.shot("compare-missed-call", "A missed call in the app: a new caller, what she needs and where, with buttons to call back or text back")}</figure>',
        tone="grey", id="text-back-wins", cls="vs-wins")
    both = K.split("Using both", K.prose("You can use both. The service takes the live calls, and the text is the safety net for a new caller it misses.",
                                         "If you're weighing the whole missed-call problem, not just this choice, start with our guide to <a href=\"blog/stop-losing-jobs-to-missed-calls.html\">stopping lost jobs from missed calls</a>."),
                   '<ul class="vs-both"><li><span>The live call</span><b>A person</b></li><li><span>The new caller they miss</span><b>Your text</b></li></ul>', tone="gold", id="both")
    we = K.split("What Northern Peak does", K.prose(
        F.POSITIONING, f"Missed-call text-back comes with NPS Solo, {F.SOLO['monthly_line']}, and with NPS Complete. No contract and no setup fee. {F.BASED_LINE}")
        + f'<p class="vs-go">{K.link(F.COMPARE_LABEL, F.PRICING_URL)}{K.link("See what your callers get", "features/missed-call-text-back.html")}</p>', K.photo("site/trade-plumbing"), id="northern-peak", cls="vs-we")
    last = K.close("See it <em>on a job like yours</em>", "Bring an example of a job you do often. In 15 minutes over Google Meet (a video call, on your phone or computer), we'll show you what your customer sees and what lands on your phone.",
                   "compare-close", img="hvac", more=K.FAQ_LINK)
    K.write(page, K.with_name("Answering Service vs Missed-Call Text-Back for Trades"),
            "A fair comparison for small trades businesses: what your caller gets, who books the job, after-hours and emergency calls, and what each one costs.",
            "\n".join(["", top, answer, how, side, service, ours, both, we, K.questions(Q, "Questions about the two options", tone="grey"), last, ""]),
            sells=("solo", "complete"), faq=Q, crumbs=here)


# ---------------------------------------------------------------- trades/index.html


def trades():
    here = [("Trades", "trades/")]
    top = K.page_top("Built for the owner <em>who still does the work.</em>",
                     "You price it, you do it, you send the bill. Pick your trade and see one of your own jobs, from the first call to what it left you.",
                     kind="Trades we work with, from Northern Peak Systems (NPS)",
                     points=["Estimates, visits and invoices in every plan", "New callers you miss get a text back, from NPS Solo", f"{F.FROM_LINE}, no contract"],
                     acts=K.trial("trades-top") + K.demo("trades-top"), small=F.TRIAL_SMALL,
                     pic=K.pair("site/trade-roofing", K.phone("est-phone", "The estimate on the customer's phone: a basement bathroom rough-in, with an extra ticked and a button to approve it"), "100% 50%"))

    def big(img, name, line, tag, to, go, cls):
        return (f'<li class="card {cls}"><img src="img/site/trade-{img}.webp" alt="" loading="lazy"><div>{tag}<h3>{name}</h3><p>{line}</p>'
                f'<a class="link" href="{to}">{go}</a></div></li>')

    three = K.section("Three trades, <em>three real kinds of job.</em>", '<ul class="trd-three">' + "".join([
        big("plumbing", "Plumbers", "From the burst pipe to the paid invoice.", "", "trades/plumbing.html", "See the plumbing page", "trd-lead"),
        big("hvac", "HVAC", "No heat gets marked urgent. The furnace quote gets followed up.", "", "trades/hvac.html", "See the HVAC page", "trd-side"),
        big("electrical", "Electricians", "They approve the panel upgrade on their phone.", "", "trades/electrical.html", "See the electrical page", "trd-side"),
    ]) + "</ul>", id="trades", lede="A water heater, a furnace and a panel, each followed to the end.")

    def other(i, img, name, line, tag, to, go):
        pic = f'<img src="img/site/{img}.webp" alt="" loading="lazy">'
        return f'<li class="card trd-{i}" id="{i}">{pic}<div>{tag}<h3>{name}</h3><p>{line}</p><a class="link" href="{to}">{go}</a></div></li>'

    others = K.section("Don't see yours? <em>Your day looks the same.</em>", '<ul class="cards trd-others">' + "".join([
        other("roofing", "trade-roofing", "Roofers", "The quote goes quiet, and NPS follows up for you.", "", "features/lead-follow-up.html", "What the follow-ups say"),
        other("carpentry", "trade-carpentry", "Carpenters and builders", "Extras on the bill, not in your head.", "", "features/invoices.html", "How the bill is made"),
        other("landscaping", "trade-landscaping", "Landscaping", "Your best yards, on a website we build and look after.", "", "features/website.html", "See the website"),
        other("concrete", "trade-concrete", "Concrete", "Know what the pour left you.", "", "features/job-profit.html", "What a job made you"),
        other("painting", "trade-painting", "Painting", "Your customer reads the price and says yes on their phone.", "", "features/estimates.html", "How they say yes"),
        other("handyman", "card-invoice", "Handyman", "Small jobs get invoiced too.", "", "features/invoices.html", "How you get paid"),
    ]) + '</ul><div class="trd-more"><ul class="points">' + "".join(f"<li>{n}</li>" for n in ("Pest control", "Fencing", "Pressure washing", "Tree services", "Windows and doors"))
        + '</ul><p>If your customers call you and you send the bill, it works for you too.</p></div>', tone="grey", id="other-trades",
        lede="It doesn't matter what's on the truck. If you quote the work and send the bill, NPS works the same way for you. Miss calls while you work? That's NPS Solo.")
    last = K.close("Pick a job from your trade. <em>We'll show you the plan that fits.</em>", F.PRICE_LINE, "trades-close", img="hero-van-m", more=K.FAQ_LINK)
    K.write("trades/index", K.with_name("Trades We Work With"),
            f"For plumbers, HVAC, electricians and more. NPS Lite, {LITE}: quotes, visits, invoices. NPS Solo: missed calls too. NPS Complete: a website too.",
            "\n".join(["", top, three, K.trialbar("trades-band"), others, last, ""]), sells=F.SOLD_PLANS, crumbs=here)


# ---------------------------------------------------------------- trades/plumbing, hvac, electrical

LITE, SOLO, COMPLETE = (p["monthly_line"] for p in F.PLANS.values())

# does: what each plan does for this trade, in the order of F.PLANS. reply: what the caller writes. bill: an example, never a price list.
TRADES = [
    dict(key="plumbing", name="Plumbing", who="plumbers", title="Canadian Plumbers", h1="From the burst pipe <em>to the paid invoice.</em>",
         desc=f"Price the water heater, book the swap and send the invoice from your phone: NPS Lite, {LITE}. NPS Solo, {SOLO}, texts back the callers you miss.",
         lede="Price the job, book it, and send the invoice before you start the truck. With NPS Solo, new callers you miss get a text back too.",
         work=["Burst pipes", "Water heaters", "Drains", "Sump pumps"],
         does=("Price the water heater in the basement. Book the swap. Send the invoice before you start the truck.",
               "The burst pipe gets a text back and reaches you marked urgent. And you see what the swap left you.",
               "A website with your services and your towns on it. We build it and look after it."),
         calls="You're under a sink and somebody's water heater just quit. They get a text from your business asking what they need. A burst pipe reaches you marked urgent.",
         reply=["No hot water since this morning. Not an emergency, but can someone come today?", "14 Birch Crescent"],
         yes_h="Price the swap in the basement. <em>They say yes on their phone.</em>", yes="The water heater is your price. The new shutoff valve is an extra they can tick.",
         item="Water heater", extra="New shutoff valve", quote="water heater quote",
         close="See it on <em>a water heater job.</em>", img="contractor"),
    dict(key="hvac", name="HVAC", who="HVAC companies", title="Canadian HVAC Companies", h1="The furnace quits at 2 a.m. <em>They still hear from you.</em>",
         desc=f"Quote the furnace, book the install and get paid from your phone: NPS Lite, {LITE}. With NPS Solo, {SOLO}, a no-heat call at 2 a.m. hears from you.",
         lede="With NPS Solo, a new caller you miss gets a text back at any hour. In every plan you quote the furnace, book the install and send the invoice from your phone.",
         work=["Furnaces", "AC", "Tune-ups", "Installs"],
         does=("Price the furnace at the kitchen table. Book the install. Send the invoice before you start the truck.",
               "No heat at 2 a.m.? They get a text back, and it reaches you marked urgent. And you see what the install left you.",
               "A website for your installs and your tune-ups. We build it and look after it."),
         calls='No heat in January. They get a text from your business asking what they need, and "no heat" reaches you marked urgent. If you haven\'t looked in 10 minutes, we tell you again.',
         reply=["Furnace quit overnight and the house is at 12 degrees. Can someone come today?"],
         yes_h="Price the furnace at the kitchen table. <em>They say yes when they've talked it over.</em>", yes="The thermostat upgrade is an extra they can tick.",
         item="Furnace", extra="Thermostat upgrade", quote="AC quote",
         bill=("Furnace swap", [("Billed, before tax", "$5,900"), ("Parts", "$3,150"), ("Bought for this job, with the permit", "$140"), ("Your time, 12 hours at $65", "$780")], "$1,830"),
         close="See it on <em>a furnace job.</em>", img="hvac"),
    dict(key="electrical", name="Electrical", who="electricians", title="Canadian Electricians", h1="From the dead outlet <em>to the paid invoice.</em>",
         desc=f"They say yes to the panel upgrade on their phone: NPS Lite, {LITE}. NPS Solo, {SOLO}, texts back the callers you miss.",
         lede="They approve the price on their phone, and you send the invoice from the job. With NPS Solo, new callers you miss get a text back too.",
         work=["Panel upgrades", "EV chargers", "Service calls"],
         does=("Price the panel before you leave. Book the day. Send the invoice from the job.",
               "Hands in a panel when they call? They get a text back, and you read it when it's safe to. And you see what the panel left you.",
               "A website for your panel upgrades and EV chargers. We build it and look after it."),
         calls="Your hands are in a panel and somebody new calls. They get a text from your business asking what they need, and you read it when it's safe to.",
         reply=["Half the kitchen outlets are dead since last night. Not an emergency, but can someone come today?"],
         yes_h="Price the panel before you leave. <em>They say yes on their phone.</em>", yes="The EV charger is an extra they can tick.",
         item="Panel upgrade", extra="EV charger", quote="panel quote",
         bill=("Panel upgrade", [("Billed, before tax", "$3,400"), ("Parts", "$1,280"), ("Bought for this job, with the permit", "$90"), ("Your time, 11 hours at $70", "$770")], "$1,260"),
         close="See it on <em>a panel job.</em>", img="electrician"),
]


def panel(cls: str, id: str, tag: str, head: str, words: str, fig: str) -> str:
    hid = "h-" + (id or cls)
    return f'<section class="trd-panel {cls}"{f" id={chr(34)}{id}{chr(34)}" if id else ""} aria-labelledby="{hid}">{tag}<h2 id="{hid}">{head}</h2><p>{words}</p>{fig}</section>'


def trade(t: dict):
    key, biz = t["key"], E[t["key"]]
    page = f"trades/{key}"
    here = [("Trades", "trades/"), (t["name"], page)]
    hello = f"Hey, it's {MIKE} with {biz}. Sorry I missed your call. What can I help you with?"

    Q = [*K.qa_items("which_plan", "how_paid", "new_number", "emergency", "setup"),
         ("Does it work with my answering service?", "You can use both. The service takes the live calls, and with NPS Solo a new caller it misses can still get your text. "
          '<a href="compare/answering-service-vs-missed-call-text-back.html">See how the two compare.</a>', "")]

    top = K.page_top(t["h1"], t["lede"], kind=f"For Canadian {t['who']}, from Northern Peak Systems (NPS)", points=t["work"],
                     acts=K.trial(f"{key}-top") + K.demo(f"{key}-top"), small=F.TRIAL_SMALL,
                     pic=K.photo(f"site/trade-{key}", over=K.bubbles([("when", "With NPS Solo, a new caller you missed"), ("me", hello)])))
    does = "".join(f'<li><h2>{p["label"]}</h2><p><b>{p["tagline"]}</b> {words}</p><a class="link" href="{p["page"]}.html">See {p["label"]}</a></li>'
                   for p, words in zip(F.PLANS.values(), t["does"]))
    strip = f'<section class="trd-plans" aria-label="What each plan does for {t["who"]}"><div class="wrap"><ul>{does}</ul></div></section>'

    thread = K.bubbles([("when", "They called. You were busy."), ("me", hello), *[("them", r) for r in t["reply"]]])
    if key == "plumbing":
        side = (f'<figure class="trd-urgent">{K.shot("trades-urgent", "A missed call in the app, marked urgent: Our basement is flooding. Yes. Call them now.")}</figure>')
    elif key == "hvac":
        side = '<p class="trd-mark"><b>10 min</b> If you haven\'t looked, we tell you again.</p>'
    else:
        side = '<p class="trd-mark"><b>1 text</b> asking what they need. Their answer waits on your phone.</p>'
    calls = K.section("They call. You're busy. <em>They still hear from you.</em>",
                      f'<div class="trd-calls"><div class="trd-thread">{thread}</div>{side}</div>',
                      tone="grey", id="missed-calls", tag=K.FROM_SOLO, lede=t["calls"])

    estimate = (f'<figure class="app app-card trd-est"><div class="app-pad"><span class="q">Estimate from {biz}</span></div>'
                f'<div class="app-row"><span>{t["item"]}</span><span>Your price</span></div>'
                f'<div class="app-row"><span class="trd-tick">{K.CHECK}<span>{t["extra"]} <span class="app-tag n">Optional</span></span></span><span>Your price</span></div>'
                f'<div class="trd-ok"><span class="app-btn g">{K.CHECK}Approve</span></div></figure>')
    yes = K.split(t["yes_h"], f'<p class="lede">{t["yes"]}</p>{K.link("See how they say yes", "features/estimates.html")}', estimate, tag=K.EVERY, cls="trd-yes")

    quotes = K.split("Quote gone quiet? <em>Your customer hears from you again.</em>",
                     f'<p class="lede">You sent the {t["quote"]} Tuesday and heard nothing. NPS checks in for you, in your name: one email with NPS Lite, up to three texts or emails with NPS Solo.</p>'
                     + K.link("See what the follow-ups say", "features/lead-follow-up.html"),
                     K.bubbles([("when", "Thursday, by text with NPS Solo"), ("me", f"Hi {IVY}, {MIKE} from {biz} here. Just making sure you got the quote. Any questions I can answer?"),
                                ("when", f"{IVY} answers, and the follow-ups stop.")]), tone="dark", id="quotes", tag=K.EVERY, flip=True, cls="trd-quiet")

    visit = panel("trd-visit", "visit", K.EVERY, "They know you're coming. <em>You know what's next.</em>",
                  F.REMINDER_LINE + " A couple of taps tell them you're on the way.",
                  f'<div class="trd-told">{reminder_mail(key)}{K.bubbles([("when", "That morning"), ("me", on_the_way(biz))])}</div>' + K.link("See how a visit goes", "features/crm-and-booking.html"))
    bill = panel("trd-inv", "go-home", K.EVERY, "Send the invoice <em>before you start the truck.</em>",
                 "Look it over and tap Send. They see what they owe and how to pay you, by e-transfer, cash or cheque.",
                 f'<figure>{K.shot("home-invoice", "An invoice in the app for Ivy Chen: $3,410.00 of $4,410.00 left, due December 31, with a Send invoice button") if key == "plumbing" else K.shot("app-to-pay", "The end of an invoice in the app: what was paid, and $3,410.00 still to pay")}</figure>'
                 + K.link("See how you get paid", "features/invoices.html"))
    pair = f'<div class="sec trd-pair"><div class="wrap">{visit}{bill}</div></div>'

    made = K.split("Busy is one thing. <em>Know what you made.</em>",
                   '<p class="lede">Put in what the parts cost and what an hour of your time costs you, and see what the job left.</p>' + K.link("See what goes into it", "features/job-profit.html"),
                   bathroom_bill(LABEL) if key == "plumbing" else job_bill(*t["bill"], LABEL), tone="grey", id="what-it-made", tag=K.FROM_SOLO)

    reviews = K.split("Get the Google review <em>without the awkward ask.</em>",
                      '<p class="lede">Once the job is paid, they get your Google link. NPS Lite sends one email. NPS Solo can text it, and reminds them if they forget.</p>'
                      + K.link("See what your customer gets", "features/review-automation.html"),
                      K.bubbles([("when", "By text, with NPS Solo"), ("me", f"Hi {IVY}, thanks for choosing {biz}! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u> Anything not right? Reply here and I'll fix it."),
                                 ("when", "She opened your link.")]), id="reviews", tag=K.EVERY, flip=True, cls="trd-review")
    plans = K.plans_section(f"{key}-plans", tone="grey")
    last = K.close(t["close"], "A free 15-minute demo over Google Meet. We'll show you which plan fits.",
                   f"{key}-close", img=t["img"], more=K.link("See all trades", "trades/"))
    K.write(page, f"Missed Calls, Estimates & Invoices for {t['title']}", t["desc"],
            "\n".join(["", top, strip, calls, yes, quotes, pair, made, reviews, plans, K.questions(Q), last, ""]), sells=F.SOLD_PLANS, faq=Q, crumbs=here)
