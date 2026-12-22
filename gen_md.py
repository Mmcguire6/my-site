# -*- coding: utf-8 -*-
"""Generate the AI-readable copies of the site (SEO Task 5, 2026-12-01).

Run from the my-site directory:  python gen_md.py
Outputs:
  - llms.txt                 site guide for AI assistants (llmstxt.org format), indexable;
                             sections Pages, Trades, Compare (gen_compare.py page) and Guides
  - <page>.md                a clean Markdown copy of each page in MD_PAGES, at the page URL
                             plus ".md" (/pricing -> /pricing.md, / -> /index.md). HTML pages
                             are converted from their <main>; blog posts come from their
                             blog_posts/<slug>.md source. Served noindex (headers below).
  - netlify.toml             the [[headers]] block between the AI_MARK markers: Content-Type
                             for llms.txt and every .md file, X-Robots-Tag: noindex on the .md

sync_nav.apply_nav() adds <link rel="alternate" type="text/markdown"> to every page in
MD_PAGES, so after changing MD_PAGES run  python sync_nav.py  as well.
The .md files never reach the sitemap (gen_locations.py scans *.html only), and the
forced-404 rule for /gen_md.py in netlify.toml keeps this script off the public site.

Facts in llms.txt are the confirmed ones: see the LLMS_* constants. The plan, prices, trial line and plan lines come
from site_facts.py (NPS Essentials, Matt's decisions 2026-12-22).
"""
from __future__ import annotations
import html as htmllib
import posixpath
import re
from html.parser import HTMLParser
from pathlib import Path

import site_facts as F

ROOT = Path(__file__).parent
SITE = "https://northernpeaksystems.ca"
BRAND = "Northern Peak Systems"
POSITIONING = ("Northern Peak Systems is a missed-call text-back and lead follow-up system for Canadian trades: "
               "it texts back every missed call and follows up on every lead and estimate until the customer replies.")

# canonical URL path -> (source file, published Markdown path). Order = order in llms.txt.
MD_PAGES: dict[str, tuple[str, str]] = {
    "/": ("index.html", "index.md"),
    "/platform": ("platform.html", "platform.md"),
    "/how": ("how.html", "how.md"),
    "/pricing": ("pricing.html", "pricing.md"),
    "/features/missed-call-text-back": ("features/missed-call-text-back.html", "features/missed-call-text-back.md"),
    "/features/lead-follow-up": ("features/lead-follow-up.html", "features/lead-follow-up.md"),
    "/trades/hvac": ("trades/hvac.html", "trades/hvac.md"),
    "/trades/plumbing": ("trades/plumbing.html", "trades/plumbing.md"),
    "/trades/electrical": ("trades/electrical.html", "trades/electrical.md"),
    "/compare/answering-service-vs-missed-call-text-back": ("compare/answering-service-vs-missed-call-text-back.html", "compare/answering-service-vs-missed-call-text-back.md"),
    "/faq": ("faq.html", "faq.md"),
    "/locations": ("locations.html", "locations.md"),
    "/about": ("about.html", "about.md"),
    "/contact": ("contact.html", "contact.md"),
    "/blog/stop-losing-jobs-to-missed-calls": ("blog_posts/stop-losing-jobs-to-missed-calls.md",
                                               "blog/stop-losing-jobs-to-missed-calls.md"),
    "/blog/why-isnt-my-business-on-google-maps": ("blog_posts/why-isnt-my-business-on-google-maps.md",
                                                  "blog/why-isnt-my-business-on-google-maps.md"),
}
GUIDES = {"/blog/stop-losing-jobs-to-missed-calls", "/blog/why-isnt-my-business-on-google-maps"}
TRADES = {"/trades/hvac", "/trades/plumbing", "/trades/electrical"}
COMPARE = {"/compare/answering-service-vs-missed-call-text-back"}

