# -*- coding: utf-8 -*-
"""Fail when a built page, or the app catalogue, disagrees with site_facts.py (NPS Essentials, 2026-12-22).

Run from anywhere (isolated mode is fine; the script finds site_facts.py itself):

    python -I scripts/check_site_facts.py                  every built page, plus the app catalogue when found
    python -I scripts/check_site_facts.py pricing.html     only the pages named (paths relative to the site root)
    python -I scripts/check_site_facts.py --summary        one line per failing page instead of every finding
    python -I scripts/check_site_facts.py --app-src DIR    where northern-peak/packages/core/src is
    python -I scripts/check_site_facts.py --require-app    fail when the app catalogue can't be found

Built pages: every .html outside work/, campground/ and the source folders, each .md copy that sits beside an
.html page, and llms.txt. On each page it reads what a visitor, a screen reader or a search engine sees: the text,
the <title>, meta content, alt / aria-label / title / placeholder attributes and the JSON-LD (inline scripts and
CSS are skipped, except the script rule below). It fails on:

  retired-price     $97, $297, $247, $2,470, $397, $3,970 (and any unsold plan price read from the app catalogue)
  period-price      a "$X a month" / "$X/month" that isn't $147, or a "$X a year" that isn't $1,470
  offer-price       a JSON-LD Offer whose price isn't 147 or 1470 CAD; a JSON-LD block that doesn't parse
  plan-name         The Peak System, Peak (not "Northern Peak"), Base System / Base, NPS Solo, NPS Team,
                    or a misspelt "NPS Essential"
  trial             a trial of any length but 14 days, "charged at checkout", "first month is charged", or a
                    "Your 14 days start ..." sentence that isn't the approved trial line
  guarantee         any guarantee (the booked-job guarantee is retired)
  integrations      any integration claim (not built)
  live-in-days      the retired "7-10 days" go-live promise
  old-checkout      a link to /api/checkout or /start/... (retired 2026-12-22)
  signup-closed     a link to the app's /start while site_facts.APP_SIGNUP_URL is empty
  script-price      a retired plan key or price inside an inline script (tracking values, calculators)

The legacy clause in terms.html is skipped when it sits between <!-- legacy-plans:start --> and
<!-- legacy-plans:end -->. A sentence a person has reviewed and kept goes in REVIEWED below (page, rule, phrase).

App catalogue checks (northern-peak/packages/core/src, read only): Essentials' label, monthly and yearly price,
that it is on sale, TRIAL_DAYS, the reassurance line and the yearly note, and the app's Essentials plan lines.
Exit code 1 when anything fails.
"""
from __future__ import annotations

import argparse
import html as htmllib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # isolated mode (-I) leaves the site root off sys.path
import site_facts as F  # noqa: E402

DEFAULT_APP_SRC = ROOT.parent.parent / "northern-peak" / "packages" / "core" / "src"

SKIP_DIRS = {"work", "campground", "blog_posts", "docs", "seo", "scripts", "netlify", "node_modules", "img",
             "fonts", "reference", ".git", ".claude", ".vscode"}

