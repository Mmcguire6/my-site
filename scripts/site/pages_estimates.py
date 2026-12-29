# -*- coding: utf-8 -*-
"""features/estimates.html, the model feature page. The words: 5-copy.md section 14, with 11-build-changes.md."""
import kit as K

F, E = K.F, K.E
PAGE = "features/estimates"


def build():
    here = [("NPS Solo", "solo"), ("Estimates and online approvals", PAGE)]
    Q = [("Do my customers need an account or an app?", "No. The estimate opens from a link.", ""),
         ("Do I have to build the price list?", "Yes, it's your list with your prices. There's a starter list for plumbers. Its prices are examples, so put in your own before you use it. You can add lines as you go.", "price-book"),
         ("Is their yes a legal signature?", "They type their name and approve it, and you keep that. We don't call it a legal signature. If a job needs a signed contract, use one.", ""),
         ("Can they pay the deposit by card?", "Not through us. They send it by e-transfer, or give you cash or a cheque.", ""),
         ("What if they want something changed?", 'They tap "Ask for changes" and tell you what. You fix it and send it again.', ""),
         ("I'm on NPS Essentials. Can I still send quotes?", "Yes, the way you do now. The follow-ups go out for you. Writing them here and approving them online is on NPS Solo.", ""),
         *K.qa_items("solo_setup")]
    before, after = F.cents(E["total_without_valve"]), F.cents(E["total"])

    top = K.page_top(
        "Price it there. <em>They say yes on their phone.</em>",
        "Build the estimate from your own price list and send it before you leave the driveway. Your customer opens it, picks the extras they want and approves it.",
        kind="Online estimates for trades", plan="solo", points=["From your own price list", "Nothing for them to sign up for", "You're told when they answer"],
        acts=K.trial("estimates-top") + K.demo("estimates-top"), small=F.TRIAL_SMALL, photo="site/hvac", pos="46% 50%",
        pic=K.phone("est-phone", f"The estimate on the customer's phone: a basement bathroom rough-in with the backwater valve ticked, {after} in total, and a button to approve it"),
        label=f'{E["label"]}. Shortened.')

    email = K.split(
        'No more "did you get my email?"',
        '<p class="lede">You price it standing there, while you still remember the job. They get a link, by text or email, and it opens on their phone with your name on it.</p>',
        K.photo("site/trade-plumbing", over=K.bubbles([
            ("me", f'Hi Ivy, it\'s Mike at {E["plumbing"]}. Here\'s your estimate EST-0031 for {E["job"]}: {before}. View and approve it here: <u>link to the estimate</u>')], E["label"])))

    sees = K.section("What your customer sees", '<div class="tiles est-tiles">' + "".join([
        K.tile("A clear price, from you", "Your name, your lines, the total and the tax.", cls="est-t-doc",
               fig=K.shot("est-clear", f"The estimate from {E['plumbing']}: rough-in $3,180.00, plumbing permit $375.00, GST $177.75, total {before}", "scr")),
        K.tile("The extras, if they want them", "They tick what they'd like and watch the total change.", tone="gold", cls="est-t-extras",
               fig='<div class="est-pair">' + K.shot("est-without", f"The backwater valve, $645.00, not ticked: the total is {before}", "scr") + K.shot("est-with", f"The backwater valve ticked: the total is {after}", "scr") + "</div>"),
        K.tile("One button to say yes", "They type their name and tap Approve.", tone="ink", cls="est-t-yes",
               fig=K.shot("est-approve", f"The button that says Approve version 1, {after}", "scr")),
        K.tile("A way to ask for something else", "They can ask for a change or say no, and you hear about it.", cls="est-t-other",
               fig=K.shot("est-ask", "The buttons Ask for changes and Decline", "scr")),
    ]) + f'</div><p class="small fine">{E["label"]}. The estimate is shortened.</p>', tone="grey")

    deposit = K.split(
        "Ask for the deposit <em>up front</em>",
        K.prose("Put a deposit on the estimate. They see how much it is and how to send it: your e-transfer address, or cheque, or cash. No awkward talk in the driveway. It asks for the money; it doesn't collect it.",
                "Alberta usually asks for a prepaid contracting licence before you take money up front."),
        f'<ul class="est-ways">{"".join(f"<li>{K.CHECK}{w}</li>" for w in ("E-transfer", "Cheque", "Cash"))}</ul>', tone="dark", cls="est-deposit")

    twice = K.section("Nothing typed twice", K.pic_steps([
        (K.shot("est-yes", "Ivy Chen in the app after she says yes: $4,410, needs a date, with a Schedule button"), "Their yes becomes the job.", ""),
        (K.shot("app-invoice", "Invoice INV-0023 for Ivy Chen, with a Send invoice button"), "The job becomes the invoice.", "")]),
        lede="What you priced is what you bill, plus anything you added on site.")

    quiet = K.split(
        "If they go quiet",
        f'<p class="lede">Your customer gets a friendly text in your name, 2, 5 and 10 days after, and it stops when they answer. An estimate sent from here is already in the follow-ups: nothing to add.</p>{K.link("Quote follow-ups", "features/lead-follow-up.html")}',
        '<p class="est-days" aria-hidden="true"><b>2</b><b>5</b><b>10</b> days</p>' + K.bubbles([("when", "Day 2. Ivy hasn't answered yet."), ("me", f'Hi Ivy, Mike from {E["plumbing"]} here. Just making sure you got the quote. Any questions I can answer?')], E["label"]),
        tone="grey", cls="est-quiet")

    last = K.close("Think of the last job you priced. <em>We'll do it here.</em>",
                   f"Bring it to a free 15-minute demo and see what your customer would have seen. NPS Solo is {F.SOLO_MONTHLY_LINE}.", "estimates-close", img="contractor", more=K.FAQ_LINK)

    K.write(PAGE, K.with_name("Online Estimates for Plumbers & Trades"),
            f"Price the job on your phone before you leave. Your customer opens it, adds the extras they want and says yes. In NPS Solo, {F.SOLO_MONTHLY_LINE}.",
            "\n".join(["", top, email, sees, deposit, twice, quiet, K.questions(Q), last, ""]),
            ld=[K.service("solo", PAGE, service_type="Online estimates for trades"), K.service("essentials", PAGE)], faq=Q, crumbs=here)
