#!/usr/bin/env python3
"""Figures for the December 30th, 2026 carousel (tx-2026-0458, the Port Arthur coker pilot).
Every value is read out of a claim quote by a regex, or computed here with the rule stated. Nothing is typed.
RULE: score_right of score_of is the printed 75 percent reduced to lowest terms, three of four, and both models are checked to share it."""
import json, re, sys
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = {c["id"]: c for c in json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]}
def find(cid, pat):
    m = re.search(pat, CL[cid]["quote"], re.S)
    if not m: raise SystemExit(f"no match in {cid} for {pat}: {CL[cid]['quote'][:300]}")
    return m
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
W = {"two": 2, "five": 5}
put("launch_year", int(find("c6", r"in October (\d{4})").group(1)), ["c6"], "year the pilot launched, as printed")
put("events", W[find("c35", r"forecasted (five) potential").group(1)], ["c35"], "potential events forecast, printed as a word")
put("lead_minutes", int(find("c36", r"average of (\d+) minutes").group(1)), ["c36"], "average minutes ahead of an alarm incident, as printed")
m = find("c16", r"(\d+)-(\d+) minutes earlier")
put("sooner_lo", int(m.group(1)), ["c16"], "low end, minutes earlier than before, as printed"); put("sooner_hi", int(m.group(2)), ["c16"], "high end, as printed")
put("alerts_acted", W[find("c19", r"at least (two)").group(1)], ["c19"], "AI alerts operators acted on, at least, printed as a word")
put("drum_score", int(find("c21", r"(\d+)%").group(1)), ["c21"], "percent, as printed"); put("tube_score", int(find("c23", r"about (\d+)%").group(1)), ["c23"], "percent, as printed with about")
f = Fraction(F["drum_score"]["value"], 100)
if f != Fraction(F["tube_score"]["value"], 100): raise SystemExit("the two scores differ")
put("score_right", f.numerator, ["c21", "c23"], "75 percent in lowest terms, the numerator"); put("score_of", f.denominator, ["c21", "c23"], "75 percent in lowest terms, the denominator")
m = find("c23", r"(\d+)- to (\d+)-day")
put("cycle_lo", int(m.group(1)), ["c23"], "days, as printed"); put("cycle_hi", int(m.group(2)), ["c23"], "days, as printed")
put("alarm_tags", int(find("c25", r"more than (\d+) coker tags").group(1)), ["c25"], "coker tags the alarm guide covers, at least, as printed")
json.dump(F, open(HERE / "figures.json", "w"), indent=1); print({k: v["value"] for k, v in F.items() if k != "_note"})
