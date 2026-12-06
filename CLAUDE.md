# Northern Peak Systems site
- Stack: plain HTML, CSS, JS. No frameworks. Hosted on Netlify.
- Brand: gold #D2A24C, gold light #E6BE6E, gold deep #A97C33, near-black #0A0A0C / #0F0F12, ink #16140F, ink muted #6F695D, cream #F7F5F0, cream line #E8E2D4.
- Voice: "we" / "The Northern Peak Systems Team", never "I". Canadian spelling, CAD prices.
- Product name: "The Peak System" (always exactly this). Company: Northern Peak Systems.
- Pricing: Base System $97/mo (website only). The Peak System $297/mo (text-back, review requests, estimate follow-up, past-customer reactivation). No setup fee, no contract, cancel any time: the subscription ends at the end of the billing period already paid for, with no notice period (policy changed 2026-12-06).
- Never invent testimonials, ratings, review counts, client names or results. Demo content must be clearly labelled as demo.
- The 30-day free trial and the booked-job guarantee appear nowhere on the site except terms.html (cold-call only). Never add them to any other page, CTA, FAQ, schema or llms.txt.
- Primary audience right now: owner-operator plumbers in Canada.
- Before editing, show me a plan. After editing, check the page at mobile width.

## Working rules carried over from the SEO tasks (Dec 2026)
- Positioning sentence, verbatim: "Northern Peak Systems is a missed-call text-back and lead follow-up system for Canadian trades: it texts back every missed call and follows up on every lead and estimate until the customer replies." Location: "Based in Edmonton, Alberta, working with trades across Canada". No street address. areaServed = Canada.
- Banned words (brand spec): "growth system", "AI-powered", "autopilot", "smart", "solutions".
- Sales call = "free demo", over Google Meet. No walkthrough-video line. Clients get a NEW local number that rings straight through; the old number keeps working. Never promise "keep your phone number" as the text-back number.
- "Live in 7–10 days" is always qualified: "of completing setup".
- Every statistic needs a visible inline link to a primary source and its year. Vendor blogs are not sources. Invoca 27% (2024) is the only approved stat so far.
- Emergency wording: text-back is not a live answer; the caller waits on the owner's reply; the text can ask "Is this an emergency?" and the reply alerts the owner's phone. Only gas smells point to the gas utility or 911. Never say the text tells emergencies to call 911.
- Git: one commit per task, stage only that task's files by path (never `git add -A`, `.` or `-a`), show `git diff --cached --stat` before committing, push only when told. Log every shipped change in seo/CHANGELOG.md. Run git only inside my-site/ (a second repo tracks the home directory).
- Leave untracked and never commit: work/OT-Solutions/, img/*.png, fonts/*.woff2, _seoaudit.py.
- Generated pages are edited at the source and regenerated: blog_posts/*.md → gen_blog.py; trades/ index → gen_trades.py; trades/plumbing|hvac|electrical → gen_plumbing.py; features/website → gen_website.py (carousel in website_carousel.py); features/crm-and-booking|review-automation|marketing-campaigns → gen_feature_pages.py (kept blocks in feature_blocks.py); locations/ → gen_locations.py (also build_sitemap); compare/ → gen_compare.py; Markdown copies + llms.txt → gen_md.py; header/footer → sync_nav.py. Order after a content change: page generator → sync_nav.py → build_sitemap → gen_md.py.
- Weekly loop: seo/WEEKLY.md.
