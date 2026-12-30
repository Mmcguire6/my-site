# -*- coding: utf-8 -*-
"""features/index: "Everything NPS does", in the order of a job: win the work, do the work, get paid, grow.

Each part has two to four big blocks with a real screen, laid out differently every time, then a compact list of the smaller things
by plan. What NPS does, the plan it starts in and the proof in the app: D:/np-wt/setup/website/17-whats-new-inventory.md.
The look is css/features-index.css (fi-), with the homepage's photo cards (fc-).
"""
import kit as K
from pages_home import mail

F, E = K.F, K.E
PAGE = "features/index"
LEFT = "What Ivy's job left: invoiced $4,200.00, parts $1,070.00, bought for this job $214.00, your time $910.00, left $2,006.00"
LOG = [("me", "Done Ivy"),  # his text, then our answer: packages/core/src/owner-text.ts, appliedReply()
       ("them", "Nice work. Marked done: basement bathroom rough-in for Ivy Chen (number ending 0119). We'll ask for a Google review once it's billed and paid.")]

PARTS = [("win", "Win the work", "Quote it, get the yes.", "card-quote", "70% 30%"), ("do", "Do the work", "Show up ready.", "hvac", "60% 50%"),
         ("paid", "Get paid", "Bill it before you leave.", "card-invoice", "50% 20%"), ("grow", "Grow", "Good work gets seen.", "crew-van", "30% 30%")]

WIN = [("Your own price list.", "Price the job in the driveway."), ("Extras they can tick.", "They pick the upgrade, and the total follows."), ("A deposit, where your province allows it.", "Ask for it right on the estimate."),
       ("Done this job before?", "Copy the last estimate."), ("Changed your mind?", "Fix a sent estimate. They see it when you're ready."),
       ("Quotes you sent another way.", "NPS follows up on those too."), ("Every open quote.", "In one list, with what they add up to."),
       ("Your logo and tax number.", "On everything you send."), ("The customers you have now.", "Bring them and your open quotes with you.")]
WIN_SOLO = [("Your own business number.", "It rings the cell you carry."), ("One inbox.", "Calls, texts and voicemail together."),
            ("Urgent calls first.", "Floods and no heat jump to the top."),
            ("Ready-made answers.", "One tap for the texts you send every day.")]
DO = [("One next step.", "Open a job and see what to do now."), ("Say \"between 9 and 10\".", "Keep your real plan private."),
      ("Photos, notes and the gate code.", "They stay with the job."), ("Directions.", "Tap the address and go."),
      ("On my way.", "A couple of taps let them know."), ("Running late?", "Move the visit, and they're told."),
      ("Big job?", "Add as many visits as it takes."), ("Waiting on a part?", "The job waits with you."),
      ("Two jobs at once?", "You get a warning before you book it.")]
DO_SOLO = [("On my way, in one tap.", "It goes from your business number."), ("They confirm with one letter.", "So you know the visit is on."),
           ("One customer, the whole story.", "Every call, text, quote and job."), ("They text their address.", "Tap once to keep it.")]
PAID = [("How to pay.", "E-transfer, cheque or cash, right on the invoice."), ("Late invoices.", "They get a polite nudge. You skip that call."),
        ("Receipts.", "Money's in? Send one from the same screen."), ("Paid in parts?", "Only the rest gets asked for."),
        ("Extras you did on site.", "They land on the bill."), ("Done but not billed?", "It's on your first screen."),
        ("7, 15 or 30 days to pay.", "You pick."), ("Take a bit off.", "When it's fair, right on the bill."),
        ("Somebody else pays the bill?", "Send it straight to their office."), ("Two files for your bookkeeper.", "No shoebox.")]
PAID_SOLO = [("The whole month, job by job.", "See which jobs are worth taking."), ("Your hours count too.", "At the rate you set."),
             ("Invoices by text.", "They tap the link and see how to pay.")]
GROW = [("Who opened your link.", "You'll see it beside their name."), ("Somebody you work for often?", "They aren't asked after every job."),
        ("Your Google rating.", "On your screen, with how many reviews you have."), ("Your month, in one short email.", "Read it with your coffee."),
        ("Your list is yours.", "Take it any time."), ("Ready for more?", "Move up a plan and see the price first.")]
GROW_SOLO = [("A thank-you with your crew on it.", "Your photo, their name."), ("Two friendly reminders.", "For the ones who forgot.")]
GROW_COMPLETE = [("Requests from your website.", "Straight to your inbox."), ("Changes made for you.", "Just tell us."), ("Set up with you.", "By our team, start to finish.")]


