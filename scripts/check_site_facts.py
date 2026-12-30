# -*- coding: utf-8 -*-
"""Fail when a built page, or the app catalogue, disagrees with site_facts.py (three plans, 2026-12-29).

Run from anywhere (isolated mode is fine; the script finds site_facts.py itself):

    python -I scripts/check_site_facts.py                  every built page, plus the app catalogue when found
    python -I scripts/check_site_facts.py pricing.html     only the pages named (paths relative to the site root)
    python -I scripts/check_site_facts.py --summary        one line per failing page instead of every finding
    python -I scripts/check_site_facts.py --app-src DIR    where northern-peak/packages/core/src is
    python -I scripts/check_site_facts.py --require-app    fail when the app catalogue can't be found
    python -I scripts/check_site_facts.py --release        before the site goes up: the app must be there and sell the same three
                                                           plans, or it fails. Without it, plans the app lacks are a NOTE

Built pages: every .html outside work/, campground/ and the source folders, each .md copy that sits beside an
.html page, and llms.txt. On each page it reads what a visitor, a screen reader or a search engine sees: the text,
the <title>, meta content, alt / aria-label / title / placeholder attributes and the JSON-LD (inline scripts and
CSS are skipped, except the script rule below). It fails on:

  retired-price     $97, $297, $397, $3,970 (and any unsold plan price read from the app catalogue)
  period-price      a "$X a month" / "$X/month" that isn't $69, $147 or $247, or a "$X a year" that isn't $690, $1,470 or $2,470
  offer-price       a JSON-LD Offer whose price isn't one of those six, in CAD; a JSON-LD block that doesn't parse
  plan-name         NPS Essentials (retired 2026-12-29; only section 9 of the Terms still has it, word for word), The Peak
                    System, Peak (not "Northern Peak"), Base System / Base, NPS Team
  trial             a trial of any length but 14 days, "charged at checkout", "first month is charged", a
                    "Your 14 days start ..." sentence that isn't site_facts.TRIAL_START, a card saved at sign-up, or free days
                    that wait for a line to go live
  guarantee         any guarantee (the booked-job guarantee is retired)
  integrations      any integration claim (not built)
  live-in-days      the retired "7-10 days" go-live promise
  old-checkout      a link to /api/checkout or /start/... (retired 2026-12-22)
  signup-closed     a link to the app's /start while site_facts.SIGNUP_OPEN is False, or one that names no sold plan
  script-price      a retired plan key or price inside an inline script (tracking values, calculators)
  reactivation      while site_facts.REACTIVATION_SOLD is False (Matt, 2026-12-22): any claim that past customers are
                    reminded, reactivated or brought back (plan lists, pricing cards, JSON-LD, llms.txt, FAQs), the
                    "Customer Retention" feature name, "generate repeat business" / "repeat customers", "service
                    reminders", a demo row labelled "Past customer . reminder", or "coming soon". The guide page
                    (REACTIVATION_GUIDE_PAGE) may give advice about past customers, but fails on any "included in" /
                    "part of NPS Lite / Solo / Complete" claim, any JSON-LD Offer, and "coming soon"
  porting           an offer to move (port) a number in or out: "port your number", "move my number over to ...",
                    "transfer your number to ...", "port-in", "number porting"
  number            the retired business-number wording (Matt's final decision, 2026-12-22, which follows Stone
                    Systems: a dedicated local number comes with the subscription, the customer keeps their existing
                    number, nothing is ported, owned or forwarded after the plan ends): "30 days" or "thirty days" in a
                    sentence about a number or forwarding; forwarding "after your plan ends / you leave / you cancel";
                    "stays with us" / "stays with Northern Peak"; "we keep the number", "keep your business number",
                    "the number is yours", "yours to keep", "number ownership", "moved to another provider";
                    the word "port" in any form
                    ("port", "ported", "porting", "portability", "port-out"); "transfer" or "release" in a sentence
                    about a number. terms.html must also carry section 9 exactly as Matt wrote it
                    (site_facts.TERMS_NUMBER_HEADING, then site_facts.TERMS_NUMBER_SECTION and nothing else)
  demo-format       the demo described as a phone call ("phone call", "by phone", "we'll call you") or as anything
                    but 15 minutes, or a sentence that puts the demo on Google Meet without saying 15 minutes (the
                    Privacy Policy's list of providers is exempt); it is a free 15-minute Google Meet
  followup-wording  an open-ended follow-up promise: "until the customer replies", "until they answer / say yes or
                    no / book", "follows up forever", "never stops"; the app sends up to three over 10 days

Added 2026-12-29 (D:/np-wt/setup/website/11-build-changes.md, part 5):

  trial-button      "Start your free trial" that goes anywhere but pricing#plans or a sign-up link, that doesn't carry the plan on
                    /lite, /solo and /complete, or that appears at all while SIGNUP_OPEN is False
  button-names      "Get Started", "See the two plans", "Sign up, $0" or "Book a Demo" on a button
  retired-lines     "Catch the next job", "One plan", "Atlantic Canada" and their like; TODO
  price-cad         one of the six prices without CAD in its sentence, card or description (CA$ is fine)
  price-tax         "No GST added" or "the price you see is the full price"
  fine-print        a disclaimer outside terms.html and privacy.html ("Sell the vacation, not the headache", owner,
                    2026-12-29), or a pricing page that doesn't say we email before the first charge
  where             the other SOLD_WHERE value's words anywhere, "across Canada" or "everywhere in Canada" (only with "except Quebec",
                    and only when SOLD_WHERE is canada_minus_quebec), or hidden data that names other places than site_facts.AREAS
  example-names     old example businesses, or a made-up number outside 555-0100 to 555-0199
  nps-explained     the first "NPS" in the main part with no "Northern Peak Systems" before it or beside it
  own-phone         "on your own phone" beside try, test or call
  hours             "24/7" or "opens 24" about us, "business day", opening hours in the hidden data
  trial             another number of free days; free days that start at sign-up or with an "office line" (they start when NPS can
                    work for the customer); a card saved at sign-up (it is added later)
  signup-closed     a link to the app's sign-up, "sign up tonight", "the minute you sign up", "No card needed" and their like while
                    SIGNUP_OPEN is False, or a page that says sign-up is closed or coming
  deposit           "ask for a deposit" on a page that never says "where your province allows it"
  trial-once        TRIAL_START twice in one section (each plan card may have its own)
  voice             seamless, streamline, all-in-one, powerful
  all-plans         a page that sells and doesn't name the three plans with their prices
  missed-call       "every missed call": only new callers get the text
  zapier, books     Zapier; QuickBooks while BOOKS_ON is False (an article may name it)
  check-in          "check-in" outside an example text: quotes get follow-ups
  solo-named        missed calls, voicemail, a business number or job profit on a page (or in its description) that never says NPS Solo
  offer-mix         two plans' prices in one hidden entry, or an entry for Lite or Solo that sells what the plan doesn't have

Added for the three plans (16-three-plans-brief.md):

  plan-price        a plan's name beside another plan's price ("NPS Solo, $247"), or a plan card with a price that isn't its own
  two-plans         "both plans", "two plans", "either plan"
  website-plan      the website we build promised in every plan, in Lite or in Solo: it is in NPS Complete only
  lite-claim        a business number, missed calls, voicemail, the inbox, texting from NPS or job profit said of NPS Lite, on /lite with
                    no NPS Solo beside it, or under the tag "In every plan"
  reply-stop        "stops when they reply" about Lite, or where nothing near it says NPS Solo: on Lite a reply lands in the owner's own
                    mailbox, so a follow-up stops when the customer answers the estimate online or the owner taps "They answered"

Pages in site_facts.RETIRED_PAGES (work.html, platform.html) are still in the folder and are skipped.

    python -I scripts/check_site_facts.py --root DIR       a trial copy made with scripts/site/build.py --out DIR
                                                           (set NPS_TRY_SOLD_WHERE / NPS_TRY_SIGNUP to match it)

terms.html and privacy.html hold the live versions word for word, and the rules skip them while they do (LIVE_LEGAL below); section 9 of
the Terms is always read. The legacy clause in terms.html is skipped when it sits between <!-- legacy-plans:start --> and
<!-- legacy-plans:end -->. A sentence a person has reviewed and kept goes in REVIEWED below (page, rule, phrase).

App catalogue checks (northern-peak/packages/core/src, read only; by default D:/np-wt/solo-join while it's there, else the older copy
beside the site). What waits for the app's three plans is a NOTE, and a failure with --release: each plan (found by its sign-up code,
site_facts.PLANS[...]["code"]) with its label, monthly and yearly price, that it is on sale, its lines when the app has them, no other
plan on sale, the app's open provinces against SOLD_WHERE, the trial line, the yearly note and the cancel line. Always a failure:
TRIAL_DAYS, the quote follow-up days (send-window.ts FOLLOWUP_OFFSETS_DAYS) and the visit reminder's timing. The app's "Move my number
over" setup choice and any number status for porting are notes.
Exit code 1 when anything fails.
"""
from __future__ import annotations

import argparse
import hashlib
import html as htmllib
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # isolated mode (-I) leaves the site root off sys.path
import site_facts as F  # noqa: E402

_APPS = (Path("D:/np-wt/solo-join/packages/core/src"), ROOT.parent.parent / "northern-peak" / "packages" / "core" / "src")
DEFAULT_APP_SRC = next((p for p in _APPS if p.is_dir()), _APPS[-1])

