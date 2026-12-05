#!/usr/bin/env python3
"""Figures for the December 5th, 2026 carousel, Firefly's Blue Ghost south pole lander moving into production (tx-2026-0410).

Every value is read out of a claim quote by a regex, or computed here from values so read.

RULES, stated so they are choices rather than accidents:
- Every figure is Firefly's own. Launch is a target ("no earlier than 2029"), kept as a floor and never a date.
- "more than 12 days" and "more than 14 days" are floors. They are never compared, subtracted or set as a ratio.
- "up to 12" landers and orbital vehicles is a capacity ceiling, never a count of vehicles being built.
- The first mission's 100 meter target and 10 instruments belong to the first mission only and are never credited to
  the vision system.
- The two rovers and three instruments are counted from words in the quote. Five payloads is the CDR's own count.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
W = {"two": 2, "three": 3, "four": 4, "five": 5, "fourth": 4}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed here from values so extracted."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("launch_no_earlier", int(rx("c1", r"no earlier than (\d{4})")), ["c1"], "launch target year, a floor")
put("payloads", W[rx("c3", r"for (five) NASA")], ["c3"], "NASA CLPS payloads the design supports")
put("rovers", W[rx("c4", r"deliver (two) rovers")], ["c4"], "rovers aboard")
put("instruments", W[rx("c4", r"and (three) NASA science")], ["c4"], "NASA science instruments aboard")
assert F["rovers"]["value"] + F["instruments"]["value"] == F["payloads"]["value"]
put("lunar_mission_no", W[rx("c5", r"Firefly's (fourth) lunar")], ["c5"], "Firefly's count of this lunar mission")
put("task_order_musd", float(rx("c6", r"\$(\d+\.\d) million")), ["c6"], "NASA CLPS task order, millions of dollars")
put("line_capacity", int(rx("c8", r"up to (\d+) lunar")), ["c8"], "landers and orbital vehicles the cleanroom line enables, a ceiling")
put("surface_days_floor", int(rx("c10", r"more than (\d+) days")), ["c10"], "planned days of instrument operations, a floor")
put("elytra_years", W.get(rx("c12", r"for (\w+) years"), None) or int(rx("c12", r"for (\d+) years")), ["c12"], "years Elytra keeps operating in lunar orbit")
put("missions_ahead", W[rx("c15", r"has (four) additional")], ["c15"], "additional lunar missions under contract ahead of this one")
put("m1_instruments", int(rx("c22", r"carrying (\d+) NASA")), ["c22"], "NASA instruments on the first mission")
put("m1_target_m", int(rx("c23", r"within its (\d+)-meter")), ["c23"], "first mission landing target, metres")
put("m1_days_floor", int(rx("c25", r"more than (\d+) days")), ["c25"], "first mission surface operations, a floor")
put("m1_daylight_h", int(rx("c25", r"\((\d+) hours")), ["c25"], "first mission hours of daylight")
put("cleanroom_times", W[rx("c26", r"is (four) times")], ["c26"], "new cleanroom size against the existing one")
put("grant_musd", float(rx("c28", r"\$(\d+\.\d) million")), ["c28"], "Texas Space Commission grant announced February 2025, millions")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
