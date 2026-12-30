# -*- coding: utf-8 -*-
"""The files that aren't pages, made from the pages just built. build.py runs this last, every time.

    sitemap.xml        every page Google may show, at its own canonical address. A date changes only when the words change
                       (remembered in docs/sitemap-lastmod.json); an article's date is its own "modified" date.
    <page>.md          the plain-text copy of each page in kit.MD_PAGES, read out of the page's own <main>. The two guides
                       come from their blog_posts/<slug>.md. Not shown by Google (the headers below).
    llms.txt           the guide for AI assistants: who it's for, plans, how it starts, and a line for each copy.
    netlify.toml       only the part between the two marks: where the old sign-up links go (follows SIGNUP_OPEN), one
                       address per page (.html to clean), and the headers of the plain-text files. Not in a trial copy.

The words of llms.txt come from D:/np-wt/setup/website/5-copy.md, section 27, with the changes in 11-build-changes.md.
"""
import hashlib
import html as htmllib
import json
import posixpath
import re
import tomllib
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

import kit as K

F = K.F
SITE = F.SITE_URL
START = "# --- made by scripts/site/site_files.py: change that file, not this part ---"
END = "# --- end of the part made by scripts/site/site_files.py ---"
GUIDES = ("blog/stop-losing-jobs-to-missed-calls", "blog/why-isnt-my-business-on-google-maps")
PER_YEAR = ", ".join(f'{p["label"]} {p["monthly_line"]} or {p["annual_line"]}' for p in F.PLANS.values())

# Page, name and one line for llms.txt. Every page in kit.MD_PAGES has to be here.
NOTES = (
    ("Pages", (
        ("index", "Home", "the three plans on one job, from a missed call to what the job left, with a calculator"),
        ("pricing", "Pricing", f"{PER_YEAR}, what each covers, and the pricing questions"),
        ("lite", "NPS Lite", f"the whole job by email: estimates, schedule, invoices, follow-ups and review requests, {F.LITE['monthly_line']}"),
        ("solo", "NPS Solo", f"everything in Lite plus a business number, missed-call texts, one inbox, texting and job profit, {F.SOLO['monthly_line']}"),
        ("complete", "NPS Complete", f"everything in Solo plus a website we build and look after, {F.COMPLETE['monthly_line']}"),
        ("features/index", "Everything NPS does", "the whole list in the order of a job: win the work, do the work, get paid, grow; with the plan for each"),
        ("how", "How it starts", f"{'pick a plan with no card, or see a free demo first' if F.SIGNUP_OPEN else 'a free demo first, then we get you set up'}; the {F.TRIAL_DAYS} free days start when NPS can work for you"),
        ("features/estimates", "Estimates and online approvals", "estimates customers open, change and approve on their phone; every plan"),
        ("features/crm-and-booking", "Scheduling and visit reminders", "the owner's schedule and jobs, with reminders to the customer; every plan; not online booking"),
        ("features/invoices", "Invoices and payment tracking", "invoices, deposits, receipts and reminders; paid by e-transfer, cash or cheque; every plan"),
        ("features/lead-follow-up", "Quote follow-ups", f"one by email on NPS Lite; {F.FOLLOWUP_SHORT} from NPS Solo, stopping when the customer answers"),
        ("features/review-automation", "Google review requests", "one by email on NPS Lite once the job is paid; from NPS Solo a text or email with two reminders at most"),
        ("features/missed-call-text-back", "Missed-call text-back", "what a new caller gets when you can't pick up, and who doesn't get a text; from NPS Solo"),
        ("features/job-profit", "Job profit", "what was billed, less parts, costs and hours, for each job; from NPS Solo"),
        ("faq", "Questions", "plans, calls and texts, getting paid, your website, starting and leaving"),
        ("locations", "Service areas", f"based in Edmonton, with pages for Edmonton, St. Albert, Sherwood Park, Spruce Grove and Leduc"),
        ("about", "About", "who we are and where"),
        ("contact", "Contact", "ask a question or book a free demo"),
    )),
    ("Trades", (
        ("trades/plumbing", "For plumbers", "one job for that trade, from the first call to the invoice, and the three plans"),
        ("trades/hvac", "For HVAC companies", "one job for that trade, from the first call to the invoice, and the three plans"),
        ("trades/electrical", "For electricians", "one job for that trade, from the first call to the invoice, and the three plans"),
    )),
    ("Compare", (
        ("compare/answering-service-vs-missed-call-text-back", "Answering service vs missed-call text-back",
         "which is better for a small trades business, how each works, a side-by-side table, when the answering service is the better "
         "choice, using both, and the three plans; answering-service pricing is described as a model with no dollar figures"),
    )),
    ("Guides", (
        (GUIDES[0], "How to stop losing jobs to missed calls", "booking jobs after a missed call, catching after-hours leads, recovering missed calls without hiring"),
        (GUIDES[1], "Why isn't my business showing up on Google Maps?", "causes from verification to suspensions and address rules, and the fix for each"),
    )),
)