def photo_card(cls: str, to: str, img: str, pos: str, tag: str, head: str, words: str, ui: str) -> str:
    """The homepage's photo card with its plan on it. The whole card is the link."""
    return (f'<a class="fc {cls}" href="{to}"><img src="img/site/{img}.webp" alt="" loading="lazy" style="object-position:{pos}">'
            f'<div class="fc-t">{tag}<h3>{head}</h3><p>{words}</p></div><div class="fc-u" aria-hidden="true">{ui}</div></a>')


def more(*groups) -> str:
    """The smaller things, by plan: (tag, rows). The first group is the long one. Six stand there; the rest opens with one tap."""
    row = lambda x: f"<li>{K.MARK}<p><b>{x[0]}</b> {x[1]}</p></li>"  # noqa: E731
    list_ = lambda rows: f'<ul>{"".join(map(row, rows))}</ul>'  # noqa: E731
    rest = lambda rows: f'<details class="fi-rest"><summary>See the rest{K.PLUS}</summary>{list_(rows)}</details>' if rows else ""  # noqa: E731
    return f'<div class="fi-more n{len(groups)}">' + "".join(f'<div><h3>{tag}</h3>{list_(rows[:6])}{rest(rows[6:])}</div>' for tag, rows in groups) + "</div>"


def part(n: int, head: str, lede: str, body: str, tone: str) -> str:
    key = PARTS[n - 1][0]
    return (f'<section class="sec {tone} fi" id="{key}" aria-labelledby="h-{key}"><div class="wrap"><div class="fi-h"><i aria-hidden="true">{n}</i>'
            f'<h2 id="h-{key}">{head}</h2><p class="lede">{lede}</p></div>{body}</div></section>')


