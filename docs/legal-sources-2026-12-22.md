# Terms of Service and Privacy Policy, version 2.1 (2026-12-22): where each clause comes from

For Matt's approval and the lawyer's review. Not legal advice. Pages: `terms.html` and `privacy.html` on branch
`essentials-launch` (launch plan track SITE-4). Not published yet. Version 2.1 applies Matt's final business-number
decision (`northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md`) and the other decisions of the same day (reminders to past customers off public pricing, quote
follow-ups as the app sends them, the saved card removed on a cancellation before go-live). What changed since 2.0,
quoted before and after: `docs/qa-2026-12-22/legal-changes-2026-12-22.md`.

The source types are:
- **Matt**: Matt's decisions of 2026-12-22, as given to the launch workflow.
- **ADR n**: `northern-peak/docs/decisions/00nn-*.md`.
- **Code**: a path under `northern-peak/`, read on 2026-12-22. Some of it is uncommitted work in progress from the sign-up build (ADR 0018) and is marked *(WIP)*.
- **Site**: this repo.
- **Default**: the code and decisions don't settle the point. I chose the wording that protects the customer more, and logged it in `northern-peak/docs/OPEN_DECISIONS_2026-12-22.md` as LEGAL-n.
- **Law**: a legal requirement, stated in general terms for the lawyer to confirm.