WHO_FOR = (
    "Trades owners who price the job, do the job and send the bill themselves. You and your truck. The schedule is for one "
    "person.",
    "Plumbers first, and HVAC, electricians, roofers, landscapers and other trades.",
    "NPS Lite: owners who want to quote, book and get paid from their phone. NPS Solo: owners who miss calls while they work. NPS Complete: "
    "owners who want their website handled too.",
)
NOT_FOR = (
    "Businesses that need a live person to answer every call around the clock. A text isn't a live answer, so an answering service fits better.",
    "Crews where several people need their own login. There is one login, for the owner.",
    "Businesses that want their customers to pay by card. Customers pay by e-transfer, cash or cheque.",
    "Anyone who wants to bulk-text bought or scraped contact lists. We don't do that.",
)


def _plan(key: str) -> str:
    p = F.PLANS[key]
    lines = "; ".join(x[0].lower() + x[1:] for x in p["lines"])
    return f'{p["label"]}: {p["monthly_line"]} or {p["annual_line"]} paid up front ({F.ANNUAL_NOTE}). It includes: {lines}.'


PLANS = (
    *(_plan(k) for k in F.SOLD_PLANS),
    "On every plan: no setup fee, no per-call fees, no contract. Cancel any time; the plan runs to the end of what's been paid for.",
    f"Where: {F.PLACE_ANSWER}",
    "On NPS Lite everything NPS sends reaches the customer by email, and their replies go to the owner's own email. The website we build is in NPS Complete only.",
    "Who gets the text, from NPS Solo: new callers on a Canadian mobile. People the business already knows get its voicemail, and the owner sees who called.",
    f"{F.FOLLOWUP_LITE} {F.FOLLOWUP_LINE}",
    f"The first {F.TRIAL_DAYS} days are free. {F.TRIAL_START} {F.TRIAL_WHEN} {F.TRIAL_CARD} {F.TRIAL_EMAIL}",
    f"No card by the end of the free days: {F.TRIAL_NO_CARD[0].lower()}{F.TRIAL_NO_CARD[1:]}",
    f"How customers pay the business, on every plan: by e-transfer, cash or cheque, straight to the owner. {F.BRAND} never holds the money and takes nothing off invoices.",
    "Follow-ups and review requests go by themselves to customers who have said yes to them; for anyone else NPS fills in the words and the owner sends the email.",
    "What a job made, from NPS Solo: billed amount before tax, less the parts, costs and hours the owner enters.",
    "Customers on older plans keep their current price and terms until they move.",
)
_REST = f"{F.FIRST_EMAILS} With NPS Solo we get the business number working with you, and with NPS Complete our team sets it all up with you. {F.WEBSITE_START}"
STARTS = (
    f"Pick a plan on the pricing page and sign up, no card needed, or see a free {F.DEMO_MINUTES}-minute demo over Google Meet first ({F.BOOK_URL_ABSOLUTE}). {_REST}"
    if F.SIGNUP_OPEN else
    f"Start with a free {F.DEMO_MINUTES}-minute demo over Google Meet ({F.BOOK_URL_ABSOLUTE}). If it's a fit, we get you set up. {_REST}")


# ---------------------------------------------------------------- a page as plain text

VOID = {"br", "hr", "img", "input", "meta", "link", "source", "wbr", "col", "area", "base", "track", "embed", "param"}
SKIP_TAGS = {"script", "style", "svg", "noscript", "template", "form", "button", "select", "textarea", "iframe", "video", "audio",
             "canvas", "picture", "nav", "output"}