# One line per page for llms.txt (facts only; descriptions mirror the pages).
PAGE_NOTES = {
    "/": ("Home", f"what {F.PLAN_LABEL} does for a trades business: missed-call text-back, quote follow-up, "
                  "review requests and past-customer reminders, with a payback calculator"),
    "/platform": (F.PLAN_LABEL, "each customer's calls, texts and quotes in one record; who it is and isn't for"),
    "/how": ("How it works", "book a free demo, sign up with nothing to pay today, then we set up your line and build "
                             f"your website with you; {F.TRIAL_LINE.split('. ', 1)[1][0].lower()}{F.TRIAL_LINE.split('. ', 1)[1][1:-1]}"),
    "/pricing": ("Pricing", f"{F.PLAN_LABEL}, {F.MONTHLY_LINE} or {F.ANNUAL_LINE}, what it covers, the 14 days, and the pricing FAQ"),
    "/features/missed-call-text-back": ("Missed-call text-back", "the caller gets a text back in seconds and the inquiry is kept organized"),
    "/features/lead-follow-up": ("Estimate follow-up", "automatic check-ins on outstanding estimates that stop when the customer replies"),
    "/trades/hvac": (f"{F.PLAN_LABEL} for HVAC companies", "outcome-led page for Canadian HVAC companies: missed calls get a text back so the homeowner waits, AC and furnace quotes are followed up until answered, every finished job asks for a review, past furnace customers get a fall tune-up reminder; " + F.MONTHLY_LINE),
    "/trades/plumbing": (f"{F.PLAN_LABEL} for plumbers", "outcome-led page for Canadian owner-operator plumbers: missed calls get a text back so the customer waits for you, forgotten quotes get followed up, Google reviews keep climbing, past customers call back; " + F.MONTHLY_LINE + "; FAQ incl. phone number, emergencies, legality, setup, answering services"),
    "/trades/electrical": (f"{F.PLAN_LABEL} for electricians", "outcome-led page for Canadian electricians: missed calls get a text back so the homeowner waits, panel and EV-charger quotes are followed up until answered, every finished job asks for a review, past EV-charger customers get an annual check reminder; " + F.MONTHLY_LINE),
    "/compare/answering-service-vs-missed-call-text-back": ("Answering service vs missed-call text-back",
        "which is better for a small trades business, how each works, a side-by-side table (caller experience, booking, after-hours, "
        "emergencies, cost model, contract terms, who owns the conversation, setup time), when the answering service is the better choice, "
        "using both, and a FAQ; answering-service pricing is described as a model with no dollar figures"),
    "/faq": ("FAQ", "straight answers on pricing, contracts, setup time, phone numbers, websites and results"),
    "/locations": ("Service areas", "Edmonton-based, working with trades across Canada; pages for Edmonton, Sherwood Park, St. Albert, Spruce Grove and Leduc, with Red Deer, Fort Saskatchewan and Beaumont on the hub"),
    "/about": ("About", "who runs Northern Peak Systems, and where"),
    "/contact": ("Contact and book a demo", "tell us about your business and book a free demo"),
    "/blog/stop-losing-jobs-to-missed-calls": ("How to stop losing jobs to missed calls",
        "booking jobs after a missed call, catching after-hours leads, recovering missed calls without hiring"),
    "/blog/why-isnt-my-business-on-google-maps": ("Why isn't my business showing up on Google Maps?",
        "causes from verification to suspensions and address rules, and the fix for each"),
}

AI_MARK_START = "# --- AI-readable files (generated by gen_md.py; edit gen_md.py, not this block) ---"
AI_MARK_END = "# --- end AI-readable files ---"


# ---------------------------------------------------------------- helpers

def md_path(path: str) -> str:
    return MD_PAGES[path][1]


def md_url(path: str) -> str:
    return f"{SITE}/{md_path(path)}"


def write_text(rel: str, text: str) -> None:
    """New text files are LF; an existing file keeps its line endings."""
    p = ROOT / rel
    eol = "\n"
    if p.exists() and "\r\n" in p.read_bytes().decode("utf-8"):
        eol = "\r\n"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.replace("\r\n", "\n").replace("\n", eol).encode("utf-8"))


def sitemap_dates() -> dict[str, str]:
    """{url path: lastmod} from sitemap.xml."""
    try:
        sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    except OSError:
        return {}
    out = {}
    for loc, mod in re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", sm):
        out[loc[len(SITE):] or "/"] = mod
    return out


