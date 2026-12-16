#!/usr/bin/env python3
"""Figures for the December 15th, 2026 carousel, Kodiak AI's daily driverless highway service for IKEA
between Dallas and Houston (tx-2026-0198).

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES:
- Mileages, loads and truck counts are read as printed. "nearly", "more than" and "approximately" travel
  with the figure in its basis and must travel with it on any slide.
- The driverless share of IKEA's route is c37's leg over c38's route, rounded half up to a whole percent.
- Days from first driverless run to the announcement are c3's date to c1's date, by date arithmetic.
- Years hauling the lane with a driver are c34's start year to the release year, by subtraction.
- The readiness series is c39's three months plus c31 and c41, in month order, as printed.
"""
import json, re, datetime as dt
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
def num(s): return int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

rel = dt.datetime.strptime(rx("c1", r"\((Dec \d+, \d{4})\)"), "%b %d, %Y").date()
first = dt.datetime.strptime(rx("c3", r"Saturday, (Dec\. \d+, \d{4})").replace(".", ""), "%b %d, %Y").date()
assert first.weekday() == 5
put("release_date", rel.isoformat(), ["c1"], "date line of the Kodiak release")
put("first_driverless_date", first.isoformat(), ["c3"], "first driverless IKEA route, a Saturday")
put("days_first_run_to_release", (rel - first).days, ["c1", "c3"], "calendar days from the first driverless run to the release")
put("lane_miles", num(rx("c37", r"cover (\d+) miles")), ["c27", "c37"], "driver-out leg along Interstate 45, miles, as printed")
assert rx("c27", r"(\d+) miles apart") == str(F["lane_miles"]["value"])
put("ikea_route_miles", num(rx("c38", r"(\d+)-mile")), ["c38"], "IKEA route Baytown distribution center to Frisco store, miles, as printed")
share = (Decimal(F["lane_miles"]["value"]) / Decimal(F["ikea_route_miles"]["value"]) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
put("driverless_share_of_route_pct", int(share), ["c37", "c38"], "the driver-out leg over the whole IKEA route, whole percent, half up")
put("ikea_loads_nearly", num(rx("c6", r"nearly ([\d,]+) loads")), ["c6"], "loads delivered carrying IKEA products, NEARLY")
put("ikea_miles_more_than", num(rx("c6", r"more than ([\d,]+) miles")), ["c6"], "miles driven carrying IKEA products, MORE THAN")
put("unsupervised_miles_approx", num(rx("c10", r"approximately ([\d,]+) unsupervised")), ["c10"], "unsupervised autonomous miles with no one in the cab, APPROXIMATELY")
put("industrial_driverless_trucks", num(rx("c9", r"in (\d+) trucks")), ["c9"], "trucks with Kodiak's driverless technology in an industrial application, no human aboard")
put("lane_since_year", num(rx("c34", r"since (\d{4})")), ["c34"], "year Kodiak began hauling Dallas to Houston with safety drivers")
put("years_with_driver", rel.year - F["lane_since_year"]["value"], ["c34", "c1"], "release year minus the year hauling began")
arm = [("February", num(rx("c39", r"ARM of (\d+)% as of February"))), ("April", num(rx("c39", r"(\d+)% through April"))),
       ("July", num(rx("c39", r"(\d+)% as of July"))), ("August", num(rx("c31", r"stood at (\d+)%"))),
       ("September", num(rx("c41", r"reached (\d+)%")))]
put("arm_series", [{"month": m, "pct": v} for m, v in arm], ["c39", "c31", "c41"], "Autonomy Readiness Measure by month, percent, as printed")
put("arm_target_pct", num(rx("c33", r"reach (\d+)%")), ["c33"], "the measure Kodiak said it would reach before launch")
put("humans_in_cab_daily_run", 0, ["c4"], "humans inside the cab on the daily IKEA run, per c4 'without a human inside the cab'")
assert "without a human inside the cab" in C["c4"]["quote"]
put("interstate", num(rx("c27", r"along Interstate (\d+)")), ["c27"], "the interstate the lane runs along, as printed")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
