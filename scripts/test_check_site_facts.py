# -*- coding: utf-8 -*-
"""Rule tests for check_site_facts.py: each rule added on 2026-12-22 fails on the retired wording and passes the
approved wording (Matt's business-number decision, reminders off public pricing, the 15-minute Google Meet demo,
follow-ups as the app sends them).

    python -I scripts/test_check_site_facts.py        exit 1 when a rule misses old wording or flags approved wording
"""
import importlib.util
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SITE))
spec = importlib.util.spec_from_file_location("chk", SITE / "scripts" / "check_site_facts.py")
chk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk)

BAD = {
    "number": [
        "The number stays with Northern Peak Systems.",
        "For 30 days after your plan ends, we forward its calls to your cell.",
        "Calls forward to your cell for thirty days after you leave.",
        "We forward its calls after your plan ends.",
        "After that we release the number.",
        "It can't be moved to another provider.",
        "Your business number stays with us.",
        "We keep the number when you leave.",
        "You keep your business number if you cancel.",
        "The number is yours to keep.",
        "Cancel anytime and the number is yours.",
        "We can port your number in.",
        "Number porting is not offered.",
        "No port-out.",
        "You can transfer the number to another carrier.",
    ],
    "porting": ["Move my number over to Northern Peak.", "Port your existing number to us."],
    "reactivation": ["Past customers reminded to book again.", "Reactivation campaigns bring them back.", "Coming soon."],
    "demo-format": ["Book a 30-minute demo.", "The demo is a quick phone call.", "A short call over Google Meet to see the demo."],
    "followup-wording": ["Every estimate followed up until the customer replies.", "Quotes are followed up until answered.",
                         "We follow up forever."],
}
GOOD = [
    "Get a dedicated local business number for calls and texts, while keeping your existing phone number.",
    "You keep the number customers already call.",
    "Any existing phone number you have remains with your current provider.",
    "Access to your NPS business number ends when your subscription ends, subject to applicable law and carrier requirements.",
    "Every quote gets up to three follow-ups over 10 days, and they stop as soon as the customer replies.",
    "A free 15-minute demo over Google Meet.",
    "If we register, you get 30 days' notice before tax is added.",
    "Your inbox stays readable for 30 days.",
    "Read our report on support.",
]


def findings(text: str, rel: str = "test.html"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.html"
        p.write_text(f"<html><body><main><p>{text}</p></main></body></html>", encoding="utf-8")
        out = []
        chk.check_page(chk.Page(p, rel), set(chk.F.RETIRED_PRICES), out)
        return {r for _, _, r, _ in out}


bad_ok = True
for rule, samples in BAD.items():
    for s in samples:
        got = findings(s)
        if rule not in got:
            bad_ok = False
            print(f"MISSED [{rule}] {s!r} -> {sorted(got)}")
good_ok = True
for s in GOOD:
    got = findings(s)
    if got:
        good_ok = False
        print(f"FALSE ALARM {s!r} -> {sorted(got)}")
print("bad wording caught:", bad_ok, "| good wording passes:", good_ok)
raise SystemExit(0 if bad_ok and good_ok else 1)
