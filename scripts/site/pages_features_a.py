# -*- coding: utf-8 -*-
"""Missed calls, quote follow-ups, Google reviews: features/missed-call-text-back, lead-follow-up, review-automation.

Missed calls start with NPS Solo. Follow-ups and review requests are in every plan: one, by email, on NPS Lite; more of them, by text
too, from NPS Solo. Only this group edits this file and css/features-a.css. See README.md for the pieces.
"""
import kit as K
from pages_home import mail

F, E = K.F, K.E
SHOP, OWNER, IVY = E["plumbing"], E["owner"], E["customer"].split()[0]
ALL = ("Everything NPS does", "features/")
BY_TEXT = "By text, from NPS Solo"


def acts(loc: str) -> dict:
    return {"acts": K.trial(loc) + K.demo(loc), "small": F.TRIAL_SMALL}


def services(page: str, service_type: str, plans=F.SOLD_PLANS) -> list:
    """Each plan that has it, with its own two prices, under the page's own service name."""
    return [K.service(p, page, service_type=service_type) for p in plans]


# ---------------------------------------------------------------- missed calls, from NPS Solo

INVOCA = "https://invoca.com/blog/how-much-missed-sales-calls-cost-home-services-businesses"
MISSED_SHARE = 27  # percent; the only outside number the site uses

CALC = '''<script>
(function () {
  var f = document.getElementById("sc"); if (!f) return;
  var $ = function (i) { return document.getElementById(i); }, num = function (i) { return parseFloat($(i).value.replace(/[$,%\\s]/g, "")); };
  function put(el, n, words) { var b = document.createElement("b"); b.textContent = n.toLocaleString("en-CA"); el.textContent = ""; el.appendChild(b); el.appendChild(document.createTextNode(" " + words)); }
  function work() {
    var calls = +$("sc-calls").value, job = num("sc-val"), keep = num("sc-margin"), left = job * keep / 100;
    $("sc-c").textContent = calls;
    put($("sc-miss"), Math.round(calls * +f.dataset.share / 100 * 52 / 12), "calls a month could be going unanswered right now.");
    if (!(left > 0) || !isFinite(left) || keep > 100) { $("sc-jobs").textContent = "Enter an amount to see the answer."; return; }
    var n = Math.ceil(+f.dataset.price / left - 1e-9);
    put($("sc-jobs"), n, (n === 1 ? "job a month covers " : "jobs a month cover ") + f.dataset.plan + ".");
  }
  f.addEventListener("input", work); f.addEventListener("submit", function (e) { e.preventDefault(); }); work();
})();
</script>'''


