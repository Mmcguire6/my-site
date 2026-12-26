# Self-serve checkout: setup and operations

> **RETIRED 2026-12-22.** The $97 Base System / $297 Peak System self-serve checkout no longer takes orders.
> In `netlify.toml`, `/api/checkout` and `/start/*` are 302 redirects to `/book` (free demo) with `force = true`,
> so no visit, crawler or link preview opens a live Stripe Checkout session any more, and sales links already
> sent land on the demo page. `netlify/functions/checkout.js` stays in the repo as dead code behind that redirect;
> do not point anything at it again.
>
> **Still running:** `/api/stripe-webhook` (`netlify/functions/stripe-webhook.js`). The existing Base / Peak
> subscribers (including the one past-due $297 subscription) and the GoHighLevel hand-off still use it, and it
> ignores other products' prices on the same Stripe account (the app's NPS Essentials prices included). Existing
> Base and Peak subscribers keep their current terms until they move to NPS Essentials. `/api/client` and
> `/client.html` also stay for old post-checkout links.
>
> **What replaces it:** NPS Essentials (CA$147 a month or CA$1,470 a year), signed up in the NPS app at
> `https://my.northernpeaksystems.ca`, which has its own Stripe webhook endpoint and portal configuration. When
> the public sign-up opens, `/start/*` will point at `https://my.northernpeaksystems.ca/start?plan=essentials`.
> Until then, "Book a free demo" is the way in. Everything below describes the retired flow and is kept for
> reference and for operating the remaining legacy subscriptions only. Section 5's sales links no longer reach
> Checkout, and section 7's go-live checklist must not be run.

**Flow (retired):** Get Started → Stripe Checkout (server-created session, server-side price) → Stripe confirms payment →
webhook records the customer in Supabase → welcome email + team notice + GoHighLevel event → the GHL workflow sends
the setup form (and, for Peak, the app sign-in) → we build and go live.

The Client Hub (private sign-in links, setup form, uploads, progress, billing page) was retired on 2026-12-06.
`/client.html` is now only the page Stripe returns to after checkout; Sign in in the site header goes to
https://my.northernpeaksystems.ca/login (since 2026-12-26). Setup information is collected in GoHighLevel, not on the site.

Book a Demo is unchanged (`/book` → Google Calendar). Both paths stay on every key page.

Billing policy (decided 2026-10-22, cancellation changed 2026-12-06): **first month charged at checkout**, renews
monthly, cancel any time with the subscription ending at the end of the paid billing period (no notice period).
Terms, FAQ and pricing copy say this.

## What lives where

| Piece | File |
| --- | --- |
| Start a checkout (`/api/checkout?plan=`, `/start/base`, `/start/peak`) | `netlify/functions/checkout.js` |
| Stripe webhook (`/api/stripe-webhook`) | `netlify/functions/stripe-webhook.js` |
| Post-checkout confirmation (`/api/client`: verify only) | `netlify/functions/client.js` |
| Shared code (Stripe, Supabase, emails, GHL, plans) | `netlify/lib/*.js` |
| Post-checkout page (old `welcome.html` redirects here) | `client.html` |
| Database tables | `docs/supabase-checkout.sql`, `docs/supabase-checkout-emails.sql` (the two `supabase-client-hub*.sql` files added Hub columns that are no longer written; harmless to leave) |
| One-time Stripe setup (prices, portal, webhook) | `scripts/stripe-setup.mjs` |
| Local server with functions | `scripts/dev-server.mjs` |
| Automated tests (no credentials needed) | `scripts/test-checkout.mjs` |

## 1. Supabase (once)

Supabase → SQL Editor → paste `docs/supabase-checkout.sql` → Run. It creates `nps_customers` and
`nps_stripe_events` (and an `nps_onboarding_queue` view that is no longer used), with row-level security on and no
public access. Customers are visible in Table Editor → `nps_customers`.

## 2. Stripe, test mode first

1. In **the NPS Stripe account** (not CloseCombat), copy the test secret key into `my-site/.env.local`:
   `STRIPE_SECRET_KEY=sk_test_...`
2. `node scripts/stripe-setup.mjs` creates (or finds) the two products and CAD monthly prices and a Customer
   Portal configuration, and prints `STRIPE_PRICE_BASE`, `STRIPE_PRICE_PEAK`, `STRIPE_PORTAL_CONFIGURATION`.
   Re-running never duplicates anything (prices are found by lookup key).