def abs_url(href: str, base_dir: str, page_url: str) -> str:
    """Absolute, clean URL for a link found on a page in `base_dir` ('/' or '/features/')."""
    if href.startswith(("http:", "https:", "mailto:", "tel:")):
        return href
    if href.startswith("#"):
        return page_url + href
    frag = ""
    if "#" in href:
        href, frag = href.split("#", 1)
        frag = "#" + frag
    trailing = href.endswith("/")
    path = href if href.startswith("/") else posixpath.normpath(posixpath.join(base_dir, href))
    if trailing and not path.endswith("/"):
        path += "/"
    if path.endswith("/index.html"):
        path = path[: -len("index.html")]
    elif path.endswith(".html"):
        path = path[:-5]
    if not path.startswith("/"):
        path = "/" + path
    return SITE + path + frag


def pretty_date(iso: str) -> str:
    from datetime import date
    y, m, d = (int(x) for x in iso.split("-"))
    return date(y, m, d).strftime("%B %d, %Y").replace(" 0", " ")


# ---------------------------------------------------------------- HTML -> Markdown

VOID = {"br", "hr", "img", "input", "meta", "link", "source", "wbr", "col", "area", "base", "track", "embed", "param"}
SKIP_TAGS = {"script", "style", "svg", "noscript", "template", "form", "input", "button", "select", "textarea",
             "iframe", "video", "audio", "canvas", "img", "picture", "source", "nav", "label", "output"}
# decorative chrome, CTA buttons and the interactive demos / calculators (their text is UI, not content):
# the homepage demos sit in .cv-stage, the feature/platform demos in .fp-fit / .fp-stage, the platform
# dashboard in .pk-dash / .pk-pnl panels, the calculators in #math (home) and .sc (missed-call page)
SKIP_TOKENS = {"btn", "arr", "eyebrow", "sv", "sk", "sc", "roi", "mrow", "pnotice", "plans-secure", "plan-flag",
               "cv-stage", "cv-note", "fp-fit", "fp-stage", "fp-cap", "fp-note", "fp-actions", "pk-dash", "pk-app",
               "pk-panels", "pk-pnl", "pk-rows", "pk-bottom", "pk-side", "pk-top", "pk-tag", "efb", "fp-kick",
               "wwx-eyebrow", "skip-md", "reveal-bg", "wcard-link"}
SKIP_PREFIX = ("mci-", "mch-", "sv-", "sk-", "sc-", "ro-", "ch-", "hv3-stage", "hv3-mock", "wsx", "mock", "demo-", "roi-")
SKIP_IDS = {"math", "see-it-in-action"}
HEADING_CLASS = {"plan-name": "### "}  # styled labels that act as headings
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
BLOCKS = HEADINGS | {"p", "blockquote", "summary", "dt", "dd", "figcaption", "td", "th"}
BREAKS = {"div", "section", "article", "aside", "header", "footer", "main", "dl", "details", "table", "tr",
          "thead", "tbody", "figure"}
LIST_RE = re.compile(r"^\s*(?:- |\d+\. )")


def _skip_class(cls: str) -> bool:
    return any(t in SKIP_TOKENS or t.startswith(SKIP_PREFIX) for t in cls.split())


