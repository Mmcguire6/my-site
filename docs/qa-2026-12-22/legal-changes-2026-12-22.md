# What changed in the Terms of Service and Privacy Policy (version 2.0 to 2.1, 2026-12-22)

Only the changes since the version 2.0 draft you read. Everything not listed here is word for word the same. Both
pages are on the `essentials-launch` branch in `my-site-essentials` (terms.html, privacy.html); nothing is published.

Why they changed:
- **Your final business-number decision** (`northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md`): a dedicated
  local number comes with the subscription, the customer keeps their existing number, no porting, no ownership, no
  30 days of forwarding after the plan ends. Section 9 is now your text, word for word.
- **Reminders to past customers are off public pricing**, so the Terms and Privacy Policy no longer describe them as
  part of NPS Essentials.
- **Quote follow-ups are described as the app sends them**: up to three texts over 10 days.
- **The saved card is removed if a customer cancels before their line goes live.**

Pricing, the 14 days, plan structure, refunds, liability, data export and every retention period are unchanged.

---

## Terms of Service

### Version line (top of the page and the note at the bottom)

- Before: "Version 2.0 · Last updated December 22, 2026" and "Version 2.0, December 22, 2026."
- After: "Version 2.1 · Last updated December 22, 2026" and "Version 2.1, December 22, 2026."

### Plain-English summary

**Cancel any time** (one clause added, about the saved card)
- Before: "Your plan runs to the end of the period you've paid for, then stops. Cancel before your 14 days end and you pay nothing. ..."
- After: "Your plan runs to the end of the period you've paid for, then stops. Cancel before your line goes live and we remove the card you saved; cancel before your 14 days end and you pay nothing. ..."

**The business number** (replaced)
- Before: "**Your business number stays with us.** For 30 days after your plan ends, its calls forward to your cell, then we release it. It can't be moved to another provider."
- After: "**Your business number:** NPS Essentials includes a dedicated local business number for calls and texts. Any number you already have stays with your current provider. Access to the business number ends when your subscription ends (section 9)."

In plain English: no more "stays with us", no 30 days of forwarding, nothing about moving the number. It points to
section 9 for the detail.

### Section 2, What NPS Essentials includes

- Removed from the list: "Past customers reminded to book again".
- Before: "A new local number for your business"
- After: "A dedicated local business number for calls and texts"
- Added after the list, a new paragraph: "**Quote follow-ups.** When you send a quote, the customer gets up to three follow-up texts over 10 days, and they stop as soon as the customer replies, or when you mark the quote won or lost."

In plain English: the list now has 10 lines, and the follow-ups are described exactly as the app sends them
(days 2, 5 and 10; they stop on a reply, or when the quote is marked won or lost).

### Section 3, Signing up

- Before: "A setup list then takes you through the rest: your business details, your new number and your website. We set up your line with you, and test it before it goes live."
- After: "A setup list then takes you through the rest: your business details, your business number and your website. If you'd like missed calls on a number you already have to get a text back too, we can help you forward them to your business number, where your phone company supports it. We set up your line with you, and test it before it goes live."

In plain English: the optional forwarding help from your decision (point 4), with "where your phone company supports
it" so it isn't a promise for every phone.

### Section 5, Your 14 days

- Before: "Your office line goes live on the day we switch your new number on for your customers, ..."
- After: "Your office line goes live on the day we switch your business number on for your customers, ..."

(The bullet "Cancel before your line goes live and nothing is ever charged, and we'll remove the card you saved." was
already there in 2.0 and is unchanged.)

### Section 6, Renewals and failed payments

- Before: "after 14 days, follow-ups, review requests and reminders to past customers pause until it's fixed. Calls and texts still come in;"
- After: "after 14 days, quote follow-ups and review requests pause until it's fixed. Calls and texts still come in;"

### Section 7, Cancelling

- Before: "**Before your line goes live:** reply to any of our emails, or email matt@northernpeaksystems.ca. Nothing is charged."
- After: "**Before your line goes live:** reply to any of our emails, or email matt@northernpeaksystems.ca. Nothing is charged, and we remove the card you saved."

When your plan ends:
- Before: "follow-ups, review requests and reminders stop, and messages can no longer be sent from your account;"
- After: "quote follow-ups and review requests stop, and messages can no longer be sent from your account;"
- Before: "calls to your business number forward to your cell for 30 days (section 9);"
- After: "your access to your business number ends, and calls and texts to it no longer reach you through NPS Essentials (section 9);"

In plain English: the 30-day forwarding promise is gone; phone and text service stop with the plan.

