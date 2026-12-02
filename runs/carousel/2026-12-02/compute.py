#!/usr/bin/env python3
"""Figures for the December 2nd, 2026 carousel, TSMC's JETI application in Brazos County (tx-2026-0261).

Every value is read out of a claim quote by a regex, or computed here from values so read.

RULES, stated so they are choices rather than accidents:
- the 20 year table (Comptroller packet, Attachment B) is read row by row from its own claims, columns in
  the packet's order: tax year, levy without, cumulative without, levy with, cumulative with, annual loss,
  cumulative loss. Nothing is re-added by hand. The script asserts that the annual losses sum to the
  printed cumulative loss within two dollars (the packet rounds each row) and that the last printed
  cumulative equals the Attachment A gross benefit.
- loss_m_by_year is each annual loss in millions of dollars rounded to one decimal, a DRAWING value only.
  It is never printed as a figure. Printed figures are the packet's own whole dollar amounts.
- benefit_share_pct is the gross benefit over the levy without the limitation, rounded half up to a whole
  percent. It is the only percentage the deck may print besides the packet's own 50%.
- bond_share_pct is the performance bond over the gross benefit, rounded half up to a whole percent.
- pre_period_loss is the cumulative loss printed in the last construction year (2031). in_period_loss is
  the gross benefit minus it.
"""
import json, re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
def num(s): return int(s.replace(",", "").replace("$", ""))
def pct(a, b): return int((Decimal(a) * 100 / Decimal(b)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed here from values so extracted."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

rows = {}
for cid, c in C.items():
    m = re.match(r"^(20\d\d) ((?:\$[\d,]+ ){5}\$[\d,]+)$", c["quote"])
    if m:
        vals = [num(x) for x in m.group(2).split()]
        rows[int(m.group(1))] = (cid, vals)
years = sorted(rows)
assert years == list(range(2027, 2047)), years
cum = 0
for y in years:
    cum += rows[y][1][4]
    assert abs(cum - rows[y][1][5]) <= 2, (y, cum, rows[y][1][5])  # the packet rounds each row to the dollar

put("levy_without", num(rx("c15", r"(\$[\d,]+)")), ["c15"], "estimated school M&O levy without the limitation, dollars")
put("levy_with", num(rx("c16", r"(\$[\d,]+)")), ["c16"], "estimated school M&O levy with the limitation, dollars")
put("benefit", num(rx("c17", r"(\$[\d,]+)")), ["c17"], "estimated M&O gross tax benefit, dollars")
assert abs(F["levy_without"]["value"] - F["levy_with"]["value"] - F["benefit"]["value"]) <= 2  # packet rounding
assert rows[years[-1]][1][5] == F["benefit"]["value"]
put("limit_pct", int(rx("c14", r"\) (\d+)%")), ["c14"], "limitation percent")
put("bond", num(rx("c21", r"(\$[\d,]+)")), ["c21"], "performance bond, dollars")
put("wage_floor", num(rx("c22", r"(\$[\d,]+)$")), ["c22"], "minimum annual wage per qualifying job, dollars")
put("min_jobs", int(rx("c23", r" (\d+)$")), ["c23"], "statutory minimum jobs")
put("jobs", num(rx("c32", r"at least ([\d,]+) direct jobs")), ["c32"], "direct jobs the county release projects, a floor (at least)")
put("salary", num(rx("c32", r"(\$[\d,]+)$")), ["c32"], "average annual salary the county release projects, dollars")
put("project_b", rx("c31", r"\$([\d.]+) billion"), ["c31"], "the county's figure for the project, billions of dollars, as printed")
put("build_start", int(rx("c10", r"(\d{4})$")), ["c10"], "projected first year of construction")
put("build_end", int(rx("c11", r"(\d{4})$")), ["c11"], "projected last year of construction")
put("period_start", int(rx("c12", r"(\d{4})$")), ["c12"], "first year of the incentive period")
put("period_end", int(rx("c13", r"(\d{4})$")), ["c13"], "last year of the incentive period")
put("period_years", F["period_end"]["value"] - F["period_start"]["value"] + 1, ["c12", "c13"], "years in the incentive period, inclusive count")
put("table_years", len(years), [rows[y][0] for y in years], "rows in the 20 year table")
put("table_first", years[0], [rows[years[0]][0]], "first tax year in the table")
put("table_last", years[-1], [rows[years[-1]][0]], "last tax year in the table")
put("loss_by_year", {str(y): rows[y][1][4] for y in years}, [rows[y][0] for y in years], "estimated levy loss each tax year, dollars")
put("loss_m_by_year", {str(y): float(Decimal(rows[y][1][4]) / Decimal(1000000)).__round__(1) for y in years}, [rows[y][0] for y in years], "annual loss in millions, one decimal, a DRAWING value only")
put("levy_without_by_year", {str(y): rows[y][1][0] for y in years}, [rows[y][0] for y in years], "levy without the limitation each year, dollars")
put("levy_with_by_year", {str(y): rows[y][1][2] for y in years}, [rows[y][0] for y in years], "levy with the limitation each year, dollars")
pre = rows[F["build_end"]["value"]][1][5]
put("pre_period_loss", pre, [rows[F["build_end"]["value"]][0]], "cumulative estimated loss printed for 2031, before the incentive period")
put("in_period_loss", F["benefit"]["value"] - pre, ["c17", rows[F["build_end"]["value"]][0]], "gross benefit minus the loss counted through 2031")
put("loss_years", sum(1 for y in years if rows[y][1][4] > 0), [rows[y][0] for y in years], "table years with a loss above zero")
put("zero_years", sum(1 for y in years if rows[y][1][4] == 0), [rows[y][0] for y in years], "table years with no loss")
put("y2032_without", rows[2032][1][0], [rows[2032][0]], "2032 levy without the limitation")
put("y2032_with", rows[2032][1][2], [rows[2032][0]], "2032 levy with the limitation")
put("y2032_loss", rows[2032][1][4], [rows[2032][0]], "2032 estimated loss")
put("y2041_loss", rows[2041][1][4], [rows[2041][0]], "2041 estimated loss")
put("y2042_levy", rows[2042][1][0], [rows[2042][0]], "2042 levy, equal with and without")
assert rows[2042][1][0] == rows[2042][1][2]
put("benefit_share_pct", pct(F["benefit"]["value"], F["levy_without"]["value"]), ["c15", "c17"], "gross benefit as a share of the levy without the limitation, half up to a whole percent")
put("bond_share_pct", pct(F["bond"]["value"], F["benefit"]["value"]), ["c17", "c21"], "bond as a share of the gross benefit, half up to a whole percent")
def half_up(x): return int(Decimal(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
# DRAWING RULES for frame 4: one brick course stands for $1 million, half up. Never printed as a figure.
put("course_dollars", 1000000, [], "drawing rule, one brick course per $1 million")
put("pier_without_courses", half_up(Decimal(rows[2032][1][0]) / Decimal(1000000)), [rows[2032][0]], "2032 levy without, in courses, half up")
put("pier_with_courses", half_up(Decimal(rows[2032][1][2]) / Decimal(1000000)), [rows[2032][0]], "2032 levy with, in courses, half up")
put("pole_gold_courses", F["pier_without_courses"]["value"] - F["pier_with_courses"]["value"], [rows[2032][0]], "courses between the two piers, the loss on the pole")
# DRAWING RULE for frames 1 and 6: one metre of pillar per $10 million.
put("pillar_dollars_per_m", 10000000, [], "drawing rule, one metre of pillar per $10 million")
put("build_years", F["build_end"]["value"] - F["build_start"]["value"] + 1, ["c10", "c11"], "construction years, inclusive count")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
for k, v in F.items():
    if k != "_note" and not isinstance(v["value"], dict): print(k, v["value"])