`site_facts.py` holds the price, plan lines, trial line, cancel line, GST line, the follow-up days and the business-number lines (`TERMS_NUMBER_SECTION` is Matt's section 9, word for word; the checker fails if terms.html loses any of it). `python -I scripts/check_site_facts.py terms.html privacy.html` checks both pages against it and against the app catalogue (`packages/core/src/entitlements.ts`, `billing.ts`, `signup.ts`).

## Terms of Service

| § | Clause | Source |
|---|---|---|
| Summary | Plain-English summary of §§2–22 | Each line is sourced in its own section below |
| 1 | Operator is Matthew McGuire, Edmonton, Alberta; "you" means the business | Old terms.html (2026-12-01); site CLAUDE.md (no street address) |
| 1 | You are at least 18 and allowed to agree for the business; the service is for businesses | Default (LEGAL-1) |
| 1 | The whole agreement is these terms, the Privacy Policy, the chosen plan and billing, and anything confirmed in writing; written confirmations win | Old terms legal-note; "written confirmations win" is a default (LEGAL-1) |
| 2 | The 10 plan lines | `site_facts.PLAN_LINES`. The first five are `PLAN_CATALOG.essentials.signupLines` (`packages/core/src/entitlements.ts:141-148`); the app's sixth, "Past customers reminded to book again", is off public pricing (Matt, 2026-12-22) and the check script reports it as a NOTE until the app drops it. The rest are checked in SITE-2; the number line is worded as Matt's example ("a dedicated local business number for calls and texts"). No integrations (Matt) |
| 2 | Quote follow-ups: up to three texts over 10 days after a quote is sent, stopping when the customer replies or the quote is marked won or lost | Matt ("advertise three follow-ups over 10 days"); `packages/core/src/send-window.ts:94` `FOLLOWUP_OFFSETS_DAYS = [2, 5, 10]`; `packages/services/src/jobs.ts:332, 398, 581` `cancelPendingForJob` (won, lost, replied); `site_facts.FOLLOWUP_DAYS`, compared with the app by the check script |
| 2 | 2 GB for photos and files; nothing is deleted to make room | `entitlements.ts:150` (`storageGb: 2`); Billing page storage note (`apps/web/app/(app)/settings/billing/page.tsx`); `docs/PHOTO_RETENTION.md` §4 |
| 2 | Not an answering or emergency service; the text is not a live answer; no promised results | Site CLAUDE.md (emergency wording, no invented promises); "rings through to your cell" from site CLAUDE.md (business number) |
| 3 | Sign-up steps (email proof, password, monthly or yearly, card saved, $0) | ADR 0018 items 4–7; `site_facts.TODAY_LINE`; `docs/SIGNUP_FLOW_BUILD_PLAN.md` |
| 3 | Help forwarding missed calls from an existing number to the business number, where the phone company supports it | Matt, number decision 4 (`northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md`); onboarding offers it (`packages/core/src/signup.ts` `NUMBER_CHOICE_COPY.forward`) |
| 3 | The account is created when the card is saved; a setup list follows; the line is tested before it goes live | ADR 0018 items 7 and 9; test-call step in `packages/core/src/billing.ts` `onboardingSteps` |
| 3 | Website sign-ups are checked before they can message customers or take inquiries | ADR 0018 item 7; `packages/core/src/billing.ts:161` `reviewHoldRefusal` *(WIP)* |
| 3 | One login is one person and one business | ADR 0017 §6 |
| 4 | $147 a month or $1,470 a year (ten months), CAD, no setup fee, no per-call fee | Matt; `site_facts.py`; `entitlements.ts:136-137`; pricing.html FAQ |
| 4 | No GST charged; 30 days' notice if NPS registers | Matt; `site_facts.GST_LINE` |
| 4 | Stripe processes payments; NPS never sees full card numbers; the customer authorizes charges at trial end and each renewal; the card can be changed in Settings › Billing | ADR 0003, ADR 0018 item 6; `packages/db/src/schema/billing.ts` (no card digits stored); Billing page portal button. The authorization wording is for card-network rules (Law, LEGAL-2) |
| 4 | To switch monthly or yearly, ask us | Billing page ("Ask us to switch") |
| 5 | "No charge today. Your 14 days start when your office line goes live." | Matt (verbatim); `site_facts.TRIAL_LINE`; `packages/core/src/signup.ts` `SIGNUP_REASSURANCE` *(WIP)* |
| 5 | 14 days from go-live; nothing before go-live; never charged if never live | `packages/core/src/billing.ts:11` `TRIAL_DAYS`; ADR 0003 §§1–4; ADR 0018 item 1 |
| 5 | Go-live email; a reminder before the first charge | ADR 0018 item 10 (go-live email, Stripe's 7-day reminder, NPS's 3-day reminder); `packages/services/src/billing.ts:258` `trial_will_end` handler |
| 5 | How to cancel before you're charged | `site_facts.CANCEL_LINE` = OPEN_DECISIONS item 42 |
| 5 | Cancel before go-live and NPS removes the saved card (also in the summary and §7) | Matt, 2026-12-22 ("remove upon cancellation before activation"; was the default LEGAL-3). No app code removes the card yet (no Stripe detach call found on 2026-12-22), so it is a manual Stripe step until the app does it; the page doesn't say "automatically" |
| 5 | The 14 days happen once per business | ADR 0018 item 14 ("the trial never restarted by a second launch") |
| 6 | Renewals on the same date until cancelled; invoices in Settings › Billing | Stripe subscription created at activation (ADR 0003 §2); Billing page portal |
| 6 | Failed payment: email at once; reminder at 7 days; quote follow-ups and review requests paused at 14 days; plan ended at 30 days | `packages/core/src/billing.ts:81` `DUNNING_DAYS`; `packages/services/src/billing.ts:277` (day-0 email), `:535` `runDunning` (day-7 text and email, day-14 pause, day-30 cancel and offboard); Billing page banner ("calls and texts still come in") |
| 6 | Paying restores the account | `docs/OVERNIGHT_REVIEW_RESPONSE.md` ("A past-due account that pays is restored automatically") |
| 7 | No contract or fee; cancel any time, effective at the end of the paid period | Matt ("month to month ... existing published position"); `site_facts.CANCEL_RULE` |
| 7 | How to cancel before and after go-live | OPEN_DECISIONS item 42 (needs cancel-at-period-end in the live Stripe portal) |
| 7 | When the plan ends: sending stops, read-only for 30 days, download, access to the business number ends (no forwarding after the end: Matt's number decision 7 removed the 30 days), confirmation email, deletion at 90 days | `packages/services/src/billing.ts:620` `startOffboarding` (pause, cancelled messages, number to `grace`, exit email); `packages/core/src/billing.ts:92` `OFFBOARDING_DAYS`, `:109` `canSendManually`, `:130` `closedAccountAllows` |
| 8 | No refunds for billed time, yearly included; mistakes refunded in full | Matt; `site_facts.YEARLY_REFUND_RULE`; old terms "Refunds" |
| 8 | If NPS ends a plan without a breach, the unused prepaid part is refunded | Default (LEGAL-4) |
| 9 | Matt's three paragraphs, word for word: a dedicated local business phone number for calling and texting, provided as part of the subscription through our telecommunications provider; any existing number remains with the current provider; access to the NPS business number ends when the subscription ends, subject to applicable law and carrier requirements | Matt, final (`northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md`). It replaces 2.0's "NPS keeps the number, forwards 30 days, then releases it; no port-out" and the default LEGAL-5. `site_facts.TERMS_NUMBER_SECTION`. App side: `startOffboarding` moves the number to `grace` and `runOffboarding` quarantines it at day 30 (`packages/services/src/billing.ts:620, 656`); the release is still manual (OVERNIGHT_REVIEW_RESPONSE row 8), and Matt wants it automated where possible (decision 8) |
| 10 | Website built and looked after by NPS while subscribed, by hand, no fixed build time; quote form on an existing site | Matt; `site_facts.WEBSITE_LINE`; site CLAUDE.md (no build time); pricing.html FAQ |
| 10 | "We host it, keep it working and make reasonable changes you ask for" | Default (LEGAL-6) |
| 10 | Takedown or refusal of unlawful or infringing content | Launch plan, risk row "Website terms and per-site privacy" ("takedown rule in SITE-4") |
| 10 | Customer keeps their domain (if it's in their name), content and data; the site comes down at the end | Matt (task brief); pricing.html FAQ; old terms "What you keep" |
| 10 | A domain NPS registered is moved into the customer's name on request | Default (LEGAL-7) |
| 10 | Portfolio use unless the customer says no | Old terms "Portfolio use" (the opt-out no longer needs to be in writing before launch) |
| 11 | The business is the CASL sender; messages name the business | Old terms; `packages/core/src/templates.ts:11-36` (every template names `{{business}}`) |
| 11 | Import attestation: each person bought from you (with the date) or asked for a quote; no bought or scraped lists | `docs/legal/client-agreement-draft.md` (CASL attestation). The app's import screen has no tick box (LEGAL-8) |
| 11 | Automatic texts to a past customer only within 2 years of the last purchase; none without a date (2.0 said "reminders"; reminders to past customers are off public pricing) | `packages/core/src/consent.ts:3-5` (24 and 6 months); `packages/services/src/imports.ts:99-100, 282-318`; `packages/core/src/reactivation.ts:64` |
| 11 | Consent records are kept for the client and given on request or complaint | `client-agreement-draft.md` (consent records); `packages/services/src/consents.ts` `recordConsent`; web form consent text and version (`packages/services/src/web-capture.ts:142-159`) |
| 11 | STOP, UNSUBSCRIBE, CANCEL, END, QUIT stop texts; only START resumes; the footer goes on the first text (the app also adds it to every past-customer reminder, which isn't offered today) | `packages/core/src/optout.ts:4-6`; `packages/core/src/send-rules.ts:18,34`; `packages/core/src/footer.ts` |
| 11 | Send window 9 a.m. to 8 p.m. local time, Monday to Saturday, no Sundays or statutory holidays; missed-call texts right away | `packages/core/src/send-window.ts:10`; `packages/services/src/scheduling/dispatch-one.ts:252-262`; `packages/services/src/voice/textback.ts:101` (`exemptFromWindow`) |
| 11 | Daily send limit; the excess goes out the next day | `packages/core/src/automations.ts:148`; `packages/core/src/console-settings.ts:162` |
| 11 | Carrier registration details, and authority to register on the customer's behalf | `client-agreement-draft.md` (carrier registration); `packages/core/src/registration.ts:4-12` |
| 11 | No incentives for reviews; follow Google's rules | Default (LEGAL-9), Google's review policy |
| 12 | Acceptable use: carrier-banned content, misleading or abusive messages, no consent, impersonation, other businesses, unlawful use, security, resale | `client-agreement-draft.md` (acceptable use: SHAFT, misleading sender names, no messages outside the agreed features without consent); the rest are defaults (LEGAL-9) |
| 13 | Login security is the customer's responsibility | `docs/legal/terms-of-service-draft.md` §3 |
| 13 | Support access: read-only by default, changes need a fresh code and last 15 minutes, every opening recorded, no access to the card page; consent given through the terms | ADR 0017 §9; `packages/core/src/ops.ts:68-74`; Billing page `actingAs` (`apps/web/app/(app)/settings/billing/page.tsx:64`). Only the support person sees the banner, so the terms don't mention one |
| 14 | The customer owns their data; NPS processes it only to provide the service; no selling or sharing | Old terms "Your customer data"; `terms-of-service-draft.md` §6 |
| 14 | CSV download of customers, jobs and conversations; files on request | Billing page `EXPORTS` (line 14); `packages/services/src/billing.ts:688` `exportOrgCsv`. Files aren't exported (OVERNIGHT_REVIEW_RESPONSE §6); sending them is a default (LEGAL-10) |
| 14 | Deletion 90 days after the plan ends, except records NPS must keep | Matt; `OFFBOARDING_DAYS.deleteData = 90`. Code only marks the account `cancelled` at day 90; the deletion is manual (LEGAL-11, OVERNIGHT_REVIEW_RESPONSE row 8) |
| 14 | Deletion on request | Old terms; no function exists, so this is manual (LEGAL-11) |
| 15 | No promise of uninterrupted service; telecom dependency; maintenance; 30 days' notice before removing an included feature; support channels with no response time | `terms-of-service-draft.md` §4 and §7; site CLAUDE.md (no response-time promise); the notice period is a default (LEGAL-12) |
| 16 | Pausing for breach, carrier or legal requirement; ending for serious breach; stopping the plan with 30 days' notice and a refund | Defaults (LEGAL-4, LEGAL-12) |
| 17 | Legacy Base ($97) and Peak ($297) subscribers keep their terms dated 2026-12-01; GoHighLevel clients stay on GoHighLevel | Matt. This is the only clause with old prices or names, between `<!-- legacy-plans:start/end -->` |
| 18 | NPS owns the app, designs, code and templates; the customer's content stays theirs, with a licence to NPS to provide the service | Old terms "Ownership"; default wording (LEGAL-12) |
| 19 | Liability capped at fees paid in the preceding 12 months; no indirect losses; no liability for carrier or telecom failures; exceptions the law requires | Matt ("existing published position"); old terms; `terms-of-service-draft.md` §7 (its 3-month cap is replaced by Matt's 12 months) |
| 20 | Indemnity for missing consent, the customer's content and breach | Old terms "Indemnity", extended to website content and breach (LEGAL-12) |
| 21 | 30 days' email notice of changes; cancel instead; the same rule for prices from the next renewal; earlier versions kept | Old terms (30 days); price rule is a default (LEGAL-12) |
| 22 | Alberta law and courts; consumer law protections; severability | Matt (Alberta); old terms |
| 23 | Use of this website | Old terms ("enquiries" respelt "inquiries") |
| 24 | Contact: matt@northernpeaksystems.ca, (587) 200-5649 | Old terms. `privacy@` from the draft is not used: I couldn't confirm that inbox exists (LEGAL-13) |

## Privacy Policy

| § | Clause | Source |
|---|---|---|
| Summary | Plain-English summary | Each line is sourced in its own section below |
| 1 | PIPA (Alberta) and PIPEDA; the privacy officer | Law; `docs/legal/privacy-policy-draft.md` ("Privacy officer: Matt McGuire") |
| 2 | Two roles: NPS is in charge of its own customers' data and processes clients' customers' data for them | `privacy-policy-draft.md` ("We process homeowners' information on each Client's behalf"); old privacy.html "Information we handle for our clients" |
| 3 | Website visit: the Netlify host, GA4 `G-CR8009ZP6T`, Clarity `wh3e6pv2u4`, campaign tags in localStorage (`nps_attr`) | Site: the `<head>` of every page; the footer script (sync_nav source in index.html) |
| 3 | Contact form fields, emailed through Resend | Site: `netlify/functions/contact.js:65-110` |
| 3 | Demo booking through Google Calendar and Meet | Site: `book.html` (calendar.app.google link); site CLAUDE.md (Google Meet) |
| 3 | Sales line: a virtual receptionist that may record and transcribe | Old privacy.html; `side-proj/nps-receptionist/STATUS.md` (Twilio, Vapi, ElevenLabs). Matt to confirm (LEGAL-14) |
| 3 | Invite fields (name, business, email, cell, area code, province, plan, interval, call notes) | `packages/db/src/schema/billing.ts:64-95` `account_invites` |
| 3 | Email proof; the password stored hashed by the sign-in provider | ADR 0018 items 4–5; Supabase Auth (GoTrue) |
| 3 | Setup list fields, plus the existing number and its phone company when the customer wants forwarding help | ADR 0018 item 9; `packages/services/src/onboarding.ts:21-40`; `packages/core/src/signup.ts` `SignupSetup.number` (`currentE164`, `carrier`) |
| 3 | Hashed IP and email attempt counts; Cloudflare bot check | ADR 0018 item 11; `packages/db/src/schema/billing.ts:120,173-187` *(WIP)*; `packages/providers/src/cloudflare/turnstile.ts` |
| 3 | Terms acceptance date and version recorded | `packages/db/src/schema/billing.ts:103-104`; `packages/services/src/signups.ts:769-777` *(WIP)*; OPEN_DECISIONS item 49 |
| 3 | Billing: no card digits held; Stripe's result and references kept; Stripe fraud checks | `packages/db/src/schema/billing.ts:9-44` (customer, subscription and SetupIntent ids, dates, status), `:115` `last_card_error`; ADR 0018 item 11 (Radar) |
| 3 | App use: sign-in, security records, push address, support-access records, Sentry with phones removed | `packages/services/src/audit.ts`; `packages/providers/src/push/web-push.ts`; `packages/core/src/console-activity.ts:242-245`; `apps/web/sentry.server.config.ts` (`scrubPhones` in `beforeSend`) |
| 4 | Clients' customer data list | `packages/services/src/web-capture.ts:87-159` (form fields, `ipHash`, `userAgent`, consent version); `packages/services/src/messaging/inbound.ts:121-135` (MMS); `packages/services/src/voice/voicemail.ts:21-26` (only voicemail is recorded); `packages/services/src/imports.ts`; review click tracking (OPEN_DECISIONS item 6); `packages/services/src/consents.ts`, `optouts.ts` |
| 4 | Google rating snapshot | `packages/providers/src/google/places.ts` (field mask: rating, count, review link, name; only the Place ID is sent) |
| 4 | Use only for the service; texts name the business; footer and STOP/START | As Terms §11 |
| 4 | Customers of a client contact the business, or NPS passes the request on | Old privacy.html |
| 5 | Purposes; no analytics or advertising tools in the app | Code: no analytics SDK in `apps/web` (searched for gtag, Clarity, PostHog, Vercel Analytics); `next/font` is self-hosted at build |
| 6 | App providers: Supabase, Vercel, Twilio (incl. Lookup), Stripe, Resend, Cloudflare Turnstile, Sentry, Google Places, browser push services, Better Stack | `docs/PROVIDERS.md` matrix; `packages/providers/src/*` (`storage/blob.ts`, `twilio/*`, `stripe/billing.ts`, `resend/email.ts`, `cloudflare/turnstile.ts`, `google/places.ts`, `push/web-push.ts`); Sentry in `apps/web/instrumentation*.ts` (session replays 0); Better Stack only pings `HEARTBEAT_URL_DISPATCH` and probes `/api/health` (ok or degraded) |
| 6 | Google Calendar is not listed for the app | `packages/providers/src/google/calendar.ts` pushes appointments, which belong to Solo's schedule (`entitlements.ts:85-99`) and are shown as "planned" without OAuth keys. Add it if it is ever switched on for Essentials (LEGAL-15) |
| 6 | Site providers: Netlify, Resend, Google Calendar and Meet, GA, Clarity, Google Fonts (blog pages only), Twilio, Vapi and ElevenLabs | Site: `netlify.toml`, `netlify/functions/contact.js`, page heads, `blog/*.html` (fonts.googleapis.com); LEGAL-14 |
| 6 | Disclosure when the law requires it, for safety, or on a sale (the buyer bound by the policy) | Default (LEGAL-16) |
| 7 | Database, files and sign-in in Supabase Canada (Central), Montréal; app functions in Montréal (yul1) | `docs/OWNER_SETUP.md:207-240` (staging is in both regions, and production must be Canada Central). **Must be true before publishing**: production Supabase in ca-central-1 and Vercel functions in yul1 (LEGAL-17) |
| 7 | Providers outside Canada; foreign-law access; the privacy officer answers questions about providers outside Canada | `privacy-policy-draft.md` ("may process data outside Canada"); Law (PIPA's notice about service providers outside Canada) |
| 8 | Life of the account; read-only for 30 days; deletion 90 days after the plan ends, by our team | Matt; `OFFBOARDING_DAYS`; manual deletion (LEGAL-11) |
| 8 | Consent and opt-out records up to 3 years after the last message; security records up to 2 years | `docs/BUILD_PLAN.md:1171-1175` (retention defaults); `privacy-policy-draft.md`. No purge is built (`docs/COST_AUDIT.md:70`), so these are upper limits to build toward (LEGAL-11) |
| 8 | Voicemail audio isn't given a separate 12-month limit | BUILD_PLAN's 12-month voicemail default isn't built; the page says it is deleted with the account instead (LEGAL-11) |
| 8 | Billing and tax records generally kept six years | Law (CRA books and records) |
| 8 | Unfinished sign-ups: kept until you ask; unconfirmed website sign-ups cleared 30 days after expiry; the attempt log deleted after 30 days | OPEN_DECISIONS items 51 and 62; `packages/core/src/signup.ts:48-49` *(WIP)* |
| 8 | Backups kept 7 days | `docs/COST_AUDIT.md:35` (Supabase Pro daily backups, 7 days; PITR, if added, is also 7 days). A planned weekly off-site dump would need adding here (LEGAL-17) |
| 9 | Encryption in transit and at rest; separate businesses; private storage with links that expire (10 minutes in the app, a day for pictures sent by text; corrected 2026-12-22 adversarial review: the 300 s default is overridden); AES-256 for provider keys; 12-character passwords; console authenticator; time-limited support access; phones masked in logs | `docs/BUILD_PLAN.md` §12.4; `packages/providers/src/storage/blob.ts:29` (300 s default), `packages/services/src/attachments.ts:99,211` and `customers.ts:433` (600 s), `packages/services/src/messaging/outbound.ts:128` and `reviews/image.ts:96` (24 h for MMS); `packages/services/src/crypto.ts:13`; ADR 0017 §§2, 9, 10; `packages/core/src/ops.ts:68-74`; `apps/web/lib/logger.ts` and `packages/core/src/mask.ts` |
| 10 | Rights: access, correction, deletion, withdrawal, outside-Canada questions; 30 days; no fee; complaints to OIPC Alberta or OPC | Law (PIPA, PIPEDA); old privacy.html. I dropped the old "most requests within one business day" (no response-time promises) |
| 11 | Site cookies (GA, Clarity) and localStorage tags; app cookies only for sign-in, sign-up, password reset and support access; Stripe's fraud cookies on the card page | `apps/web/lib/auth/reset-marker.ts`; ADR 0018 item 11 (signed sign-up cookie); support-access cookie (`apps/web/lib/auth/session.ts`); Stripe Payment Element (ADR 0018 item 6) |
| 12 | Children under 13 | Old privacy.html, plus "we delete it" (LEGAL-16) |
| 13 | Breach notice to the person and the commissioner when there's a real risk of significant harm; tell the client at once | Law (PIPA s. 34.1, PIPEDA breach rules); client notice is a default (LEGAL-16) |
| 14 | Changes: 30 days' email notice to customers plus a notice on the site | Old privacy.html (homepage notice for 30 days), aligned with Terms §21 |
| 15 | Legacy: HighLevel for older-plan clients and NPS's own sales records and texts; the old checkout's Supabase project and Stripe | Old privacy.html; site `netlify/functions/client.js`, `stripe-webhook.js`; Matt (GHL clients not switched). This is the only place HighLevel is named, between `<!-- legacy-plans:start/end -->` |
| 16 | Contact and privacy officer | As Terms §24 |

## Must be true before these pages go live (Matt)

1. Production Supabase is in Canada (Central) and the production Vercel functions are in Montréal (yul1). Privacy §7 says so.
2. The live Stripe customer portal allows cancelling at the end of the period. Terms §§5 and 7 depend on it (OPEN_DECISIONS item 42).
3. A deletion runbook exists before the first account reaches day 90 after cancelling, covering data and files. Terms §14 and Privacy §8 promise it (OVERNIGHT_REVIEW_RESPONSE row 8). The business number's cleanup is automated where possible and respects carrier and regulatory obligations (Matt's number decision 8); Terms §9 no longer promises a release date.
6. Phone and messaging service on the business number stop when the plan ends (Terms §7 and §9). Today the app moves the number to `grace` for 30 days: make sure nothing forwards calls to the former customer's cell in that time.
4. matt@northernpeaksystems.ca is read for privacy requests (or name another inbox).
5. Set `LEGAL_TERMS_URL` = https://northernpeaksystems.ca/terms and `LEGAL_PRIVACY_URL` = https://northernpeaksystems.ca/privacy. Record the terms version as `2.1` (or `2026-12-22`).

## Questions for the lawyer

1. Review requests (and "past customers reminded", off public pricing for now) under CASL: are they commercial electronic messages? Is implied consent from a purchase (2 years) enough? Is the footer, which goes only on the first text and every reminder, enough identification and unsubscribe?
2. Consent purpose. The app counts any unexpired consent record as valid for reminders (`packages/core/src/consent.ts:21`, `packages/services/src/reactivation.ts:120`). Express consent from a website inquiry ("texts ... about your request") never expires. So a past web lead could get reminders indefinitely. Should reminders need marketing-purpose consent? This is not claimed on the pages; it's an app question.
3. The business number (Terms §9, Matt's wording): is "access ... ends when your subscription ends, subject to applicable law and carrier requirements" enough, and does Canadian number-portability law give our business customers any right to take the number that we must honour? (Matt: no porting feature, but legally required portability rights are kept.)
4. The 12-month liability cap and the carrier carve-out against a business customer in Alberta.
5. PIPA's notice about service providers outside Canada (Privacy §7): is the wording enough?
6. Website content takedown (Terms §10) and per-site privacy notices for the websites NPS builds (launch plan, NP-11).