class _Md(HTMLParser):
    """Walks a page's <main> and emits Markdown blocks into .out."""

    def __init__(self, base_dir: str, page_url: str):
        super().__init__(convert_charrefs=True)
        self.base_dir, self.page_url = base_dir, page_url
        self.out: list[str] = []
        self.buf: list[str] = []
        self.prefix = ""
        self.wrap = ""
        self.stack: list[tuple[str, bool, bool]] = []  # (tag, skipped, flush at end)
        self.skip = 0
        self.lists: list[list] = []
        self.in_li = 0
        self.inline: list[tuple[str, int, str | None]] = []  # (kind, buf index, href)
        self.table: list[list[str]] | None = None  # rows of a <table> being collected (compare page)
        self.row: list[str] = []

    # -- blocks
    def flush(self) -> None:
        text = " ".join("".join(self.buf).split())
        self.buf = []
        prefix, wrap = self.prefix, self.wrap
        self.prefix, self.wrap = "", ""
        if not text:
            return
        text = re.sub(r"\s+([.,;:!?)])", r"\1", text)
        text = re.sub(r"\(\s+", "(", text)
        if LIST_RE.match(prefix):  # step labels ("01", "1") are printed in the HTML as well as numbered by the list
            m = re.match(r"\s*(\d+)\. $", prefix)
            n = m.group(1) if m else None
            text = re.sub(r"^(?:0\d|%s) (?=\S)" % (n or "(?!x)x"), "", text)
        if wrap:
            text = f"{wrap}{text}{wrap}"
        self.out.append(prefix + text)

    def _open_inline(self, kind: str, href: str | None = None) -> None:
        self.inline.append((kind, len(self.buf), href))

    def _close_inline(self, kind: str) -> None:
        for i in range(len(self.inline) - 1, -1, -1):
            if self.inline[i][0] == kind:
                _k, start, href = self.inline.pop(i)
                inner = " ".join("".join(self.buf[start:]).split())
                del self.buf[start:]
                if not inner:
                    return
                if kind == "a":
                    inner = f"[{inner}]({abs_url(href, self.base_dir, self.page_url)})" if href else inner
                elif kind == "b":
                    inner = f"**{inner}**"
                elif kind == "em":
                    inner = f"*{inner}*"
                self.buf.append(" " + inner + " ")
                return

    # -- parser callbacks
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in VOID:
            if self.skip:
                return
            if tag == "br":
                self.buf.append(" ")
            elif tag == "hr":
                self.flush()
                self.out.append("---")
            return
        cls = a.get("class", "") or ""
        skipping = (self.skip > 0 or tag in SKIP_TAGS or a.get("aria-hidden") == "true" or "hidden" in a
                    or a.get("id") in SKIP_IDS or _skip_class(cls))
        heading = next((HEADING_CLASS[t] for t in cls.split() if t in HEADING_CLASS), None) if not skipping else None
        self.stack.append((tag, skipping, bool(heading) and not self.in_li))
        if skipping:
            self.skip += 1
            return
        if heading and not self.in_li:
            self.flush()
            self.prefix = heading
            return
        if tag == "table":
            self.flush()
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.table is not None:
            self.buf = []
        elif tag in ("ul", "ol"):
            if not self.in_li:
                self.flush()
            self.lists.append([tag, 0])
        elif tag == "li":
            self.flush()
            if self.lists:
                self.lists[-1][1] += 1
                kind, n = self.lists[-1]
            else:
                kind, n = "ul", 1
            indent = "  " * max(0, len(self.lists) - 1)
            self.prefix = indent + ("- " if kind == "ul" else f"{n}. ")
            self.in_li += 1
        elif tag in HEADINGS:
            if self.in_li:
                self._open_inline("b")
            else:
                self.flush()
                self.prefix = "#" * int(tag[1]) + " "
        elif tag == "blockquote":
            self.flush()
            self.prefix = "> "
        elif tag in ("summary", "dt"):
            self.flush()
            self.wrap = "**"
        elif tag in BLOCKS or tag in BREAKS:
            if self.in_li:
                self.buf.append(" ")
            else:
                self.flush()
        elif tag == "a":
            self._open_inline("a", a.get("href"))
        elif tag in ("b", "strong"):
            self._open_inline("b")
        elif tag == "em":
            self._open_inline("em")

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        skipping = None
        while self.stack:
            t, s, heading = self.stack.pop()
            if s:
                self.skip -= 1
            if t == tag:
                skipping = s
                break
        if skipping is None or skipping:
            return
        if heading:
            self.flush()
            return
        if tag in ("td", "th") and self.table is not None:
            self.row.append(" ".join("".join(self.buf).split()).replace("|", "\\|"))
            self.buf = []
        elif tag == "tr" and self.table is not None:
            if self.row:
                self.table.append(self.row)
            self.row = []
        elif tag == "table" and self.table is not None:
            rows, self.table = self.table, None
            self.buf = []
            if rows:
                width = max(len(r) for r in rows)
                rows = [r + [""] * (width - len(r)) for r in rows]
                lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
                lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
                self.out.append("\n".join(lines))
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag == "li":
            self.flush()
            self.in_li = max(0, self.in_li - 1)
        elif tag in HEADINGS:
            if self.in_li:
                self._close_inline("b")
            else:
                self.flush()
        elif tag in BLOCKS or tag in BREAKS:
            if self.in_li:
                self.buf.append(" ")
            else:
                self.flush()
        elif tag == "a":
            self._close_inline("a")
        elif tag in ("b", "strong"):
            self._close_inline("b")
        elif tag == "em":
            self._close_inline("em")

    def handle_data(self, data):
        if not self.skip and data:
            self.buf.append(data)


