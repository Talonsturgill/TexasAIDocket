#!/usr/bin/env python3
"""Figures for the December 28th, 2026 carousel (tx-2026-0447, San Antonio's wrong-way driver detectors and AI).
Every value is read out of a claim quote by a regex, or computed here with the rule stated. Nothing is typed.
RULES: signs_per_detector is the detection system's printed cost per ramp divided by the flashing sign's printed cost per ramp,
exact. The four shares are printed as percentages (or the word Three) of all radar detections. closing_hour is the hour of the
printed 2:00 a.m., closing_minute its minutes."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = {c["id"]: c for c in json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]}
def find(cid, pat):
    m = re.search(pat, CL[cid]["quote"])
    if not m: raise SystemExit(f"no match in {cid} for {pat}")
    return m
n = lambda s: int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("ramps", n(find("c1", r"at (\d+) freeway exit ramps").group(1)), ["c1"], "exit ramps with countermeasures, as printed")
put("sign_ramps", n(find("c2", r"about (\d+) ramps").group(1)), ["c2"], "ramps with flashing LED signs, about, as printed")
put("detector_ramps", n(find("c5", r"Another (\d+) ramps").group(1)), ["c5"], "ramps with detection systems, as printed")
put("sign_cost", n(find("c3", r"\$([\d,]+) per ramp").group(1)), ["c3"], "dollars per ramp, approximate, as printed")
put("detector_cost", n(find("c6", r"\$([\d,]+) per ramp").group(1)), ["c6"], "dollars per ramp, approximate, as printed")
a, b = F["detector_cost"]["value"], F["sign_cost"]["value"]
if a % b: raise SystemExit("the cost ratio is not a whole number")
put("signs_per_detector", a // b, ["c3", "c6"], "detector_cost divided by sign_cost, exact")
put("test_ramps", n(find("c25", r"the (\d+) I35 ramps").group(1)), ["c25"], "ramps in the radar test's final dataset, as printed")
put("test_alerts", n(find("c25", r"detected (\d+) WW events").group(1)), ["c25"], "radar detections in the test, as printed")
WORDS = {"Three": 3}
put("share_other_vehicles", n(find("c26", r"(\d+) percent").group(1)), ["c26"], "percent of detections, as printed")
put("share_real", n(find("c27", r"(\d+) percent").group(1)), ["c27"], "percent of detections, as printed")
put("share_false", n(find("c28", r"(\d+) percent").group(1)), ["c28"], "percent, the false call rate, as printed")
put("share_animals_people", WORDS[find("c29", r"(Three) percent").group(1)], ["c29"], "percent of detections, printed as a word")
t = find("c13", r"(\d):(\d\d) a\.m\.")
put("closing_hour", int(t.group(1)), ["c13"], "hour of the printed closing time"); put("closing_minute", int(t.group(2)), ["c13"], "minutes of the printed closing time")
y = re.search(r"January (\d{4})", CL["c37"]["source_title"]); put("study_year", int(y.group(1)), ["c37"], "year the TTI report was published, from its source title")
s = sum(F[k]["value"] for k in ("share_other_vehicles", "share_real", "share_false", "share_animals_people"))
put("share_total", s, ["c26", "c27", "c28", "c29"], "the four printed shares added")
if s != 100: raise SystemExit(f"the four shares add to {s}, not 100")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print({k: v["value"] for k, v in F.items() if k != "_note"})
