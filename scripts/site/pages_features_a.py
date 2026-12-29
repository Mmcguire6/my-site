# -*- coding: utf-8 -*-
"""Missed calls, quote follow-ups, reviews, website: features/missed-call-text-back, lead-follow-up, review-automation, website.

The words: 5-copy.md sections 12, 13, 17 and 18, with 11-build-changes.md. Only this group edits this file and
css/features-a.css. See README.md for the pieces.
"""
import kit as K

F, E = K.F, K.E
FROM = f'In both plans, from {F.MONTHLY_LINE}.'
BOTH = f'NPS Essentials is {F.MONTHLY_LINE}. NPS Solo is {F.SOLO_MONTHLY_LINE}.'
SHOP, OWNER, IVY = E["plumbing"], E["owner"], E["customer"].split()[0]


def top_acts(loc: str) -> dict:
    return {"acts": K.trial(loc) + K.demo(loc), "small": F.TRIAL_SMALL, "plan": "both"}


def services(page: str, service_type: str) -> list:
    """Both plans, each with its own two prices, under the page's own service name."""
    return [K.service(p, page, service_type=service_type) for p in F.SOLD_PLANS]


# ---------------------------------------------------------------- missed calls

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
    Q = [("What does the text message say?", f"It says who you are and asks what they need. For example: \"Hey, it's {OWNER} with {SHOP}. Sorry I missed your call. What can I help you with?\" The first one also tells them how to stop.", ""),
         ("Can I change what it says?", "Yes. Tell us how you talk, and we change the words for you.", ""),
         ("What if the customer replies?", "It comes to your phone, and you text back or call. The call, the texts and any photos stay together.", ""),
         ("Do I need to answer the texts myself?", "The first one goes for you. After that it's you, from your phone or a computer.", ""),
         *K.qa_items("everyone_text", "emergency", "stop")]

    top = K.page_top(
        "Can't pick up? <em>New callers get a text back from you.</em>",
        "You're under a sink and somebody new calls. The text asks what they need, in your business's name. You read the answer when your hands are clean.",
        kind="Missed-call text-back", points=["A text in your name", "Their answer on your phone", "You keep the number you have"],
        photo="site/contractor", pos="58% 50%", label=E["label"],
        pic=K.phone("missed-call-phone", f"The app after a missed call: the text {SHOP} sent, and the new caller's answer asking about a basement bathroom"),
        **top_acts("missed-top"))

    how = K.split(
        'How does <span class="nb">missed-call</span> text-back work?',
        K.prose("When a new caller can't reach you, they get a text from your business asking what they need. Their answer comes to your phone, so you know what the job is before you call back. It works from a local business number that rings the cell you already carry.")
        + K.steps([("You can't pick up.", "They hear a voicemail greeting in your business's name."),
                   ("They get a text.", "If they're new and on a Canadian mobile, it asks what they need."),
                   ("They tell you.", "What they need, where, and how urgent, in their own words. They can send a photo too."),
                   ("You call back ready.", "You already know what the job is.")]),
        K.photo("site/trade-plumbing", pos="62% 50%", over=K.bubbles([
            ("when", "You miss the call&hellip;"),
            ("me", f"Hey, it's {OWNER} with {SHOP}. Sorry I missed your call. What can I help you with?"),
            ("them", "No hot water since this morning. 14 Birch Crescent. Can someone come today?"),
            ("me", "I can be there at 3. Does that work?"),
            ("when", "&hellip;they hear from you anyway.")], E["label"])),
        id="how-it-works", cls="mc-how")

    greet = "Your voicemail greeting"
    who = K.section(
        "Who gets the text, <em>and who doesn't</em>",
        K.table("What each caller gets, and what you get", ["What they get", "What you get"], [("", [
            ("Somebody new, on a Canadian mobile", f"<b>{greet}, then a text</b>", "Told at once, and their answer when it comes"),
            ("A customer you already have", greet, "Told they called"),
            ("Your supplier or your family, once you've marked them", f'{greet}, and no "sorry I missed you" text', "Told they called"),
            ("A landline or a hidden number", f"{greet}. Nobody can text those.", "Told they called, with the number if there is one"),
            ("A U.S. number, or somebody who hangs up in the first few seconds", "No text", "Told they called")])], cls="cmp mc-who"),
        tone="grey")

    flood = K.split(
        "The flood <em>stands out</em>",
        K.prose("Somebody with a flood, a burst pipe or no heat gets the same text. Their answer reaches you marked urgent, and we tell you again after 10 minutes if you haven't looked.",
                "It isn't a live answer. If somebody smells gas, they should call the gas utility or 911 first."),
        K.shot("missed-call-urgent", "A missed call in the app, marked urgent: our basement is flooding, 42 Birch Ave, Sherwood Park. Call them now.", "scr")
        + f'<p class="small">{E["label"]}</p>', flip=True, cls="mc-flood")

    inbox = (
        '<section class="sec dark mc-inbox" aria-labelledby="h-inbox"><div class="wrap"><div class="mc-inbox-top"><h2 id="h-inbox">You hear about <em>every call you miss.</em></h2>'
        '<p class="lede">Voicemails, texts and hidden numbers too. Whoever is waiting on you stays at the top of your list until you answer.</p></div>'
        '<picture><source media="(max-width:699px)" srcset="img/site/missed-call-list.webp" width="676" height="1300">'
        f'<img src="img/site/missed-call-computer.webp" alt="{K.attr(f"The inbox of {SHOP} on a computer: a list of customers, and one conversation with the texts both ways")}" loading="lazy"></picture>'
        + f'<p class="small">{E["label"]}</p>'
        + K.ticks(["Play the voicemail on your phone", "Text back from your phone or computer", "Calls, texts and photos with one customer, together"]) + "</div></section>")

    calls, job, keep = 25, 850, 40
    missed = round(calls * MISSED_SHARE / 100 * 52 / 12)
    numbers = f'''<section class="sec gold" id="speed-to-lead" aria-labelledby="h-numbers"><div class="wrap mc-nums">
<div><p class="mc-27" aria-hidden="true">{MISSED_SHARE}%</p><h2 id="h-numbers"><span class="vh">{MISSED_SHARE}% </span>of calls to home services businesses go unanswered</h2><p class="lede">You're not the only one under a sink.</p><p class="small"><a href="{INVOCA}" target="_blank" rel="noopener">Invoca, 2024</a>, US data.</p></div>
<form class="mc-calc" id="sc" data-share="{MISSED_SHARE}" data-price="{F.MONTHLY_PRICE}" data-plan="{F.PLAN_LABEL}"><h3>Run your own numbers.</h3>
<div class="mc-range"><label class="f-lab" for="sc-calls">Calls your business gets in a week</label><output id="sc-c" for="sc-calls">{calls}</output><input type="range" id="sc-calls" min="5" max="150" step="5" value="{calls}"></div>
<div class="mc-pair"><div><label class="f-lab" for="sc-val">A usual job</label><div class="money"><span aria-hidden="true">$</span><input id="sc-val" type="text" inputmode="decimal" autocomplete="off" value="{job}"></div></div>
<div><label class="f-lab" for="sc-margin">What you keep from it<span class="vh">, in percent</span></label><div class="money"><input id="sc-margin" type="text" inputmode="decimal" autocomplete="off" value="{keep}"><span aria-hidden="true">%</span></div></div></div>
<div class="mc-outs" aria-live="polite"><p id="sc-miss"><b>{missed}</b> calls a month could be going unanswered right now.</p><p id="sc-jobs"><b>1</b> job a month covers {F.PLAN_LABEL}.</p></div>
<p class="small">Uses the {MISSED_SHARE}% above, which is US data. Napkin math, not a promise.</p>
<p class="small">{FROM} No setup fee. No contract.</p></form>
</div></section>'''

    you = K.split(
        "What changes <em>for you</em>",
        K.names([("New callers hear from you anyway.", "Even at 2 a.m."),
                 ("You call back ready.", "You know what they need and where."),
                 ("You're not checking all day.", "Your phone tells you when somebody needs you.")])
        + f'<p class="fa-links">{K.link("Read: how to stop losing jobs to missed calls", "blog/stop-losing-jobs-to-missed-calls.html")}{K.link("Answering service vs text-back", "compare/answering-service-vs-missed-call-text-back.html")}</p>',
        K.photo("site/trade-electrical", pos="30% 50%"), cls="fa-tall")

    last = K.close("See what your callers <em>would get.</em>", f"Book a free demo and we'll show you on the screen. It's in both plans: {F.PLAN_LABEL} is {F.MONTHLY_LINE}, {F.SOLO_LABEL} is {F.SOLO_MONTHLY_LINE}.",
                   "missed-close", img="electrician", more=K.FAQ_LINK)

    K.write(page, K.with_name("Missed Call Text-Back for Contractors"),
            f"Can't pick up? New callers get a text from your business asking what they need, and their answer comes to your phone. {FROM}",
            "\n".join(["", top, how, who, flood, inbox, numbers, you, K.questions(Q, tone="grey"), last, ""]),
            ld=services(page, "Missed call text-back for trades"), faq=Q, crumbs=[("Missed-call text-back", page)], scripts=CALC)