# Drawn app pieces, example websites, buttons, calculators and the photo strip: things to look at or press, not to read.
SKIP_CLASSES = {"btn", "vh", "bar", "phone", "app", "browser", "ws", "sub-pic", "sub-bg", "hero-app", "tr", "trialbar", "math", "mc-calc",
                "kind", "loc-map", "bill", "trd-panel", "trd-ok", "toast", "fu-toast"}
CAPTION = re.compile(r"(?:Examples? (?:from|of)|Example (?:job|website)$|Sample |A drawing |What an urgent one)")  # under a picture that isn't in the copy
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
BLOCKS = HEADINGS | {"p", "blockquote", "summary", "dt", "dd", "figcaption"}
BREAKS = {"div", "section", "article", "aside", "header", "footer", "main", "dl", "details", "figure"}
LIST = re.compile(r"^\s*(?:- |\d+\. )")


def address(href: str, page: str) -> str:
    """The clean public address of a link found on a page ("features/estimates")."""
    if re.match(r"[a-z][a-z0-9+.-]*:", href, re.I):
        return href
    own = "/" if page == "index" else "/" + re.sub(r"(^|/)index$", r"\1", page)
    path, hash_, spot = href.partition("#")
    if not path:
        return SITE + own + hash_ + spot
    to = path if path.startswith("/") else posixpath.normpath(posixpath.join("/" + posixpath.dirname(page), path)) + ("/" if path.endswith("/") else "")
    to = re.sub(r"/index\.html$", "/", re.sub(r"^/+", "/", to))
    return SITE + to.removesuffix(".html") + hash_ + spot


class _Text(HTMLParser):
    """Walks <main> and collects Markdown blocks in .out."""

    def __init__(self, page: str):
        super().__init__(convert_charrefs=True)
        self.page, self.out, self.buf = page, [], []
        self.prefix = self.wrap = ""
        self.stack, self.inline, self.lists = [], [], []
        self.skip = self.in_li = 0
        self.table = None
        self.row = []

    def flush(self):
        words = " ".join("".join(self.buf).split())
        prefix, wrap = self.prefix, self.wrap
        self.buf, self.prefix, self.wrap = [], "", ""
        words = re.sub(r"\(\s+", "(", re.sub(r"\s+([.,;:!?)])", r"\1", words))
        if words:
            self.out.append(f"{prefix}{wrap}{words}{wrap}")

    def _open(self, kind, href=None):
        self.inline.append((kind, len(self.buf), href))

    def _close(self, kind):
        for i in range(len(self.inline) - 1, -1, -1):
            if self.inline[i][0] == kind:
                _, start, href = self.inline.pop(i)
                words = " ".join("".join(self.buf[start:]).split())
                del self.buf[start:]
                if words:
                    a, z = {"a": ("[", f"]({address(href, self.page)})") if href else ("", ""), "b": ("**", "**"), "em": ("*", "*"), "u": ("[", "]")}[kind]
                    self.buf.append(f" {a}{words}{z} ")
                return

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        if tag in VOID:
            if tag == "br" and not self.skip:
                self.buf.append(" ")
            return
        skip = bool(self.skip or tag in SKIP_TAGS or a.get("aria-hidden") == "true" or "hidden" in a or cls & SKIP_CLASSES)
        self.stack.append((tag, skip))
        if skip:
            self.skip += 1
        elif tag == "table":
            self.flush()
            self.table = []
        elif self.table is not None:
            if tag == "tr":
                self.row = []
            elif tag in ("td", "th"):
                self.buf = []
            elif tag in ("a", "b", "strong", "em", "u"):
                self._open("b" if tag == "strong" else tag, a.get("href"))
        elif tag in ("ul", "ol"):
            self.flush()
            self.lists.append([tag, 0])
        elif tag == "li":
            self.flush()
            kind = self.lists[-1] if self.lists else ["ul", 0]
            kind[1] += 1
            self.prefix = "  " * max(0, len(self.lists) - 1) + ("- " if kind[0] == "ul" else f"{kind[1]}. ")
            self.in_li += 1
        elif tag == "p" and "msg" in cls:  # a text message in an example
            self.flush()
            self.prefix = "> Your text: " if "me" in cls else "> Their text: "
        elif self.in_li and (tag in HEADINGS or tag in ("summary", "dt")):
            self._open("b")
        elif self.in_li and (tag in BLOCKS or tag in BREAKS):
            self.buf.append(" ")
        elif tag in HEADINGS:
            self.flush()
            self.prefix = "#" * int(tag[1]) + " "
        elif tag in ("summary", "dt"):
            self.flush()
            self.wrap = "**"
        elif tag in BLOCKS or tag in BREAKS:
            self.flush()
        elif tag in ("a", "b", "strong", "em", "u"):  # u: a link inside an example text, "[your Google review link]"
            self._open("b" if tag == "strong" else tag, a.get("href"))
        elif "in" in cls and self.in_li:  # the plan tag at the end of a row
            self.buf.append(" · ")
        elif "in" in cls and not self.buf:  # the plan tag above a heading
            self.wrap = "*"
        if not skip and tag == "blockquote":
            self.prefix = "> "

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack:
            t, skip = self.stack.pop()
            self.skip -= skip
            if t == tag:
                break
        else:
            return
        if skip:
            return
        if tag in ("a", "b", "strong", "em", "u"):
            self._close("b" if tag == "strong" else tag)
        elif self.table is not None:
            if tag in ("td", "th"):
                self.row.append(" ".join("".join(self.buf).split()).replace("|", "\\|"))
                self.buf = []
            elif tag == "tr" and self.row:
                self.table.append(self.row)
            elif tag == "table":
                rows, self.table, self.buf = self.table, None, []
                wide = max(map(len, rows))
                rows = [r + [""] * (wide - len(r)) for r in rows]
                self.out.append("\n".join([f"| {' | '.join(rows[0])} |", "|" + "---|" * wide] + [f"| {' | '.join(r)} |" for r in rows[1:]]))
        elif tag == "li":
            self.flush()
            self.in_li -= 1
        elif tag in ("ul", "ol"):
            self.flush()
            self.lists.pop()
        elif self.in_li and (tag in HEADINGS or tag in ("summary", "dt")):
            self._close("b")
            if self.buf and re.search(r"\w\*\* $", self.buf[-1]):
                self.buf[-1] = self.buf[-1][:-3] + ":** "
        elif self.in_li and (tag in BLOCKS or tag in BREAKS):
            self.buf.append(" ")
        elif tag in BLOCKS or tag in BREAKS:
            self.flush()

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)


