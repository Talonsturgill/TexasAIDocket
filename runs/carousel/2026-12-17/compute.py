#!/usr/bin/env python3
"""Figures for the December 17th, 2026 carousel, Texas's automated vehicle authorizations as TxDMV
lists them (tx-2026-0188), from the department's December 14th company and vehicle summary report.

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES:
- Vehicle and company counts are read as printed in each report.
- Changes are the later report minus the earlier one, by subtraction.
- Shares are one count over the report's total, whole percent, half up.
- A multiple is the later count over the earlier, rounded to one decimal, half up.
- Days between reports are calendar days between the "Data as of" dates.
- The other companies are every December 14th company except Tesla Robotaxi and Waymo; their sum is
  the report total minus Tesla and Waymo, and is checked against the sum of their own lines.
"""
import json, re, sys
from datetime import date
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "claims.json"
CL = json.load(open(src))["claims"]
def find(url_tail, pat):
    for c in CL:
        if c["url"].endswith(url_tail):
            m = re.search(pat, c["quote"])
            if m: return m.group(1), c["id"]
    raise SystemExit(f"no claim for {url_tail} {pat}")
def num(s): return int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
REPORTS = {"oct29": "10292026.pdf", "nov16": "11162026.pdf", "dec01": "12012026.pdf", "dec14": "12142026.pdf"}
for key, tail in REPORTS.items():
    s, cid = find(tail, r"Data as of: (\d\d/\d\d/\d{4})")
    m, d_, y = (int(x) for x in s.split("/"))
    put(f"{key}_date", date(y, m, d_).isoformat(), [cid], "report's Data as of date")
    v, cid = find(tail, r"Total Companies: (\d+)"); put(f"{key}_companies", num(v), [cid], "companies listed, as printed")
    v, cid = find(tail, r"Total Automated Vehicles: ([\d,]+)"); put(f"{key}_total", num(v), [cid], "automated vehicles listed, as printed")
    v, cid = find(tail, r"Tesla Robotaxi, LLC ([\d,]+)"); put(f"{key}_tesla", num(v), [cid], "Tesla Robotaxi vehicles, as printed")
    v, cid = find(tail, r"Waymo LLC dba Waymo LLC ([\d,]+)"); put(f"{key}_waymo", num(v), [cid], "Waymo vehicles, as printed")
def days(a, b): return (date.fromisoformat(F[b]["value"]) - date.fromisoformat(F[a]["value"])).days
put("days_oct29_dec14", days("oct29_date", "dec14_date"), F["oct29_date"]["from"] + F["dec14_date"]["from"], "calendar days between the two reports")
put("days_dec01_dec14", days("dec01_date", "dec14_date"), F["dec01_date"]["from"] + F["dec14_date"]["from"], "calendar days between the two reports")
def diff(k, a, b, basis):
    put(k, F[b]["value"] - F[a]["value"], F[a]["from"] + F[b]["from"], basis)
diff("tesla_add_2wk", "dec01_tesla", "dec14_tesla", "Tesla Robotaxi December 14th minus December 1st")
diff("waymo_add_2wk", "dec01_waymo", "dec14_waymo", "Waymo December 14th minus December 1st")
diff("total_add_2wk", "dec01_total", "dec14_total", "all vehicles December 14th minus December 1st")
diff("tesla_add_7wk", "oct29_tesla", "dec14_tesla", "Tesla Robotaxi December 14th minus October 29th")
diff("waymo_add_7wk", "oct29_waymo", "dec14_waymo", "Waymo December 14th minus October 29th")
diff("total_add_7wk", "oct29_total", "dec14_total", "all vehicles December 14th minus October 29th")
diff("companies_add_2wk", "dec01_companies", "dec14_companies", "companies December 14th minus December 1st")
put("others_add_2wk", F["total_add_2wk"]["value"] - F["tesla_add_2wk"]["value"] - F["waymo_add_2wk"]["value"], F["total_add_2wk"]["from"] + F["tesla_add_2wk"]["from"] + F["waymo_add_2wk"]["from"], "two week change in all vehicles minus Tesla's and Waymo's")
def pct(a, b): return int((Decimal(a) / Decimal(b) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
put("tesla_share_dec14_pct", pct(F["dec14_tesla"]["value"], F["dec14_total"]["value"]), F["dec14_tesla"]["from"] + F["dec14_total"]["from"], "Tesla over all vehicles, December 14th, whole percent half up")
put("tesla_share_oct29_pct", pct(F["oct29_tesla"]["value"], F["oct29_total"]["value"]), F["oct29_tesla"]["from"] + F["oct29_total"]["from"], "Tesla over all vehicles, October 29th, whole percent half up")
put("two_share_dec14_pct", pct(F["dec14_tesla"]["value"] + F["dec14_waymo"]["value"], F["dec14_total"]["value"]), F["dec14_tesla"]["from"] + F["dec14_waymo"]["from"] + F["dec14_total"]["from"], "Tesla plus Waymo over all vehicles, December 14th, whole percent half up")
put("tesla_add_share_2wk_pct", pct(F["tesla_add_2wk"]["value"], F["total_add_2wk"]["value"]), F["tesla_add_2wk"]["from"], "Tesla's two week addition over all vehicles added, whole percent half up")
mult = (Decimal(F["dec14_tesla"]["value"]) / Decimal(F["oct29_tesla"]["value"])).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
put("tesla_multiple_7wk", float(mult), F["oct29_tesla"]["from"] + F["dec14_tesla"]["from"], "Tesla December 14th over October 29th, one decimal half up")
# the other sixteen, line by line
others = []
for c in CL:
    if c["url"].endswith(REPORTS["dec14"]) and re.match(r"The December 14th report lists (.+?) with ([\d,]+) automated", c["text"]):
        m = re.match(r"The December 14th report lists (.+?) with ([\d,]+) automated", c["text"])
        name = m.group(1)
        if name in ("Tesla Robotaxi", "Waymo"): continue
        q = re.search(r"([\d,]+)$", c["quote"]).group(1)
        assert q == m.group(2), (c["id"], q, m.group(2))
        others.append({"name": name, "vehicles": num(q), "claim": c["id"]})
others.sort(key=lambda o: -o["vehicles"])
put("others_dec14", others, [o["claim"] for o in others], "every December 14th company but Tesla Robotaxi and Waymo, with its count as printed, largest first")
put("others_count", len(others), [o["claim"] for o in others], "count of the other companies listed")
s = sum(o["vehicles"] for o in others)
assert s == F["dec14_total"]["value"] - F["dec14_tesla"]["value"] - F["dec14_waymo"]["value"], s
put("others_total_dec14", s, [o["claim"] for o in others], "sum of the other companies' lines, equal to the total minus Tesla and Waymo")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k not in ("_note", "others_dec14")}))