# ---------------------------------------------------------------- quote follow-ups

TEXTS = (  # the app's own three, word for word (packages/core/src/templates.ts)
    f"Hi {IVY}, {OWNER} from {SHOP} here. Just making sure you got the quote. Any questions I can answer?",
    f"Hi {IVY}, {SHOP} here, following up on your quote. Happy to adjust anything or find a time that works for you.",
    f"Hi {IVY}, last check-in on your quote from {SHOP}. If you went another way, no worries. Just reply if you'd still like to get it booked.")
OPEN_QUOTES = ((E["customer"], E["job"], E["total_without_valve"], True), ("James Carter", "Main drain repair", 340000, False),
               ("Emily Roberts", "Water heater swap", 210000, False), ("Michael Thompson", "Whole-house repipe", 420000, True))
OPEN_TOTAL = F.cents(sum(q[2] for q in OPEN_QUOTES))


def follow_up() -> None:
    page = "features/lead-follow-up"
    Q = [("How does the estimate follow-up work?", "You send the quote the way you do now, then tell us who it's for, the job and the amount. Friendly texts go in your name 2, 5 and 10 days later, and they stop as soon as your customer answers.", ""),
         ("Can I change the words?", "Yes. Tell us how you'd say it, and we change them for you.", ""),
         ("What if the customer replies?", "You're told on your phone, and the follow-ups stop for that quote. Nobody gets a reminder after they've answered.", ""),
         ("I already have something I quote with. Is that a problem?", "No. Keep quoting the way you do now. When a quote goes out, tell us who it's for, the job and the amount, and the follow-ups go from there. On NPS Solo you write the quote on your phone, they approve it online, and there's nothing to add: it's already followed up.", ""),
         ("Will it send too many messages?", "No. Three follow-ups at most for each quote, and they stop when your customer answers.", ""),
         ("What if I only have an email for them?", "The follow-ups go by text, so they need a mobile number. Without one, the quote stays on your list so you can call.", "")]

    top = K.page_top(
        "You did the estimate. <em>Don't let it go quiet.</em>",
        "You drove there, you priced it, and then nothing. Your customer gets a friendly text in your name, up to three times over 10 days.",
        kind="Estimate follow-up", points=["<span>Three follow-ups at most</span>", "In words that sound like you", "They stop when your customer answers"],
        photo="site/hvac", pos="46% 50%", label=E["label"],
        pic=K.phone("lead-follow-up-phone", f"The app two days after the quote: the follow-up text to {E['customer']}, their answer, and {OWNER}'s reply"),
        **top_acts("follow-top"))

    sent = sum(q[3] for q in OPEN_QUOTES)
    quiet = (
        '<section class="sec gold" aria-labelledby="h-out"><div class="wrap"><div class="fu-out"><h2 id="h-out">How many quotes are sitting out there right now?</h2>'
        '<p class="lede">You meant to call them Thursday. Then Thursday happened.</p></div>'
        f'<ul class="fu-nums"><li><b>{OPEN_TOTAL}</b><span>still out there</span></li><li><b>{len(OPEN_QUOTES)}</b><span>customers thinking it over</span></li><li><b>{sent}</b><span>of them already followed up</span></li></ul>'
        f'<p class="small">{E["label"]}</p></div></section>')

    how = K.section(
        'The <span class="nb">follow-up</span> happens. Even when you forget.',
        '<ol class="fu-days">' + "".join(
            f'<li><p class="fu-day">Day <b>{d}</b></p><p class="msg me">{t}</p></li>' for d, t in zip(F.FOLLOWUP_DAYS, TEXTS)) + f'</ol><p class="small fine">{E["label"]}</p>',
        lede="Send the quote the way you do now, by email, on paper, from any app. Then tell us who the quote is for, the job and the amount. The follow-ups go around 10 in the morning, 2, 5 and 10 days later.",
        id="how-it-works", tone="grey")

    rows = "".join(
        f'<li><div><b>{n}</b><span>{j}</span></div><div><b>{F.cents(a)}</b><span class="app-tag{"" if s else " n"}">{"Follow-up sent" if s else "Waiting"}</span></div></li>' for n, j, a, s in OPEN_QUOTES)
    every = K.split(
        "See every open quote, <em>and what they add up to</em>",
        '<p class="lede">One list, one total. Tap won or lost, and the follow-ups stop.</p>',
        f'<figure class="fu-list-wrap"><div class="app app-card fu-list"><p class="fu-head"><span>{len(OPEN_QUOTES)} open quotes</span><b>{OPEN_TOTAL}</b></p><ul>{rows}</ul></div>'
        f'<div class="fu-toast">{K.OKAY}<p><b>Follow-up sent to {E["customer"]}</b>just now</p></div><figcaption class="small">{E["label"]}</figcaption></figure>', tone="dark")

    stop = K.split(
        "Three follow-ups at most, <em>then they stop</em>",
        K.names([("They go out for you.", "In your name, 2, 5 and 10 days after you send the quote."),
                 ("Nobody gets pestered.", "Never at night, on Sundays or on holidays."),
                 ("You can hold one back.", "Pause a quote's follow-ups, or move the next one.")]),
        K.photo("site/trade-roofing", pos="40% 50%"), flip=True, cls="fa-tall")

    solo = K.split(
        "Write the quote here too",
        '<p class="lede">On Solo you price the job on your phone, send it, and your customer says yes on theirs. An estimate you send from here is already in the follow-ups, so there\'s nothing to add by hand.</p>'
        + K.link("See how they say yes", "features/estimates.html"),
        K.shot("est-approve", f"The button on the customer's phone that says Approve version 1, {F.cents(E['total'])}", "scr") + f'<p class="small">{E["label"]}</p>',
        tag=K.SOLO, tone="grey", cls="fu-solo")

    last = K.close('You did the hard part. <em>The <span class="nb">follow-up</span> goes out for you.</em>', f"It's in both plans. {BOTH} Book a free demo and we'll show you.",
                   "follow-close", img="contractor", more=K.FAQ_LINK)

    K.write(page, K.with_name("Estimate Follow-Up for Contractors"),
            f"You send the quote. Your customer gets a friendly text in your name 2, 5 and 10 days later. It stops when they answer. {FROM}",
            "\n".join(["", top, quiet, how, every, stop, solo, K.questions(Q), last, ""]),
            ld=services(page, "Quote follow-up for trades"), faq=Q, crumbs=[("Quote follow-ups", page)])


