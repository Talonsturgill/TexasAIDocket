#!/usr/bin/env python3
"""Figures for the December 3rd, 2026 carousel, Lubbock's December 1st data center vote (tx-2026-0138).

Every value is read out of a claim quote by a regex, or computed here from values so read.

RULES, stated so they are choices rather than accidents:
- feet are converted to metres at the exact definition 0.3048 m per foot, rounded half up to a whole metre.
  The metre values are DRAWING values for a scene built in metres. The deck prints feet, as the source does.
- yards are feet divided by 3, exact. A football field is 100 yards between the goal lines by the rules of
  the game, a definition rather than a measurement, so building_setback_fields is a count of fields.
- gen_over_building is the on-site generation setback over the building setback, to one decimal, half up.
- motion_gen_multiple is the motion's generation setback over the draft's, a whole multiple, asserted exact.
- fee_year is the staff's monthly estimate times twelve, exact dollars. The deck may print it only as
  "about $27,168 a year at the threshold", computed, never as a staff figure.
"""
import json, re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
def num(s): return int(s.replace(",", "").replace("$", ""))
def r0(x): return int(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
def r1(x): return float(Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed here from values so extracted."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

put("vote_for", int(rx("c1", r"voted (\d)–")), ["c1"], "council votes to postpone the zoning rules")
put("vote_against", int(rx("c1", r"voted \d–(\d)")), ["c1"], "council votes against postponing")
put("fee_vote_for", int(rx("c2", r"voted (\d)–")), ["c2"], "council votes to advance the water fee on first reading")
put("fee_vote_against", int(rx("c2", r"voted \d–(\d)")), ["c2"], "council votes against the water fee")
put("noise_db", int(rx("c5", r"(\d+)-decibel")), ["c5"], "noise cap at the property line, decibels")
put("building_setback_ft", int(rx("c6", r"(\d+)-foot")), ["c6"], "setback for buildings bordering property outside the industrial districts, feet")
put("gen_setback_ft", int(rx("c7", r"(\d+)-foot")), ["c7"], "setback for on-site power generation in the draft, feet")
put("motion_gen_setback_ft", num(rx("c10", r"([\d,]+)-foot")), ["c10"], "setback for on-site generation in the motion under discussion, feet")
put("interconnect_years", {"five": 5}[rx("c11", r"up to (\w+) years")], ["c11"], "years an operator would have to secure a grid interconnection agreement under the motion")
put("water_threshold_gpd", num(rx("c17", r"at least ([\d,]+) gallons")), ["c17"], "gallons of city water a day that brings a development under the fee")
put("fee_share_pct", int(rx("c18", r"(\d+)%")), ["c18"], "share of estimated consumption the monthly fee is based on")
put("fee_month", num(rx("c19", r"(\$[\d,]+)")), ["c19"], "staff estimate of the monthly charge at the threshold, dollars")
put("agreement_years", {"two": 2}[rx("c20", r"at least (\w+) years")], ["c20"], "minimum term of a reservation agreement, years")
put("zoning_back", rx("c1", r"until (Jan\. \d+, \d{4})"), ["c1"], "date the postponed zoning rules return, as printed")
put("moratorium_hearing", rx("c23", r"hearing (Dec\. \d+)"), ["c23"], "second public hearing on the 90 day moratorium, as printed")
put("moratorium_days", int(rx("c23", r"(\d+)-day")), ["c23"], "length of the proposed moratorium, days")

FT = Decimal("0.3048")
for k in ("building_setback_ft", "gen_setback_ft", "motion_gen_setback_ft"):
    put(k.replace("_ft", "_m"), r0(Decimal(F[k]["value"]) * FT), [k], "the same setback in metres, a drawing value, 0.3048 m per foot, half up")
put("building_setback_yd", F["building_setback_ft"]["value"] // 3, ["building_setback_ft"], "the building setback in yards, feet over 3, exact")
assert F["building_setback_ft"]["value"] % 3 == 0
put("building_setback_fields", F["building_setback_yd"]["value"] / 100, ["building_setback_yd"], "football fields of 100 yards between the goal lines")
put("gen_over_building", r1(F["gen_setback_ft"]["value"] / F["building_setback_ft"]["value"]), ["gen_setback_ft", "building_setback_ft"], "generation setback over building setback, one decimal")
assert F["motion_gen_setback_ft"]["value"] % F["gen_setback_ft"]["value"] == 0
put("motion_gen_multiple", F["motion_gen_setback_ft"]["value"] // F["gen_setback_ft"]["value"], ["motion_gen_setback_ft", "gen_setback_ft"], "the motion's generation setback over the draft's, a whole multiple")
put("fee_year", F["fee_month"]["value"] * 12, ["fee_month"], "the monthly estimate times twelve, dollars, computed")
put("council_seats", F["vote_for"]["value"] + F["vote_against"]["value"], ["vote_for", "vote_against"], "members voting on the postponement")
assert F["council_seats"]["value"] == F["fee_vote_for"]["value"] + F["fee_vote_against"]["value"]

# THE DAY OF WATER, drawing values only, never printed. One US gallon is exactly 231 cubic inches, which is
# 0.003785411784 cubic metres. The cube side is the cube root, rounded half up to two decimals.
GAL = Decimal("0.003785411784")
m3 = Decimal(F["water_threshold_gpd"]["value"]) * GAL
put("water_threshold_m3", float(m3.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), ["water_threshold_gpd"], "the threshold day in cubic metres, a drawing value, 231 cubic inches a gallon")
put("water_cube_side_m", float(Decimal(str(float(m3) ** (1 / 3))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), ["water_threshold_m3"], "side of a cube holding that day, metres, a drawing value")
# THE CALENDAR, date math, drawing values for tick placement. Day 0 is the December 1st vote.
from datetime import date
d0 = date(2026, 12, 1)
put("days_to_hearing", (date(2026, 12, 10) - d0).days, ["moratorium_hearing", "c1"], "days from the December 1st vote to the December 10th hearing")
put("days_to_zoning", (date(2027, 1, 26) - d0).days, ["zoning_back", "c1"], "days from the December 1st vote to January 26th, 2027")
put("rule_days", (date(2027, 2, 1) - d0).days, [], "December and January drawn on the rule, one tick a day, computed from the calendar")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print({k: v["value"] for k, v in F.items() if k != "_note"})