SKIP_DIRS = {"work", "campground", "blog_posts", "docs", "seo", "scripts", "netlify", "node_modules", "img",
             "fonts", "reference", ".git", ".claude", ".vscode"}

# Sentences a person reviewed and kept: (page glob, rule, phrase regex). Keep this list short.
REVIEWED = [
    # The owner's own homepage top has no "(NPS)" in it; the header beside it says Northern Peak Systems.
    ("index.html", "nps-explained", r"."),
    # He took the trial small print out from under the first button (December 29, 2026). It stays by the prices and the last button.
    ("index.html", "trial-button", r"Run your business"),
    # Advice to contractors about their OWN guarantee, not an NPS promise.
    ("blog/contractor-website-not-getting-leads.*", "guarantee", r"any guarantee right on the page"),
    # The study on calling a new lead back fast, not our sign-up.
    ("blog/contractor-website-not-getting-leads.*", "signup-closed", r"within a minute of receiving a lead"),
    # Warning about agencies that promise rankings, quoting Google.
    ("blog/why-isnt-my-business-on-google-maps.*", "guarantee", r"promises a guaranteed spot"),
    # A town's business licence fee, sourced; not an NPS price.
    ("locations/spruce-grove.*", "period-price", r"\$440 a year"),
    # The plain statement on the guide page that NPS doesn't remind past customers (no date, no "coming soon").
    ("features/marketing-campaigns.*", "reactivation", r"(?:doesn.t|does not|isn.t|is not)[^.]{0,80}\bNPS\b|\bNPS(?: Lite| Solo| Complete)? (?:doesn.t|does not)"),
]

# ---------------------------------------------------------------- app catalogue