# ---------------------------------------------------------------- Google reviews


def reviews() -> None:
    page = "features/review-automation"
    Q = [("Do customers have to leave a review?", "No. They get the text, and it's up to them.", ""),
         ("What if they forget?", "Two friendly reminders, after 3 and 7 days, unless they've opened the link. Then we leave them alone.", ""),
         ("What about my past customers?", "Bring your list with you, and you can send any of them the same text.", ""),
         ("Will the same customer get asked every time?", "No. One request in 30 days at most, and none for about six months after they've opened your link.", ""),
         ("Do I see who left a review?", "You see who opened your link and how many reviews you have. Google doesn't tell us who wrote which.", ""),
         *K.qa_items("legal", "setup")]
    ask = f"Hi {IVY}, thanks for choosing {SHOP}! If you have 30 seconds, a quick Google review would really help a small local business: <u>your Google review link</u> Anything not right? Reply here and I'll fix it."

    top = K.page_top(
        "Get the Google review <em>without the awkward ask.</em>",
        "You did good work and they said so at the door. Tap \"Job done\", and later that day, or the next texting day if it's late, they get a text with your Google link.",
        kind="Google review requests", points=["One tap from you", "One tap for them", "Two reminders at most"], label=E["label"],
        pic='<div class="rv-top"><img src="img/site/trade-landscaping.webp" alt="" width="552" height="345">'
            + K.phone("review-phone", f"The app after the job: job done, and the text to {E['customer']} asking for a Google review") + "</div>",
        **top_acts("review-top"))

    why = K.split(
        "People look you up <em>before they call</em>",
        '<p class="lede">A few recent reviews say more than anything on your truck. Most owners mean to ask, and forget.</p>'
        + K.names([("You don't have to remember.", "Tap \"Job done\" and the text goes."),
                   ("You don't have to ask to their face.", "They do it later, when they have a minute."),
                   ("You don't have to search for the link.", "It's already in the text.")]),
        K.photo("site/trade-painting", pos="40% 50%"), id="why", cls="fa-tall")

    how = K.section("How it goes", '<div class="tiles rv-tiles">' + "".join([
        K.tile("You finish.", 'Tap "Job done".', tone="gold", cls="rv-done", fig=K.shot("review-done", "The Job done button in the app, above the message box", "scr")),
        K.tile("They get a text,", "about an hour later, or the next texting day if it's late.", cls="rv-text white", fig=f'<figure class="thread"><p class="msg me">{ask}</p></figure>'),
        K.tile("Two reminders at most.", "After 3 and 7 days, unless they've opened the link.", tone="ink", cls="rv-two", fig='<p class="rv-37" aria-hidden="true"><b>3</b><b>7</b> days</p>'),
        K.tile("Everybody gets the same text.", "We don't hide unhappy customers, and Google doesn't allow it. If something isn't right, they can write back to you.", cls="rv-same",
               fig=K.shot("review-opened", f"{E['customer']} in the list of requests, marked Link opened", "scr")),
    ]) + f'</div><p class="small fine">{E["label"]}.</p>', lede="One tap from you. We do the rest.", id="how-it-works", tone="grey")

    past = ('<section class="sec dark rv-past" aria-labelledby="h-past"><div class="wrap"><h2 id="h-past">Have customers <em>from before?</em></h2><div>'
            '<p class="lede">Pick any one of them and send the same text.</p>'
            + K.link("Why a business doesn't show up on Google Maps", "blog/why-isnt-my-business-on-google-maps.html") + "</div></div></section>")

    last = K.close("Give the next customer <em>something good to read.</em>",
                   f"One tap when the job's done, and your customer has your Google link. It's in both plans: {F.PLAN_LABEL} is {F.MONTHLY_LINE}, {F.SOLO_LABEL} is {F.SOLO_MONTHLY_LINE}.",
                   "review-close", img="hvac", more=K.FAQ_LINK)

    K.write(page, K.with_name("Google Review Requests for Contractors"),
            f"Finish the job, tap once, and your customer gets a friendly text with your Google link. Two reminders at most. {FROM}",
            "\n".join(["", top, why, how, past, K.questions(Q), last, ""]),
            ld=services(page, "Google review requests for trades"), faq=Q, crumbs=[("Google review requests", page)])


