# -*- coding: utf-8 -*-
"""Schedule, invoices, repeat work guide, the comparison and the trades pages.

Only this group edits this file and css/features-b.css. See README.md for the pieces.
The words: 5-copy.md sections 15, 16, 19, 20 and 21, with 10-final-copy.md and 11-build-changes.md on top.
"""
import kit as K

F, E = K.F, K.E
MIKE = E["owner"]
IVY = "Ivy"
WHERE = "6 Regency Dr, Sherwood Park, AB"  # the example visit, as in shots/app/words.md
BOTH_PRICES = f"NPS Essentials is {F.MONTHLY_LINE}. NPS Solo is {F.SOLO_MONTHLY_LINE}."
LABEL = E["label"]


def build():
    crm()
    invoices()
    repeat_work()
    compare()
    trades()
    for t in TRADES:
        trade(t)


# ---------------------------------------------------------------- pieces of this group


def with_photo(tile: str, img: str, pos: str = "50% 50%") -> str:
    """A photo behind a tile made with tone="pic"."""
    return tile.replace('<div class="t">', f'<img class="bg" src="img/site/{img}.webp" alt="" loading="lazy" style="object-position:{pos}"><div class="t">', 1)


def reminder(name: str) -> str:
    return (f"Hi {IVY}, reminder from {name}: we're coming Tue Dec 15 between 9 and 10 at {WHERE}. "
            "Reply C to confirm, or text us if anything has changed.")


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


# ---------------------------------------------------------------- features/crm-and-booking.html


def crm():
    page = "features/crm-and-booking"
    here = [("NPS Solo", "solo"), ("Scheduling and visit reminders", page)]
    Q = [("Which plan is this in?", "Your schedule and your jobs are in NPS Solo. Every customer's calls, texts and photos in one place is in both plans.", ""),
         ("Can customers book online?", "No. They call, text or use the form on your website, and you pick the time.", ""),
         ("What if my customer has no cell phone?", "The reminder goes by email instead. With no mobile and no email, you'll want to call them.", ""),
         ("Can I have more than one person on the schedule?", "No. It's one calendar and one login, for you.", ""),
         *K.qa_items("reminder_when", "stop", "safe", "new_number", "setup", "support")]

    top = K.page_top(
        "They know you're coming. <em>You know what's next.</em>",
        "Book the visit and your customer gets a reminder before you come. The photos, the hours and the gate code are on your phone when you get there.",
        kind="Scheduling and jobs", plan="solo", points=["Told before each visit", "One page for each job", "One calendar, yours"],
        acts=K.trial("schedule-top") + K.demo("schedule-top"), small=F.TRIAL_SMALL, photo="site/electrician", pos="50% 34%",
        pic=K.phone("crm-week", "Mike's week in the app: a faucet replacement on Monday and Ivy Chen's bathroom rough-in on Tuesday, confirmed"), label=LABEL)

    told = K.section("Nobody waits at home <em>wondering where you are.</em>", '<div class="tiles crm-told">' + "".join([
        with_photo(K.tile("A reminder the evening before.", "When the visit is later in the day, they get another about two hours before. By text, or by email when there's no mobile number.",
                          fig=K.bubbles([("me", reminder(E["plumbing"]))]), tone="pic", cls="crm-t-eve"), "contractor", "70% 40%"),
        K.tile("Tell them you're on the way in a couple of taps.", "Pick 10, 20, 30 or 45 minutes, and they get a text.", tone="gold", cls="crm-t-way",
               fig=K.shot("app-on-my-way", "The On my way screen with 20 minutes picked, the text Ivy will get, and a button to send it", "scr")),
        K.tile('"Between 9 and 10."', "They see the window. Your real plan stays with you.", cls="crm-t-window",
               fig=K.shot("crm-window", "The visit on the job page: Tuesday, December 15, 9:00 AM to 4:00 PM. Customer told between 9 and 10", "scr")),
    ]) + f'</div><p class="small fine">{LABEL}.</p>', tone="grey", id="why", tag=K.SOLO,
        lede="Your customer hears from you before you come, and again when you're on the way.")

    flow = "".join(f'<li><i aria-hidden="true">{n}</i><h3>{w}</h3></li>' for n, w in enumerate(
        ("They say yes", "You pick a day, and they're told", "You do the work", "You send the invoice"), 1))
    week = K.section("Your week <em>in front of you.</em>",
                     '<figure class="crm-week"><picture><source media="(max-width:759px)" srcset="img/site/feat-schedule.webp" width="750" height="840">'
                     '<img src="img/site/crm-week-wide.webp" alt="The week of December 14 in the app: a job on Monday afternoon, Ivy Chen on Tuesday and Wednesday, and one on Thursday" loading="lazy"></picture>'
                     f'<figcaption class="small">{LABEL}</figcaption></figure><ol class="crm-flow">{flow}</ol>', id="how-it-works", tag=K.SOLO,
                     lede="See your day, your week or your month, and get a warning before you book two visits at once.")

    job = K.section("Always know <em>what's next.</em>",
                    '<div class="crm-job"><figure class="crm-job-pic">'
                    + K.phone("crm-job", "Ivy Chen's job in the app: basement bathroom rough-in, in progress, with one gold button that says Visit done", lazy=True)
                    + K.shot("crm-note", "A note on the job: Side door is open. Inspector comes Wednesday at 1, before we pour.", "crm-note")
                    + f'<figcaption class="small">{LABEL}</figcaption></figure>'
                    + K.names([("The one thing to do now.", "Each job shows it: book it, finish it, bill it."),
                               ("The photos, the notes, the gate code.", "They stay with the job and the address, for next time too."),
                               ("The extras get billed.", "Add the work you did on site, and it's on the invoice."),
                               ("Running late?", "Move the visit, and see the message before it goes.")]) + "</div>",
                    tone="dark", id="product", tag=K.SOLO)

    everyone = K.split("Every customer on one phone",
                       K.names([("The whole story, by customer", "Calls, texts, voicemails and photos, together. On NPS Solo, their estimates, visits and invoices too."),
                                ("See who's waiting on you", "They stay at the top until you answer."),
                                ("Your customers come with you", "We bring in your list and your open quotes with you."),
                                ("Your list is yours", "Download it any time.")]),
                       f'<figure class="crm-inbox">{K.shot("crm-inbox", "The inbox: every customer in one list, with what happened last and which ones are missed calls")}<figcaption class="small">{LABEL}</figcaption></figure>',
                       tone="gold", tag=K.IN, flip=True, cls="crm-all")

    plainly = ('<section class="crm-plain" aria-label="Said plainly"><div class="wrap"><p>It\'s one calendar for one person. '
               "Your customers can't book themselves in, and there are no logins for a crew.</p></div></section>")

    last = K.close("Show us your week. <em>We'll put it on one page.</em>",
                   f"Book a free demo and see a job go from a yes to a finished invoice. NPS Solo is {F.SOLO_MONTHLY_LINE}. NPS Essentials, for missed calls, quotes, reviews and your website, is {F.MONTHLY_LINE}.",
                   "schedule-close", img="hvac", more=K.FAQ_LINK)
    K.write(page, K.with_name("Job Scheduling for Plumbers & Trades"),
            f"Your customer is told before each visit. You always know what's next on a job. Every call, text and photo stays with the customer. NPS Solo, {F.SOLO_MONTHLY_LINE}.",
            "\n".join(["", top, told, week, job, everyone, plainly, K.questions(Q), last, ""]),
            ld=[K.service("solo", page, service_type="Scheduling and jobs for trades"),
                K.service("essentials", page, service_type="Customer calls, texts and photos in one place")], faq=Q, crumbs=here)


