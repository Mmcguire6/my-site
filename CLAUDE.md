# Northern Peak Systems site
- Stack: plain HTML, CSS, JS. No frameworks. Hosted on Netlify.
- Brand: gold #D2A24C, gold light #E6BE6E, gold deep #A97C33, near-black #0A0A0C / #0F0F12, ink #16140F, ink muted #6F695D, cream #F7F5F0, cream line #E8E2D4.
- Voice: "we" / "The Northern Peak Systems Team", never "I". Canadian spelling ("inquiries"), CAD prices, Alberta time for any time or date.
- Never invent testimonials, ratings, review counts, client names or results. Demo content must be clearly labelled as demo.
- Primary audience: owners in the trades who do the work and run the business.
- Before editing, show me a plan. After editing, check the page at mobile width.

## The offer: three plans (Matt, 2026-12-29; they replace NPS Essentials)
- **NPS Lite** $69 CAD a month or $690 for the year; **NPS Solo** $147 or $1,470; **NPS Complete** $247 or $2,470. Each has everything in the one before it. Yearly is one payment up front, "two months free". A price always has CAD. "NPS Essentials", "The Peak System", "Base" and "NPS Team" are gone; only Terms and Privacy still say NPS Essentials.
- Every price, plan name, plan line, free-day line, place, button and shared answer comes from `site_facts.py`. How pages are built, and the three switches (sign-up open, where we sell, QuickBooks): `scripts/site/README.md`.
- Lite works by email: one follow-up, one review request, no business number, no texts from NPS, no missed calls, no job profit, and never "stops when they reply". The number, texts, missed calls, inbox and job profit start with Solo. The website we build is in Complete only.
- 14 free days on every plan, one trial each, no card to start. The days start when NPS can work for them: emails approved (Lite), number working (Solo, Complete). We email before the first charge. No card: nothing is charged, and for 90 days they can read and download. Never promise that something is deleted.
- Sign-up is closed (`SIGNUP_OPEN = False`): every button is "Book a free demo", and no page says people can sign up alone, or that it's closed or coming.
- Where: Canada except Quebec, one group of provinces at a time. Until all are open, pages say "Built for Canadian trades" and "Based in Edmonton, Alberta". Never a list of provinces, never "across Canada".
- Deposits only with "where your province allows it" close by.
- Follow-ups and review requests go to customers who said yes to messages: never promise that every customer gets one.
- Not on any page: card payments, online booking, a customer portal, QuickBooks, Zapier, texts to past customers (`REACTIVATION_SOLD = False`), search ranking work, employee logins, an app from an app store, guarantees, "coming soon".
- Sell the vacation, not the headache: no tax notes, disclaimers or legal words outside Terms and Privacy. We don't charge GST or HST today; never "plus tax" on a page.
- Terms (2.2.1) and Privacy (2.2) are the live ones word for word. 3.0 for the three plans waits in D:/np-wt/setup/website/legal-three-plans until the app is ready and Matt says so.
- Business number (Matt, 2026-12-22, final; northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md): with Solo and Complete, a dedicated local number, and they keep the number they have. Never mention porting, who owns it, transfers or 30-day forwarding in marketing. Terms section 9 is Matt's text verbatim (`site_facts.TERMS_NUMBER_SECTION`).
- Hosts: the NPS app is https://my.northernpeaksystems.ca; "Sign in" opens /login there. https://app.northernpeaksystems.ca is the old GoHighLevel login: no page links to it.

## Working rules carried over from the SEO tasks (Dec 2026)
- Positioning sentence: `site_facts.POSITIONING`, verbatim (2026-12-22: follow-ups are stated as the app does them, up to three over 10 days, stopping when the customer replies; never "until the customer replies" on its own). The demo is a free 15-minute demo over Google Meet. Location: "Based in Edmonton, Alberta". No street address. areaServed comes from `site_facts.AREAS`.
- Customer copy names outcomes (calls, customers, quotes, booked jobs), never mechanisms. Banned words: "growth system", "AI-powered", "autopilot", "smart", "solutions", "AI", "CRM", "automation"/"automated", "integration", and "system" in new copy (the positioning sentence above stays until Matt rewords it).
- Sales call = "free demo", over Google Meet. No walkthrough-video line.
- No promise of how many days or hours setup takes.
- Every statistic needs a visible inline link to a primary source and its year. Vendor blogs are not sources. Invoca 27% (2024) is the only approved stat so far.
- Emergency wording: text-back is not a live answer; the caller waits on the owner's reply; the text can ask "Is this an emergency?" and the reply alerts the owner's phone. Only gas smells point to the gas utility or 911. Never say the text tells emergencies to call 911.
- Git: one commit per task, stage only that task's files by path (never `git add -A`, `.` or `-a`), show `git diff --cached --stat` before committing, push only when told. Log every shipped change in seo/CHANGELOG.md. Run git only inside my-site/ (a second repo tracks the home directory).
- Leave untracked and never commit: work/OT-Solutions/, img/*.png, fonts/*.woff2, _seoaudit.py.
- Root .py files are not public: each needs a forced-404 rule in netlify.toml (site_facts.py has one). Scripts that are not generators go in scripts/ (already 404).
- Pages are built: edit `scripts/site/pages_*.py`, `css/*.css` or `blog_posts/*.md`, never the .html or css/site.css. Then `python -B scripts/site/build.py`, `python -I -B scripts/check_site_facts.py`, `python -I -B scripts/test_check_site_facts.py`, and `node check-site.mjs` in D:/np-wt/setup/website/shots. The old `gen_*.py` and `sync_nav.py` are in scripts/retired: never run them.
- Weekly loop: seo/WEEKLY.md.
