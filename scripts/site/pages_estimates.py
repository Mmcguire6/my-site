# -*- coding: utf-8 -*-
"""features/estimates.html, the model feature page. Estimates are in every plan: by email on NPS Lite, by text too from NPS Solo."""
import kit as K
from pages_home import mail

F, E = K.F, K.E
PAGE = "features/estimates"


def build():
    here = [("Everything NPS does", "features/"), ("Estimates and online approvals", PAGE)]
    Q = [*K.qa_items("deposit"),
         ("Do my customers need an account or an app?", "No. The estimate opens from a link.", ""),
         ("Can I send it by text?", "Yes, with NPS Solo or NPS Complete. Every plan sends it by email.", ""),
         ("Do I have to build the price list?", "You add your prices once, and new lines as you go. Plumbers get a starter list: just put in your own prices.", "price-book"),
         ("How do I know they said yes?", "It's on your first screen, ready to book.", ""),
         ("What if they want something changed?", 'They tap "Ask for changes" and tell you what. You change it when it suits you, and they see the new one when you send it.', ""),
         ("Can I add photos?", "Yes, photos and PDFs. You pick which ones your customer sees.", ""),
         ("Can they pay the deposit by card?", "It comes straight to you, by e-transfer, cash or cheque. There's no card payment.", "")]
    before, after = F.cents(E["total_without_valve"]), F.cents(E["total"])

    top = K.page_top(
        "Price it there. <em>They say yes on their phone.</em>",
        "Build the estimate from your own price list and send it before you leave the driveway. Your customer opens it, picks the extras they want and approves it.",
        kind="Online estimates for trades", plan="every", points=["From your own price list", "Nothing for them to sign up for", "Their yes, on your first screen"],
        acts=K.trial("estimates-top") + K.demo("estimates-top"), small=F.TRIAL_SMALL, photo="site/hvac", pos="46% 50%",
        pic=K.phone("est-phone", f"The estimate on the customer's phone: a basement bathroom rough-in with the backwater valve ticked, {after} in total, and a button to approve it"))

    opens = K.split(
        "It opens <em>with your name on it</em>",
        '<p class="lede">You price it standing there, while you still remember the job. They get it by email, and by text too with NPS Solo. One tap and they\'re reading your price.</p>',
        K.photo("site/trade-plumbing", over=f'<figure class="est-mail">{K.shot("lite-mail-estimate", f"The email Ivy gets from {E["plumbing"]}: Your estimate is ready, {before}, with a button to view it")}</figure>', pos="60% 50%"), id="how-it-works")

    sees = K.section("What your customer sees", '<div class="tiles est-tiles">' + "".join([
        K.tile("A clear price, from you", "Your lines, the tax and the total.", cls="est-t-doc",
               fig=K.shot("est-lines", f"The estimate from {E['plumbing']}: rough-in $3,180.00, plumbing permit $375.00, an optional backwater valve, GST $177.75, total {before}", "scr")),
        K.tile("The extras, if they want them", "They tick what they'd like and watch the total change.", tone="gold", cls="est-t-extras",
               fig='<div class="est-pair">' + K.shot("est-without", f"The backwater valve, $645.00, not ticked: the total is {before}", "scr") + K.shot("est-with", f"The backwater valve ticked: the total is {after}", "scr") + "</div>"),
        K.tile("One button to say yes", "They type their name and tap Approve. Or they ask for a change.", tone="ink", cls="est-t-yes",
               fig='<div class="est-say">' + K.shot("est-yes-button", f"The button that says Approve version 1, {after}") + K.shot("est-ask", "The buttons Ask for changes and Decline") + "</div>"),
        K.tile("Photos of the job, right on it", "They see what you saw.", cls="est-t-photos pic",
               fig='<figure class="bg"><img src="img/site/card-calls.webp" alt="" loading="lazy" style="object-position:40% 50%"></figure>'),
    ]) + "</div>", tone="grey")

    twice = K.section("Nothing typed twice", K.pic_steps([
        (K.shot("est-job", "The job in the app: Basement bathroom rough-in, JOB-0025, Ivy Chen, $4,410.00"), "Their yes becomes the job.", ""),
        (K.shot("app-invoice", "Invoice INV-0023 for Ivy Chen, with a Send invoice button"), "The job becomes the invoice.", "")]),
        lede="What you priced is what you bill, plus anything you added on site.")

    deposit = K.split(
        "Ask for the deposit <em>up front</em>",
        K.prose("Where your province allows it, put a deposit on the estimate. They see how much it is and how to send it. No awkward talk in the driveway."),
        f'<ul class="est-ways">{"".join(f"<li>{K.CHECK}{w}</li>" for w in ("E-transfer", "Cheque", "Cash"))}</ul>', tone="dark", cls="est-deposit", id="deposit")

    drive = ('<section class="sec grey" aria-labelledby="h-drive"><div class="wrap"><h2 id="h-drive">Made for <em>the front seat of a truck</em></h2><div class="also-grid est-drive">'
             + K.also([("Your prices, ready to pick", "Put them in once. After that it's a tap."),
                       ("Did this job before?", "Copy that estimate and change what's different."),
                       ("Your logo at the top", "And your tax number, so the tax adds itself up."),
                       ("Photos and files go with it", "You pick which ones your customer sees.")])
             + K.photo("site/trade-electrical", pos="40% 50%") + "</div></div></section>")

    quiet = K.split(
        "If they go quiet",
        '<p class="lede">NPS checks in, so you don\'t have to chase. Once by email with NPS Lite, up to three times by text or email with NPS Solo.</p>' + K.link("Quote follow-ups", "features/lead-follow-up.html"),
        K.photo("site/card-follow", over=mail(f'Hi Ivy, Mike from {E["plumbing"]} here. Just making sure you got the quote. Any questions I can answer?'), pos="50% 0"),
        cls="pp-follow pp-request")

    last = K.close("Think of the last job you priced. <em>We'll do it here.</em>",
                   f"Bring it to a free 15-minute demo and see what your customer would have seen. Estimates are in every plan, from {F.LITE['monthly_line']}.",
                   "estimates-close", img="trade-carpentry", more=K.FAQ_LINK)

    K.write(PAGE, K.with_name("Online Estimates for Plumbers & Trades"),
            f"Price the job on your phone before you leave. Your customer opens it, adds the extras they want and says yes. In every plan, from {F.LITE['monthly_line']}.",
            "\n".join(["", top, opens, sees, twice, deposit, drive, quiet, K.questions(Q, tone="grey"), last, ""]),
            ld=[K.service(p, PAGE, service_type="Online estimates for trades") for p in F.SOLD_PLANS], faq=Q, crumbs=here)
