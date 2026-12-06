#!/usr/bin/env python3
"""Figures for the December 6th, 2026 carousel, Foxconn's Houston plant as the first maker of NVIDIA DSX POD
containers (tx-2026-0413).

Every value is read out of a claim quote by a regex. Nothing is computed from two claims.

RULES, stated so they are choices rather than accidents:
- "as little as 14 days" is a floor on time and a company claim. It is never a typical time.
- Foxconn's "six months" baseline (c20) is Foxconn's own and is never set against a measured time.
- "more than 500 jobs" is a floor and belongs to Wistron's Fort Worth factory only.
- The 40 foot container is TECO's concept exhibit (c21), never the Houston container's size.
- 72 GPUs and 36 CPUs are one Vera Rubin NVL72 rack (c17). No source gives racks per container,
  so no frame multiplies them or counts racks in a container as a fact.
- "seven chip plants in Texas and Utah" is never split between the two states.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
W = {"six": 6, "seven": 7}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("deploy_days_min", int(rx("c3", r"as little as (\d+) days")), ["c3"], "days to deploy at a prepared site, a company floor")
assert int(rx("c20", r"as little as (\d+) days")) == F["deploy_days_min"]["value"]
put("deploy_months_before", W[rx("c20", r"from (six) months")], ["c20"], "Foxconn's stated deployment time before DSX POD, months")
put("expected_year", int(rx("c4", r"early (\d{4})")), ["c4"], "year NVIDIA expects DSX POD, early in it")
put("wistron_jobs_floor", int(rx("c5", r"more than (\d+) jobs")), ["c5"], "jobs Wistron's Fort Worth factory has created, a floor")
put("ti_invest_busd", int(rx("c6", r"more than \$(\d+) billion")), ["c6"], "Texas Instruments investment, billions of dollars, a floor")
put("ti_plants", W[rx("c7", r"includes (seven) chip")], ["c7"], "chip plants in Texas and Utah together")
put("partners_busd", int(rx("c10", r"up to \$(\d+) billion")), ["c10"], "NVIDIA and partners' planned US production, billions, a ceiling")
put("vdc", int(rx("c14", r"(\d+) VDC")), ["c14"], "DSX POD power architecture, volts direct current")
put("rack_gpus", int(rx("c17", r"(\d+) Rubin GPUs")), ["c17"], "Rubin GPUs in one Vera Rubin NVL72 rack")
put("rack_cpus", int(rx("c17", r"(\d+) Vera CPUs")), ["c17"], "Vera CPUs in one Vera Rubin NVL72 rack")
put("concept_container_ft", int(rx("c21", r"within a (\d+)-foot")), ["c21"], "length of TECO's DSX POD concept container, feet, an exhibit")
# MODELED, for drawing only and never printed: the six months as day wells, at the mean Gregorian month of 365.2425 / 12
# days, rounded half up to a whole well. The source gives months, not days, so this count is labelled modeled.
MEAN_MONTH = 365.2425 / 12
put("modeled_days_before", int(F["deploy_months_before"]["value"] * MEAN_MONTH + 0.5), ["c20"], "MODELED: six months as day wells at the mean Gregorian month, drawn only, never printed")
# a unit conversion, feet to metres at the exact international foot (0.3048 m), rounded to the centimetre, for drawing only
put("concept_container_m", round(F["concept_container_ft"]["value"] * 0.3048, 2), ["c21"], "TECO's concept container length in metres, converted for drawing only, never printed")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
