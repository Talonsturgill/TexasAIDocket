#!/usr/bin/env python3
"""Figures for the December 27th, 2026 carousel (tx-2026-0445, Parkland Health and its AI).
Every value is read out of a claim quote by a regex, or computed here with the rule stated. Nothing is typed.
RULES: patches is the printed predictions divided by 100,000, rounded to the nearest whole patch.
plan_years is the last fiscal year minus the first plus one. altered_tools counts the algorithm the viewpoint
describes ("an algorithm's outputs"), one. suspended_tools is the same one tool, from the suspension sentence."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = {c["id"]: c for c in json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]}
def find(cid, pat):
    m = re.search(pat, CL[cid]["quote"])
    if not m: raise SystemExit(f"no match in {cid} for {pat}")
    return m
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("models", int(find("c5", r"(\d+) deployed AI models").group(1)), ["c5"], "deployed AI models, as printed")
pm = float(find("c5", r"approximately ([\d.]+) million").group(1))
put("predictions_m", pm, ["c5"], "AI-driven clinical predictions, millions, as printed")
put("per_patch", 100000, ["c5"], "the drawing's own unit, one patch for this many predictions")
put("patches", round(pm * 1_000_000 / 100000), ["c5"], "predictions divided by per_patch, nearest whole patch")
put("beds", int(find("c1", r"(\d+)-bed").group(1)), ["c1"], "licensed acute care beds, as printed")
put("altered_tools", 1 if find("c6", r"an algorithm.s outputs") else 0, ["c6"], "the one algorithm the viewpoint describes")
put("suspended_tools", 1 if find("c10", r"suspended the tool") else 0, ["c10"], "the one tool suspended")
y = find("c25", r"FY (\d{4}) . (\d{4})")
put("plan_first", int(y.group(1)), ["c25"], "first fiscal year, as printed"); put("plan_last", int(y.group(2)), ["c25"], "last fiscal year, as printed")
put("plan_years", int(y.group(2)) - int(y.group(1)) + 1, ["c25"], "last fiscal year minus first plus one")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print({k: v["value"] for k, v in F.items() if k != "_note"})