def join_blocks(blocks: list[str]) -> str:
    out = []
    for b in blocks:
        if out and LIST_RE.match(b) and LIST_RE.match(out[-1]):
            out[-1] += "\n" + b
        else:
            out.append(b)
    return "\n\n".join(out)


def _head_meta(html: str) -> tuple[str, str]:
    head = html[: html.find("</head>")]
    t = re.search(r"<title>(.*?)</title>", head, re.S)
    d = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)', head, re.I)
    title = htmllib.unescape(t.group(1).strip()) if t else BRAND
    title = re.sub(r"\s*\|\s*Northern Peak Systems\s*$", "", title)
    desc = htmllib.unescape(d.group(1)) if d else ""
    return title, desc


def page_markdown(path: str, dates: dict[str, str]) -> str:
    src = ROOT / MD_PAGES[path][0]
    html = src.read_text(encoding="utf-8")
    title, desc = _head_meta(html)
    m = re.search(r"<main\b.*?</main>", html, re.S)
    main = re.sub(r"<!--.*?-->", "", m.group(0) if m else html, flags=re.S)
    base_dir = posixpath.dirname(path if path != "/" else "/x") + "/"
    conv = _Md(base_dir.replace("//", "/"), SITE + ("/" if path == "/" else path))
    conv.feed(main)
    conv.close()
    conv.flush()
    blocks = conv.out
    h1 = next((b[2:] for b in blocks if b.startswith("# ")), title)
    blocks = [b for b in blocks if not b.startswith("# ")]
    meta = f"{BRAND} · {SITE}{'' if path == '/' else path} · Markdown copy of the page"
    if path in dates:
        meta += f" · Updated {dates[path]}"
    head = [f"# {h1}", ""]
    if desc:
        head += [f"> {desc}", ""]
    head += [meta, "", "---", ""]
    return "\n".join(head) + join_blocks(blocks) + "\n"


def _frontmatter(raw: str) -> tuple[dict, str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw.replace("\r\n", "\n"), re.S)
    if not m:
        raise ValueError("missing frontmatter")
    meta = {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in m.group(1).split("\n") if ":" in ln)}
    return meta, m.group(2).strip()


def post_markdown(path: str) -> str:
    meta, body = _frontmatter((ROOT / MD_PAGES[path][0]).read_text(encoding="utf-8"))
    body = re.sub(r"\]\(([^)\s]+)\)", lambda mm: "](" + abs_url(mm.group(1), "/blog/", SITE + path) + ")", body)
    body = re.sub(r"</?em>", "*", body)
    title = re.sub(r"<[^>]+>", "", meta["title"])
    line = f"{BRAND} · {SITE}{path} · Markdown copy of the post · Published {pretty_date(meta['date'])}"
    mod = meta.get("modified", "")
    if mod and mod != meta["date"]:
        line += f" · Updated {pretty_date(mod)}"
    if meta.get("read_time"):
        line += f" · {meta['read_time']} min read"
    head = [f"# {title}", ""]
    if meta.get("description"):
        head += [f"> {meta['description']}", ""]
    head += [line, "", "---", ""]
    return "\n".join(head) + body + "\n"


# ---------------------------------------------------------------- llms.txt

LLMS_WHO_FOR = [
    "Owner-operated trades businesses, roughly 1–5 trucks, where the owner or crew answers the phone between jobs.",
    "Businesses that get most new work from phone calls, texts and Google searches.",
    "Plumbers, HVAC, electricians, roofers, landscapers and other trades that send estimates and lose track of following up.",
]
LLMS_NOT_FOR = [
    "Businesses that need a live person to answer and dispatch every emergency call around the clock. A text-back isn't a live answer, so an answering service fits better.",
    "Companies with an in-house dispatch team or call centre that already answers every call.",
    "Anyone who wants to bulk-text bought or scraped contact lists. We don't do that.",
]
LLMS_PLANS = [
    (f"{F.PLAN_LABEL}, {F.MONTHLY_LINE} or {F.ANNUAL_LINE} ({F.ANNUAL_NOTE}), in Canadian dollars with no GST. It "
     "includes: " + "; ".join(line[0].lower() + line[1:] for line in F.PLAN_LINES) + ". No setup fee, no per-call "
     "fees, no contract; cancel any time, effective at the end of the period already paid for."),
    (f"{F.TRIAL_LINE} The card is saved at sign-up; nothing is charged until {F.TRIAL_DAYS} days after the office line "
     "goes live, and we email the day the line goes live and again before the first charge."),
    (f"It is the only plan sold, and it is fully managed: the team sets up the line and builds and looks after the "
     f"website by hand, with you. Customers on older plans keep their current price and terms until they move to "
     f"{F.PLAN_LABEL}."),
]
LLMS_START = [
    f"Start with a free demo over Google Meet ({SITE}/book). Five steps to your first texted-back call: book a free demo; "
    "sign up with the link we send (confirm your email, create a password, save a card; nothing is charged today); fill "
    "in a short setup list (your details, hours, services and Google listing) and send your logo and photos; we set "
    "up your new local number and build your "
    f"website with you; go live, and your {F.TRIAL_DAYS} days start. No go-live date is promised: a new business number "
    "has to clear the phone companies' checks first.",
]


