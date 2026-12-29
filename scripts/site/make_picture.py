# -*- coding: utf-8 -*-
"""Turns a picture of the app into one the site can use. Only needed for a new picture; building never needs it.

    python scripts/site/make_picture.py D:/.../shots/app/08-week.png feat-week                 the whole picture
    python scripts/site/make_picture.py D:/.../03-x.png est-lines --rows 0:1338                only these rows
    python scripts/site/make_picture.py D:/.../03-x-long-full.png est-page --rows 0:230 --rows 560:1900 --side 40
    python scripts/site/make_picture.py D:/.../00-inbox-full.png my-phone --phone              720 x 1248 for phone()

Writes img/site/<name>.webp and stops if that name is taken (--again replaces it; only for your own pictures).
Several --rows are joined top to bottom: only to leave rows out of a long screen, never to make up a screen.
Never show: "4.9 stars / 124 Google reviews", "text sent in 1 s", the job photo, Solo's $8,364 estimates won, the
04-mikes-home-after-yes screen, or the customer's estimate with a deposit on it.
"""
import argparse
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent.parent / "img" / "site"

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("source", type=Path)
ap.add_argument("name")
ap.add_argument("--rows", action="append", help="from:to in the picture's own pixels; may be given more than once")
ap.add_argument("--side", type=int, default=0, help="pixels to take off the left and the right")
ap.add_argument("--width", type=int, default=750)
ap.add_argument("--phone", action="store_true", help="a phone screen: the top rows and the app's own bottom bar")
ap.add_argument("--again", action="store_true")
a = ap.parse_args()

to = OUT / f"{a.name}.webp"
if to.exists() and not a.again:
    raise SystemExit(f"{to.name} is there already. Pick another name, or --again if it is yours.")
im = Image.open(a.source).convert("RGB")
W, H = im.size
if a.phone:  # full-screen pictures are 1125 x 2436; the bar with Home, Inbox ... is the last 198 rows
    parts, a.width = [(0, 1752), (2238, 2436)], 720
else:
    parts = [tuple(int(x) for x in r.split(":")) for r in a.rows or [f"0:{H}"]]
out = Image.new("RGB", (W - 2 * a.side, sum(y1 - y0 for y0, y1 in parts)), im.getpixel((a.side + 4, min(parts[-1][1], H) - 4)))
y = 0
for y0, y1 in parts:
    out.paste(im.crop((a.side, y0, W - a.side, y1)), (0, y))
    y += y1 - y0
if out.width > a.width:
    out = out.resize((a.width, round(out.height * a.width / out.width)), Image.LANCZOS)
out.save(to, quality=88, method=6)
print(to, out.size, f"{to.stat().st_size // 1024} KB")
