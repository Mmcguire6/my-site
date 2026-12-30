# -*- coding: utf-8 -*-
"""features/website: the website in NPS Complete, shown with our own finished example sites.

The pictures are real pages we built (Documents/GHL/demos), photographed by D:/np-wt/setup/website/shots/web-mock/sites.mjs,
which leaves out their made-up ratings and review quotes. Sell the vacation: no caveats here (Terms has them).
"""
import kit as K

F, E = K.F, K.E
PAGE = "features/website"
SITES = [  # picture, trade, what it's like, colour behind it
    ("heat", "Heating and cooling", "Warm, friendly and easy to call.", "#0f4f8d"),
    ("bolt", "Plumbing", "Bright, bold and hard to miss.", "#0b2fb0"),
    ("land", "Landscaping", "Lets the finished yards do the talking.", "#1d3a2b"),
    ("navy", "Plumbing", "Clean, solid and straight to the point.", "#0a1c36"),
]


def frame(k: str, trade: str, look: str, colour: str) -> str:
    return (f'<li style="--c:{colour}"><div class="wsite" tabindex="0" role="img" aria-label="An example {trade.lower()} website we built, on a computer and on a phone">'
            f'<div class="wsite-win"><img src="img/site/web-{k}.webp" alt="" loading="lazy"></div><div class="wsite-ph"><img src="img/site/web-{k}-phone.webp" alt="" loading="lazy"></div></div>'
            f'<h3>{trade}</h3><p>{look}</p></li>')


def build() -> None:
    service = [K.service("complete", PAGE, service_type="Website design and hosting for trades")]
    Q = [*K.qa_items("have_website"),
         ("Will people find me on Google?", 'Every website we build says what you do and where you work, so people and Google can tell. For the map, your Google listing matters most. <a href="blog/why-isnt-my-business-on-google-maps.html">Here\'s how to get it right.</a>', ""),
         ("Is my web address mine?", "Yes. Your web address, your logo, your photos and your words are always yours. The design and hosting are part of your plan, so the website itself comes down if you leave.", ""),
         ("Can I get only the website?", f"It comes with NPS Complete, {F.COMPLETE['monthly_line']}. You also get everything in NPS Solo: the business number, your quotes, your calendar and your invoices.", ""),
         ("Can I start on a smaller plan and add the website later?", f"Yes. Start on NPS Lite or NPS Solo and move up to NPS Complete when you're ready. {F.WEBSITE_START}", ""),
         *K.qa_items("setup")]

    top = f'''<section class="sub web-hero"><div class="wrap sub-in"><div class="sub-txt"><!--crumbs--><p class="kind">Your website, built and managed for you</p><h1>A website you'll be <em>proud to put on your truck.</em></h1><p class="lede">We design it, build it and look after it. When someone asks for a quote, it lands on your phone.</p><div class="acts">{K.trial("website-top")}{K.demo("website-top")}</div>{K.small_print()}<p class="who-plan">In NPS Complete, from Northern Peak Systems (NPS)</p></div><figure class="web-lap"><img src="img/site/web-top.webp" alt="A heating company's website on a laptop and on a phone" fetchpriority="high"></figure></div></section>'''

    show = K.section("Pick a look. <em>We'll make it yours.</em>", f'<ul class="wsites">{"".join(frame(*s) for s in SITES)}</ul><p class="small">Example websites, designed and built by our team.</p>',
                     lede="Your name, your colours, your photos, your towns.", id="designs", tone="grey")

    phones = "".join(f'<li><img src="img/site/web-{k}-phone.webp" alt="" loading="lazy"></li>' for k in ("land", "heat", "bolt", "navy"))
    phone = f'''<section class="web-hand" aria-labelledby="h-hand"><div class="wrap"><div><h2 id="h-hand">They're looking you up on their phone. Look like the pro you are.</h2><ul class="web-three"><li><b>It opens fast.</b><span>They're reading about you, not waiting.</span></li><li><b>One tap to call.</b><span>Your number is always under their thumb.</span></li><li><b>They see your work.</b><span>Your best jobs, up front.</span></li></ul></div></div><ul class="web-fan" aria-hidden="true">{phones}</ul></section>'''

    lands = K.split("They ask for a quote. <em>It's on your phone.</em>",
                    '<p class="lede">No inbox to check at night. Their request lands in NPS beside your calls and texts, and they hear back right away.</p>' + K.link("See what else lands there", "features/missed-call-text-back.html"),
                    K.photo("site/crew-van", over=K.bubbles([("when", "Ivy fills in your form at 9:40 PM"), ("me", f'Hi Ivy, it\'s {E["plumbing"]}. We got your message and we\'ll text you back here.')]), pos="30% 40%"), id="requests", cls="web-lands")

    steps = K.section("You do the work you're good at. <em>We'll do this part.</em>",
                      K.steps([("Tell us about your business.", "What you do, where you go, and a few photos of work you're proud of."),
                               ("See your new website.", "We walk you through it and change what you'd like changed."),
                               ("Say yes, and it's live.", "We keep it running and up to date from there. Need something changed? Just tell us.")]),
                      id="how-it-works", tone="dark", cls="web-how")

    whole = K.split("The website is only <em>part of it.</em>",
                    f'<p class="lede">NPS Complete is {F.COMPLETE["monthly_line"]}, and it takes the rest of the office off your plate too.</p>' + K.names([
                        ("The calls you miss", "New callers get a text back, and you see what they need before you call."),
                        ("Your quotes, visits and invoices", "Done from your phone before you leave the driveway."),
                        ("The setup", "Our team does it with you, from your business number to your first quote.")])
                    + f'<div class="acts"><a class="btn btn-ink" href="complete.html">See NPS Complete</a></div>',
                    K.pair("site/trade-electrical", K.phone("app-inbox", "The inbox in the NPS app, with calls and texts from customers in one list", lazy=True), "40% 50%"), id="complete", tone="grey", cls="web-whole")

    last = K.close("Let's build yours", f"It's included with NPS Complete, {F.COMPLETE['monthly_line']}. Want to see one for your trade first? Book a free demo.", "website-close", img="hero-van-m", more=K.link(F.COMPARE_LABEL, F.PRICING_URL))

    K.write(PAGE, K.with_name("Websites for Trades, Built and Managed"),
            f"A website you'll be proud to put on your truck. We design it, build it and look after it, and quote requests land on your phone. In NPS Complete, {F.COMPLETE['monthly_line']}.",
            "\n".join(["", top, show, phone, lands, steps, whole, K.questions(Q), last, ""]), ld=service, faq=Q, crumbs=[("Managed website", PAGE)])