class AppCatalog:
    def __init__(self, src: Path):
        self.src = src
        self.plans: dict[str, dict] = {}
        self.trial_days: int | None = None
        self.reassurance: str | None = None
        self.annual_note: str | None = None
        self.cancel_line: str | None = None
        self.followup_days: tuple[int, ...] | None = None
        self.reminder_hours: int | None = None
        self.number_choices: tuple[str, ...] = ()
        self.porting_statuses: tuple[str, ...] = ()
        self.provinces: tuple[str, ...] | None = None

    @classmethod
    def load(cls, src: Path) -> "AppCatalog | None":
        ent = src / "entitlements.ts"
        if not ent.is_file():
            return None
        cat = cls(src)
        text = ent.read_text(encoding="utf-8")
        months = re.search(r"ANNUAL_MONTHS_CHARGED\s*=\s*(\d+)", text)
        annual_months = int(months.group(1)) if months else None
        body = text[text.index("PLAN_CATALOG"):] if "PLAN_CATALOG" in text else ""
        for m in re.finditer(r"^\s{2}(\w+):\s*\{(.*?)^\s{2}\},", body, re.S | re.M):
            key, block = m.group(1), m.group(2)
            plan: dict = {"key": key}
            if lab := re.search(r'label:\s*"([^"]+)"', block):
                plan["label"] = lab.group(1)
            mc = re.search(r"monthlyCents:\s*(null|\d+)", block)
            plan["monthly"] = None if not mc or mc.group(1) == "null" else int(mc.group(1))
            ac = re.search(r"annualCents:\s*(null|annual\((\d+)\)|\d+)", block)
            if not ac or ac.group(1) == "null":
                plan["annual"] = None
            elif ac.group(2):
                plan["annual"] = int(ac.group(2)) * annual_months if annual_months else None
            else:
                plan["annual"] = int(ac.group(1))
            sel = re.search(r"sellable:\s*(true|false)", block)
            plan["sellable"] = bool(sel and sel.group(1) == "true")
            lines = re.search(r"signupLines:\s*\[(.*?)\]", block, re.S)
            plan["lines"] = re.findall(r'"([^"]+)"', lines.group(1)) if lines else []
            feats = re.search(r"features:\s*(\w+)", block)
            plan["features_ref"] = feats.group(1) if feats else None
            plan["blurb"] = (re.search(r'blurb:\s*"([^"]*)"', block) or [None, ""])[1]
            cat.plans[key] = plan
        billing = src / "billing.ts"
        if billing.is_file():
            if td := re.search(r"export const TRIAL_DAYS\s*=\s*(\d+)", billing.read_text(encoding="utf-8")):
                cat.trial_days = int(td.group(1))
        window = src / "send-window.ts"
        if window.is_file():
            if fo := re.search(r"FOLLOWUP_OFFSETS_DAYS\s*=\s*\[([\d,\s]+)\]", window.read_text(encoding="utf-8")):
                cat.followup_days = tuple(int(x) for x in re.findall(r"\d+", fo.group(1)))
        visits = src / "appointments.ts"
        if visits.is_file():
            if rh := re.search(r"REMINDER_DAY_BEFORE_HOURS\s*=\s*(\d+)", visits.read_text(encoding="utf-8")):
                cat.reminder_hours = int(rh.group(1))
        for ts in sorted(src.glob("*.ts")):
            found = re.search(r"\b(?:OPEN|SOLD)_PROVINCES\b[^=\n]*=\s*(?:new Set\()?\[([^\]]*)\]", ts.read_text(encoding="utf-8"))
            if found:
                cat.provinces = tuple(re.findall(r'"([A-Z]{2})"', found.group(1)))
                break
        types = src / "types.ts"
        if types.is_file():
            if ns := re.search(r"NUMBER_STATUSES\s*=\s*\[([^\]]*)\]", types.read_text(encoding="utf-8")):
                cat.porting_statuses = tuple(s for s in re.findall(r'"(\w+)"', ns.group(1)) if s.startswith("porting"))
        signup = src / "signup.ts"  # being built (ADR 0018); optional
        if signup.is_file():
            st = signup.read_text(encoding="utf-8")
            mail = src / "nps-email.ts"  # the line lives there since December 2026
            if r := re.search(r"export const SIGNUP_REASSURANCE\s*=\s*`([^`]*)`", st + (mail.read_text(encoding="utf-8") if mail.is_file() else "")):
                cat.reassurance = r.group(1).replace("${TRIAL_DAYS}", str(cat.trial_days))
            if n := re.search(r'export const SIGNUP_ANNUAL_NOTE\s*=\s*"([^"]*)"', st):
                cat.annual_note = n.group(1)
            if c := re.search(r'"(To cancel[^"]*)"', st):
                cat.cancel_line = c.group(1)
            if nc := re.search(r"NUMBER_CHOICES\s*=\s*\[([^\]]*)\]", st):
                cat.number_choices = tuple(re.findall(r'"(\w+)"', nc.group(1)))
        return cat

    def unsold_prices(self) -> set[int]:
        out = set()
        for key, p in self.plans.items():
            if key in {p["code"] for p in F.PLANS.values()}:
                continue
            for cents in (p.get("monthly"), p.get("annual")):
                if cents:
                    out.add(cents // 100)
        return out


def check_app(cat: AppCatalog) -> tuple[list[str], list[str], list[str]]:
    """(failures, waiting, notes) comparing site_facts with the app. Waiting: what the app has to have before the site goes up. main()
    prints it as a NOTE, and as a failure with --release."""
    fails, waiting, notes = [], [], []
    codes = {p["code"]: p for p in F.PLANS.values()}
    for code, p in codes.items():
        app = cat.plans.get(code)
        if not app:
            waiting.append(f"no '{code}' plan yet: the site sells {p['label']}, {p['monthly_line']}")
            continue
        for what, theirs, ours in (("label", app.get("label"), p["label"]),
                                   ("monthly price in cents", app.get("monthly"), p["monthly"] * 100),
                                   ("yearly price in cents", app.get("annual"), p["annual"] * 100)):
            if theirs != ours:
                waiting.append(f"{code} {what}: app {theirs!r}, site {ours!r}")
        if not app.get("sellable"):
            waiting.append(f"the site sells {p['label']} and the app doesn't yet ('{code}' has sellable: false)")
        if not app.get("lines"):
            notes.append(f"the app has no sign-up lines for {p['label']} to compare with the site's")
        elif tuple(re.sub(r"\benquir", "inquir", x) for x in app["lines"]) not in (tuple(p["lines"]), tuple(p["ticks"])):
            waiting.append(f"{p['label']} lines differ: app {app['lines']}, site {list(p['lines'])} (or its four ticks)")
    for key, plan in cat.plans.items():
        if plan.get("sellable") and key not in codes:
            waiting.append(f"the app still sells '{key}' ({plan.get('label')}); the site sells {', '.join(p['label'] for p in codes.values())}")
    if cat.provinces is None:
        waiting.append(f"no list of open provinces yet; the site says: {F.PLACE_LINE}")
    elif F.SOLD_WHERE != "opening" and set(cat.provinces) != set(F.OPEN_PROVINCE_CODES):
        waiting.append(f"open provinces: app {sorted(cat.provinces)}, site {sorted(F.OPEN_PROVINCE_CODES)} (SOLD_WHERE = {F.SOLD_WHERE!r})")
    for what, theirs, ours in (("trial line", cat.reassurance, F.TRIAL_START), ("yearly note", cat.annual_note, F.ANNUAL_NOTE),
                               ("cancel line", cat.cancel_line, F.CANCEL_LINE)):
        if theirs is not None and theirs != ours:
            waiting.append(f"{what}: app {theirs!r}, site {ours!r}")
    if cat.trial_days is not None and cat.trial_days != F.TRIAL_DAYS:
        fails.append(f"trial days: app {cat.trial_days}, site {F.TRIAL_DAYS}")
    if cat.followup_days is not None and cat.followup_days != F.FOLLOWUP_DAYS:
        fails.append(f"quote follow-up days: app {list(cat.followup_days)} (send-window.ts FOLLOWUP_OFFSETS_DAYS), "
                     f"site {list(F.FOLLOWUP_DAYS)}: the site's '{F.FOLLOWUP_SHORT}' no longer matches the app")
    if cat.reminder_hours is not None and F.EVENING_REMINDER:  # still counted in hours: 24 before the visit, not the evening before
        fails.append(f"the site says the visit reminder goes the evening before; this app sends it {cat.reminder_hours} hours before "
                     "(appointments.ts REMINDER_DAY_BEFORE_HOURS). Point --app-src at the version that goes up; if that is this one, "
                     "EVENING_REMINDER has to be False in site_facts.py")
    elif cat.reminder_hours is None and (cat.src / "appointments.ts").is_file() and not F.EVENING_REMINDER:
        notes.append("the app no longer counts the visit reminder in hours (appointments.ts): if it goes the evening before now, "
                     "set EVENING_REMINDER to True in site_facts.py and build the site again")
    if "move" in cat.number_choices:
        notes.append("app setup list still offers 'Move my number over to Northern Peak' (signup.ts NUMBER_CHOICES "
                     "'move'); Matt's number decision (2026-12-22) removes it. App change: drop the 'move' choice")
    if cat.porting_statuses:
        notes.append(f"app number statuses still include {list(cat.porting_statuses)} (types.ts NUMBER_STATUSES); "
                     "no porting feature is built or offered (Matt, 2026-12-22). App change: retire those statuses "
                     "once no row uses them")
    return fails, waiting, notes


# ---------------------------------------------------------------- reading a page

KEEP_ATTRS = re.compile(r'\s(?:content|alt|aria-label|title|placeholder)\s*=\s*"([^"]*)"', re.I)
ENTITY = re.compile(r"&(?:#\d+|#x[0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")
SCRIPT = re.compile(r"<script\b([^>]*)>(.*?)</script>", re.S | re.I)
HIDDEN = re.compile(r"<style\b.*?</style>|<!--.*?-->|<svg\b.*?</svg>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")
MD_LINK = re.compile(r"(?<=\])\(([^)\s]+)\)")
HREF = re.compile(r'\shref\s*=\s*"([^"]*)"', re.I)
LEGACY = re.compile(r"<!--\s*legacy-plans:start\s*-->.*?<!--\s*legacy-plans:end\s*-->", re.S)


def _blank(s: str) -> str:
    return re.sub(r"[^\n]", " ", s)


class Page:
    """A page's visible text with a map back to source offsets (for line numbers)."""

    def __init__(self, path: Path, rel: str):
        self.path, self.rel = path, rel
        self.src = path.read_text(encoding="utf-8", errors="replace")
        self.is_html = path.suffix == ".html"
        self.scripts: list[tuple[int, str]] = []
        self.ldjson: list[tuple[int, str]] = []
        self.hrefs: list[tuple[int, str]] = []
        masked = self.src
        legacy = [(m.start(), m.end()) for m in LEGACY.finditer(self.src)]
        if self.is_html:
            masked = self._mask_html(masked)
        else:  # the address behind a link isn't read, and its dots don't end a sentence
            self.hrefs = [(m.start(1), m.group(1)) for m in MD_LINK.finditer(masked)]
            masked = MD_LINK.sub(lambda m: _blank(m.group()), masked)
        for a, b in legacy:  # the legacy clause is not checked
            masked = masked[:a] + _blank(masked[a:b]) + masked[b:]
            self.hrefs = [(o, h) for o, h in self.hrefs if not a <= o < b]
        self.text, self.offs = self._decode(masked)

    def _mask_html(self, s: str) -> str:
        out = s
        for m in SCRIPT.finditer(s):
            if "application/ld+json" in m.group(1).lower():
                self.ldjson.append((m.start(2), m.group(2)))
                out = out[:m.start()] + _blank(s[m.start():m.start(2)]) + s[m.start(2):m.end(2)] + _blank(s[m.end(2):m.end()]) + out[m.end():]
            else:
                self.scripts.append((m.start(2), m.group(2)))
                out = out[:m.start()] + _blank(s[m.start():m.end()]) + out[m.end():]
        for m in HIDDEN.finditer(out):
            out = out[:m.start()] + _blank(m.group()) + out[m.end():]
        chars = list(out)
        for m in TAG.finditer(out):
            tag = m.group()
            for h in HREF.finditer(tag):
                self.hrefs.append((m.start() + h.start(1), htmllib.unescape(h.group(1))))
            keep = [(m.start() + a.start(1), m.start() + a.end(1)) for a in KEEP_ATTRS.finditer(tag)]
            for i in range(m.start(), m.end()):
                if chars[i] != "\n":
                    chars[i] = " "
            for a, b in keep:  # attribute values a visitor or a search engine reads, set apart by a full stop
                chars[a:b] = list(out[a:b])
                if a > m.start():
                    chars[a - 1] = "."
        return "".join(chars)

    @staticmethod
    def _decode(masked: str) -> tuple[str, list[int]]:
        parts, offs, i = [], [], 0
        for m in ENTITY.finditer(masked):
            parts.append(masked[i:m.start()])
            offs.extend(range(i, m.start()))
            dec = htmllib.unescape(m.group())
            parts.append(dec)
            offs.extend([m.start()] * len(dec))
            i = m.end()
        parts.append(masked[i:])
        offs.extend(range(i, len(masked)))
        text = "".join(parts)
        text = text.translate({0xA0: " ", 0x2011: "-", 0x2010: "-", 0x202F: " ", 0x2009: " "})
        return text, offs

    def line_of(self, text_pos: int) -> int:
        src_pos = self.offs[min(text_pos, len(self.offs) - 1)] if self.offs else 0
        return self.src.count("\n", 0, src_pos) + 1

    def line_of_src(self, src_pos: int) -> int:
        return self.src.count("\n", 0, src_pos) + 1


# ---------------------------------------------------------------- the rules

NUM = r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\.\d{2})?(?![\d,]*\d)"
MONTHLY = re.compile(NUM + r"\s*(?:CAD\s*)?(?:/\s*mo(?:nth)?\b|a\s+month\b|per\s+month\b|each\s+month\b|(?-i:monthly)\b|/\s*m\b)", re.I)
YEARLY = re.compile(NUM + r"\s*(?:CAD\s*)?(?:/\s*y(?:ea)?r\b|a\s+year\b|per\s+year\b|each\s+year\b|(?-i:yearly)\b|annually\b|/\s*annum\b)", re.I)
ANY_PRICE = re.compile(NUM)
PLAN_NAMES = [
    (re.compile(r"\bThe\s+Peak\s+System\b|\bPeak\s+System\b"), "The Peak System (retired)"),
    (re.compile(r"(?<!Northern )(?<!Northern\n)(?<!The )\bPeak\b(?!\s+System\b)(?!\s*season)"), "Peak (retired plan name)"),
    (re.compile(r"\bBase\b(?!\s*camp)"), "Base (retired plan name)"),
    (re.compile(r"\bNPS\s+Team\b|\bTeam\s+plan\b"), "NPS Team (not sold)"),
    (re.compile(r"\bEssentials?\b"), "NPS Essentials (retired plan name)"),
]
TRIAL_LEN = re.compile(r"\b(\d+)\s*-?\s*days?\s+(?:free\s+)?trial\b|\btrial\s+(?:of|for)\s+(\d+)\s+days\b|\bfree\s+for\s+(\d+)\s+days\b", re.I)
TRIAL_OLD = re.compile(r"charged\s+at\s+checkout|first\s+month(?:'s|\u2019s)?\s+(?:is\s+)?charged|pay\s+at\s+checkout", re.I)
TRIAL_SENTENCE = re.compile(r"Your\s+\d+\s+(?:free\s+)?days\s+(?:start|begin)[^.]*\.")
CARD_AT_SIGNUP = re.compile(r"\bsav(?:e|es|ed|ing)\s+(?:a|your|the)\s+card\b|\bcard\s+(?:that\s+)?(?:you(?:['\u2019]ve)?\s+saved|is\s+saved)\b|\bsaved\s+card\b|\bcard\s+on\s+file\b", re.I)
DAYS_START = re.compile(r"\bdays?\b[^.\n]{0,40}\b(?:start|begin)s?\b[^.\n]{0,40}\b(?:sign[- ]?up|sign\s+up|right\s+away|today|tonight|the\s+minute|the\s+day\s+you)\b"
                        r"|\bdays?\b[^.\n]{0,40}\b(?:start|begin)s?\b[^.\n]{0,40}\boffice\s+line\b", re.I)