def build() -> None:
    top = K.page_top("Everything it takes <em>to run the job.</em>",
                     "Northern Peak Systems (NPS) helps you win the work, keep the day straight and get the bill out. Here's all of it, with the plan it comes with.",
                     kind="Everything NPS does", acts=K.trial("features-top") + K.demo("features-top"), small=F.TRIAL_SMALL, photo="site/contractor", pos="60% 50%",
                     pic=K.phone("crm-week", "The week in the NPS app: a faucet for Nadia Karim on Monday, Ivy Chen's bathroom on Tuesday"))
    jump = '<nav class="fi-jump" aria-label="The parts of a job"><ol>' + "".join(
        f'<li><a href="#{k}"><img src="img/site/{img}.webp" alt="" style="object-position:{pos}"><b>{name}</b><span>{line}</span></a></li>' for k, name, line, img, pos in PARTS) + "</ol></nav>"

    win = part(1, "Win the work", "Price it while you're standing there. Get the yes while they're still keen.", '<div class="fi-win">'
               + photo_card("fi-yes", "features/estimates.html", "card-quote", "70% 30%", K.EVERY, "They say yes on their phone", "They see the price, tick the extras and approve it.",
                            K.shot("feat-approve", ""))
               + K.tile("The calls you miss, handled", "New callers get a text back. You see what they need before you call.", tag=K.FROM_SOLO, tone="ink", cls="fi-call",
                        fig=K.shot("home-call-summary", "What you see after a missed call: a bathroom in the basement, 6 Regency Dr, Sherwood Park, not urgent", "scr"),
                        go=K.link("Missed-call text-back", "features/missed-call-text-back.html"))
               + K.tile("Quiet quotes get a nudge", "NPS checks in, so you don't have to remember.", tag=K.EVERY, cls="fi-nudge",
                        fig=mail("Hi Ivy, just making sure you got the quote. Any questions I can answer?"), go=K.link("Quote follow-ups", "features/lead-follow-up.html"))
               + "</div>" + '<div class="fi-trio">'
               + K.tile("Photos on the estimate", "They see what you saw behind the drywall.", tag=K.EVERY, tone="pic", cls="fi-photos").replace('<div class="t">', '<img class="bg" src="img/site/card-calls.webp" alt="" loading="lazy"><div class="t">', 1)
               + K.tile("Mum calls? Just Mum.", 'Tap "Not a customer" once, and she never gets a text.', tag=K.FROM_SOLO, tone="gold")
               + K.tile("Already have a website?", "Keep it. Its requests can reach your phone too.", tag=K.FROM_SOLO)
               + "</div>" + more((K.EVERY, WIN), (K.FROM_SOLO, WIN_SOLO)), "grey")

    week = ('<picture><source media="(max-width:699px)" srcset="img/site/feat-schedule.webp" width="750" height="840">'
            '<img src="img/site/crm-week-wide.webp" alt="The week of December 14 in the app: Nadia Karim on Monday, Ivy Chen on Tuesday and Wednesday, Gord Peters on Thursday" loading="lazy"></picture>')
    do = part(2, "Do the work", "Your whole week is in your pocket, and your customers know when you're coming.", '<div class="fi-do">'
              + K.tile("Your day, your week, your month", "Book the visit and it's on your phone, with the address and everything you noted.", tag=K.EVERY, tone="gold", cls="fi-week", fig=week,
                       go=K.link("Scheduling and visits", "features/crm-and-booking.html"))
              + photo_card("fi-eve", "features/crm-and-booking.html", "trade-hvac", "40% 50%", K.EVERY, "They know you're coming", F.REMINDER_LINE, K.shot("email-reminder", ""))
              + K.tile("Text in the job you finished", "Text your business number, and it's written down before you're back in the truck.", tag=K.FROM_SOLO, tone="ink", cls="fi-log", fig=K.bubbles(LOG))
              + "</div>" + more((K.EVERY, DO), (K.FROM_SOLO, DO_SOLO)), "")

    paid = part(3, "Get paid", "The bill goes out while they're still smiling at the new tap.", '<div class="fi-paid">'
                + photo_card("fi-bill", "features/invoices.html", "card-invoice", "50% 20%", K.EVERY, "Bill it before you drive off", "Finish the job, send the invoice, start the truck.", K.shot("home-invoice", ""))
                + K.tile("What came in this month", "And what's still on its way.", tag=K.EVERY, cls="fi-month",
                         fig=K.shot("month-money", "This month in the app: invoiced $8,090.25, received $6,783.00, owed to you now $3,192.00", "scr"))
                + K.tile("Who still owes you", "Oldest first. One tap when it lands.", tag=K.EVERY, cls="fi-owed",
                         fig=K.shot("feat-owed", "Unpaid invoices, oldest first: Bev Lindqvist $844.20, 8 days late; Marcus Bell $299.25, due today; Olena Petryk $2,048.55", "scr"),
                         go=K.link("Invoices and payments", "features/invoices.html"))
                + K.tile("What each job left in your pocket", "After parts, costs and your own hours.", tag=K.FROM_SOLO, tone="ink", cls="fi-left",
                         fig=K.shot("app-profit", LEFT, "scr"), go=K.link("Job profit", "features/job-profit.html"))
                + (K.tile("Your books keep up", "Your invoices and the payments you record go to QuickBooks, so nobody types them twice.", tag=K.FROM_SOLO, tone="gold", cls="fi-books")
                   if F.BOOKS_ON else "")  # shows by itself once QuickBooks is proven and BOOKS_ON is True
                + "</div>" + more((K.EVERY, PAID), (K.FROM_SOLO, PAID_SOLO)), "grey")

    grow = part(4, "Grow", "Good work brings the next job, once people can see it.", '<div class="fi-grow">'
                + photo_card("fi-star", "features/review-automation.html", "crew-van", "30% 30%", K.EVERY, "Reviews, asked for you", "Your Google review link goes out once the job is paid.",
                             mail("Thanks, Ivy! If you have 30 seconds, a quick Google review would really help: <u>your Google review link</u>"))
                + K.tile("A website you'll be proud of", "We build it, and we look after it.", tag=K.COMPLETE, tone="gold", cls="fi-site", fig=K.website_pic(label=False), go=K.link("See example websites", "features/website.html"))
                + K.tile("How your month went", "Your calls, quotes and jobs, summed up for you.", tag=K.FROM_SOLO, cls="fi-report",
                         fig="<figure>" + K.shot("month-report", "The report for November 2026: your office caught 5 missed calls, brought in 5 new leads and helped finish 4 jobs. $5,607 in estimates won.", "scr") + '<figcaption class="small">Example month</figcaption></figure>')
                + "</div>" + more((K.EVERY, GROW), (K.FROM_SOLO, GROW_SOLO), (K.COMPLETE, GROW_COMPLETE)), "dark")

    last = K.close("See it on a job like yours", f"Bring a job you do often. In {F.DEMO_MINUTES} minutes over Google Meet, we'll show you what your customer sees and what lands on your phone.",
                   "features-close", img="electrician", more=K.FAQ_LINK)
    K.write(PAGE, K.with_name("Everything NPS Does for Trades"),
            "Win the work, do the work, get paid and grow: everything Northern Peak Systems (NPS) does for a trades business, with the plan each thing comes with.",
            "\n".join(["", top, jump, win, do, K.trialbar("features-band"), paid, grow, K.plans_section("features-plans"), last, ""]),
            crumbs=[("Everything NPS does", "features/")], sells=F.SOLD_PLANS)