3. Stripe dashboard settings to check:
   - Settings → Branding: logo, colours, business name (shown on Checkout and receipts).
   - Settings → Customer emails: turn on successful-payment receipts and failed-payment emails if you want Stripe to send them.
   - Settings → Public details: statement descriptor, support email/phone.
   - **Tax:** prices are $97 / $297 with no GST/HST added. If NPS is GST-registered, decide whether prices are
     tax-inclusive or set up Stripe Tax before going live.
4. Webhook: `node scripts/stripe-setup.mjs --webhook https://northernpeaksystems.ca/api/stripe-webhook`
   creates the endpoint with the right events. Its signing secret is written to `.env.local` as
   `STRIPE_WEBHOOK_SECRET` (never printed). Copy it into Netlify.

## 3. Netlify environment variables

| Variable | Required | Value |
| --- | --- | --- |
| `STRIPE_SECRET_KEY` | yes | `sk_test_...` now, `sk_live_...` at launch |
| `STRIPE_WEBHOOK_SECRET` | yes | `whsec_...` from step 2.4 (test and live endpoints have different secrets) |
| `STRIPE_PRICE_BASE` / `STRIPE_PRICE_PEAK` | yes | price IDs from step 2.2 (test and live IDs differ) |
| `SUPABASE_URL` | yes | `https://<ref>.supabase.co` |
| `SUPABASE_SERVICE_KEY` | yes | Supabase secret (service role) key |
| `RESEND_API_KEY` | yes (already set) | used by the contact form too |
| `GHL_WEBHOOK_URL` | optional | GoHighLevel inbound-webhook URL (section 4) |
| `TO_EMAIL` / `FROM_EMAIL` | optional | team inbox / sender (defaults: matt@ / noreply@northernpeaksystems.ca) |
| `SITE_URL` | optional | defaults to Netlify's `URL`; set it on a test deploy so Stripe returns to that deploy |

Until these are set, Get Started sends people back to the pricing page with "Online checkout isn't available
right now. Book a demo or call…", so nothing breaks.

## 4. GoHighLevel (inbound webhook)

Create a workflow: **Trigger: Inbound Webhook**. Copy its URL into `GHL_WEBHOOK_URL`, buy a test subscription
once so GHL sees a sample payload, then map fields.

Every POST is JSON with:

```
event                  purchase_verified | payment_failed | renewal_paid |
                       subscription_status_changed | subscription_cancel_scheduled | subscription_canceled | refund_issued
email, first_name, last_name, phone, company_name
plan                   base | peak            plan_label   Base System | The Peak System
stripe_customer_id, stripe_subscription_id, subscription_status
pipeline_stage         New Purchase (purchase)
tags                   ["NPS Customer", "<plan> Subscription"]
source                 utm_source or ref of the first visit
+ per event: amount, currency, previous_status, attempt_count, ends_at, amount_refunded
```

Suggested workflow branches (If/Else on `event`):

- **purchase_verified:** Create/Update Contact (email) → custom fields: Stripe customer ID, Stripe subscription
  ID, subscription status, plan → Add tags from `tags` → Create/Update Opportunity in pipeline
  **NPS Onboarding**, stage **New Purchase** → **send the setup form** (a GHL form or survey: business details,
  services, service area, brand, current phone/CRM setup for Peak, logo and photo uploads) within one business day,
  and for `plan = peak` create the sub-account user and send the app sign-in. The site's welcome email tells the
  customer to expect both; don't send a second welcome. Reminders for an unfinished form live in GHL too.
- **payment_failed / subscription_status_changed / subscription_cancel_scheduled / subscription_canceled /
  refund_issued:** update the status field and notify the team. Nothing on the site is switched off automatically.

Pipeline: **New Purchase → Awaiting Information → Setup in Progress → Customer Review → Live**. Only the first is
set by the site; the rest are moved in GHL (by the form submission workflow or by a person).

Purchases do **not** opt anyone into SMS or marketing. Keep promotional campaigns behind your normal consent steps.

## 5. Sales links (after a demo or a call) (retired 2026-12-22)

These links now 302 to `/book`; they no longer open Checkout. Kept for reference only.