# While sign-up is closed nobody can do it alone, tonight or in a minute; and no page says that it is closed or coming.
SIGNUP_WORDS = re.compile(r"\bsign(?:s|ing)?\s+up\s+(?:tonight|today|now|online|in\s+(?:a|one|two|five|\d+)\s+minutes?)\b|\bin\s+the\s+app\s+(?:the\s+minute|right\s+away|tonight)\b"
                          r"|\b(?:the\s+minute|as\s+soon\s+as|the\s+moment)\s+you\s+sign\s+up\b|\bwithin\s+a\s+minute\b|\bcreate\s+your\s+(?:own\s+)?account\s+(?:now|today|tonight)\b"
                          r"|\bsign-?up\s+(?:is\s+)?(?:closed|opens?\s+soon|isn['\u2019]t\s+open)\b|\bopening\s+soon\b|\bNo\s+card\s+needed\b", re.I)
# Deposits: the provinces have their own rules, so the promise always has these words close by.
DEPOSIT = re.compile(r"\b(?:ask\s+for|take|collect|request|set|add|get)s?\s+(?:a|your|the)\s+deposit\b", re.I)
DEPOSIT_OK = re.compile(r"\bprovince\s+allows\b", re.I)
GUARANTEE = re.compile(r"\bguarantee(?:d|s)?\b", re.I)
INTEGRATIONS = re.compile(r"\bintegrat(?:ion|ions|es|ed|ing)\b", re.I)
LIVE_IN_DAYS = re.compile(r"\b7\s*(?:-|\u2013|\u2014|to)\s*10\s+(?:business\s+)?days\b", re.I)
SCRIPT_PRICE = re.compile(r"(?:\b(?:value|MONTH|PRICE|price|amount)\b\s*[:=][^;\n]*?\b(97|297|397|3970)\b)|(?:base\|peak|peak\|base|['\"](?:peak|base)['\"])")
OLD_CHECKOUT = re.compile(r"(?:^|/)api/checkout\b|(?:^|/)start/[a-z]")
# Decision 3 (Matt, 2026-12-22): reminders to past customers are off public pricing while REACTIVATION_SOLD is False.
APOS = "['\u2019]"
REACTIVATION = re.compile(
    r"past[- ]customers?\s+(?:are\s+|get\s+|gets\s+|being\s+|will\s+be\s+)?remind"
    r"|remind(?:s|ed|ing|ers?)?\s+(?:sent\s+)?(?:to\s+|for\s+|of\s+)?(?:your\s+|our\s+|their\s+)?(?:past|previous|old|former)\s+customers"
    r"|reminded\s+to\s+book\s+again"
    r"|past[- ]customer\s+(?:reminders?|reactivation|campaigns?|check-?ins?)"
    r"|\breactivat\w*"
    r"|\bbring(?:s|ing)?\s+(?:back\s+)?(?:your\s+)?(?:past\s+|previous\s+)?customers\s+back\b|\bbring(?:s|ing)?\s+back\s+(?:your\s+)?(?:past|previous)\s+customers"
    r"|\bseasonal\s+(?:reminders?|campaigns?|check-?ins?)"
    r"|\btext(?:s|ed|ing)?\s+(?:your\s+)?past\s+customers"
    r"|past\s+customers\s+(?:call\s+(?:you\s+)?back|hear\s+from\s+you)"
    r"|\bcustomer\s+retention\b"
    r"|\b(?:generat|driv|win|winn|get|gett|earn|bring|land)\w*\s+(?:in\s+)?(?:more\s+)?repeat\s+(?:business|work|jobs|customers)\b"
    r"|\brepeat\s+customers\b"
    r"|\bservice\s+reminders?\b"
    r"|past[- ]customers?\W{1,8}(?:service\s+)?(?:reminders?|check-?ins?)\b"
    r"|\bcoming\s+soon\b", re.I)
GUIDE_CLAIM = re.compile(r"(?:included\s+in|part\s+of|comes?\s+with)\s+(?:your\s+)?(?:NPS\s+(?:Lite|Solo|Complete)|every\s+plan)|\bcoming\s+soon\b", re.I)
GUIDE_NEGATION = re.compile(r"\b(?:not|n" + APOS + r"t|no)\b", re.I)
# Decision 2: no number moved (ported) in or out.
PORTING = re.compile(
    r"\b(?:port|transfer|move|bring)(?:s|ed|ing)?\s+(?:in\s+|over\s+)?(?:your|my|their|the)\s+(?:(?:existing|current|old|own|business|phone|cell|office)\s+){0,3}number\s+(?:over\s+)?(?:to|into|in|across)\b"
    r"|\bport(?:ed|ing)?[- ]in\b|\bnumber\s+port(?:ing|ability)\b|\bport(?:ing)?\s+(?:your|my|their)\s+(?:\w+\s+){0,2}number"
    r"|\bmove\s+my\s+number\b", re.I)
# Matt's final business-number decision (2026-12-22, northern-peak/docs/BUSINESS_NUMBER_DECISION_2026-12-22.md).
THIRTY_DAYS = re.compile(r"\b(?:30|thirty)[\s-]+days?\b|\b30-day\b", re.I)
NUMBER_OR_FORWARD = re.compile(r"\bnumbers?\b|\bforward", re.I)
NUMBER_WORD = re.compile(r"\bnumbers?\b", re.I)
FORWARD_AFTER = re.compile(
    r"\bforward\w*\b[^.\n]{0,80}?\bafter\s+(?:your\s+(?:plan|subscription)|the\s+(?:plan|subscription)|you\s+(?:leave|cancel)|cancell?ation|it\s+ends)", re.I)
NUMBER_OLD = re.compile(
    r"\b(?:stays?|remains?)\s+with\s+(?:us|Northern\s+Peak(?:\s+Systems)?|NPS)\b"
    r"|\b(?:we|NPS|Northern\s+Peak(?:\s+Systems)?)\s+keeps?\s+(?:the|your)\s+(?:\w+\s+){0,2}number\b"
    r"|\bkeep(?:s|ing)?\s+(?:the|your|this)\s+(?:(?:business|NPS|new|local|dedicated)\s+){1,3}(?:phone\s+)?number\b"
    r"|\bkeep(?:s|ing)?\s+the\s+number\b(?!\s+(?:you|your\s+customers|customers|people|they)\s+(?:already|have|know))"
    r"|\bnumber\s+(?:is|stays|remains)\s+yours\b|\byours\s+to\s+keep\b|\bnumber\s+ownership\b"
    r"|\bown(?:s|ership\s+of)?\s+(?:the|your)\s+(?:\w+\s+){0,2}number\b"
    r"|\b(?:moved|taken|transferred)\s+to\s+another\s+(?:provider|carrier|phone\s+company)\b", re.I)
PORT_WORD = re.compile(r"\bport(?:s|ed|ing|ability|able)?\b(?:[- ](?:in|out)\b)?", re.I)
TRANSFER_RELEASE = re.compile(r"\btransfer\w*|\breleas\w*", re.I)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\u2019", "'")).strip()


# Decision 4: the demo is a free 15-minute Google Meet.
DEMO_PHONE = re.compile(r"\bphone\s+call\b|\bby\s+phone\b|\bover\s+the\s+phone\b|\bon\s+the\s+phone\b|\bzoom\b|\bteams\s+call\b", re.I)
# (a missed-call text saying "we'll call you right back" is fine: that's the caller, not the demo)
WE_CALL_YOU = re.compile(r"\bwe(?:" + APOS + r"ll|\s+will)\s+(?:give\s+you\s+a\s+)?call\b(?!\s+(?:you\s+)?(?:right\s+|straight\s+)?back)", re.I)
DEMO_WORD = re.compile(r"\bdemo\b", re.I)
GOOGLE_MEET = re.compile(r"\bGoogle\s+Meet\b")
FIFTEEN = re.compile(r"\b15\b|\bfifteen\b", re.I)
MINUTES = re.compile(r"\b(\d+)[\s-]*min(?:ute)?s?\b", re.I)
# Decision 5: quote follow-ups are up to three over 10 days, never open-ended.
FOLLOWUP_OPEN = re.compile(
    r"\buntil\s+(?:the\s+|a\s+|each\s+|every\s+|your\s+)?(?:customer|customers|homeowner|homeowners|client|clients|lead|leads|they|someone|people|it|the\s+job)"
    r"\s+(?:(?:finally|actually)\s+)?(?:reply|replies|replied|respond|responds|answer|answers|book|books|is\s+booked|says?|decides?|gets?\s+back|buy|buys|hires?)\b"
    r"|\buntil\s+(?:answered|replied|they(?:'re|\u2019re)?\s+booked)\b"
    r"|\bfollow(?:s|ed|ing)?[- ]?up\s+forever\b|\bnever\s+(?:stops?|gives?\s+up)\b|\bkeeps?\s+(?:on\s+)?(?:following|chasing)\b"
    r"|\bhandles?\s+the\s+chase\s+until\b", re.I)


# The Terms (2.2.1) and the Privacy Policy (2.2) are the live ones, word for word. They describe NPS Essentials and a saved card until the owner
# puts 3.0 up, so the rules for new pages don't read them. One changed word, and every rule does.
#     python -I scripts/check_site_facts.py --legal     the two numbers, after new versions went in on purpose
LIVE_LEGAL = {"terms.html": "633c07400d7803ea", "privacy.html": "84c9ca6e32d13d75"}
LEGAL_BODY = re.compile(r"<main\b.*?</main>", re.S)


def legal_print(src: str) -> str:
    body = LEGAL_BODY.search(re.sub(r"<!--.*?-->|<(style|script|svg)\b.*?</\1>", " ", src, flags=re.S))
    words = re.sub(r"\s+", "", htmllib.unescape(TAG.sub(" ", body.group() if body else src)))  # the words, not the spaces a tag leaves
    return hashlib.sha256(words.encode("utf-8")).hexdigest()[:16]