### Section 9, Your business number (replaced with your text, word for word)

Before (version 2.0):

> NPS Essentials comes with a new local number for your business. We provide it through our phone provider, and it
> stays with Northern Peak Systems: you can use it for your business while you're subscribed, but it isn't yours to
> keep or move.
> - **Your own number keeps working.** Any number you already have stays with your phone company. We don't take it over.
> - **When your plan ends,** calls to the business number forward to your cell for 30 days, so customers who call it
>   still reach you. After that we release the number, and the phone company may later give it to someone else.
> - **No moving it.** The business number can't be moved (ported) to another provider, during your plan or after it.
> - **Before you leave,** tell your customers your number is changing, and update it wherever you've published it.

After (version 2.1, your text):

> NPS Essentials includes a dedicated local business phone number for calling and texting. This number is provided
> as part of your subscription through our telecommunications provider.
>
> Any existing phone number you have remains with your current provider.
>
> Access to your NPS business number ends when your subscription ends, subject to applicable law and carrier
> requirements.

Notes:
- The heading is "9. Your business number", exactly your words. (This first pass kept the page's usual closing full
  stop; the verification pass at the end of this file took it off.) The three paragraphs are exactly your words,
  nothing added inside them.
- The old "Before you leave, tell your customers your number is changing" tip went with the old section. It isn't
  anywhere else in the Terms now. Say if you want it back somewhere (for example in section 7).
- The check script now fails if terms.html loses any word of these three paragraphs.

### Section 10, Your website (a heading renamed, nothing else)

- Before: "**What stays with us.** The website's design, code and hosting are part of your subscription; ..."
- After: "**What's part of the subscription.** The website's design, code and hosting are part of your subscription; ..."

In plain English: same meaning. Renamed so "stays with us" no longer appears anywhere in the Terms (it was the old
number wording, and the check script now fails on it).

### Section 11, Your customers and your messages

- Before: "NPS Essentials texts your customers for you: missed-call texts, quote follow-ups, review requests, reminders to past customers, and the messages you send from your inbox."
- After: "NPS Essentials texts your customers for you: missed-call texts, quote follow-ups, review requests, and the messages you send from your inbox."

**CASL's time limits**
- Before: "Reminders go to a past customer only within two years of their last purchase, unless they've told you they want to hear from you. Past customers with no date for their last job aren't sent reminders. Quote follow-ups go only to the person the quote is for."
- After: "Automatic texts to a past customer go out only within two years of their last purchase, unless they've told you they want to hear from you, and never when there's no date for their last job. Quote follow-ups go only to the person the quote is for."

In plain English: the same protection, without naming reminders as something the plan does.

**STOP always works**
- Before: "The first text your business sends anyone, and every reminder to a past customer, ends with "Reply STOP to opt out.""
- After: "The first text your business sends anyone ends with "Reply STOP to opt out.""

**Reasonable hours**
- Before: "Follow-ups, review requests and reminders go out between 9 a.m. and 8 p.m. your time, ..."
- After: "Quote follow-ups and review requests go out between 9 a.m. and 8 p.m. your time, ..."

**A daily limit**
- Before: "... there's a daily limit on follow-ups, review requests and reminders. ..."
- After: "... there's a daily limit on quote follow-ups and review requests. ..."

### Checked and left alone

- Section 1 (who we are, definitions), 4 (price, GST), 8 (refunds), 12 to 24, and the older-plans clause (section 17):
  nothing in them was about the number, reminders, follow-ups or the card, so they are unchanged.
- Section 14 (your data): the downloads "for at least 30 days after your plan ends" and deletion at 90 days are the
  data rules, not the number, so they stay as they were.
- Section 19 (liability): the carrier carve-out ("calls that don't connect", "outages") still fits the new section 9.

---

## Privacy Policy

### Version line (top and bottom)

- Before: "Version 2.0 · Last updated December 22, 2026" and "Version 2.0, December 22, 2026."
- After: "Version 2.1 · Last updated December 22, 2026" and "Version 2.1, December 22, 2026."

### Section 1, Who we are

- Before: "We provide NPS Essentials, which texts back missed calls, follows up on quotes, asks happy customers for Google reviews, reminds past customers to book again, and builds and looks after a website for trades businesses."
- After: "We provide NPS Essentials, which gives trades businesses a dedicated local business number for calls and texts, texts back missed calls, follows up on quotes, asks happy customers for Google reviews, and builds and looks after a website for them."

### Section 3, What we collect about you