- `https://northernpeaksystems.ca/start/peak?ref=demo` (or `/start/base`): straight to Checkout for that plan.
- Add `&email=owner@business.ca` to pre-fill their email, and `utm_source` / `utm_campaign` for cold email.
- `ref` and `utm_*` are saved on the subscription, in Supabase and in GHL (`source`), so direct purchases can be
  told apart from demo-first ones.

## 6. Testing

- Offline: `node --test scripts/test-checkout.mjs` (17 scenarios: both plans, the post-checkout page, duplicate and
  replayed webhooks, failed payments, cancellations and refunds).
- Local, end to end with Stripe test mode: `node scripts/dev-server.mjs`, then in another terminal
  `stripe listen --api-key sk_test_... --forward-to localhost:8790/api/stripe-webhook` (put the printed
  `whsec_...` in `.env.local` as `STRIPE_WEBHOOK_SECRET`), open http://localhost:8790/pricing.html, click
  Get Started and pay with `4242 4242 4242 4242`, any future date, any CVC. Decline test: `4000 0000 0000 0002`.

## 7. Go-live checklist (retired 2026-12-22: do not run)

1. Test mode passes scenarios A to H on a deployed test site (Stripe test keys in Netlify).
2. Run `node scripts/stripe-setup.mjs --live` with the live key (creates live prices/portal), then `--webhook`
   for the live endpoint. Put the live values in Netlify (production context only).
3. One real purchase with a real card, then refund it from the Stripe dashboard; check the welcome email,
   team notice, Supabase row and GHL contact.
4. Watch the Netlify function logs and the "Action needed: NPS automation failed" emails for the first week.

## Emails

All emails share one branded layout (`netlify/lib/mail.js`); the header logo is `img/email/nps-logo-white.png`.
Previews: render them with sample data before changing copy.

| Email | To | When | Sent once by |
| --- | --- | --- | --- |
| Welcome (setup form and, for Peak, app sign-in are "coming by email" from GHL) | customer | Stripe confirms the first payment | `welcome_sent_at` |
| Payment didn't go through (pay-with-another-card link) | customer | a renewal payment fails | the Stripe event |
| Cancellation confirmed / subscription ended | customer | a cancellation is scheduled, or it ends without one | `cancel_confirm_sent_at` |
| New purchase, billing updates, alerts | team | as they happen | the column / Stripe event |

**Receipts come from Stripe, not this code.** In Stripe (live mode): Settings → Customer emails → turn on
**Successful payments** and **Refunds**. Because the site sends its own failed-payment email, turn **off**
Stripe's: Settings → Billing → Subscriptions and emails → Manage failed payments → "Send emails when card
payments fail" (keep Smart Retries on). Optional: Settings → Branding (logo, brand colour `#d2a24c`) so receipts match.

Database: run `docs/supabase-checkout-emails.sql` once (adds the columns above) **before** deploying this code.

## Operations

- **Cancellations:** customers email us (or use the Stripe Customer Portal once its hosted login link is on the
  site); the subscription ends at the end of the paid billing period. In Stripe, cancel **at period end**, never
  immediately. The portal's cancel button is on, at period end (`scripts/stripe-setup.mjs`).
- **Failed automations:** the team gets one "Action needed" email per failing Stripe event; Stripe retries for
  up to 3 days and each retry only redoes the step that failed. `nps_stripe_events` shows status and error.
- **Nothing is deleted** on cancellation or failed payment. Offboarding (site removal) is a manual decision.
- **Customer sign-in:** Peak customers use https://app.northernpeaksystems.ca/ (GHL); Base customers have no login
  and deal with us by email and phone.

## Post-checkout page

`/client.html` is where Stripe sends the buyer after Checkout (`?session_id=`). It calls `/api/client` (`verify`),
which confirms the payment with the Stripe API and returns only the plan, price and first name. The page then shows
"You're in", the plan box and three next steps (setup form by email within one business day, build, review and
launch). Peak buyers get a "Sign in to The Peak System" button; Base buyers don't. A bank payment still clearing
shows "Almost there"; an unpaid session shows "Your payment didn't go through"; no session, an expired session or an
old emailed `#t=` link shows "Looking for your account?" with the app sign-in and contact details.

Preview without a purchase: `/client.html?preview=peak` or `?preview=base`. Sample data only; nothing is saved or sent.