def page_text(page: str, days: dict) -> str:
    src = (K.OUT / f"{page}.html").read_text(encoding="utf-8")
    head = src[: src.index("</head>")]
    title = htmllib.unescape(re.search(r"<title>(.*?)</title>", head, re.S).group(1)).removesuffix(f" | {F.BRAND}")
    desc = htmllib.unescape(re.search(r'<meta name="description" content="([^"]*)"', head).group(1))
    main = re.sub(r"<!--.*?-->", "", re.search(r"<main\b.*?</main>", src, re.S).group(0), flags=re.S)
    walk = _Text(page)
    walk.feed(main)
    walk.close()
    walk.flush()
    out = ""
    h1 = next((b[2:] for b in walk.out if b.startswith("# ")), title)
    for b in (b for b in walk.out if not b.startswith("# ")):
        if CAPTION.match(b) and not re.match(r"[>|]", out.rsplit("\n", 1)[-1]):
            continue
        out += ("\n" if out and ((LIST.match(b) and LIST.match(out.rsplit("\n", 1)[-1])) or (b.startswith("> ") and out.rsplit("\n", 1)[-1].startswith("> "))) else "\n\n") + b
        if b.startswith("> "):
            out += "  "  # each message on its own line
    out = "\n".join(line if line.startswith("> ") else line.rstrip() for line in out.split("\n"))
    url = "/" + re.sub(r"(^|/)index$", r"\1", page)
    day = f" · Updated {days[url]}" if url in days else ""
    return f"# {h1}\n\n> {desc}\n\n{F.BRAND} · {SITE}{url if url != '/' else ''} · Plain-text copy of the page{day}\n\n---{out.rstrip()}\n"


def _post(slug: str) -> tuple[dict, str]:
    raw = (K.ROOT / f"blog_posts/{slug}.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    top, body = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S).groups()
    return {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in top.split("\n") if ":" in ln)}, body.strip()