def missed_calls() -> None:
    page = "features/missed-call-text-back"
    Q = [("What does the text message say?", f"It says who you are and asks what they need. For example: \"Hey, it's {OWNER} with {SHOP}. Sorry I missed your call. What can I help you with?\"", ""),
         ("Can I change what it says?", "Yes. Tell us how you talk, and we change the words for you.", ""),
         ("Do I need to answer the texts myself?", "The first one goes for you. After that it's you, by text or by calling back, from your phone or a computer.", ""),
         ("What about family and friends?", 'They get your voicemail, like always, once you\'ve tapped "Not a customer" on their number. Changed your mind? One tap undoes it.', ""),
         *K.qa_items("everyone_text", "emergency", "new_number", "live")]

    top = K.page_top(
        "Can't pick up? <em>New callers get a text back from you.</em>",
        "You're under a sink and somebody new calls. The text asks what they need, in your business's name. You read the answer when your hands are clean.",
        kind="Missed-call text-back", plan="solo", points=["A text in your name", "Their answer on your phone", "You keep the number you have"],
        pic=K.pair("site/trade-electrical", K.phone("missed-call-thread", f"The app after a missed call: the text {SHOP} sent, and the new caller's answers about a basement bathroom")),
        **acts("missed-top"))

    how = K.split(
        'How does <span class="nb">missed-call</span> text-back work?',
        K.prose("When a new caller can't reach you, they get a text from your business asking what they need. Their answer comes to your phone, so you know what the job is before you call back. It works from a local business number that rings the cell you already carry.")
        + K.steps([("You can't pick up.", "They hear a voicemail greeting in your business's name."),
                   ("They get a text.", "It's in your name, and it asks what they need."),
                   ("They tell you.", "What they need, where, and how urgent, in their own words."),
                   ("You call back ready.", "You already know what the job is.")]),
        K.photo("site/trade-plumbing", pos="62% 50%", over=K.bubbles([
            ("when", "You miss the call&hellip;"),
            ("me", f"Hey, it's {OWNER} with {SHOP}. Sorry I missed your call. What can I help you with?"),
            ("them", "No hot water since this morning. 14 Birch Crescent. Can someone come today?"),
            ("me", "I can be there at 3. Does that work?"),
            ("when", "&hellip;they hear from you anyway.")])),
        id="how-it-works", cls="mc-how")

    summed = K.section("The call you missed, <em>summed up</em>", '<div class="tiles mc-tiles">' + "".join([
        K.tile("Know the job before you call back", "What they need, where, and if it can't wait.",
               fig=K.shot("compare-missed-call", "A missed call summed up in the app: they want to add a bathroom in the basement, at 6 Regency Drive in Sherwood Park, with buttons to call back, text back, or say it isn't a customer", "scr")),
        K.tile("The flood stands out", "It's marked urgent, and we tell you again after 10 minutes if you haven't looked.", tone="ink",
               fig=K.shot("missed-call-urgent", "A missed call in the app, marked urgent: our basement is flooding, 42 Birch Ave, Sherwood Park. Call them now.", "scr")),
    ]) + "</div>", tone="grey", id="summed-up")

    inbox = (
        '<section class="first" aria-labelledby="h-inbox"><div class="wrap"><div><h2 id="h-inbox">You hear about <em>every call you miss.</em></h2>'
        '<p class="lede">Calls, texts and voicemails in one inbox. Whoever is waiting on you stays at the top until you answer.</p>'
        f'<ul class="mc-ticks">{K.ul(["Play the voicemail on your phone", "They can send a photo of the problem", "Text back from your phone or computer"])}</ul>'
        + f'</div><figure>{K.phone("app-inbox", "The inbox in the app: a leaking hot water tank marked urgent at the top, then Ivy Chen, then a missed call", lazy=True)}</figure></div></section>')

    calls, job, keep = 25, 850, 40
    missed = round(calls * MISSED_SHARE / 100 * 52 / 12)
    solo = F.SOLO
    numbers = f'''<section class="sec gold" id="speed-to-lead" aria-labelledby="h-numbers"><div class="wrap mc-nums">
<div><p class="mc-27" aria-hidden="true">{MISSED_SHARE}%</p><h2 id="h-numbers"><span class="vh">{MISSED_SHARE}% </span>of calls to home services businesses go unanswered</h2><p class="lede">You're not the only one under a sink.</p><p class="small"><a href="{INVOCA}" target="_blank" rel="noopener">Invoca, 2024</a></p></div>
<form class="mc-calc" id="sc" data-share="{MISSED_SHARE}" data-price="{solo["monthly"]}" data-plan="{solo["label"]}"><h3>Run your own numbers.</h3>
<div class="mc-range"><label class="f-lab" for="sc-calls">Calls your business gets in a week</label><output id="sc-c" for="sc-calls">{calls}</output><input type="range" id="sc-calls" min="5" max="150" step="5" value="{calls}"></div>
<div class="mc-pair"><div><label class="f-lab" for="sc-val">A usual job</label><div class="money"><span aria-hidden="true">$</span><input id="sc-val" type="text" inputmode="decimal" autocomplete="off" value="{job}"></div></div>
<div><label class="f-lab" for="sc-margin">What you keep from it<span class="vh">, in percent</span></label><div class="money"><input id="sc-margin" type="text" inputmode="decimal" autocomplete="off" value="{keep}"><span aria-hidden="true">%</span></div></div></div>
<div class="mc-outs" aria-live="polite"><p id="sc-miss"><b>{missed}</b> calls a month could be going unanswered right now.</p><p id="sc-jobs"><b>1</b> job a month covers {solo["label"]}.</p></div>
<p class="small">{solo["label"]} is {solo["monthly_line"]}. No setup fee. No contract.</p></form>
</div></section>'''

    you = K.split(
        "What changes <em>for you</em>",
        K.names([("New callers hear from you anyway.", "Even at 2 a.m."),
                 ("You're not checking all day.", "Your phone tells you when somebody needs you."),
                 ("Mum calls? Just Mum.", 'Tap "Not a customer" and she never gets a text.')])
        + f'<p class="fa-links">{K.link("Read: how to stop losing jobs to missed calls", "blog/stop-losing-jobs-to-missed-calls.html")}{K.link("Answering service vs text-back", "compare/answering-service-vs-missed-call-text-back.html")}</p>',
        K.photo("site/trade-carpentry", pos="70% 50%"), cls="fa-tall")

    last = K.close("See what your callers <em>would get.</em>", f"Book a free demo and we'll show you on the screen. It starts with <span class='nb'>NPS Solo</span>, {F.SOLO['monthly_line']}.",
                   "missed-close", plan="solo", img="hvac", more='<a class="link" href="solo.html">Everything in NPS Solo</a>')

    K.write(page, K.with_name("Missed Call Text-Back for Contractors"),
            f"Can't pick up? New callers get a text from your business asking what they need, and you see it summed up on your phone. In NPS Solo, {F.SOLO['monthly_line']}.",
            "\n".join(["", top, how, summed, inbox, numbers, you, K.questions(Q, tone="grey"), last, ""]),
            ld=services(page, "Missed call text-back for trades", ("solo", "complete")), faq=Q, crumbs=[ALL, ("Missed-call text-back", page)], scripts=CALC)