# ---------------------------------------------------------------- the website

# Three example websites, drawn in html with the owner's trade pictures. The old example pictures are out: they were made by
# a picture tool and showed made-up reviews, guarantees and phone numbers.
SITES = {
    "plumbing": (E["plumbing"], "Plumbing in Sherwood Park.", "Leaks, water heaters, drains and bathrooms.", ("Leaks", "Water heaters", "Drains", "Bathrooms"), "trade-plumbing", "copperlark.example"),
    "hvac": (E["hvac"], "Heating and cooling in St.&nbsp;Albert.", "Furnaces, air conditioners and gas lines.", ("Furnaces", "Air conditioners", "Gas lines"), "trade-hvac", "copperlark-heating.example"),
    "electrical": (E["electrical"], "Electrical work in Leduc.", "Panels, lights, plugs and EV chargers.", ("Panels", "Lights", "EV chargers"), "trade-electrical", "copperlark-electric.example"),
}


def mini(kind: str, phone: bool = False) -> str:
    """One example website: a browser window, or the same site on a phone."""
    name, head, line, jobs, img, address = SITES[kind]
    page = (f'<div class="ws ws-{kind}"><p class="ws-nav"><b>{name}</b>' + ("" if phone else "<span>Services</span><span>Areas</span><span>Contact</span>") + "</p>"
            f'<div class="ws-hero"><div><strong>{head}</strong><p>{line}</p><i>Ask for a price</i><i class="ws-call">Call</i></div><img src="img/site/{img}.webp" alt="" loading="lazy"></div>'
            f'<ul>{"".join(f"<li>{j}</li>" for j in jobs)}</ul></div>')
    if phone:
        return f'<div class="phone ws-phone">{K.BAR}{page}</div>'
    return f'<div class="browser"><div class="browser-bar"><i>{address}</i></div>{page}</div>'