def llms_txt() -> str:
    lines = [f"# {BRAND}", "", f"> {POSITIONING}", "",
             f"Based in Edmonton, Alberta, working with trades across Canada. Phone (587) 200-5649. "
             f"Prices are in Canadian dollars, monthly or yearly, with no GST. Website: {SITE}", "",
             "## Who it's for", ""] + [f"- {s}" for s in LLMS_WHO_FOR] + ["", "## Who it's not for", ""]
    lines += [f"- {s}" for s in LLMS_NOT_FOR] + ["", "## Plans", ""] + [f"- {s}" for s in LLMS_PLANS]
    lines += ["", "## How it starts", ""] + [f"- {s}" for s in LLMS_START]
    lines += ["", "## Pages", "", "Each link is a Markdown copy of the page; the HTML page is the same URL without .md "
              "(the homepage is /).", ""]
    for path in MD_PAGES:
        if path in GUIDES or path in TRADES or path in COMPARE:
            continue
        name, note = PAGE_NOTES[path]
        lines.append(f"- [{name}]({md_url(path)}): {note}")
    lines += ["", "## Trades", ""]
    for path in MD_PAGES:
        if path in TRADES:
            name, note = PAGE_NOTES[path]
            lines.append(f"- [{name}]({md_url(path)}): {note}")
    lines += ["", "## Compare", ""]
    for path in MD_PAGES:
        if path in COMPARE:
            name, note = PAGE_NOTES[path]
            lines.append(f"- [{name}]({md_url(path)}): {note}")
    lines += ["", "## Guides", ""]
    for path in MD_PAGES:
        if path in GUIDES:
            name, note = PAGE_NOTES[path]
            lines.append(f"- [{name}]({md_url(path)}): {note}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- netlify.toml headers

def netlify_headers_block() -> str:
    rules = [AI_MARK_START,
             "# llms.txt is indexable plain text; the .md copies are noindex so they never compete with the HTML pages.",
             "[[headers]]", '  for = "/llms.txt"', "  [headers.values]", '    Content-Type = "text/plain; charset=utf-8"', ""]
    for path in MD_PAGES:
        rules += ["[[headers]]", f'  for = "/{md_path(path)}"', "  [headers.values]",
                  '    Content-Type = "text/markdown; charset=utf-8"', '    X-Robots-Tag = "noindex"', ""]
    rules.append(AI_MARK_END)
    return "\n".join(rules)


def write_netlify_headers() -> None:
    p = ROOT / "netlify.toml"
    raw = p.read_bytes().decode("utf-8")
    eol = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    block = netlify_headers_block()
    if AI_MARK_START in text and AI_MARK_END in text:
        s, e = text.index(AI_MARK_START), text.index(AI_MARK_END) + len(AI_MARK_END)
        text = text[:s] + block + text[e:]
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    p.write_bytes(text.replace("\n", eol).encode("utf-8"))


# ---------------------------------------------------------------- main

def main() -> None:
    dates = sitemap_dates()
    for path in MD_PAGES:
        text = post_markdown(path) if path in GUIDES else page_markdown(path, dates)
        write_text(md_path(path), text)
        print("wrote", md_path(path))
    write_text("llms.txt", llms_txt())
    print("wrote llms.txt")
    write_netlify_headers()
    print("updated netlify.toml headers block")


if __name__ == "__main__":
    main()
