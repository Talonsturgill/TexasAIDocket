#!/usr/bin/env python3
"""Figures for the December 11th, 2026 carousel, the Texas A&M System's SAFER Texas autonomous wildfire
demonstration (tx-2026-0420).

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES, stated so they are choices rather than accidents:
- The demonstration date is the Tuesday on or before the release date (c2 says Tuesday, the release is
  dated Dec. 9, 2026 in its document line). Computed by date arithmetic.
- A helicopter job is one item of the release's own comma list (c6), split on commas and the final "and".
- A craft kind is one item of c1's comma list: drones, fixed wing aircraft, an autonomous helicopter,
  ground vehicles.
- Acre figures are read as printed (millions). The Smokehouse share is c9 over c10, rounded half up to a
  whole percent, and is labelled as a share of a "more than" figure on both sides.
- Fiscal years in the appropriation are the two named in c21 (FY26 to FY27).
"""
import json, re, datetime as dt
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

m = re.search(r"Dec\. (\d+), (\d{4})", C["c2"]["document"]); release = dt.date(int(m.group(2)), 12, int(m.group(1)))
assert "Tuesday" in C["c2"]["quote"]
demo = release - dt.timedelta(days=(release.weekday() - 1) % 7 or 7) if release.weekday() == 1 else release - dt.timedelta(days=(release.weekday() - 1) % 7)
assert demo.weekday() == 1 and demo < release
put("release_date", release.isoformat(), ["c2"], "date line of the A&M System release")
put("demo_date", demo.isoformat(), ["c2"], "the Tuesday on or before the release date, which the release calls Tuesday")
put("appropriation_musd", float(rx("c21", r"\$(\d+\.\d) million")), ["c3", "c21"], "the state investment in millions of dollars, as printed")
assert rx("c3", r"\$(\d+\.\d) million") if "$" in C["c3"]["quote"] else True
fy = re.search(r"FY(\d\d).(\d\d)", C["c21"]["quote"]); put("fiscal_years", int(fy.group(2)) - int(fy.group(1)) + 1, ["c21"], "fiscal years the appropriation covers, FY26 to FY27 inclusive")
jobs = [p.strip() for p in re.split(r",\s*(?:and\s+)?|\s+and\s+", C["c6"]["quote"]) if p.strip()]
assert jobs[0] == "water drops" and jobs[-1] == "aerial reconnaissance", jobs
put("helicopter_jobs", len(jobs), ["c6"], "jobs helicopters do on a wildfire that SAFER Texas focuses on: " + "; ".join(jobs))
q1 = C["c1"]["quote"].replace("A combined system of overhead ", "").replace(" combined", "")
kinds = [p.strip() for p in re.split(r",\s*(?:and\s+)?", q1) if p.strip()]
assert len(kinds) == 4 and kinds[-1] == "ground vehicles", kinds
put("craft_kinds", len(kinds), ["c1"], "kinds of craft in the combined system: " + "; ".join(kinds))
smoke = Decimal(rx("c9", r"more than (\d+) million acres")); tx = Decimal(rx("c10", r"more than (\d+\.\d) million acres"))
put("smokehouse_macres", float(smoke), ["c9"], "Smokehouse Creek Fire acres burned, millions, as printed (more than)")
put("texas_2021_2024_macres", float(tx), ["c10"], "Texas wildfire acres 2021 to 2024, millions, as printed (more than)")
put("smokehouse_share_pct", int((smoke / tx * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)), ["c9", "c10"], "c9 over c10 as a whole percent, both figures are floors")
put("program_start_year", int(rx("c17", r"summer (\d{4})")), ["c17"], "year the program began, summer")
put("ops_year", int(rx("c15", r"going into (\d{4})")), ["c15"], "year the project director says operations improve going into")
put("opv_plan_year", int(rx("c24", r"June (\d{4})")), ["c24"], "year BCDC's July 2026 review planned the first OPV, June")
put("cargo_lb_per_load", int(rx("c20", r"up to ([\d,]+) pounds").replace(",", "")), ["c20"], "company target, pounds per load")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