When we invite you after a demo:
- Before: "... the area code you'd like for your new number, ..."
- After: "... the area code you'd like for your business number, ..."

Your setup list (one sentence added):
- Before: "Your setup list collects your business details: your business name, your first name, the cell your calls forward to, your hours, the services you offer, your Google business listing, and the phone you want alerts on."
- After: the same, plus "If you'd like help forwarding missed calls from a number you already have, it also records that number and its phone company."

In plain English: the setup list already asks for the existing number and carrier when someone wants forwarding help
(the app's setup step stores both), and 2.0 didn't say so.

### Section 4, What we handle for our clients

- Before: "quotes being followed up, review requests sent and whether the review link was opened, and reminders sent; and"
- After: "quotes being followed up, and review requests sent and whether the review link was opened; and"
- Before: "**Texts name the business.** The first text, and every reminder to a past customer, says how to stop. ..."
- After: "**Texts name the business.** The first text says how to stop. ..."

### Section 5, How we use it

- Before: "**To provide NPS Essentials:** set up your number, line and website, deliver texts and calls, send the follow-ups, review requests and reminders, and send your monthly report."
- After: "**To provide NPS Essentials:** set up your business number, line and website, deliver texts and calls, send the quote follow-ups and review requests, and send your monthly report."

### Checked and left alone

- Section 8 (how long we keep it): every period is unchanged, including read-only for 30 days and deletion at 90 days.
  None of them described the number, so none moved. Call records are deleted with the rest of the account's data at
  90 days, as before.
- Section 6 (providers): Twilio still provides "business numbers, calls, texts and picture messages", which fits
  "through our telecommunications provider" in Terms section 9.
- Sections 2, 7, 9 to 16: nothing about the number, reminders or follow-ups.

---

## For you to decide or confirm

1. **Section 9 and the law.** Your wording keeps "subject to applicable law and carrier requirements". The lawyer
   question in `docs/legal-sources-2026-12-22.md` (question 3) now asks whether number-portability rules give our
   customers any right we must honour.
2. **The saved card.** The Terms say "we remove the card you saved", not "automatically". On 2026-12-22 the app had no
   code that removes it, so until the app does it, it is a manual Stripe step.
3. **Phone and texts stop at the end of the plan** (sections 7 and 9). Today the app keeps the number in a 30-day
   "grace" state after cancelling; the app has to make sure nothing forwards calls to the former customer in that time.
4. **The "Before you leave" tip** from old section 9 is gone (see the section 9 notes).

---

## Verification pass (2026-12-22, night)

A second check of the built terms.html and privacy.html against your decision file, character by character for
section 9, and against the FAQ, pricing and the rest of the site.

### Terms section 9 heading (the only legal change in this pass)

- Before: "9. Your business number." (the page's usual closing full stop)
- After: "9. Your business number" (your text exactly; no full stop)

In plain English: the three paragraphs already matched your words exactly; the heading had one extra character. It now
matches too. Every other heading on the page still ends with a full stop, so this one looks slightly different. If you'd
rather it matched the others, say so and we put the full stop back. The check script now fails unless section 9 is
exactly your heading followed by your three paragraphs, with nothing added and nothing missing
(`site_facts.TERMS_NUMBER_HEADING` and `site_facts.TERMS_NUMBER_SECTION`).

### Checked and left alone

- Terms: the summary ("Access to the business number ends when your subscription ends (section 9)"), section 3 (help
  forwarding missed calls "where your phone company supports it"), section 5, section 7 ("your access to your business
  number ends ... (section 9)") and section 11 all agree with section 9. No porting, ownership, transfer, release or
  30 days of forwarding anywhere. The other "30 days" in the Terms are about the inbox after the plan ends, data
  downloads, failed payments, GST notice and notice of changes, none about the number.
- Terms section 2: "up to three follow-up texts over 10 days, and they stop as soon as the customer replies, or when you
  mark the quote won or lost" matches the app (days 2, 5 and 10; the app cancels follow-ups on a reply, on won and on
  lost).
- Privacy: nothing changed. Version 2.1 already describes the business number as "a dedicated local business number for
  calls and texts", records the existing number and its phone company only when forwarding help is wanted, and keeps
  every retention period.
- The FAQ and pricing answer to "What happens to my business number if I leave?" points to section 9 and says nothing
  that section 9 doesn't. The cancel answers ("we remove the card you saved") match sections 5 and 7.
- Outside the legal pages, the FAQ group that holds the two number questions was called "Ownership & support". It is
  now "Your account & support", so no page pairs the number with ownership (see the QA index for the other copy fixes).