def check_section9(page: Page, add):
    flat = _norm(page.text)
    for para in F.TERMS_NUMBER_SECTION:
        if _norm(para) not in flat:
            add("number", 0, f"terms.html section 9 is missing Matt's wording: {para}")
    for problem in terms_section9_problems(page.src):
        add("number", 0, problem)


def check_page(page: Page, retired: set[int], findings: list):
    if LIVE_LEGAL.get(page.rel) == legal_print(page.src):
        if page.rel == "terms.html":
            check_section9(page, lambda rule, pos, words: findings.append((page.rel, 1, rule, words[:140])))
        return

    def add(rule, pos, snippet, src=False):
        line = page.line_of_src(pos) if src else page.line_of(pos)
        for glob, r, phrase in REVIEWED:
            if r == rule and Path(page.rel).match(glob) and re.search(phrase, snippet):
                return
        findings.append((page.rel, line, rule, snippet.strip()[:140]))

    t = page.text
    monthly = {p["monthly"] for p in F.PLANS.values()}
    yearly = {p["annual"] for p in F.PLANS.values()}

    def context(m, before=40, after=60):
        return re.sub(r"\s+", " ", t[max(0, m.start() - before):m.end() + after])

    for m in ANY_PRICE.finditer(t):
        n = int(m.group(1).replace(",", ""))
        if n in retired:
            add("retired-price", m.start(), context(m))
    for m in MONTHLY.finditer(t):
        n = int(m.group(1).replace(",", ""))
        if n not in monthly and n not in retired:
            add("period-price", m.start(), context(m))
    for m in YEARLY.finditer(t):
        n = int(m.group(1).replace(",", ""))
        if n not in yearly and n not in retired:
            add("period-price", m.start(), context(m))
    for rx, what in PLAN_NAMES:
        for m in rx.finditer(t):
            if page.rel == "terms.html" and _kept_in_section9(t, m.start()):
                continue
            add("plan-name", m.start(), f"{what}: {context(m)}")
    for m in TRIAL_LEN.finditer(t):
        n = int(next(g for g in m.groups() if g))
        if n != F.TRIAL_DAYS:
            add("trial", m.start(), context(m))
    for m in TRIAL_OLD.finditer(t):
        add("trial", m.start(), context(m))
    for m in TRIAL_SENTENCE.finditer(t):
        sentence = re.sub(r"\s+", " ", m.group())
        if sentence not in (F.TRIAL_START, f"Your {F.TRIAL_DAYS} free days start when it works."):  # "it": the business number, named just before
            add("trial", m.start(), f"not the approved line: {sentence}")
    for m in CARD_AT_SIGNUP.finditer(t):
        add("trial", m.start(), f"no card is saved at sign-up any more: {context(m)}")
    for m in DAYS_START.finditer(t):
        add("trial", m.start(), f"the free days start when NPS can work for them, not at sign-up: {context(m)}")
    if not F.SIGNUP_OPEN:
        for m in SIGNUP_WORDS.finditer(t):
            add("signup-closed", m.start(), f"sign-up is closed (SIGNUP_OPEN): {context(m)}")
    if not page.rel.startswith("blog/"):  # an article may talk about a contractor's own deposit
        for m in DEPOSIT.finditer(t):
            if not DEPOSIT_OK.search(t):
                add("deposit", m.start(), f'"where your province allows it" is nowhere on the page: {context(m)}')
    for m in GUARANTEE.finditer(t):
        add("guarantee", m.start(), context(m))
    for m in INTEGRATIONS.finditer(t):
        add("integrations", m.start(), context(m))
    for m in LIVE_IN_DAYS.finditer(t):
        add("live-in-days", m.start(), context(m))

    guide = Path(page.rel).with_suffix(".html").as_posix() == F.REACTIVATION_GUIDE_PAGE
    if not F.REACTIVATION_SOLD:
        if not guide:
            for m in REACTIVATION.finditer(t):
                add("reactivation", m.start(), context(m))
        else:  # advice is fine; any claim that a plan includes it, or will, is not
            for m in GUIDE_CLAIM.finditer(t):
                sentence = _sentence(t, m.start())
                if "coming soon" in m.group().lower() or not GUIDE_NEGATION.search(sentence):
                    add("reactivation", m.start(), f"guide page claims it: {sentence}")
            if page.ldjson and any(True for _, raw in page.ldjson if '"Offer"' in raw):
                add("reactivation", page.ldjson[0][0], "guide page carries a JSON-LD Offer", src=True)
    for m in PORTING.finditer(t):
        add("porting", m.start(), context(m))
    for m in THIRTY_DAYS.finditer(t):
        sentence = _sentence(t, m.start())
        if NUMBER_OR_FORWARD.search(sentence):
            add("number", m.start(), f"30 days beside a number or forwarding: {sentence}")
    for m in FORWARD_AFTER.finditer(t):
        add("number", m.start(), f"forwarding after the plan ends: {context(m)}")
    for m in NUMBER_OLD.finditer(t):
        add("number", m.start(), context(m))
    for m in PORT_WORD.finditer(t):
        add("number", m.start(), f"porting: {context(m)}")
    for m in TRANSFER_RELEASE.finditer(t):
        sentence = _sentence(t, m.start())
        if NUMBER_WORD.search(sentence):
            add("number", m.start(), f"{m.group().lower()} beside a number: {sentence}")
    if page.rel == "terms.html":
        check_section9(page, add)
    for m in WE_CALL_YOU.finditer(t):
        add("demo-format", m.start(), context(m))
    for m in DEMO_WORD.finditer(t):
        sentence = _sentence(t, m.start())
        if DEMO_PHONE.search(sentence):
            add("demo-format", m.start(), f"demo as a phone call: {sentence}")
        for mm in MINUTES.finditer(sentence):
            if int(mm.group(1)) != F.DEMO_MINUTES:
                add("demo-format", m.start(), f"demo isn't {F.DEMO_MINUTES} minutes: {sentence}")
    if page.rel not in ("privacy.html",):
        for m in GOOGLE_MEET.finditer(t):
            sentence = _sentence(t, m.start())
            if not FIFTEEN.search(sentence):
                add("demo-format", m.start(), f"Google Meet demo without its 15 minutes: {sentence}")
    for m in FOLLOWUP_OPEN.finditer(t):
        add("followup-wording", m.start(), context(m))

    for pos, href in page.hrefs:
        h = href.strip()
        if OLD_CHECKOUT.search(h.split("#")[0].split("?")[0] + ("?" + h.split("?", 1)[1] if "?" in h else "")):
            add("old-checkout", pos, f"href={h}", src=True)
        if F.APP_HOST in h and "/start" in h and (not F.SIGNUP_OPEN or h.split("&")[0] not in F.APP_SIGNUP_URL.values()):
            add("signup-closed", pos, f"href={h}", src=True)
        if "app.northernpeaksystems.ca" in h:
            add("old-login", pos, f"href={h} (the old GoHighLevel login; sign-in is {F.APP_LOGIN_URL})", src=True)

    for pos, code in page.scripts:
        for m in SCRIPT_PRICE.finditer(code):
            add("script-price", pos + m.start(), re.sub(r"\s+", " ", code[max(0, m.start() - 30):m.end() + 30]), src=True)

    for pos, raw in page.ldjson:
        try:
            data = json.loads(raw)
        except ValueError as e:
            add("offer-price", pos, f"JSON-LD does not parse: {e}", src=True)
            continue
        for offer in _offers(data):
            price = offer.get("price")
            cur = offer.get("priceCurrency")
            if price is None:
                continue
            try:
                value = float(str(price).replace(",", ""))
            except ValueError:
                value = None
            if value not in PRICES or cur != F.CURRENCY:
                add("offer-price", pos, f"Offer price={price!r} currency={cur!r}", src=True)

    check_words(page, add)
    if page.is_html:
        def add_line(rule, line, words):
            if not any(r == rule and Path(page.rel).match(glob) and re.search(phrase, words) for glob, r, phrase in REVIEWED):
                findings.append((page.rel, line, rule, words.strip()[:140]))
        check_tree(page, add_line)
    else:
        check_plans([(n, line) for n, line in enumerate(page.src.splitlines(), 1) if line.strip()],
                    lambda rule, line, words: findings.append((page.rel, line, rule, words.strip()[:140])))


# ---------------------------------------------------------------- the rules for the new site (2026-12-29)
# They read the page as a tree, so "in the same section" and "on a button" mean exactly that.

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
QUIET = {"script", "style", "svg", "template"}
INLINE = {"a", "b", "em", "i", "span", "small", "strong", "u", "sup", "sub", "code", "mark", "abbr", "time", "data"}
BLOCKS = {"p", "li", "td", "th", "h1", "h2", "h3", "h4", "dt", "dd", "summary", "figcaption", "label", "caption", "legend", "button", "a", "title"}


