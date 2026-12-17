#!/usr/bin/env python3
"""Figures for the December 16th, 2026 carousel, Round Rock police ending all use of Flock license plate
reader cameras (tx-2026-0427).

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES:
- Camera counts, years, days and bill counts are read as printed.
- Cameras not paid by the grant are c54's total minus c54's grant count.
- The grant's share of the cameras is the grant count over the total, whole percent, half up.
- Years of plate readers and of Flock are the release year minus the start year, by subtraction.
- "about" and "at least" travel with the state figures and must travel with them on any slide.
- The neighbour count is the number of cities c67 names, counted by splitting the list.
"""
import json, re, sys
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "claims.json"
C = {c["id"]: c for c in json.load(open(src))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
def num(s): return int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

put("decision_day", num(rx("c74", r"contract Dec\. (\d+)")), ["c74"], "day of December Round Rock ended its Flock contract")
put("cameras_total", num(rx("c54", r"of the (\d+) Flock")), ["c54"], "Flock plate reader cameras Round Rock ran, as printed")
put("cameras_grant", num(rx("c54", r"^(\d+) of the")), ["c54"], "cameras funded through the Motor Vehicle Crime Prevention Authority grant, as printed")
put("cameras_not_grant", F["cameras_total"]["value"] - F["cameras_grant"]["value"], ["c54"], "total cameras minus grant funded cameras")
share = (Decimal(F["cameras_grant"]["value"]) / Decimal(F["cameras_total"]["value"]) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
put("grant_share_pct", int(share), ["c54"], "grant funded cameras over all cameras, whole percent, half up")
put("alpr_since", num(rx("c53", r"since (\d{4})")), ["c53"], "year the department began using plate readers")
put("flock_since", num(rx("c56", r"Since (\d{4})")), ["c56"], "year the department began using Flock")
put("release_year", num(re.search(r"/(\d{4})-12-04/", C["c65"]["url"]).group(1)), ["c65"], "year of the decision, read from the dated KUT report of it")
put("years_alpr", F["release_year"]["value"] - F["alpr_since"]["value"], ["c53"], "release year minus the plate reader start year")
put("years_flock", F["release_year"]["value"] - F["flock_since"]["value"], ["c56"], "release year minus the Flock start year")
words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
put("skip_lines", F["release_year"]["value"] - F["alpr_since"]["value"] + 1, ["c53", "c65"], "one road line per calendar year from the first plate reader year through the decision year, inclusive")
put("retention_days", words[rx("c57", r"a (\w+)-day")], ["c57"], "days the department kept plate data, as printed in words")
put("reasons_count", len(re.findall(r"(?:the grant-funded contract expiring|a reduction in participating agencies|multiple ALPR-related bills)", C["c64"]["quote"])), ["c64"], "reasons the chief named, counted in his sentence")
cities = [x.strip() for x in re.split(r",| and ", rx("c67", r"^(.*?) all recently")) if x.strip()]
put("neighbour_cities", cities, ["c67"], "cities KUT names as recently ending Flock, as printed")
put("neighbour_count", len(cities), ["c67"], "count of the cities c67 names")
put("bills_filed", words[rx("c70", r"filed (\w+) bills")], ["c70"], "license plate reader bills filed as of December 4th, as printed in words")
put("fee_dollars", num(rx("c82", r"by \$(\d+)")), ["c82"], "auto insurance increase passed in 2023, dollars")
put("fee_year", num(rx("c82", r"In (\d{4})")), ["c82"], "year the fee law passed")
put("state_cameras_at_least", num(rx("c84", r"at least ([\d,]+) Flock")), ["c84", "c78"], "Flock cameras the state agency funded, AT LEAST")
put("state_million_at_least", num(rx("c83", r"at least \$(\d+) million")), ["c83"], "millions of the fee put toward the state network, AT LEAST")
put("searches_2025", num(rx("c85", r"searched ([\d,]+) times")), ["c85"], "plate reader data searches in 2025, as printed")
put("cleared_cases_about", num(rx("c85", r"about ([\d,]+) cleared")), ["c85"], "cleared catalytic converter theft cases, ABOUT")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