def example(kind: str, trade: str, cls: str = "") -> str:
    return f'<figure class="ws-fig{" " + cls if cls else ""}"><div role="img" aria-label="Example website for a made-up {trade} business">{mini(kind)}</div></figure>'


def website() -> None:
    page = "features/website"
    MAPS = '<a href="blog/why-isnt-my-business-on-google-maps.html">Here\'s why a business doesn\'t show up on Google Maps.</a>'
    Q = [("Do you do SEO?", f"Every website we build says what you do, where you work and how to reach you, so people and Google can tell. We don't promise where you'll show up: nobody honest can. For the map, your Google listing matters most. {MAPS}", ""),
         ("What if I already have a website?", K.qa_items("website")[0][1], ""),
         ("Do I own my website?", "Your web address and everything you give us (logo, photos, words) are yours. The website's design and hosting come with your plan, which is how there's no setup fee. If you leave, you keep your web address and your content, and the website itself comes down when your plan ends.", ""),
         ("What happens to it if I leave?", "It comes down when your plan ends. You keep your web address and the words and photos you gave us.", ""),
         ("Can I get only the website?", "Not on its own. It comes with NPS Essentials or NPS Solo.", ""),
         *K.qa_items("setup", "support")]

    top = K.page_top(
        "We build your website. <em>You don't have to touch it.</em>",
        "It says what you do, where, and how to reach you. We build it with you and look after it, and when somebody fills in the form, it's on your phone.",
        kind="Websites for trades", points=["Built by our team, with you", "Looked after while you're with us", "In both plans"], label=E["label_business"],
        pic=f'<div class="web-top" role="img" aria-label="An example website for a made-up plumbing business, on a computer and on a phone">{mini("plumbing")}{mini("plumbing", phone=True)}</div>',
        **top_acts("website-top"))

    phone = K.split(
        "When did you last <em>look at yours on a phone?</em>",
        '<p class="lede">That\'s where your customers look at it. Three things matter.</p>'
        + K.names([("Does it load fast on a phone?", "Nobody waits for a slow page."),
                   ("Can they reach you in one tap?", "Click-to-call, a short form and your number on every page. No digging."),
                   ("Does it say what you do, and where?", "Your services and your towns, in plain words.")]),
        f'<div class="web-phones" role="img" aria-label="Two example websites on phones, for a made-up electrical and a made-up heating business">{mini("electrical", phone=True)}{mini("hvac", phone=True)}</div>'
        f'<p class="small">{E["label_business"]}</p>', id="problem", cls="web-look")

    designs = K.section(
        "Example websites",
        '<div class="web-sites">' + example("plumbing", "plumbing", "web-big") + example("hvac", "heating") + example("electrical", "electrical") + "</div>",
        lede="These are our own example designs, not customers' websites.", id="designs", tone="grey")

    steps = K.section(
        "Four steps. <em>We do three of them.</em>",
        '<ol class="web-steps">' + "".join(f'<li><i aria-hidden="true">{n}</i><h3>{a}</h3><p>{b}</p></li>' for n, (a, b) in enumerate([
            ("Tell us about your business", "After you sign up, you send us your services, the area you serve, your logo and photos."),
            ("We build it with you", "Built by hand around your trade and your brand."),
            ("You review, we adjust", "We walk you through it and make your changes before anything goes live."),
            ("It goes live, and we look after it", "We host it, keep it working and make reasonable changes you ask for while you're subscribed.")], 1)) + "</ol>",
        lede="No technical work on your side. You tell us about the business; we do the rest.", id="how-it-works", tone="dark")

    comes = K.section("What comes with it", '<div class="tiles web-tiles">' + "".join([
        K.tile("They call or write in one tap.", "Messages come to your phone, and they get a text saying you got it.", tone="gold", cls="web-t-msg",
               fig=K.bubbles([("when", "They fill in your form at 9:40 PM"),
                              ("me", f"Hi {IVY}, it's {SHOP}. We got your message and we'll text you back here. If it can't wait, call <span class=\"nb\">(780) 555-0121</span>.")], E["label"])),
        f'<article class="tile pic web-t-photo"><img class="bg" src="img/site/trade-carpentry.webp" alt="" loading="lazy"><div class="t"><h3>Your own photos.</h3><p>The job you\'re proud of, where people can see it.</p></div></article>',
        K.tile("We keep it running.", "Nothing for you to install or update.", cls="web-t-s"),
        K.tile("Your trade and your towns.", "So people know you do the work, and that you come to them.", cls="web-t-s"),
        K.tile("Built for your business", "Built by hand around your brand and your trade, with you.", cls="web-t-s"),
        K.tile("Changes when you ask", "We make reasonable changes you ask for while you're subscribed.", cls="web-t-s"),
    ]) + f'</div><p class="web-price"><b>Your website comes with both plans.</b> {BOTH} No setup fee for the website on either.</p>{K.link(F.COMPARE_LABEL, F.PRICING_URL)}', tag=K.IN, id="included", tone="grey", cls="web-in")

    last = K.close("Tell us about the business. <em>We'll build the website.</em>", f"Book a free demo and see a few examples for your trade. It's in both plans, from {F.MONTHLY_LINE}.",
                   "website-close", img="contractor", more=K.FAQ_LINK)

    K.write(page, K.with_name("Websites for Trades, Built and Looked After"),
            f"We build your website and look after it. It says what you do, where, and how to reach you, and inquiries come to your phone. {FROM}",
            "\n".join(["", top, phone, designs, steps, comes, K.questions(Q), last, ""]),
            ld=services(page, "Website design and hosting for trades"), faq=Q, crumbs=[("Managed website", page)])


def build():
    missed_calls()
    follow_up()
    reviews()
    website()
