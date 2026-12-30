# -*- coding: utf-8 -*-
"""Builds the site.

    python scripts/site/build.py                     every page and the stylesheet
    python scripts/site/build.py features-a          one group of pages (and the stylesheet)
    python scripts/site/build.py css                 the stylesheet only
                                                     (each of these also makes sitemap.xml, the .md copies and llms.txt:
                                                     see site_files.py)
    python scripts/site/build.py --list              the groups

    python scripts/site/build.py --out D:/tmp/try --signup-open --where canada_minus_quebec --books
                                                     the same pages with the other settings, into another folder

Nothing is published. Several groups can be built at the same time.
"""
import argparse
import importlib
import os
import sys
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
GROUPS = ("home", "walkthrough", "plans", "estimates", "features-a", "features-b", "website", "company", "local-blog")
GROUPS += tuple(g for f in sorted(HERE.glob("pages_*.py")) if (g := f.stem[6:].replace("_", "-")) not in GROUPS)  # a new pages_x.py joins by itself


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("groups", nargs="*", help="groups to build; none means all")
    ap.add_argument("--list", action="store_true", help="show the groups")
    ap.add_argument("--out", type=Path, help="write into this folder instead of the site")
    ap.add_argument("--where", choices=("opening", "canada_minus_quebec", "eight", "five", "alberta"), help="try SOLD_WHERE (needs --out)")
    ap.add_argument("--signup-open", action="store_true", help="try SIGNUP_OPEN = True (needs --out)")
    ap.add_argument("--signup-closed", action="store_true", help="try SIGNUP_OPEN = False (needs --out)")
    ap.add_argument("--books", action="store_true", help="try BOOKS_ON = True (needs --out)")
    ap.add_argument("--day-before", action="store_true", help="try EVENING_REMINDER = False (needs --out)")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if a.list:
        print("\n".join(GROUPS))
        return 0
    if (a.where or a.signup_open or a.signup_closed or a.books or a.day_before) and not a.out:
        ap.error("--where, --signup-open, --signup-closed, --books and --day-before only work with --out. For the real site, change site_facts.py.")
    if not a.out and any(os.environ.get(n) for n in ("NPS_TRY_SOLD_WHERE", "NPS_TRY_SIGNUP", "NPS_TRY_BOOKS", "NPS_TRY_EVENING", "NPS_SITE_OUT")):
        ap.error("NPS_TRY_... is set in this window: clear it, the real site is built from site_facts.py alone.")
    if a.out:
        os.environ["NPS_SITE_OUT"] = str(a.out.resolve())
        if a.where:
            os.environ["NPS_TRY_SOLD_WHERE"] = a.where
        if a.signup_open or a.signup_closed:
            os.environ["NPS_TRY_SIGNUP"] = "closed" if a.signup_closed else "open"
        if a.books:
            os.environ["NPS_TRY_BOOKS"] = "on"
        if a.day_before:
            os.environ["NPS_TRY_EVENING"] = "off"
    unknown = [g for g in a.groups if g not in GROUPS + ("css",)]
    if unknown:
        ap.error(f"no such group: {', '.join(unknown)}. There are: {', '.join(GROUPS)}, css")

    import kit as K  # after the settings above
    problems = K.F.self_test()
    if problems:
        print("site_facts.py has a problem, nothing was built:")
        print("\n".join(f"  {p}" for p in problems))
        return 1
    failed = []
    for g in a.groups or GROUPS:
        if g == "css":
            continue
        print(g)
        try:
            importlib.import_module("pages_" + g.replace("-", "_")).build()
        except Exception:  # one group's mistake doesn't stop the others
            traceback.print_exc()
            failed.append(g)
    K.build_css()
    if not a.out or not a.groups:  # sitemap, plain-text copies, llms.txt and the made part of netlify.toml
        print("site files")
        try:
            importlib.import_module("site_files").build()
        except Exception:
            traceback.print_exc()
            failed.append("site files")
    K.check_links()
    print(f"stylesheet joined ({', '.join(K.CSS_FIRST + K.CSS_GROUPS + K.CSS_LAST)})")
    for w in K.WARNINGS:
        print(f"LOOK  {w}")
    if failed:
        print(f"FAILED: {', '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
