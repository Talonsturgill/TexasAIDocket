#!/usr/bin/env python3
"""Figures for the December 25th, 2026 carousel (tx-2026-0437, HHSC rural AI and telehealth grants).
Every value is read out of a claim quote by a regex, or computed here with the rule stated. Nothing is typed.
RULES: money is read as printed; the three money figures are SEPARATE and are never summed or nested.
Tape length ratios are each figure over the five year figure. The cooperative diorama draws ten equal units
(a drawing choice) of which rural_units = units x the claim's minimum percent / 100."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]
def find(cid, pat):
    for c in CL:
        if c["id"] == cid:
            m = re.search(pat, c["quote"])
            if m: return m.group(1)
    raise SystemExit(f"no match in {cid} for {pat}")
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
five = int(round(float(find("c6", r"\$([\d.]+) billion")) * 1e9))
two = float(find("c7", r"\$([\d,]+\.\d\d)").replace(",", ""))
offer = int(round(float(find("c1", r"\$([\d.]+) million")) * 1e6))
put("five_year_usd", five, ["c6"], "about $1.4 billion over five years, as printed")
put("two_year_usd", two, ["c7"], "awarded for the first two years, as printed")
put("offer_usd", offer, ["c1"], "offered by HHSC, as printed")
put("tape_ratio_five", 1.0, ["c6"], "five year figure over itself")
put("tape_ratio_two", round(two / five, 4), ["c7", "c6"], "two year figure over five year figure")
put("tape_ratio_offer", round(offer / five, 4), ["c1", "c6"], "offer over five year figure")
pct = int(find("c13", r"(\d+)% rural"))
put("rural_min_pct", pct, ["c13"], "minimum rural members, percent, as printed")
put("federal_pct", int(find("c5", r"(\d+)% federally")), ["c5"], "as printed")
put("units", 10, ["c13"], "equal units drawn in the cooperative diorama, a drawing choice")
put("rural_units", 10 * pct // 100, ["c13"], "units times minimum percent over 100")
def items(cid, pat): return len([x for x in re.split(r",\s*|\s+and\s+", find(cid, pat)) if x])
put("telehealth_services", items("c3", r"telehealth for (.+)$"), ["c3"], "count of services listed")
put("paperwork_tasks", items("c15", r"support (.+?) requests"), ["c15"], "count of tasks listed")
put("outcome_measures", items("c18", r"across (.+)$"), ["c18"], "count of outcome areas listed")
put("stakeholders", items("c22", r"stakeholders: (.+)$"), ["c22"], "count of stakeholder groups listed")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