class Node:
    __slots__ = ("tag", "attrs", "parent", "kids", "line")

    def __init__(self, tag, attrs, parent, line):
        self.tag, self.attrs, self.parent, self.kids, self.line = tag, dict(attrs), parent, [], line

    def walk(self):
        yield self
        for k in self.kids:
            if isinstance(k, Node):
                yield from k.walk()

    def text(self, skip=lambda n: False) -> str:
        out = []

        def go(n):
            for k in n.kids:
                if isinstance(k, str):
                    out.append(k)
                elif k.tag == "br":
                    out.append(" ")
                elif k.tag not in QUIET and not skip(k):
                    gap = "" if k.tag in INLINE else "\n"
                    out.append(gap)
                    go(k)
                    out.append(gap)
        go(self)
        return _norm("".join(out).replace("\u2011", "-"))

    def up(self, test):
        n = self
        while n is not None and not test(n):
            n = n.parent
        return n

    def has(self, cls: str) -> bool:
        return cls in (self.attrs.get("class") or "").split()


class _Tree(HTMLParser):
    def __init__(self, src: str):
        super().__init__(convert_charrefs=True)
        self.root = self.at = Node("#page", (), None, 1)
        self.feed(src)
        self.close()

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.at, self.getpos()[0])
        self.at.kids.append(n)
        if tag not in VOID:
            self.at = n

    def handle_startendtag(self, tag, attrs):
        self.at.kids.append(Node(tag, attrs, self.at, self.getpos()[0]))

    def handle_endtag(self, tag):
        n = self.at
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.at = n.parent

    def handle_data(self, data):
        self.at.kids.append(data)


PRICES = {p[k] for p in F.PLANS.values() for k in ("monthly", "annual")}
PAIRS = [{float(p["monthly"]), float(p["annual"])} for p in F.PLANS.values()]
CAD = re.compile(r"\bCAD\b|\bCA\$|\bCanadian dollars\b")
# (Not the Alberta line: "For trades in Alberta" stays true wherever else we sell.)
ALL_CANADA = re.compile(r"\b(?:across|(?:every|any)where\s+in|all\s+(?:of|over))\s+Canada\b[^.\n]{0,40}", re.I)
WRONG_PLACES = [F.place_line(v) for v in F.SOLD_WHERE_VALUES if v not in (F.SOLD_WHERE, "alberta")]
WRONG_COUNT = re.compile(r"\b(?:%s)\s+provinces\b" % "|".join(v for v in F.SOLD_WHERE_VALUES if v not in (F.SOLD_WHERE, "alberta")), re.I)
OLD_BUTTONS = ("get started", "see the two plans", "sign up, $0", "book a demo")
EXAMPLE_NAMES = re.compile(r"\b(?:Anchor Plumbing|Ridgeline|Flow Right|Northstar|Bright Line|Summit Yard|Priya)\b|\bSam with\b")  # the owner in every example is Mike
FAKE_NUMBER = re.compile(r"\b555[-. ]?(\d{4})\b")
OWN_PHONE = re.compile(r"\bon your own phone\b", re.I)
TRY_WORDS = re.compile(r"\b(?:try|test|call)(?:s|ed|ing|ies|ied)?\b", re.I)
HOURS = re.compile(r"\bopens? 24\b|\bbusiness days?\b|\b24/7\b", re.I)
ABOUT_US = re.compile(r"\b(?:we|us|our|NPS|Northern Peak)\b", re.I)
VOICE = re.compile(r"\bseamless(?:ly)?\b|\bstreamlin(?:e|es|ed|ing)\b|\ball-in-one\b|\bpowerful(?:ly)?\b", re.I)
PRICE_TAX = re.compile(r"\bno GST added\b|\bthe price you see is the full price\b", re.I)
RETIRED_LINES = re.compile(
    r"(?i:\bcatch the next job\b|\bget paid for the last one\b|\bland the work\b|\bfor Alberta businesses for now\b"
    r"|\bisn['\u2019]t for Quebec\b|\bevery province\b|\bAtlantic Canada\b"
    r"|\byou get the message and call back\b)|\bOne plan\b|\bTODO\b")
EVERY_MISSED = re.compile(r"\bevery missed call(?:er)?s?\b", re.I)
CHECK_IN = re.compile(r"\bcheck-ins?\b", re.I)
# What NPS Lite never has, and what only NPS Complete has.
SOLO_THINGS = re.compile(r"\bjob (?:profit|costs?|costing)\b|\bwhat (?:each|the|a|every) job made\b|\bmissed[- ]calls?\b|\bcall(?:er)?s you miss(?:ed)?\b"
                         r"|\bvoicemails?\b|\bbusiness (?:number|line)\b|\btexts? (?:new )?callers? back\b|\btext-back\b", re.I)
LITE_NEVER = re.compile(SOLO_THINGS.pattern + r"|\bone inbox\b|\bNPS inbox\b|\b(?:by|via) text\b|\bcalls and texts\b", re.I)
PLAN = r"(?:NPS )?(Lite|Solo|Complete)"
NAME_PRICE = re.compile(r"(?<!verything in )(?<!verything in NPS )\b" + PLAN + r"\b((?:(?!\b(?:Lite|Solo|Complete)\b)[^.\n$]){0,60})" + NUM)
PRICE_NAME = re.compile(NUM + r"(?: CAD)?(?: a month| a year)?,? (?:for|on|with) " + PLAN + r"\b")
NAME_LIST = re.compile(r"\b(?:Lite|Solo|Complete)(?:,| and| or|, and| &)\s*(?:NPS )?$")
TWO_PLANS = re.compile(r"\b(?:both|either|(?:the )?two) (?:of (?:the|our) )?(?:NPS )?plans?\b|\bboth Essentials\b", re.I)
ALL_WEBSITE = re.compile(r"\b(?:every|each|any|all(?: three)?(?: of (?:the|our))?) (?:NPS )?plans?\b[^.?!\n]{0,80}\bwebsite\b"
                         r"|\bwebsite\b[^.?!\n]{0,80}\b(?:in|with|on) (?:every|each|any|all(?: three)?) (?:NPS )?plans?\b", re.I)
SITE_CLAIM = re.compile(r"\bwebsites?\b[^.?!]{0,40}\b(?:we|our team|NPS|for you|included|build|built|builds|manage[ds]?|look(?:s|ed)? after)\b|\bmanaged website\b"
                        r"|\b(?:we|our team|NPS) (?:build|builds|built|manage|manages)\b[^.?!]{0,30}\bwebsite\b|\b(?:and|plus|includes?|with|get) a (?:new )?website\b", re.I)
OWN_SITE = re.compile(r"\b(?:you (?:already )?have|you've got|already have|existing|your own) \b|\bwebsite you\b|\bEverything in (?:NPS )?Solo\b", re.I)
NOT_WORD = re.compile(r"\b(?:not|no|never|without|don't|doesn't|isn't)\b", re.I)
REPLY_STOP = re.compile(r"\bstops?\b[^.?!\n]{0,30}\b(?:when|as soon as|once|if|the moment)\b[^.?!\n]{0,25}\b(?:repl(?:y|ies|ied)|texts? (?:you )?back|writes? (?:you )?back)\b", re.I)