# ---------------------------------------------------------------- features/invoices.html


def invoices():
    page = "features/invoices"
    here = [("NPS Solo", "solo"), ("Invoices and payment tracking", page)]
    left = F.cents(E["left_to_pay"])
    late = F.ANSWERS["when_invoice"][1]
    Q = [*K.qa_items("how_paid"),
         ("Do you tell me when an e-transfer lands?", 'No, your bank does that. When you see it, tap "Got paid" and it\'s off the list.', ""),
         ("Do the reminders go by themselves?", "Only once you turn them on, and never more than three for an invoice.", ""),
         ("What if I finish at nine at night?", K.esc(late), ""),
         ("Can I take part of the money now?", "Yes. Record what they gave you, and the reminders ask only for what's left.", ""),
         ("Can I give a receipt?", "Yes, in one tap, for all of it or part of it. It goes when you say so, not by itself.", ""),
         *K.qa_items("invoice_tax", "solo_setup", "stop"),
         ("I do my invoices somewhere else. Do I need this?", "No. If you're happy with that, take NPS Essentials and keep what you use.", "")]

    top = K.page_top(
        "They see what they owe <em>and how to pay you.</em>",
        "The job is done and the numbers are already there. Look it over and tap Send. Your customer sees what they owe and how to pay you.",
        kind="Invoices, deposits and receipts", plan="solo",
        points=["<span>By e-transfer, cash or cheque</span>", "The money goes straight to you", "We take nothing off your invoices"],
        acts=K.trial("invoices-top") + K.demo("invoices-top"), small=F.TRIAL_SMALL, photo="site/contractor", pos="78% 50%",
        pic=K.phone("invoices-hers", f"The invoice on the customer's phone: {left} left to pay, how to send the e-transfer, and the cheque and cash choices"), label=LABEL)

    writes = K.split("The bill writes itself <em>from the job</em>",
                     K.names([("What you quoted, plus what you added", "The work you did on site is already on it."),
                              ("The deposit comes off by itself", "Once you've recorded it, they're asked only for what's left."),
                              ("The GST, added up", "Your number and your rates, on every invoice."),
                              ("Done but not billed", "Finished jobs still waiting for an invoice are on your first screen.")]),
                     f'<figure class="inv-paper">{K.shot("invoices-bill", f"The invoice line by line: rough-in, permit and backwater valve, GST $210.00, total {F.cents(E["total"])}, a $1,000.00 e-transfer taken off, balance due {left}")}'
                     f'<figcaption class="small">{LABEL}</figcaption></figure>', cls="inv-writes")

    how = K.split("They see how to pay you",
                  K.prose("Your e-transfer address, with a button to copy it. Who to make the cheque to. Or cash, in person.",
                          "They pay you the way they do now, and the money goes straight to you. They can't pay by card through us."),
                  f'<figure class="inv-card">{K.shot("invoices-how-to-pay", f"How to pay the {left} still owing: e-transfer, with two buttons that copy the details, a cheque, or cash in person")}'
                  f'<figcaption class="small">{LABEL}</figcaption></figure>', tone="gold", flip=True)

    owes = K.section("See who still owes you",
                     '<div class="inv-owes"><div class="inv-owes-txt">'
                     + K.prose("Oldest first, with what each one owes.", 'When the money lands, tap "Got paid", for all of it or part of it.', "A receipt is one more tap.")
                     + "</div><figure>" + K.shot("invoices-owed", "Four customers who still owe money, the oldest on top, each with a Got paid button") + "</figure><figure class=\"inv-got\">"
                     + K.shot("invoices-got-paid", "The Got paid screen: $3,410.00, by e-transfer, today, with a button to record it") + f'</figure></div><p class="small fine">Examples, not real customers.</p>',
                     tone="grey", cls="inv-owed")

    days = "".join(f"<li><b>{n}</b><span>{w}</span></li>" for n, w in (("Day 0", "The day it's due"), ("Day 3", "3 days after"), ("Day 10", "10 days after")))
    remind = K.section("The reminder goes out, <em>so you don't have to make that call</em>",
                       '<div class="inv-remind"><div>'
                       + K.prose("Nobody likes that call. Turn reminders on and your customer gets a polite one, in your name. Three at most.",
                                 "They stop when you mark it paid. If your customer writes back, they stop until you start them again.")
                       + K.bubbles([("when", "What the first one says"), ("me", f"Hi {IVY}, {E['plumbing']} here. A friendly reminder that invoice INV-0023 is due today, with {left} left to pay. You can see it and how to pay here: <u>link to the invoice</u>")], LABEL)
                       + f'</div><ol class="inv-days">{days}</ol></div>', tone="dark")

    made = K.section("Busy is one thing. <em>Know what you made.</em>",
                     '<div class="inv-made">' + bathroom_bill(f"{LABEL}. Before tax. Your truck, insurance and rent aren't in it.")
                     + '<div class="inv-month"><h3>Job by job, or the whole month</h3><p>See which kind of work is worth your while.</p>'
                     + K.shot("invoices-month", "Six jobs finished in December: $8,154 brought in before tax, $4,701 in costs, $3,453 left", "scr") + f'<p class="small">{LABEL}</p></div></div>'
                     + K.also([("It tells you what's missing", "It uses the costs and hours you put in. If a part has no cost or your hours are missing, it says so and leaves that job out of the total. A permit or another fee isn't asked for: put in what you paid for it."),
                               ("Only you see it", "It's never on anything your customer gets.")]),
                     id="what-it-made", tag=K.SOLO, lede="Put in what the parts cost and what an hour of your time costs you. You see what the job left, on the job itself.")

    books = ('<section class="sec grey" aria-label="Your records"><div class="wrap inv-two"><div class="inv-files"><h2>Two files for your bookkeeper</h2>'
             '<p class="lede">One for what you billed, one for what came in. Download them and send them on. No shoebox.</p></div>'
             '<div class="inv-wrong"><h2 class="h3">If something goes wrong</h2><p>Wrong amount? Fix it, and your customer\'s old link opens the right one. The wrong one stays on your record.</p></div></div></section>')

    last = K.close("Bring your last invoice. <em>We'll send it again in front of you.</em>",
                   f"On a free 15-minute demo we make one like it, up to what it left you. NPS Solo is {F.SOLO_MONTHLY_LINE}.", "invoices-close", img="electrician", more=K.FAQ_LINK)
    K.write(page, K.with_name("Invoicing for Plumbers & Trades in Canada"),
            f"Send the invoice before you start the truck. Paid by e-transfer, cash or cheque, and you see who still owes you. In NPS Solo, {F.SOLO_MONTHLY_LINE}.",
            "\n".join(["", top, writes, how, owes, remind, made, books, K.questions(Q), last, ""]),
            ld=[K.service("solo", page, service_type="Invoicing, deposits and receipts for trades"), K.service("essentials", page)], faq=Q, crumbs=here)


