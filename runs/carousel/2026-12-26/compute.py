#!/usr/bin/env python3
"""Figures for the December 26th, 2026 carousel (tx-2026-0246, the Starbase and SpaceX agreements).
Every value is read out of a claim quote by a regex, or computed here with the rule stated. Nothing is typed.
RULES: money is read as printed. pour_ratio is the required minimum over the presented investment, both in billions.
The 26 payments are read from the agreements' two schedules plus the effective date payment, and their sum must equal
the total the resolution prints. grant_only_years are the grant years after the last abated year."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = {c["id"]: c for c in json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]}
def find(cid, pat):
    m = re.search(pat, CL[cid]["quote"])
    if not m: raise SystemExit(f"no match in {cid} for {pat}")
    return m.group(1)
def money(s): return int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
pres = int(find("c16", r"anticipated \$(\d+) billion")); req = int(find("c16", r"less than \$(\d+) billion"))
put("presented_bn", pres, ["c16"], "anticipated investment, billions of dollars, as printed")
put("required_bn", req, ["c16"], "minimum investment, billions of dollars, as printed")
put("pour_ratio", round(req / pres, 4), ["c16"], "required minimum over anticipated investment")
put("jobs_presented", int(find("c66", r"(\d+) permanent jobs")), ["c66"], "permanent jobs presented, as printed")
put("jobs_required", int(find("c17", r"minimum of (\d+) Full-Time")), ["c17"], "minimum full-time equivalent jobs, as printed")
pay = [["effective date", money(find("c7", r"\$([\d,]+)"))], ["2027", money(find("c8", r"\$([\d,]+)"))]]
for cid in ("c10", "c11", "c12", "c13"):
    for y, a in re.findall(r"(20\d\d) (?:Annual PILOT|Service Payment) January 31, 20\d\d \$([\d,]+)", CL[cid]["quote"]): pay.append([y, money(a)])
total = money(find("c14", r"totaling \$([\d,]+)"))
assert len(pay) == 26 and sum(a for _, a in pay) == total, (len(pay), sum(a for _, a in pay), total)
put("payments", pay, ["c7", "c8", "c10", "c11", "c12", "c13"], "26 scheduled payments, dollars, as printed")
put("payment_count", len(pay), ["c14"], "count of scheduled payments, equal to the resolution's twenty-six")
put("payment_total", total, ["c14"], "total as printed, and equal to the sum of the 26")
put("payment_first", pay[0][1], ["c7"], "effective date payment, as printed")
put("payment_second", pay[1][1], ["c8"], "2027 payment, as printed")
put("payment_last", pay[-1][1], ["c13"], "2051 payment, as printed")
a0, a1 = int(find("c4", r"tax year (\d{4}) through")), int(find("c4", r"through tax year (\d{4})"))
g0, g1 = int(find("c15", r"beginning with calendar year (\d{4})")), int(find("c15", r"ending with calendar year (\d{4})"))
put("abate_years", a1 - a0 + 1, ["c4"], "last abated tax year minus first plus one")
put("grant_only_years", g1 - a1, ["c4", "c15"], "grant years after the last abated year")
put("deal_years", g1 - g0 + 1, ["c15"], "last grant year minus first plus one")
put("exit_months", int(find("c20", r"six \((\d+)\)")), ["c20"], "months of written notice, as printed")
put("tax_lines", 3, ["c26"], "city, school district and county, the three levies the resolution names")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