# ---------------------------------------------------------------- quote follow-ups, in every plan

TEXTS = (  # the app's own three, word for word (packages/core/src/templates.ts)
    f"Hi {IVY}, {OWNER} from {SHOP} here. Just making sure you got the quote. Any questions I can answer?",
    f"Hi {IVY}, {SHOP} here, following up on your quote. Happy to adjust anything or find a time that works for you.",
    f"Hi {IVY}, last check-in on your quote from {SHOP}. If you went another way, no worries. Just reply if you'd still like to get it booked.")
OPEN_QUOTES = ((E["customer"], E["job"], E["total_without_valve"], True), ("James Carter", "Main drain repair", 340000, False),
               ("Emily Roberts", "Water heater swap", 210000, False), ("Michael Thompson", "Whole-house repipe", 420000, True))
OPEN_TOTAL = F.cents(sum(q[2] for q in OPEN_QUOTES))


def follow_up() -> None:
    page = "features/lead-follow-up"
    Q = [("How do the quote follow-ups work?", "Send the quote the way you do now, then tell us who it's for, the job and the amount. NPS checks in with them in your name: once by email with NPS Lite, up to three times by text or email with NPS Solo.", ""),
         ("When do they go?", f"{F.FOLLOWUP_DAYS[0]}, {F.FOLLOWUP_DAYS[1]} and {F.FOLLOWUP_DAYS[2]} days after the quote with NPS Solo, and once with NPS Lite. Always at a decent hour, never on Sundays or holidays.", ""),
         *K.qa_items("who_followups", "follow_stop", "replies"),
         ("I already have something I quote with. Is that a problem?", "No. Keep quoting the way you do now, and add each quote when it goes out. Or write it in NPS, and it's followed up from the start.", ""),
         ("Can I change the words?", "Yes. Tell us how you'd say it, and we change them for you.", ""),
         ("What if I only have an email for them?", "That's all you need. On every plan, a quote with only an email address is followed up by email.", "")]

    top = K.page_top(
        "You did the estimate. <em>Don't let it go quiet.</em>",
        "You drove there, you priced it, and then nothing. Your customer gets a friendly note in your name, and you get your evening back.",
        kind="<span>Quote follow-ups</span>", plan="every", points=["In words that sound like you", "Done once they've answered"],
        pic=K.shot("lead-follow-up-texts", f"The app two days after the quote: the follow-up text to {E['customer']}, their answer, and {OWNER}'s reply"), label=BY_TEXT,
        **acts("follow-top"))

    sent = sum(q[3] for q in OPEN_QUOTES)
    quiet = (
        '<section class="sec gold" aria-labelledby="h-out"><div class="wrap"><div class="fu-out"><h2 id="h-out">How many quotes are sitting out there right now?</h2>'
        '<p class="lede">You meant to call them Thursday. Then Thursday happened.</p></div>'
        f'<ul class="fu-nums"><li><b>{OPEN_TOTAL}</b><span>still out there</span></li><li><b>{len(OPEN_QUOTES)}</b><span>customers thinking it over</span></li><li><b>{sent}</b><span>of them already followed up</span></li></ul>'
        f'<p class="small">{E["label"]}</p></div></section>')

    how = K.section(
        'The <span class="nb">follow-up</span> happens. Even when you forget.',
        f'<div class="fu-two"><article class="fu-lite"><h3>NPS Lite</h3><p>One friendly follow-up, by email.</p><p class="fu-day">Once, a couple of days later</p>{mail(TEXTS[0])}</article>'
        '<article class="fu-solo"><h3>NPS Solo and NPS Complete</h3><p>Up to three, by text or email.</p><ol class="fu-days">' + "".join(
            f'<li><p class="fu-day">{d}</p><p class="msg me">{t}</p></li>' for d, t in zip(("A couple of days later", "Still quiet? A few days on", "And one last time"), TEXTS)) + "</ol></article></div>",
        lede="Send the quote the way you do now, by email, on paper, from any app. NPS does the checking in.",
        id="how-it-works", tone="grey")

    rows = "".join(
        f'<li><div><b>{n}</b><span>{j}</span></div><div><b>{F.cents(a)}</b><span class="app-tag{"" if s else " n"}">{"Follow-up sent" if s else "Waiting"}</span></div></li>' for n, j, a, s in OPEN_QUOTES)
    every = K.split(
        "See every open quote, <em>and what they add up to</em>",
        '<p class="lede">One list, one total. Tap won or lost, and the follow-ups stop.</p>',
        f'<figure class="fu-list-wrap"><div class="app app-card fu-list"><p class="fu-head"><span>{len(OPEN_QUOTES)} open quotes</span><b>{OPEN_TOTAL}</b></p><ul>{rows}</ul></div>'
        f'<div class="fu-toast">{K.OKAY}<p><b>Follow-up sent to {E["customer"]}</b>just now</p></div></figure>', tone="dark")

    stop = K.split(
        "You get back to work. <em>The follow-ups go out.</em>",
        K.names([("They go out for you.", "In your name, while you're on the next job."),
                 ("Nobody gets pestered.", "Never at night, on Sundays or on holidays."),
                 ("You can hold one back.", "Pause it, or pick another day.")]),
        K.photo("site/trade-roofing", pos="40% 50%"), flip=True, cls="fa-tall")

    write = K.split(
        "Write the quote here too",
        '<p class="lede">Price the job on your phone and send it. Your customer says yes on theirs. Nothing extra to do for the follow-ups.</p>'
        + K.link("See how they say yes", "features/estimates.html"),
        K.pair("site/trade-painting", K.phone("est-phone", f"The estimate on the customer's phone: {F.cents(E['total'])} in total, with a button to approve it", lazy=True), "12% 50%"),
        tag=K.EVERY, tone="grey", cls="fu-write")

    last = K.close('You did the hard part. <em>The <span class="nb">follow-up</span> goes out for you.</em>', f"Follow-ups are in every plan. {F.FROM_LINE}.",
                   "follow-close", img="electrician", more=K.FAQ_LINK)

    K.write(page, K.with_name("Quote Follow-Ups for Contractors"),
            f"You send the quote. NPS checks in with your customer in your name, so you don't have to chase. In every plan, {F.FROM_LINE[0].lower() + F.FROM_LINE[1:]}.",
            "\n".join(["", top, quiet, how, every, stop, write, K.questions(Q), last, ""]),
            ld=services(page, "Quote follow-up for trades"), faq=Q, crumbs=[ALL, ("Quote follow-ups", page)])


