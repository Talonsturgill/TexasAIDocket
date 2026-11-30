#!/usr/bin/env python3
"""Figures for the November 28th, 2026 carousel, Riot Platforms' Corsicana lease (tx-2026-0266).

Every value is read out of a claim quote by a regex, or computed here from values so read.

RULES, stated so they are choices rather than accidents:
- leased_mw, acres and lease_years come from c1; the three phases and rent_start_days from c3
- phase_sum is the three phases added here, and must equal leased_mw or this script stops
- every dollar figure is Riot's own contract estimate (c7, c8, c17), never money paid
- mw_per_acre is leased_mw over acres, rounded half up to one decimal
- phaseN_share_pct is that phase over leased_mw times 100, rounded half up to a whole number
- corsicana_share_pct is leased_mw over total_leased_mw (c14) times 100, rounded half up to a whole number
- months_p1_to_p3 counts calendar months from the first phase's month to the last's (c3)
"""
import json, re, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat, g=1):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(g)
def r(x, q="1"):
    return Decimal(str(x)).quantize(Decimal(q), rounding=ROUND_HALF_UP)
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed here from values so extracted. Dollar values are Riot's own contract estimates."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
mw = int(rx("c1", r"covering (\d+) MW")); acres = int(rx("c1", r"(\d+)-acre")); yrs = int(rx("c1", r"(\d+)-year"))
put("leased_mw", mw, ["c1"], "critical IT capacity leased at Corsicana")
put("acres", acres, ["c1"], "the contiguous parcel")
put("lease_years", yrs, ["c1"], "initial term")
ph = re.findall(r"(\d+) MW in (\w+) (\d{4})", C["c3"]["quote"]); assert len(ph) == 3
for i, (m, mon, y) in enumerate(ph, 1):
    put(f"phase{i}_mw", int(m), ["c3"], f"phase {i} capacity")
    put(f"phase{i}_month", mon, ["c3"], f"phase {i} delivery month")
    put(f"phase{i}_year", int(y), ["c3"], f"phase {i} delivery year")
    put(f"phase{i}_share_pct", int(r(int(m) / mw * 100)), ["c3", "c1"], f"phase {i} over leased_mw, percent, half up")
s = sum(int(m) for m, _, _ in ph); assert s == mw, (s, mw)
put("phase_sum", s, ["c3"], "the three phases added, checked equal to leased_mw")
put("phase_count", len(ph), ["c3"], "phases in the delivery schedule")
put("phase1_cum_mw", int(ph[0][0]), ["c3"], "capacity delivered after phase 1")
put("phase2_cum_mw", int(ph[0][0]) + int(ph[1][0]), ["c3"], "capacity delivered after phase 2")
put("rent_start_days", int(rx("c3", r"no later than (\d+) days")), ["c3"], "days after pad delivery by which rent starts")
d1 = dt.datetime.strptime(f"{ph[0][1]} {ph[0][2]}", "%B %Y"); d3 = dt.datetime.strptime(f"{ph[2][1]} {ph[2][2]}", "%B %Y")
put("months_p1_to_p3", (d3.year - d1.year) * 12 + d3.month - d1.month, ["c3"], "calendar months from phase 1 month to phase 3 month")
put("kv", int(rx("c13", r"(\d+) kV")), ["c13"], "transmission interconnection voltage")
put("site_gw", int(rx("c12", r"(\d+) GW")), ["c12"], "high voltage capacity the site has direct access to")
put("mw_per_acre", float(r(mw / acres, "0.1")), ["c1"], "leased_mw over acres, half up to one decimal")
put("contract_bn", int(rx("c7", r"\$(\d+) billion of total")), ["c7"], "Riot's estimate of total contract value")
put("annual_rent_bn", float(rx("c7", r"\$([\d.]+) billion of average annual rent")), ["c7"], "Riot's estimate of average annual rent")
put("extended_bn", int(rx("c17", r"\$(\d+) billion")), ["c17"], "contract value if both extensions are exercised")
put("extension_years", int(rx("c17", r"(\w+)-year").replace("five", "5")), ["c17"], "length of each extension option")
put("capex_per_mw_m", int(rx("c8", r"\$(\d+) million per IT MW")), ["c8"], "Riot's capital need per IT MW")
put("capex_bn", float(rx("c8", r"\$([\d.]+) billion overall")), ["c8"], "Riot's capital need overall")
put("riot_funds_per_mw_m", int(rx("c18", r"\$(\d+) million")), ["c18"], "Riot's share per IT MW, site work and electrical")
put("reimbursed_per_mw_m", int(rx("c19", r"\$(\d+) million")), ["c19"], "per IT MW reimbursed to the tenant")
tot = int(rx("c14", r"([\d,]+) MW").replace(",", ""))
put("total_leased_mw", tot, ["c14"], "Riot's total leased critical IT capacity")
put("corsicana_share_pct", int(r(mw / tot * 100)), ["c1", "c14"], "leased_mw over total_leased_mw, percent, half up")
put("amd_mw", int(rx("c16", r"(\d+) MW")), ["c16"], "stabilized capacity delivered to AMD")
put("built_year", int(rx("c21", r"in (\d{4})")), ["c21"], "construction began")
put("operational_year", int(rx("c21", r"by (\d{4})")), ["c21"], "operational by")
put("comment_close_day", int(rx("c30", r"December ?(\d+), 2026")), ["c30"], "PUCT comment deadline, December")
put("hearing_request_day", int(rx("c31", r"December (\d+), 2026")), ["c31"], "PUCT hearing request deadline, December")
put("delay_threshold_months", int(rx("c29", r"(\d+)-month")), ["c29"], "phased energization delay threshold in the draft agreement")
put("puc_project", int(rx("c32", r"Project (\d+)")), ["c32"], "PUCT project number")
import math
bay = math.gcd(math.gcd(int(ph[0][0]), int(ph[1][0])), int(ph[2][0]))
put("bay_mw", bay, ["c3"], "drawing unit, one bay per greatest common divisor of the three phases, a rule and never a count")
for i in (1, 2, 3): put(f"bays_p{i}", int(ph[i-1][0]) // bay, ["c3"], f"phase {i} capacity over bay_mw")
put("bays_total", mw // bay, ["c1", "c3"], "leased_mw over bay_mw")
assert sum(F[f"bays_p{i}"]["value"] for i in (1, 2, 3)) == F["bays_total"]["value"]
put("bays_per_row", 10, ["c3"], "drawing rule, ten bays to a row, so one row is 100 MW")
put("row_mw", 10 * bay, ["c3"], "bays_per_row times bay_mw")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print({k: v["value"] for k, v in F.items() if k != "_note"})