# Sentences a person reviewed and kept: (page glob, rule, phrase regex). Keep this list short.
REVIEWED = [
    # Advice to contractors about their OWN guarantee, not an NPS promise.
    ("blog/contractor-website-not-getting-leads.*", "guarantee", r"any guarantee right on the page"),
    # Warning about agencies that promise rankings, quoting Google.
    ("blog/why-isnt-my-business-on-google-maps.*", "guarantee", r"promises a guaranteed spot"),
    # A town's business licence fee, sourced; not an NPS price.
    ("locations/spruce-grove.*", "period-price", r"\$440 a year"),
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

    @classmethod
    def load(cls, src: Path) -> "AppCatalog | None":
        ent = src / "entitlements.ts"
        if not ent.is_file():
            return None
        cat = cls(src)
        text = ent.read_text(encoding="utf-8")
        months = re.search(r"ANNUAL_MONTHS_CHARGED\s*=\s*(\d+)", text)
        annual_months = int(months.group(1)) if months else None
        body = text[text.index("PLAN_CATALOG"):]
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
        ess = re.search(r"const ESSENTIALS[^=]*=\s*\[(.*?)\];", text, re.S)
        cat.essentials_features = re.findall(r'"(\w+)"', ess.group(1)) if ess else []
        billing = src / "billing.ts"
        if billing.is_file():
            if td := re.search(r"export const TRIAL_DAYS\s*=\s*(\d+)", billing.read_text(encoding="utf-8")):
                cat.trial_days = int(td.group(1))
        signup = src / "signup.ts"  # being built (ADR 0018); optional
        if signup.is_file():
            st = signup.read_text(encoding="utf-8")
            if r := re.search(r"export const SIGNUP_REASSURANCE\s*=\s*`([^`]*)`", st):
                cat.reassurance = r.group(1).replace("${TRIAL_DAYS}", str(cat.trial_days))
            if n := re.search(r'export const SIGNUP_ANNUAL_NOTE\s*=\s*"([^"]*)"', st):
                cat.annual_note = n.group(1)
            if c := re.search(r'"(To cancel before you\'re charged: before go-live, reply to any of our emails;[^"]*)"', st):
                cat.cancel_line = c.group(1)
        return cat

    def unsold_prices(self) -> set[int]:
        out = set()
        for key, p in self.plans.items():
            if key in F.SOLD_PLANS:
                continue
            for cents in (p.get("monthly"), p.get("annual")):
                if cents:
                    out.add(cents // 100)
        return out


def check_app(cat: AppCatalog) -> tuple[list[str], list[str]]:
    """(failures, notes) comparing site_facts with the app catalogue."""
    fails, notes = [], []
    ess = cat.plans.get(F.PLAN_KEY)
    if not ess:
        return [f"app catalogue has no '{F.PLAN_KEY}' plan"], notes
    if ess.get("label") != F.PLAN_LABEL:
        fails.append(f"plan label: app {ess.get('label')!r}, site {F.PLAN_LABEL!r}")
    if ess.get("monthly") != F.MONTHLY_CENTS:
        fails.append(f"monthly price: app {ess.get('monthly')} cents, site {F.MONTHLY_CENTS}")
    if ess.get("annual") != F.ANNUAL_CENTS:
        fails.append(f"yearly price: app {ess.get('annual')} cents, site {F.ANNUAL_CENTS}")
    if not ess.get("sellable"):
        fails.append("app catalogue says Essentials is not on sale")
    if cat.trial_days is not None and cat.trial_days != F.TRIAL_DAYS:
        fails.append(f"trial days: app {cat.trial_days}, site {F.TRIAL_DAYS}")
    if cat.reassurance is not None and cat.reassurance != F.TRIAL_LINE:
        fails.append(f"trial line: app {cat.reassurance!r}, site {F.TRIAL_LINE!r}")
    if cat.annual_note is not None and cat.annual_note != F.ANNUAL_NOTE:
        fails.append(f"yearly note: app {cat.annual_note!r}, site {F.ANNUAL_NOTE!r}")
    if cat.cancel_line is not None and cat.cancel_line != F.CANCEL_LINE:
        fails.append(f"cancel line: app {cat.cancel_line!r}, site {F.CANCEL_LINE!r}")
    app_lines = tuple(re.sub(r"\benquir", "inquir", s) for s in ess.get("lines", []))
    if app_lines and app_lines != F.APP_PLAN_LINES:
        fails.append(f"plan lines differ: app {list(app_lines)}, site {list(F.APP_PLAN_LINES)}")
    # Known app-side gaps (Matt's decisions say the app should change, not the site): notes, not failures.
    if "integrations" in cat.essentials_features or "integration" in ess.get("blurb", "").lower():
        notes.append("app catalogue still lists 'integrations' for Essentials (not built; the site never claims it)")
    for key, p in cat.plans.items():
        if p.get("sellable") and key not in F.SOLD_PLANS:
            notes.append(f"app catalogue marks '{key}' sellable; the site sells {', '.join(F.SOLD_PLANS)} only")
    if any("enquir" in s for s in ess.get("lines", [])):
        notes.append("app plan lines spell 'enquiries'; the site spells 'inquiries'")
    return fails, notes


# ---------------------------------------------------------------- reading a page

KEEP_ATTRS = re.compile(r'\s(?:content|alt|aria-label|title|placeholder)\s*=\s*"([^"]*)"', re.I)
ENTITY = re.compile(r"&(?:#\d+|#x[0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")
SCRIPT = re.compile(r"<script\b([^>]*)>(.*?)</script>", re.S | re.I)
HIDDEN = re.compile(r"<style\b.*?</style>|<!--.*?-->|<svg\b.*?</svg>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")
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
MONTHLY = re.compile(NUM + r"\s*(?:CAD\s*)?(?:/\s*mo(?:nth)?\b|a\s+month\b|per\s+month\b|each\s+month\b|monthly\b|/\s*m\b)", re.I)
YEARLY = re.compile(NUM + r"\s*(?:CAD\s*)?(?:/\s*y(?:ea)?r\b|a\s+year\b|per\s+year\b|each\s+year\b|yearly\b|annually\b|/\s*annum\b)", re.I)
ANY_PRICE = re.compile(NUM)
PLAN_NAMES = [
    (re.compile(r"\bThe\s+Peak\s+System\b|\bPeak\s+System\b"), "The Peak System (retired)"),
    (re.compile(r"(?<!Northern )(?<!Northern\n)(?<!The )\bPeak\b(?!\s+System\b)(?!\s*season)"), "Peak (retired plan name)"),
    (re.compile(r"\bBase\b(?!\s*camp)"), "Base (retired plan name)"),
    (re.compile(r"\bNPS\s+Solo\b|\bSolo\s+plan\b"), "NPS Solo (not sold)"),
    (re.compile(r"\bNPS\s+Team\b|\bTeam\s+plan\b"), "NPS Team (not sold)"),
    (re.compile(r"\bNPS\s+Essential\b(?!s)|\bNorthern\s+Peak\s+Essentials\b"), "misspelt plan name (NPS Essentials)"),
]
TRIAL_LEN = re.compile(r"\b(\d+)\s*-?\s*days?\s+(?:free\s+)?trial\b|\btrial\s+(?:of|for)\s+(\d+)\s+days\b|\bfree\s+for\s+(\d+)\s+days\b", re.I)
TRIAL_OLD = re.compile(r"charged\s+at\s+checkout|first\s+month(?:'s|\u2019s)?\s+(?:is\s+)?charged|pay\s+at\s+checkout", re.I)
TRIAL_SENTENCE = re.compile(r"Your\s+\d+\s+(?:free\s+)?days\s+start[^.]*\.")
GUARANTEE = re.compile(r"\bguarantee(?:d|s)?\b", re.I)
INTEGRATIONS = re.compile(r"\bintegrat(?:ion|ions|es|ed|ing)\b", re.I)
LIVE_IN_DAYS = re.compile(r"\b7\s*(?:-|\u2013|\u2014|to)\s*10\s+(?:business\s+)?days\b", re.I)
SCRIPT_PRICE = re.compile(r"(?:\b(?:value|MONTH|PRICE|price|amount)\b\s*[:=][^;\n]*?\b(97|297|247|397|2470|3970)\b)|(?:base\|peak|peak\|base|['\"](?:peak|base)['\"])")
OLD_CHECKOUT = re.compile(r"(?:^|/)api/checkout\b|(?:^|/)start/[a-z]")


def check_page(page: Page, retired: set[int], findings: list):
    def add(rule, pos, snippet, src=False):
        line = page.line_of_src(pos) if src else page.line_of(pos)
        for glob, r, phrase in REVIEWED:
            if r == rule and Path(page.rel).match(glob) and re.search(phrase, snippet):
                return
        findings.append((page.rel, line, rule, snippet.strip()[:140]))

    t = page.text

    def context(m, before=40, after=60):
        return re.sub(r"\s+", " ", t[max(0, m.start() - before):m.end() + after])

    for m in ANY_PRICE.finditer(t):
        n = int(m.group(1).replace(",", ""))
        if n in retired:
            add("retired-price", m.start(), context(m))
    for m in MONTHLY.finditer(t):
        n = int(m.group(1).replace(",", ""))
        if n != F.MONTHLY_PRICE and n not in retired:
            add("period-price", m.start(), context(m))
    for m in YEARLY.finditer(t):
        n = int(m.group(1).replace(",", ""))
        if n != F.ANNUAL_PRICE and n not in retired:
            add("period-price", m.start(), context(m))
    for rx, what in PLAN_NAMES:
        for m in rx.finditer(t):
            add("plan-name", m.start(), f"{what}: {context(m)}")
    for m in TRIAL_LEN.finditer(t):
        n = int(next(g for g in m.groups() if g))
        if n != F.TRIAL_DAYS:
            add("trial", m.start(), context(m))
    for m in TRIAL_OLD.finditer(t):
        add("trial", m.start(), context(m))
    for m in TRIAL_SENTENCE.finditer(t):
        sentence = re.sub(r"\s+", " ", m.group())
        if sentence != F.TRIAL_LINE.split(". ", 1)[1]:
            add("trial", m.start(), f"not the approved line: {sentence}")
    for m in GUARANTEE.finditer(t):
        add("guarantee", m.start(), context(m))
    for m in INTEGRATIONS.finditer(t):
        add("integrations", m.start(), context(m))
    for m in LIVE_IN_DAYS.finditer(t):
        add("live-in-days", m.start(), context(m))

    for pos, href in page.hrefs:
        h = href.strip()
        if OLD_CHECKOUT.search(h.split("#")[0].split("?")[0] + ("?" + h.split("?", 1)[1] if "?" in h else "")):
            add("old-checkout", pos, f"href={h}", src=True)
        if F.APP_HOST in h and "/start" in h and not F.APP_SIGNUP_URL:
            add("signup-closed", pos, f"href={h}", src=True)
        if "app.northernpeaksystems.ca" in h and "/start" in h:
            add("old-checkout", pos, f"href={h} (app. is GoHighLevel's client login)", src=True)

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
            if value not in (float(F.MONTHLY_PRICE), float(F.ANNUAL_PRICE)) or cur != F.CURRENCY:
                add("offer-price", pos, f"Offer price={price!r} currency={cur!r}", src=True)


def _offers(node):
    if isinstance(node, dict):
        if "price" in node:
            yield node
        for v in node.values():
            yield from _offers(v)
    elif isinstance(node, list):
        for v in node:
            yield from _offers(v)


def built_pages() -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if not p.is_file() or (rel.parts and rel.parts[0] in SKIP_DIRS):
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
    ap.add_argument("--summary", action="store_true", help="one line per failing page")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    failed = False
    problems = F.self_test()
    for p in problems:
        print(f"FAIL site_facts.py: {p}")
        failed = True

    retired = set(F.RETIRED_PRICES)
    cat = AppCatalog.load(args.app_src)
    if cat is None:
        print(f"{'FAIL' if args.require_app else 'SKIP'} app catalogue not found at {args.app_src}")
        failed = failed or args.require_app
    else:
        fails, notes = check_app(cat)
        retired |= cat.unsold_prices()
        retired -= {F.MONTHLY_PRICE, F.ANNUAL_PRICE}
        for f in fails:
            print(f"FAIL app catalogue: {f}")
        for n in notes:
            print(f"NOTE app catalogue: {n}")
        if not fails:
            print(f"ok   app catalogue ({args.app_src}): {F.PLAN_LABEL} {F.MONTHLY_LINE}, {F.ANNUAL_LINE}, "
                  f"{F.TRIAL_DAYS}-day trial, plan lines match")
        failed = failed or bool(fails)

    paths = [ROOT / p for p in args.pages] if args.pages else built_pages()
    findings: list = []
    for path in paths:
        if not path.is_file():
            print(f"FAIL {path}: not found")
            failed = True
            continue
        rel = path.relative_to(ROOT).as_posix()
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