# ---------------------------------------------------------------- features/marketing-campaigns.html, a guide


def repeat_work():
    page = "features/marketing-campaigns"
    here = [("Guides", "blog/"), ("Repeat work from past customers", page)]
    ask = f"Hi {IVY}, it's {E['plumbing']}. Spring melt is a few weeks out. Want us to check the sump pump we put in last year?"
    Q = [("How often should I check in with past customers?", "When the work comes due: before the season for seasonal work, or about a year after an install for an annual check. Reaching out with a reason gives the customer something easy to say yes to.", ""),
         ("Can I text past customers in Canada?", "Under Canada's anti-spam law (CASL), you can generally message people who bought from you in the last two years, or who have told you they want to hear from you. Name your business in every text, and stop texting anyone who asks you to.", ""),
         ("What should the text say?", f'Keep it short: who you are, why you\'re reaching out now, and a simple question they can answer with a yes. For example: "{ask}"', ""),
         ("Does Northern Peak do this for me?", "No, not on either plan. Your customer list and what you did for each one stay in one place, so you know who to call. The texts in this guide are ones you'd send yourself.", "")]
    top = K.page_top(
        "Your past customers are <em>your cheapest leads.</em>",
        "They already know your work and trust your name. Here's how to stay in touch, so they call you first when they need the work done again.",
        kind="A guide for trades: repeat work", points=["Keep one clean list", "Check in when the work is due", "Make it easy to reply"],
        acts=K.trial("repeat-top") + K.demo("repeat-top"), small=F.TRIAL_SMALL,
        fine="A guide from Northern Peak Systems (NPS). The texts in it are ones you'd send yourself.",
        pic=K.photo("site/trade-landscaping", over=K.bubbles([
            ("me", f"Hi {IVY}! Spring spots are filling up. Want us to book you in again this year?"), ("them", "Yes, book me in"),
            ("me", "Great, you're on the list. We'll confirm a date this week.")])), label=LABEL)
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
        K.tile("Keep it personal and permitted", "Text people who bought from you in the last two years or asked to hear from you, name your business, and stop when they ask.", tone="gold", cls="rep-t-ask",
               fig=K.bubbles([("me", ask)])),
    ]) + '</div><p class="small fine">Examples, not real customers.</p>', tone="grey", id="how-it-works", lede="None of them need a marketing budget, and all of them start with the customers you already have.")
    last = K.close("And when somebody new calls? <em>They hear from you.</em>", f"New callers you miss get a text back, and your quotes get followed up. {BOTH_PRICES}",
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
    Q = [("Is missed-call text-back better than an answering service?", "If you answer your own phone, we think it's the better first buy: a flat price, and the answer comes to your own phone. An answering service is better when callers need a live voice right away, when a contract requires one, or when your customers won't text. You can use both.", ""),
         ("How much does an answering service cost in Canada?", "Most services bill by the minute or by the call, usually on top of a monthly minimum, with extras for after-hours or holiday coverage and an overage rate once you pass your plan. Published figures vary widely and come mostly from providers themselves, so we don't quote a range here. Get written quotes in Canadian dollars and ask every service for the same six things: the per-minute or per-call rate, the monthly minimum, any setup fee, after-hours or holiday surcharges, the overage rate, and the notice period to cancel.", ""),
         ("Can I use both?", "Yes. The service takes the live calls, and a new caller it misses can still get your text. How the two fit depends on how your calls are set up today, so we go through it on the demo.", ""),
         ("Does missed-call text-back work for emergency calls?", "It isn't a live answer, so the caller is waiting on you. If they write that there's a flood or no heat, it reaches you marked urgent, and we tell you again after 10 minutes if you haven't looked. Anyone who smells gas should call the gas utility or 911 before anything else.", ""),
         ("What does the text-back message say?", f'It says who you are and asks what they need: "{hello}" We change the words for you if you\'d say it another way.', "")]

    top = K.page_top("Answering service vs <em><span class=\"nb\">missed-call</span> text-back</em>",
                     "A fair comparison for small trades businesses: what the caller experiences, who can book the job, after-hours and emergency calls, the cost model, and who owns the conversation. Including when the answering service is the better choice.",
                     kind="Compare", plan="both", points=["Written for owners who answer their own phone", "Says when the answering service wins", "No vendor names, no made-up prices"],
                     acts=K.trial("compare-top") + K.demo("compare-top"), small=F.TRIAL_SMALL,
                     pic=K.photo("site/trade-electrical", over=K.bubbles([("me", hello + " Reply STOP to opt out."), ("them", "Half the kitchen outlets are dead since last night. Not an emergency, but can someone come today?")]).replace(E["plumbing"], E["electrical"])),
                     label=LABEL)
    answer = K.section("Which is better for a small trades business?",
                       '<div class="vs-answer"><div>'
                       + K.prose("If you answer your own phone and miss calls because you're working, we think missed-call text-back is the better first buy. A new caller on a mobile gets a text asking what they need, for a flat monthly price.",
                                 "An answering service is the better choice when the caller needs a live voice right away: emergencies around the clock, or commercial accounts whose contract requires a live answer.",
                                 "<strong>The honest trade-off is a person against a text.</strong> A person can calm a caller, ask questions and page whoever is on call. No text can. In return you pay by the minute or by the call, and the person usually can't price the job.",
                                 "A text costs the same whether you miss five calls or fifty, and the answer comes to your own phone. But it isn't a live answer. Some callers won't text, a landline can't, and you still have to write back. You can use both.")
                       + f'</div><p class="vs-27"><b>27%</b> of calls to home services businesses go unanswered <a href="{INVOCA}">Invoca, 2024, US data</a></p></div>', id="answer")
    how = K.section("How each one works", '<div class="vs-two"><article><h3>Answering service</h3>'
                    "<p>A live person at the service answers your line, usually from a script you provide. They take a message, answer basic questions, and on some plans page your on-call tech or book into a calendar you share. You get the message by text, email or a portal and call the customer back.</p></article>"
                    '<article class="vs-ours"><h3>Missed-call text-back</h3><p>Your business number rings your own cell. If you can\'t pick up, the caller hears your voicemail greeting, and a new caller on a Canadian mobile gets a text asking what they need. Their answer comes to your phone. That\'s '
                    '<a href="features/missed-call-text-back.html">missed-call text-back</a>.</p></article></div>', tone="grey", id="how")
    rows = [("What the caller experiences", "A person answers, takes their details and either answers the question, relays a message or pages someone.", "Your phone rings. If you miss it, they hear your greeting, and a new caller gets a text and can write back.", "A person on live calls. A text for a new caller on a mobile that the service misses."),
            ("Who can book or quote the job", "The agent takes details and may book into a calendar you share. Quoting stays with you, after a callback.", "You do, by text or when you call back. The caller tells you what they need in their reply.", "Either way, booking and quoting stay with you."),
            ("After-hours coverage", "Usually offered, often as a separate plan or a surcharge.", "New callers get the text at any hour, at the same price at 2 a.m. as at 2 p.m.", "A live voice when you pay for it. The text for a new caller on a mobile when nobody answers."),
            ("Emergency calls", "A live voice can triage and dispatch on the spot.", 'Not a live answer. The caller is waiting on you. "Burst pipe" or "no heat" reaches you marked urgent, and we tell you again after 10 minutes if you haven\'t looked. Gas smells go to the gas utility or 911 either way.', "Live for true emergencies, text-back for everything else."),
            ("Monthly cost model", "Per-minute or per-call plans, usually with a monthly minimum; the bill rises with call volume.", f"In both plans: {F.MONTHLY_LINE} (NPS Essentials) or {F.SOLO_MONTHLY_LINE} (NPS Solo). No per-call fees.", "The two added together."),
            ("Contract terms", "Varies by provider: check minimums, setup fees and the notice period.", "No contract, no setup fee, cancel any time.", "Each on its own terms."),
            ("Who owns the customer conversation", "The agent, relayed to you as a message. The transcript lives in the service's system.", "You do. The call and the texts stay together on your phone.", "You own the text side; messages from the service have to be entered into your records."),
            ("Setup time", "Varies by provider; the service needs your script, FAQs and calendar access before it can go live.", "We set up your line and build your website with you; how long it takes depends on the phone companies' checks on your new number.", "Both, in parallel.")]
    side = K.section("Side by side: <em>what you actually get</em>",
                     K.table("An answering service, missed-call text-back, and both together", ["Answering service", "Missed-call text-back", "Both together"], [("", rows)], cls="cmp vs-table")
                     + '<p class="small">The middle column is our text-back, the same on both plans. The answering-service column describes how those services generally work, not any one provider.</p>', id="side-by-side")
    service = K.section("When an answering service <em>is the better choice</em>", K.names([
        ("Heavy emergency or after-hours volume.", "If a real share of your calls are emergencies and the caller needs a live voice this minute, a person on the line is worth paying for. A text asks them to wait for you."),
        ("Commercial or property-management accounts.", "Some contracts promise a live answer within a set time. A text-back doesn't meet that term, so those accounts need a service or on-call staff."),
        ("Owners who never check texts.", "If you won't look at your phone until the end of the day, the caller's reply sits unanswered and you've gained nothing. A service relays the message and can call you."),
        ("Customers who won't text back.", "Some callers will not reply to a text, and anyone calling from a landline can't. If that is most of your customer base, a live answer serves them better."),
        ("You want every caller answered, not only new ones.", "Our text goes to people calling you for the first time. Customers you already have get your voicemail, and you call them back.")]),
        tone="dark", id="answering-service-wins", cls="vs-service")
    ours = K.split("When <span class=\"nb\">missed-call</span> text-back <em>is the better choice</em>", K.names([
        ("You answer your own phone.", 'You miss calls because you\'re working, not because you\'re closed. The price doesn\'t grow when you\'re busy. See how it runs for <a href="trades/plumbing.html">plumbing companies</a>.'),
        ("Callers who won't leave a message.", "Some people would rather write. A text gives them a way to. Somebody who hangs up in the first few seconds doesn't get one."),
        ("Keeping the conversation and the record in your hands.", "Every text and the original call sit together on your phone, so you're never waiting on a relayed message or reading someone else's notes."),
        ("Cost.", f"{F.MONTHLY_LINE} covers the text-back and the rest of NPS Essentials: quote follow-ups, review requests and your website. An answering service bills by use, so a busy month costs more.")]),
        f'<figure class="vs-card">{K.shot("compare-missed-call", "A missed call in the app: a new caller, what she needs and where, with buttons to call back or text back")}<figcaption class="small">{LABEL}</figcaption></figure>',
        tone="grey", id="text-back-wins", cls="vs-wins")
    both = K.split("Using both", K.prose("You can use both. The service takes the live calls, and the text is the safety net for a new caller it misses.",
                                         "How the two work together depends on how your calls are routed today, and it's one of the things we go through on the demo.",
                                         "If you're weighing the whole missed-call problem, not just this choice, start with our guide to <a href=\"blog/stop-losing-jobs-to-missed-calls.html\">stopping lost jobs from missed calls</a>."),
                   '<ul class="vs-both"><li><span>The live call</span><b>A person</b></li><li><span>The new caller they miss</span><b>Your text</b></li></ul>', tone="gold", id="both")
    we = K.split("What Northern Peak does", K.prose(
        F.POSITIONING, f"Missed-call text-back is in both plans. NPS Essentials is {F.MONTHLY_LINE} and NPS Solo is {F.SOLO_MONTHLY_LINE}, with no contract and no setup fee. {F.BASED_LINE} The demo is free: 15 minutes over Google Meet.")
        + f'<p class="vs-go">{K.link(F.COMPARE_LABEL, F.PRICING_URL)}{K.link("See what your callers get", "features/missed-call-text-back.html")}</p>', K.photo("site/trade-plumbing"), id="northern-peak", cls="vs-we")
    last = K.close("See it <em>on a job like yours</em>", "Bring an example of a job you do often. In 15 minutes over Google Meet (a video call, on your phone or computer), we'll show you what the customer sees, what lands on your phone and how each plan handles the work.",
                   "compare-close", img="contractor", more=K.FAQ_LINK)
    K.write(page, K.with_name("Answering Service vs Missed-Call Text-Back for Trades"),
            "A fair comparison for small trades businesses: what the caller experiences, cost model, after-hours and emergency calls, who owns the conversation, and when an answering service is the better choice.",
            "\n".join(["", top, answer, how, side, service, ours, both, we, K.questions(Q, "Questions about the two options", tone="grey"), last, ""]),
            sells=("essentials", "solo"), faq=Q, crumbs=here)


# ---------------------------------------------------------------- trades/index.html


def trades():
    here = [("Trades", "trades/")]
    top = K.page_top("Built for the owner <em>who still does the work.</em>",
                     "You price it, you do it, you send the bill. Pick your trade and see one of your own jobs, from the first call to what it left you. Each step says which plan it's in.",
                     kind="Trades we work with, from Northern Peak Systems (NPS)",
                     points=["New callers you miss get a text back", "Estimates and invoices from your phone, in NPS Solo", "Two plans, $147 and $247 CAD a month, no contract"],
                     acts=K.trial("trades-top") + K.demo("trades-top"), small=F.TRIAL_SMALL, photo="site/hvac", pos="60% 50%",
                     pic=K.phone("app-inbox", "Mike's inbox in the app, with new callers and customers in one list"), label=LABEL)

    def big(img, name, line, tag, to, go, cls):
        return (f'<li class="card {cls}"><img src="img/site/trade-{img}.webp" alt="" loading="lazy"><div>{tag}<h3>{name}</h3><p>{line}</p>'
                f'<a class="link" href="{to}">{go}</a></div></li>')

    three = K.section("Three trades, <em>three real kinds of job.</em>", '<ul class="trd-three">' + "".join([
        big("plumbing", "Plumbers", "From the burst pipe to the paid invoice.", K.SOLO, "trades/plumbing.html", "See the plumbing page", "trd-lead"),
        big("hvac", "HVAC", "No heat gets marked urgent. The furnace quote gets followed up.", K.IN, "trades/hvac.html", "See the HVAC page", "trd-side"),
        big("electrical", "Electricians", "They approve the panel upgrade on their phone.", K.SOLO, "trades/electrical.html", "See the electrical page", "trd-side"),
    ]) + "</ul>", id="trades", lede="A water heater, a furnace and a panel, each followed to the end.")

    def other(i, img, name, line, tag, to, go):
        pic = f'<img src="img/site/trade-{img}.webp" alt="" loading="lazy">' if img else ""
        return f'<li class="card{"" if img else " trd-nopic"}" id="{i}">{pic}<div>{tag}<h3>{name}</h3><p>{line}</p><a class="link" href="{to}">{go}</a></div></li>'

    others = K.section("Don't see yours? <em>Your day likely looks the same.</em>", '<ul class="cards trd-others">' + "".join([
        other("roofing", "roofing", "Roofers", "The quote you left Tuesday gets a follow-up Thursday.", K.IN, "features/lead-follow-up.html", "What the follow-ups say"),
        other("carpentry", "carpentry", "Carpenters and builders", "Extras on the bill, not in your head.", K.SOLO, "features/invoices.html", "How the bill is made"),
        other("landscaping", "landscaping", "Landscaping", "Customers know which morning you're coming.", K.SOLO, "features/crm-and-booking.html", "How a visit goes"),
        other("concrete", "concrete", "Concrete", "Know what the pour left you.", K.SOLO, "features/invoices.html#what-it-made", "What a job made you"),
        other("painting", "painting", "Painting", "Your customer reads the price and says yes on their phone.", K.SOLO, "features/estimates.html", "How they say yes"),
        other("handyman", "", "Handyman", "Small jobs get invoiced too.", K.SOLO, "features/invoices.html", "How you get paid"),
    ]) + '</ul><div class="trd-more"><ul class="points">' + "".join(f"<li>{n}</li>" for n in ("Pest control", "Fencing", "Pressure washing", "Tree services", "Windows and doors"))
        + '</ul><p>If your customers call you and you send the bill, it works for you too.</p></div>', tone="grey", id="other-trades",
        lede="It doesn't matter what's on the truck. If you miss calls while you work, and do the quotes yourself, NPS Essentials works the same way. If the invoices are yours to do too, that's NPS Solo.")
    last = K.close("Pick a job from your trade. <em>We'll show you both plans on it.</em>", f"{BOTH_PRICES} No setup fee, no contract.", "trades-close", img="contractor", more=K.FAQ_LINK)
    K.write("trades/index", K.with_name("Trades We Work With"),
            f"For plumbers, HVAC, electricians and other trades. NPS Essentials, {F.MONTHLY_LINE}: calls, quotes, a website. NPS Solo, {F.SOLO['monthly_text']} CAD: plus estimates, visits, invoices.",
            "\n".join(["", top, three, K.callbar(), others, last, ""]), sells=("essentials", "solo"), crumbs=here)


# ---------------------------------------------------------------- trades/plumbing, hvac, electrical

ELECTRIC_EMERGENCY = "Anyone who sees sparking, smells burning or has a downed line should stay clear and call the utility or 911 before anything else."
TRADES = [
    dict(key="plumbing", name="Plumbing", who="plumbers", title="Canadian Plumbers", h1="From the burst pipe <em>to the paid invoice.</em>",
         desc=f"New callers you miss get a text back, and quotes get followed up: NPS Essentials, {F.MONTHLY_LINE}. NPS Solo, {F.SOLO_MONTHLY_LINE}, adds estimates, visits and invoices.",
         lede="New callers you miss get a text back, and your quotes get followed up. With NPS Solo you also book the visit, send the invoice before you start the truck, and see who still owes you.",
         work=["Burst pipes", "Water heaters", "Drains", "Sump pumps"],
         calls="You're under a sink and somebody's water heater just quit. They get a text from your business asking what they need. A burst pipe reaches you marked urgent.",
         reply=["No hot water since this morning. Not an emergency, but can someone come today?", "14 Birch Crescent"],
         yes_h="Price the swap in the basement. <em>They say yes on their phone.</em>", yes="The water heater is your price. The new shutoff valve is an extra they can tick.",
         item="Water heater", extra="New shutoff valve",
         quote="The water heater quote you sent Tuesday gets a follow-up Thursday, in your name. Three at most over 10 days, and they stop when your customer answers.",
         close="See it on <em>a water heater job.</em>", img="contractor"),
    dict(key="hvac", name="HVAC", who="HVAC companies", title="Canadian HVAC Companies", h1="The furnace quits at 2 a.m. <em>They still hear from you.</em>",
         desc=f"The furnace quits at 2 a.m. and a new caller still hears from you: NPS Essentials, {F.MONTHLY_LINE}. NPS Solo, {F.SOLO_MONTHLY_LINE}, adds estimates, visits and invoices.",
         lede="A new caller you miss gets a text back at any hour, and your quotes get followed up. With NPS Solo you also book the visit, send the invoice before you start the truck, and see who still owes you.",
         work=["Furnaces", "AC", "Tune-ups", "Installs"],
         calls='No heat in January. They get a text from your business asking what they need, and "no heat" reaches you marked urgent. If you haven\'t looked in 10 minutes, we tell you again.',
         reply=["Furnace quit overnight and the house is at 12 degrees. Can someone come today?"],
         yes_h="Price the furnace at the kitchen table. <em>They say yes when they've talked it over.</em>", yes="The thermostat upgrade is an extra they can tick.",
         item="Furnace", extra="Thermostat upgrade",
         quote="The AC quote you sent Tuesday gets a follow-up Thursday, in your name. Three at most over 10 days, and they stop when your customer answers.",
         bill=("Furnace swap", [("Billed, before tax", "$5,900"), ("Parts", "$3,150"), ("Bought for this job, with the permit", "$140"), ("Your time, 12 hours at $65", "$780")], "$1,830"),
         close="See it on <em>a furnace job.</em>", img="hvac"),
    dict(key="electrical", name="Electrical", who="electricians", title="Canadian Electricians", h1="From the dead outlet <em>to the paid invoice.</em>",
         desc=f"New callers you miss get a text back: NPS Essentials, {F.MONTHLY_LINE}. With NPS Solo, {F.SOLO_MONTHLY_LINE}, they approve the panel upgrade on their phone.",
         lede="New callers you miss get a text back, and your quotes get followed up. With NPS Solo they approve the price on their phone, you send the invoice from the job, and you see what it left you.",
         work=["Panel upgrades", "EV chargers", "Service calls"],
         calls="Your hands are in a panel and somebody new calls. They get a text from your business asking what they need, and you read it when it's safe to.",
         reply=["Half the kitchen outlets are dead since last night. Not an emergency, but can someone come today?"],
         yes_h="Price the panel before you leave. <em>They say yes on their phone.</em>", yes="The EV charger is an extra they can tick.",
         item="Panel upgrade", extra="EV charger",
         quote="The panel quote you sent Tuesday gets a follow-up Thursday, in your name. Three at most over 10 days, and they stop when your customer answers.",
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
    hello = f"Hey, it's {MIKE} with {biz}. Sorry I missed your call. What can I help you with? Reply STOP to opt out."

    emergency = list(K.qa_items("emergency")[0])
    if key == "electrical":
        emergency[1] = emergency[1].rsplit(" Anyone who smells gas", 1)[0] + " " + ELECTRIC_EMERGENCY
    Q = [*K.qa_items("which_plan", "how_paid", "new_number"), tuple(emergency), *K.qa_items("legal", "setup"),
         ("Does it work with my answering service?", "You can use both. The service takes the live calls, and a new caller it misses can still get your text. How they fit depends on how your calls are set up today, so we go through it on the demo. "
          '<a href="compare/answering-service-vs-missed-call-text-back.html">See how the two compare.</a>', "")]

    top = K.page_top(t["h1"], t["lede"], kind=f"For Canadian {t['who']}, from Northern Peak Systems (NPS)", points=t["work"],
                     acts=K.trial(f"{key}-top") + K.demo(f"{key}-top"), small=F.TRIAL_SMALL,
                     pic=K.photo(f"site/trade-{key}", over=K.bubbles([("me", hello)])), label=E["label_business"])
    four = "".join(f'<li><b>{n}</b><p>{w}</p>{tag}</li>' for tag, n, w in (
        (K.IN, "Calls", "New callers you miss get a text from you"), (K.IN, "Quotes", "Up to three follow-ups, then they stop"),
        (K.SOLO, "Invoices", "Sent from the job, with who still owes you"), (K.SOLO, "Profit", "What each job left after parts and your time")))
    strip = f'<section class="trd-four" aria-label="What it does"><div class="wrap"><ul>{four}</ul></div></section>'

    thread = K.bubbles([("when", "They called. You were busy."), ("me", hello), *[("them", r) for r in t["reply"]]], LABEL)
    if key == "plumbing":
        side = (f'<figure class="trd-urgent">{K.shot("trades-urgent", "A missed call in the app, marked urgent: Our basement is flooding. Yes. Call them now.")}'
                f'<figcaption class="small">What an urgent one looks like. {LABEL}.</figcaption></figure>')
    elif key == "hvac":
        side = '<p class="trd-mark"><b>10 min</b> If you haven\'t looked, we tell you again.</p>'
    else:
        side = '<p class="trd-mark"><b>1 text</b> asking what they need. Their answer waits on your phone.</p>'
    calls = K.section("They call. You're busy. <em>They still hear from you.</em>",
                      f'<div class="trd-calls"><div class="trd-thread">{thread}</div>{side}</div><p class="small fine">{F.CALLERS_NOTE}</p>',
                      tone="grey", id="missed-calls", tag=K.IN, lede=t["calls"])

    estimate = (f'<figure class="app app-card trd-est"><div class="app-pad"><span class="q">Estimate from {biz}</span></div>'
                f'<div class="app-row"><span>{t["item"]}</span><span>Your price</span></div>'
                f'<div class="app-row"><span class="trd-tick">{K.CHECK}<span>{t["extra"]} <span class="app-tag n">Optional</span></span></span><span>Your price</span></div>'
                f'<div class="trd-ok"><span class="app-btn g">{K.CHECK}Approve</span></div></figure><p class="small trd-cap">A drawing of the estimate. {E["label_business"]}.</p>')
    yes = K.split(t["yes_h"], f'<p class="lede">{t["yes"]}</p>{K.link("See how they say yes", "features/estimates.html")}', estimate, tag=K.SOLO, cls="trd-yes")

    quotes = K.split("Quote gone quiet? <em>Your customer hears from you again.</em>",
                     f'<p class="lede">{t["quote"]}</p>{K.link("See what the follow-ups say", "features/lead-follow-up.html")}',
                     K.bubbles([("when", "Thursday. No answer yet."), ("me", f"Hi {IVY}, {MIKE} from {biz} here. Just making sure you got the quote. Any questions I can answer?"),
                                ("when", f"{IVY} answers, and the follow-ups stop.")], LABEL), tone="dark", id="quotes", tag=K.IN, flip=True, cls="trd-quiet")

    visit = panel("trd-visit", "visit", K.SOLO, "They know you're coming. <em>You know what's next.</em>",
                  "Your customer gets a reminder the evening before. When the visit is later in the day, they get another about two hours before. A couple of taps tell them you're on the way.",
                  K.bubbles([("when", "The evening before"), ("me", reminder(biz)), ("when", "That morning"), ("me", on_the_way(biz))], LABEL) + K.link("See how a visit goes", "features/crm-and-booking.html"))
    bill = panel("trd-inv", "go-home", K.SOLO, "Send the invoice <em>before you start the truck.</em>",
                 "Look it over and tap Send. They see what they owe and how to pay you, by e-transfer, cash or cheque.",
                 f'<figure>{K.shot("app-invoice", "An invoice in the app for Ivy Chen: $3,410.00 of $4,410.00 left, due December 31, with a Send invoice button")}<figcaption class="small">{LABEL}</figcaption></figure>'
                 + K.link("See how you get paid", "features/invoices.html"))
    pair = f'<div class="sec trd-pair"><div class="wrap">{visit}{bill}</div></div>'

    note = f"{LABEL}. Before tax. Your truck, insurance and rent aren't in it."
    made = K.split("Busy is one thing. <em>Know what you made.</em>",
                   '<p class="lede">Put in what the parts cost and what an hour of your time costs you, and see what the job left.</p>' + K.link("See what goes into it", "features/invoices.html#what-it-made"),
                   bathroom_bill(note) if key == "plumbing" else job_bill(*t["bill"], f"{note} Made-up prices, not going rates."), tone="grey", id="what-it-made", tag=K.SOLO)

    reviews = K.split("Get the Google review <em>without the awkward ask.</em>",
                      '<p class="lede">Tap "Job done" and they get a text with your Google link, later in the daytime, or the next texting day if it\'s late. Two reminders at most.</p>' + K.link("See what your customer gets", "features/review-automation.html"),
                      K.bubbles([("me", f"Hi {IVY}, thanks for choosing {biz}! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u> Anything not right? Reply here and I'll fix it."),
                                 ("when", "She opened your link.")], LABEL), id="reviews", tag=K.IN, flip=True, cls="trd-review")
    plans = K.plans_section(f"{key}-plans", "Two plans. <em>$147 or $247 CAD a month.</em>", tone="grey")
    last = K.close(t["close"], "A free 15-minute demo over Google Meet. We'll answer your questions and tell you straight if it fits your shop. We'll tell you which plan fits, or if neither does.",
                   f"{key}-close", img=t["img"], more=K.link("See all trades", "trades/"))
    K.write(page, f"Missed Calls, Estimates & Invoices for {t['title']}", t["desc"],
            "\n".join(["", top, strip, calls, yes, quotes, pair, made, reviews, plans, K.questions(Q), last, ""]),
            ld=[K.service("essentials", page, service_type=f"Missed-call text-back, quote follow-up, review requests and a website for {t['who']}"),
                K.service("solo", page, service_type=f"All of NPS Essentials, plus online estimates, scheduling and invoicing for {t['who']}")], faq=Q, crumbs=here)