def guide_text(page: str) -> str:
    def plain_day(iso: str) -> str:  # "December 22, 2026", as on the page
        d = date.fromisoformat(iso)
        return f"{d:%B} {d.day}, {d.year}"
    p, body = _post(page.split("/")[1])
    body = re.sub(r"\]\(([^)\s]+)\)", lambda m: f"]({address(m.group(1), page)})", re.sub(r"</?em>", "*", body))
    line = f"{F.BRAND} · {SITE}/{page} · Plain-text copy of the guide · Published {plain_day(p['date'])}"
    if p.get("modified", p["date"]) != p["date"]:
        line += f" · Updated {plain_day(p['modified'])}"
    return f"# {re.sub(r'<[^>]+>', '', p['title'])}\n\n> {p['description']}\n\n{line}\n\n---\n\n{body}\n"


def llms() -> str:
    dots = lambda L: "\n".join(f"- {x}" for x in L)  # noqa: E731
    parts = [f"# {F.BRAND}", f"> {F.POSITIONING}",
             f"{F.BASED_LINE} Phone {F.PHONE}. Pay monthly or yearly. {F.PRICE_NOTE} Website: {SITE}",
             "## Who it's for", dots(WHO_FOR), "## Who it's not for", dots(NOT_FOR), "## Plans", dots(PLANS), "## How it starts", f"- {STARTS}"]
    for head, rows in NOTES:
        parts.append(f"## {head}")
        if head == "Pages":
            parts.append("Each link is a plain-text copy of the page; the page itself is the same address without .md (the homepage is /, and features/index.md is /features/).")
        parts.append(dots(f"[{name}]({SITE}/{page}.md): {line}" for page, name, line in rows))
    return "\n\n".join(parts) + "\n"


# ---------------------------------------------------------------- the sitemap

ORDER = ("index", "pricing", "lite", "solo", "complete", "features/index", "how-it-works", "how", "faq", "about", "contact", "book", "locations", "features/estimates",
         "features/crm-and-booking", "features/invoices", "features/lead-follow-up", "features/review-automation", "features/missed-call-text-back",
         "features/job-profit", "features/website", "features/marketing-campaigns", "trades/index")
PRIORITY = {"/": 1.0, "/pricing": 0.9, "/lite": 0.85, "/solo": 0.85, "/complete": 0.85, "/features/": 0.85, "/locations": 0.85, "/about": 0.8, "/contact": 0.8, "/book": 0.8, "/blog/": 0.8,
            "/how": 0.75, "/faq": 0.7, "/features/crm-and-booking": 0.7, "/features/marketing-campaigns": 0.7}
FOLDERS = (("", 0.7), ("features/", 0.75), ("trades/", 0.75), ("compare/", 0.75), ("locations/", 0.6), ("blog/", 0.7))
DAYS = K.ROOT / "docs" / "sitemap-lastmod.json"


def pages() -> list[tuple[str, str]]:
    """(page, address) for every page with a canonical address that Google may show."""
    found = [f.relative_to(K.OUT).as_posix().removesuffix(".html") for folder, _ in FOLDERS for f in sorted((K.OUT / folder).glob("*.html"))]
    found.sort(key=lambda p: ORDER.index(p) if p in ORDER else len(ORDER))
    out = []
    for p in found:
        src = (K.OUT / f"{p}.html").read_text(encoding="utf-8")
        head = src[: src.find("</head>")]
        own = re.search(r'<link rel="canonical" href="([^"]+)"', head)
        if f"{p}.html" in F.RETIRED_PAGES or not own or re.search(r'<meta name="robots" content="[^"]*noindex', head):
            continue
        out.append((p, own.group(1).removeprefix(SITE) or "/"))
    return out


def _words(page: str) -> str:
    """A fingerprint of what a visitor reads: the title, the description and the words of <main>."""
    src = (K.OUT / f"{page}.html").read_text(encoding="utf-8")
    main = re.sub(r"<(script|style)\b.*?</\1>", " ", re.search(r"<main\b.*?</main>", src, re.S).group(0), flags=re.S)
    top = re.findall(r'<title>(.*?)</title>|<meta name="description" content="([^"]*)"', src[: src.index("</head>")], re.S)
    return hashlib.sha1("\n".join([str(top), " ".join(re.sub(r"<[^>]+>", " ", main).split())]).encode("utf-8")).hexdigest()