# ---------------------------------------------------------------- Google reviews, in every plan


def reviews() -> None:
    page = "features/review-automation"
    Q = [("When does the request go?", "Once the job is finished and paid, so your customer is happy and everything is settled. You bill somewhere else? Then it goes once the job is finished.", ""),
         ("Who gets asked?", F.ANSWERS["who_followups"][1], ""),
         ("Do customers have to leave a review?", "No. They get your link, and it's up to them.", ""),
         ("What if they forget?", "With NPS Solo they get two friendly reminders, after 3 and 7 days, unless they've opened the link. Then we leave them alone. With NPS Lite it's one email and that's it.", ""),
         ("What about an older job?", "Open the job and ask for the review. One tap and it's sent.", ""),
         ("Will the same customer get asked every time?", "No. NPS spaces them out, so a regular customer isn't asked after every job.", ""),
         ("Do I see who left a review?", "You see who opened your link and how many reviews you have. Google doesn't tell us who wrote which.", ""),
         ("Where does the crew photo come from?", "You send us one you like, and we put it in place. Your customer's name goes on by itself.", "")]
    ask = f"Hi {IVY}, thanks for choosing {SHOP}! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u> Anything not right? Reply here and I'll fix it."

    top = K.page_top(
        "Get the Google review <em>without the awkward ask.</em>",
        "You did good work and they said so at the door. Once the job is finished and paid, they get your Google link.",
        kind="Google review requests", plan="every", points=["Nothing for you to remember", "One tap for them", "In your name"],
        pic=K.pair("site/trade-hvac", K.phone("review-text", f"The app after the job: the text to {E['customer']} that says thanks and asks for a Google review")), label=BY_TEXT,
        **acts("review-top"))

    why = K.split(
        "People look you up <em>before they call</em>",
        '<p class="lede">A few recent reviews say more than anything on your truck. Most owners mean to ask, and forget.</p>'
        + K.names([("You don't have to remember.", "Finish the job, get paid, and it goes."),
                   ("You don't have to ask to their face.", "They do it later, when they have a minute."),
                   ("They don't have to search for you.", "One tap opens your Google page.")]),
        K.photo("site/trade-painting", pos="40% 50%"), id="why", cls="fa-tall")

    how = K.section("How it goes", '<div class="tiles rv-tiles">' + "".join([
        K.tile("The job is done and paid.", "That's your part.", tone="gold", cls="rv-done", fig=K.shot("review-paid", f"The invoice in the app, marked Paid: {E['customer']}, {F.cents(E['total'])}, paid in full, with nothing left owing", "scr")),
        K.tile("They get a thank-you with their name on it.", "A photo of your crew, then your Google link.", tag=K.FROM_SOLO, cls="rv-text", fig=f'<figure class="thread"><img class="msg-pic" src="img/site/home-crew-thanks.webp" alt="A photo of the crew in uniform beside their van, with the words Thanks, Ivy! across it" loading="lazy"><p class="msg me">{ask}</p></figure>'),
        K.tile("They forgot? NPS reminds them.", "Twice at most, and not once they've opened the link.", tag=K.FROM_SOLO, tone="ink", cls="rv-two", fig=K.bubbles([("me", f"Hi {IVY}, a quick reminder from {SHOP} in case our last text got buried. Your review would mean a lot: <u>your Google review link</u> Thanks again!")])),
        K.tile("See who opened your link.", "So you know who to thank.", cls="rv-same",
               fig=K.shot("review-opened", f"{E['customer']} in the list of requests, marked Link opened", "scr")),
    ]) + "</div>", lede="NPS Lite sends one friendly email. From NPS Solo it goes by text too, with your crew's photo and two reminders.", id="how-it-works", tone="grey")

    past = ('<section class="sec dark rv-past" aria-labelledby="h-past"><div class="wrap"><h2 id="h-past">Did a good job <em>last month?</em></h2><div>'
            '<p class="lede">Ask for that review too. One tap on the job.</p>'
            + K.link("Why a business doesn't show up on Google Maps", "blog/why-isnt-my-business-on-google-maps.html") + "</div></div></section>")

    last = K.close("Give the next customer <em>something good to read.</em>",
                   f"Review requests are in every plan. {F.FROM_LINE}.",
                   "review-close", img="trade-concrete", more=K.FAQ_LINK)

    K.write(page, K.with_name("Google Review Requests for Contractors"),
            f"Finish the job, get paid, and your customer gets your Google review link, so you don't have to ask. In every plan, {F.FROM_LINE[0].lower() + F.FROM_LINE[1:]}.",
            "\n".join(["", top, why, how, past, K.questions(Q), last, ""]),
            ld=services(page, "Google review requests for trades"), faq=Q, crumbs=[ALL, ("Google review requests", page)])


def build():
    missed_calls()
    follow_up()
    reviews()