def _strings(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from _strings(v)
    elif isinstance(node, list):
        for v in node:
            yield from _strings(v)


def _dicts(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from _dicts(v)
    elif isinstance(node, list):
        for v in node:
            yield from _dicts(v)


def _bare_price(s: str) -> bool:
    return any(int(m.group(1).replace(",", "")) in PRICES for m in ANY_PRICE.finditer(s)) and not CAD.search(s)


# The owner, 2026-12-29: "leave the legal jargon to the privacy and terms pages".
LEGAL_PAGES = ("terms.html", "terms.md", "privacy.html", "privacy.md", "llms.txt")
FINE_PRINT = re.compile(
    r"not a real (?:customer|business)|not real customers|made[- ]up (?:job|customer|business)|may be recorded|computer voice|"
    r"not a promise|napkin math|this is arithmetic|reply STOP|don.t charge GST|GST or HST today|hang up right away|"
    r"You save a card at sign-up, and it.s charged|doesn.t account for|subject to applicable|what you should know first|"
    r"\bno obligation\b|\bno pressure\b|\bor if neither (?:does|fits)\b|\bif it (?:isn|doesn).t (?:a )?fit\b|\bif it doesn.t, we.ll say so\b|\bno set date\b|"
    r"\bUS data\b|\bthat study is old\b|smells? gas|provincial sales tax is added|\bbusiness licen[cs]e\b", re.I)


def check_words(page: Page, add):
    """Rules for the words alone: they hold for .html, .md and llms.txt."""
    t, blog = page.text, page.rel.startswith("blog/")

    def each(rx, rule, test=lambda m, s: True):
        for m in rx.finditer(t):
            s = _sentence(t, m.start())
            if test(m, s):
                add(rule, m.start(), s)

    each(EXAMPLE_NAMES, "example-names")
    each(FAKE_NUMBER, "example-names", lambda m, s: not 100 <= int(m.group(1)) <= 199)
    each(OWN_PHONE, "own-phone", lambda m, s: TRY_WORDS.search(s))
    if not (blog and page.is_html):  # check_tree reads the articles: they may talk about a plumber's hours
        each(HOURS, "hours", lambda m, s: not blog or ABOUT_US.search(s))
    each(VOICE, "voice")
    if page.rel not in LEGAL_PAGES:
        each(FINE_PRINT, "fine-print")
    each(PRICE_TAX, "price-tax")
    each(TWO_PLANS, "two-plans")
    each(RETIRED_LINES, "retired-lines")
    each(EVERY_MISSED, "missed-call")
    each(re.compile(r"\bZapier\b", re.I), "zapier")
    if not F.BOOKS_ON and not blog:
        each(re.compile(r"\bQuickBooks\b", re.I), "books")
    each(WRONG_COUNT, "where")
    if not blog:  # an article may speak of the whole country; a claim about where we sell may not
        each(ALL_CANADA, "where", lambda m, s: F.SOLD_WHERE != "canada_minus_quebec" or "except quebec" not in s.lower())
    flat = _norm(t)
    for line in WRONG_PLACES:
        if line in flat:
            add("where", 0, f"the other SOLD_WHERE line: {line}")
    if not page.is_html:
        for line_no, line in enumerate(page.src.splitlines()):
            if _bare_price(line):
                add("price-cad", sum(len(x) + 1 for x in page.src.splitlines()[:line_no]), line, True)


def _runs(root):
    """(line, words) for every run of text between two block edges: a list row, a cell, a heading or a paragraph never runs into the next."""
    out = []

    def go(n):
        buf, line = [], n.line
        for k in n.kids:
            if isinstance(k, str):
                buf.append(k)
            elif k.tag in INLINE and not any(isinstance(x, Node) and x.tag not in INLINE and x.tag not in QUIET | VOID for x in k.walk()):
                buf.append(k.text())
            elif k.tag not in QUIET:
                out.append((line, "".join(buf)))
                buf, line = [], k.line
                go(k)
        out.append((line, "".join(buf)))
    go(root)
    return [(line, _norm(words)) for line, words in out if words.strip()]


def check_plans(pieces, add_line):
    """What is said of each plan, sentence by sentence. pieces: (line, words)."""
    own = {p["name"].lower(): {p["monthly"], p["annual"]} for p in F.PLANS.values()}
    price = lambda w: int(w.replace(",", ""))  # noqa: E731
    for line, words in pieces:
        for s in re.split(r"(?<=[.!?])\s+", words):
            named = {m.end(2) for m in PRICE_NAME.finditer(s)}  # "$690 CAD for Lite, $1,470 ...": that name already has its price
            for m in NAME_PRICE.finditer(s):  # "Lite, Solo and Complete: $69 ..." is a list, not a pair
                if m.end(1) not in named and price(m.group(3)) in PRICES - own[m.group(1).lower()] and not NAME_LIST.search(s[:m.start()]):
                    add_line("plan-price", line, f"{m.group(1)} isn't ${m.group(3)}: {s}")
            for m in PRICE_NAME.finditer(s):
                if price(m.group(1)) in PRICES - own[m.group(2).lower()]:
                    add_line("plan-price", line, f"{m.group(2)} isn't ${m.group(1)}: {s}")
            fine = OWN_SITE.search(s) or NOT_WORD.search(s)
            if ALL_WEBSITE.search(s) and not fine or SITE_CLAIM.search(s) and re.search(r"\bNPS (?:Lite|Solo)\b", s) and "Complete" not in s and not fine:
                add_line("website-plan", line, s)
            if re.search(r"(?<!verything in )\bNPS Lite\b", s) and not re.search(r"\b(?:Solo|Complete)\b", s):
                if LITE_NEVER.search(s) and not NOT_WORD.search(s):
                    add_line("lite-claim", line, s)
                if REPLY_STOP.search(s):
                    add_line("reply-stop", line, s)


def check_tree(page: Page, add_line):
    """Rules that need to know where on the page something stands. add_line(rule, line, words)."""
    root = _Tree(LEGACY.sub(lambda m: _blank(m.group()), page.src)).root
    nodes = list(root.walk())
    main = next((n for n in nodes if n.tag == "main"), root)
    whole = root.text()
    line = _norm(F.TRIAL_START)
    top = Path(page.rel).with_suffix("").as_posix()
    part = lambda n: n.up(lambda x: x.tag in ("section", "header", "footer") or x.attrs.get("id") == "mnav" or x.parent is None)

    trial_in_main = False
    for n in nodes:
        if n.tag not in ("a", "button"):
            continue
        words = n.text()
        low = words.lower()
        if any(b in low for b in OLD_BUTTONS) and (n.tag == "button" or n.has("btn")):
            add_line("button-names", n.line, words)
        if F.TRIAL_LABEL.lower() not in low:
            continue
        inside = main in _above(n)
        trial_in_main = trial_in_main or inside
        href = n.attrs.get("href") or ""
        if not F.SIGNUP_OPEN:
            add_line("trial-button", n.line, f"{words}: sign-up is closed (SIGNUP_OPEN)")
            continue
        to_app = href.split("&")[0] in F.APP_SIGNUP_URL.values()
        to_plans = re.search(r"(?:^|/)pricing(?:\.html)?#plans$", href) or (top == "pricing" and href == "#plans")
        if not (to_app or to_plans):
            add_line("trial-button", n.line, f"goes to {href!r}, not pricing#plans or a sign-up link")
        if inside and top in F.PLANS and not href.startswith(F.APP_SIGNUP_URL[top]):
            add_line("trial-button", n.line, f"on /{top} it must carry plan={top}: {href}")

    for n in nodes:  # the trial line once in a section, and once in each plan card
        if n.tag in ("section", "article") and n.text(lambda x: x.tag in ("section", "article")).count(line) > 1:
            add_line("trial-once", n.line, f"the trial line stands twice in: {n.text()[:80]}")

    for n in nodes:  # the six prices always with CAD
        for k in n.kids:
            if isinstance(k, str) and n.tag not in QUIET and _bare_price(_norm(k)):
                block = n.up(lambda x: x.tag in BLOCKS - {"a"} or x.parent is None)
                if _bare_price(block.text()):
                    add_line("price-cad", n.line, block.text())
        for a in ("content", "alt", "aria-label", "title", "placeholder"):
            if _bare_price(n.attrs.get(a) or ""):
                add_line("price-cad", n.line, f"{a}: {n.attrs[a]}")

    plan_cards = [n for n in nodes if n.has("plan") and n.tag in ("article", "div", "li")]
    for n in plan_cards:  # a card for one plan shows that plan's two prices and no other
        mine = [p for p in F.PLANS.values() if (h := next((k for k in n.walk() if k.tag in ("h2", "h3")), None)) and h.text() == p["label"]]
        shown = {int(m.group(1).replace(",", "")) for m in ANY_PRICE.finditer(n.text())} & PRICES
        if mine and shown - {mine[0]["monthly"], mine[0]["annual"]}:
            add_line("plan-price", n.line, f"the {mine[0]['label']} card shows {sorted(shown)}")
    if top == "pricing" and not re.search(r"we email you before your first charge", main.text(), re.I):
        add_line("fine-print", main.line, "the pricing page must say, in plain words, that we email before the first charge (site_facts.PAY_STEPS)")

    said_in = [(n.line, n.attrs[a]) for n in nodes for a in ("content", "alt", "aria-label", "title") if n.attrs.get(a)]
    for pos, raw in page.ldjson:
        try:
            said_in += [(page.line_of_src(pos), x) for x in _strings(json.loads(raw))]
        except ValueError:
            pass  # check_page reports it
    check_plans(_runs(root) + said_in, add_line)

    # What NPS Lite never has: on its own page, and under the tag "In every plan", unless NPS Solo is named right there.
    near = lambda n: n.up(lambda x: x.tag in ("article", "li", "details", "section", "a") or x.parent is None)  # noqa: E731
    solo_near = lambda n: any("Solo" in x.text() for x in _above(n) if x is n or x.tag in ("article", "li", "details", "a", "section") and x is not main)  # noqa: E731
    for n in main.walk():
        if n.tag in BLOCKS - {"a"} and not any(isinstance(k, Node) and k.tag in BLOCKS - {"a"} for k in n.kids):
            said = n.text()
            if top == "lite" and (m := LITE_NEVER.search(said)) and not solo_near(n) and not NOT_WORD.search(said):
                add_line("lite-claim", n.line, f"NPS Lite has no {m.group()}: {said}")
            if m := REPLY_STOP.search(said):
                if not page.rel.startswith("blog/") and (top == "lite" or not solo_near(n)):
                    add_line("reply-stop", n.line, f"true from NPS Solo only, so say so beside it: {said}")
        if n.has("in") and n.text() == "In every plan":
            box = near(n)
            said = box.text()
            if box is not main and "Solo" not in said:
                if m := SOLO_THINGS.search(said) or REPLY_STOP.search(said):
                    add_line("lite-claim", n.line, f'tagged "In every plan", but this starts with NPS Solo: {m.group()}')
                if m := SITE_CLAIM.search(said):
                    add_line("website-plan", n.line, f'tagged "In every plan": {m.group()}')

    words = main.text()
    if m := re.search(r"\bNPS\b", words):  # the first NPS is explained before it, in its sentence, or in the same top part
        holder = next(n for n in main.walk() if any(isinstance(k, str) and re.search(r"\bNPS\b", k) for k in n.kids) and n.tag not in QUIET)
        if "Northern Peak Systems" not in words[:m.start()] and "Northern Peak Systems" not in part(holder).text():
            add_line("nps-explained", holder.line, _sentence(words, m.start()))

    if plan_cards or trial_in_main or any(int(p.group(1).replace(",", "")) in PRICES for p in ANY_PRICE.finditer(words)):
        for p in F.PLANS.values():
            if p["label"] not in whole or p["monthly_text"] not in whole:
                add_line("all-plans", 1, f"this page sells, and doesn't name {p['label']} with its price")

    if page.rel.startswith("blog/"):
        for n in main.walk():
            if n.tag in BLOCKS - {"a"} and any(HOURS.search(x) and ABOUT_US.search(x) for x in re.split(r"(?<=[.!?])\s", n.text())):
                add_line("hours", n.line, n.text())
    talk = main.text(lambda n: n.has("msg") or n.has("bubbles"))
    if m := CHECK_IN.search(talk):
        add_line("check-in", main.line, _sentence(talk, m.start()))
    if not page.rel.startswith("blog/") and page.rel not in LEGAL_PAGES:
        m = SOLO_THINGS.search(words)
        if m and "NPS Solo" not in words:
            add_line("solo-named", main.line, f"names a Solo feature and never NPS Solo: {_sentence(words, m.start())}")
        for n in nodes:
            says = n.attrs.get("content") or ""
            if n.tag == "meta" and n.attrs.get("name") == "description" and SOLO_THINGS.search(says) and "NPS Solo" not in says:
                add_line("solo-named", n.line, says)

    for pos, raw in page.ldjson:
        at = page.line_of_src(pos)
        try:
            data = json.loads(raw)
        except ValueError:
            continue  # check_page reports it
        if "openingHoursSpecification" in raw or '"openingHours"' in raw:
            add_line("hours", at, "opening hours in the hidden page data")
        for s in _strings(data):
            if _bare_price(s):
                add_line("price-cad", at, s)
        for d in _dicts(data):
            if d.get("areaServed") and d.get("offers"):
                served = [a.get("name") if isinstance(a, dict) else a for a in (d["areaServed"] if isinstance(d["areaServed"], list) else [d["areaServed"]])]
                if served != [name for _, name in F.AREAS]:
                    add_line("where", at, f"hidden data says {served}, not site_facts.AREAS")
            if "offers" not in d:
                continue
            prices = {_number(o.get("price")) for o in _offers(d["offers"])}
            mixed = [n for n, pair in enumerate(PAIRS) if prices & pair]
            says = " ".join(str(d.get(k, "")) for k in ("name", "serviceType", "description"))
            if len(mixed) > 1:
                add_line("offer-mix", at, f"two plans' prices in one hidden entry: {d.get('name')}")
            elif mixed == [0] and (m := LITE_NEVER.search(says) or SITE_CLAIM.search(says)):
                add_line("offer-mix", at, f"an NPS Lite entry that sells {m.group()}: {d.get('description')}")
            elif mixed == [1] and (m := SITE_CLAIM.search(says)):
                add_line("offer-mix", at, f"an NPS Solo entry that sells {m.group()}: {d.get('description')}")


def _above(n):
    while n is not None:
        yield n
        n = n.parent


def _number(price):
    try:
        return float(str(price).replace(",", ""))
    except ValueError:
        return None


def _kept_in_section9(t: str, pos: int) -> bool:
    """The old plan name inside the owner's own paragraphs of Terms section 9, which stay word for word."""
    around = _norm(t[max(0, pos - 400):pos + 400])
    at = len(_norm(t[max(0, pos - 400):pos]))
    for para in map(_norm, F.TERMS_NUMBER_SECTION):
        start = around.find(para)
        if start != -1 and start <= at + 1 <= start + len(para) + 1:
            return True
    return False


SECTION9 = re.compile(r'<h2\b[^>]*\bid="number"[^>]*>(.*?)</h2>(.*?)(?=<h2\b|</div>\s*</div>\s*</section>)', re.S | re.I)
BLOCK = re.compile(r"<(p|li|h[3-6]|blockquote)\b[^>]*>(.*?)</\1>", re.S | re.I)


def _plain(fragment: str) -> str:
    return re.sub(r"\s+", " ", htmllib.unescape(TAG.sub("", fragment))).strip()


def terms_section9_problems(src: str) -> list[str]:
    """terms.html section 9 must be Matt's heading and his three paragraphs, character for character, and nothing else."""
    m = SECTION9.search(src)
    if not m:
        return ['terms.html has no section 9 heading (<h2 id="number">)']
    out = []
    heading = _plain(m.group(1))
    if heading != F.TERMS_NUMBER_HEADING:
        out.append(f"terms.html section 9 heading is {heading!r}, Matt's text is {F.TERMS_NUMBER_HEADING!r}")
    body = re.sub(r"<!--.*?-->", "", m.group(2), flags=re.S)
    paras = [x for x in (_plain(b.group(2)) for b in BLOCK.finditer(body)) if x]
    if tuple(paras) != tuple(F.TERMS_NUMBER_SECTION):
        out.append(f"terms.html section 9 isn't exactly Matt's three paragraphs: {paras!r}")
    return out


def _sentence(t: str, pos: int, limit: int = 220) -> str:
    """The sentence (or line) around t[pos], at most `limit` characters either side."""
    a = max(t.rfind(".", max(0, pos - limit), pos), t.rfind("\n", max(0, pos - limit), pos),
            t.rfind("!", max(0, pos - limit), pos), t.rfind("?", max(0, pos - limit), pos))
    ends = [i for i in (t.find(".", pos, pos + limit), t.find("\n", pos, pos + limit), t.find("!", pos, pos + limit),
                        t.find("?", pos, pos + limit)) if i != -1]
    b = min(ends) if ends else min(len(t), pos + limit)
    return re.sub(r"\s+", " ", t[(a + 1 if a != -1 else max(0, pos - limit)):b]).strip()


def _offers(node):
    if isinstance(node, dict):
        if "price" in node:
            yield node
        for v in node.values():
            yield from _offers(v)
    elif isinstance(node, list):
        for v in node:
            yield from _offers(v)


def built_pages(ROOT: Path = ROOT) -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if not p.is_file() or (rel.parts and rel.parts[0] in SKIP_DIRS):
            continue
        if rel.with_suffix(".html").as_posix() in F.RETIRED_PAGES:
            continue
        if p.suffix == ".html":
            out.append(p)
        elif p.suffix == ".md" and p.with_suffix(".html").is_file():
            out.append(p)
        elif p.suffix == ".md" and p.name == "index.md" and (p.parent / "index.html").is_file():
            out.append(p)
    if (ROOT / "llms.txt").is_file():
        out.append(ROOT / "llms.txt")
    return sorted(set(out))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pages", nargs="*", help="pages to check, relative to the site root (default: every built page)")
    ap.add_argument("--app-src", type=Path, default=DEFAULT_APP_SRC, help="northern-peak/packages/core/src")
    ap.add_argument("--require-app", action="store_true", help="fail when the app catalogue isn't found")
    ap.add_argument("--release", action="store_true", help="the site is about to go up: the app has to sell the same three plans")
    ap.add_argument("--summary", action="store_true", help="one line per failing page")
    ap.add_argument("--root", type=Path, default=ROOT, help="check the pages in this folder instead of the site")
    ap.add_argument("--legal", action="store_true", help="print the numbers for LIVE_LEGAL and stop")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if args.legal:
        for name in LIVE_LEGAL:
            print(name, legal_print((root / name).read_text(encoding="utf-8")))
        return 0

    failed = False
    problems = F.self_test()
    for p in problems:
        print(f"FAIL site_facts.py: {p}")
        failed = True

    retired = set(F.RETIRED_PRICES)
    cat = AppCatalog.load(args.app_src)
    if cat is None:
        print(f"{'FAIL' if args.require_app or args.release else 'SKIP'} app catalogue not found at {args.app_src}")
        failed = failed or args.require_app or args.release
    else:
        fails, waiting, notes = check_app(cat)
        retired |= cat.unsold_prices()
        retired -= PRICES
        for f in fails:
            print(f"FAIL app catalogue: {f}")
        for w in waiting:
            print(f"{'FAIL app catalogue' if args.release else 'NOTE app catalogue, before the site goes up'}: {w}")
        for n in notes:
            print(f"NOTE app catalogue: {n}")
        if not fails and not waiting:
            days = ", ".join(map(str, cat.followup_days or ())) or "not found"
            print(f"ok   app catalogue ({args.app_src}): {', '.join(p['label'] + ' ' + p['monthly_line'] for p in F.PLANS.values())}, "
                  f"{F.TRIAL_DAYS}-day trial, follow-ups on days {days}")
        failed = failed or bool(fails) or (args.release and bool(waiting))

    paths = [root / p for p in args.pages] if args.pages else built_pages(root)
    findings: list = []
    for path in paths:
        if not path.is_file():
            print(f"FAIL {path}: not found")
            failed = True
            continue
        rel = path.relative_to(root).as_posix()
        check_page(Page(path, rel), retired, findings)

    by_page: dict[str, list] = {}
    for rel, line, rule, snippet in findings:
        by_page.setdefault(rel, []).append((line, rule, snippet))
    for rel in sorted(by_page):
        items = sorted(by_page[rel])
        if args.summary:
            rules = sorted({r for _, r, _ in items})
            print(f"FAIL {rel}: {len(items)} finding(s): {', '.join(rules)}")
        else:
            for line, rule, snippet in items:
                print(f"FAIL {rel}:{line} [{rule}] {snippet}")
    clean = len(paths) - len(by_page)
    print(f"{len(paths)} page(s) checked, {clean} clean, {len(by_page)} with findings ({len(findings)} in all)")
    return 1 if failed or findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