def sitemap(all_pages) -> dict:
    """Writes sitemap.xml and gives {address: day}."""
    seen = json.loads(DAYS.read_text(encoding="utf-8")) if DAYS.is_file() else {}
    keep, days, today = {}, {}, date.today().isoformat()
    posts = {}
    for page, url in all_pages:
        if page.startswith("blog/") and page != "blog/index":
            p, _ = _post(page.split("/")[1])
            posts[url] = p.get("modified") or p["date"]
    for page, url in all_pages:
        if url in posts:
            days[url] = posts[url]
        elif url == "/blog/":
            days[url] = max(posts.values(), default=today)  # the list changes when an article does
        else:
            key = _words(page)
            days[url] = seen[url]["date"] if seen.get(url, {}).get("key") == key else today
            keep[url] = {"date": days[url], "key": key}
    rows = "".join(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{days[u]}</lastmod>\n    <priority>{PRIORITY.get(u) or next(n for f, n in reversed(FOLDERS) if p.startswith(f))}</priority>\n  </url>\n"
                   for p, u in all_pages)
    put(K.OUT / "sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n')
    if K.OUT == K.ROOT:
        put(DAYS, json.dumps(keep, indent=1, sort_keys=True) + "\n")
    return days


# ---------------------------------------------------------------- netlify.toml


def netlify(all_pages) -> None:
    file = K.ROOT / "netlify.toml"
    text = file.read_text(encoding="utf-8")
    rule = lambda a, b, n: f'[[redirects]]\n  from = "{a}"\n  to = "{b}"\n  status = {n}\n  force = true\n'  # noqa: E731
    go = "/pricing#plans" if F.SIGNUP_OPEN else "/book"
    part = [START, "# The old checkout and package links. They follow SIGNUP_OPEN in site_facts.py: the plans when sign-up is open, the free",
            "# demo when it isn't. force: nothing reaches netlify/functions/checkout.js, which stays as dead code."]
    part += [rule("/api/checkout", go, 302), rule("/start/*", go, 302),
             "# One address per page: the .html form leads to the clean one. force: the files exist. The question part of an address is",
             "# kept. Not here: client.html, welcome.html and 404.html."]
    part += [rule(f"/{p}.html", u, 301) for p, u in sorted([*all_pages, ("terms", "/terms"), ("privacy", "/privacy")])]
    part.append("# llms.txt can be found; the plain-text copies can't, so they never compete with the pages.")
    head = lambda a, kind, more="": f'[[headers]]\n  for = "{a}"\n  [headers.values]\n    Content-Type = "{kind}; charset=utf-8"\n{more}'  # noqa: E731
    part.append(head("/llms.txt", "text/plain"))
    part += [head(f"/{p}.md", "text/markdown", '    X-Robots-Tag = "noindex"\n') for p in K.MD_PAGES]
    part.append(END)
    a, z = text.index(START), text.index(END) + len(END)
    new = text[:a] + "\n".join(part) + text[z:]
    tomllib.loads(new)  # a broken file is never written
    put(file, new)


def put(path: Path, words: str) -> None:
    if K.put(path, words):
        print(f"  {path.name if path.parent == K.OUT else path.relative_to(K.ROOT if path.is_relative_to(K.ROOT) else K.OUT).as_posix()}")


def build() -> None:
    listed = [p for _, rows in NOTES for p, *_ in rows]
    if sorted(listed) != sorted(K.MD_PAGES):
        raise ValueError(f"NOTES and kit.MD_PAGES don't name the same pages: {sorted(set(listed) ^ set(K.MD_PAGES))}")
    all_pages = pages()
    days = sitemap(all_pages)
    for p in listed:
        if p not in GUIDES and not (K.OUT / f"{p}.html").is_file():  # a group hasn't written it yet
            K._warn(p, "named in kit.MD_PAGES, and the page isn't built yet: no plain-text copy")
            continue
        put(K.OUT / f"{p}.md", guide_text(p) if p in GUIDES else page_text(p, days))
    put(K.OUT / "llms.txt", llms())
    if K.OUT == K.ROOT:
        netlify(all_pages)
