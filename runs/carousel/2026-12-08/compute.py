#!/usr/bin/env python3
"""Figures for the December 8th, 2026 carousel, RoboTTT at CoRL 2026 in Austin (tx-2026-0417).

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES, stated so they are choices rather than accidents:
- 8K is the paper's own shorthand. context_steps is 8000 only because the paper writes 8K for it and
  calls it about five minutes at 30 Hz. Every frame that draws it says "about five minutes".
- The 87%, 62%, 83%, 53%, 36% and 6 of 10 are the authors' own results on their own tasks.
- No seconds figure is derived. 8K at 30 Hz is not a whole number of seconds, and the paper says about five minutes.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
W = {"five": 5, "ten": 10, "six": 6, "four": 4}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
k = int(rx("c16", r"(\d+)K timesteps")); put("context_steps", k * 1000, ["c16"], "visuomotor context, the paper's 8K timesteps")
hz = int(rx("c16", r"at (\d+) Hz")); put("hz", hz, ["c16", "c18"], "control frequency")
put("context_minutes", W[rx("c16", r"about (five) minutes")], ["c16"], "the paper's own approximation of 8K timesteps at 30 Hz")
put("stages", W[rx("c14", r"(ten)-stage")], ["c14", "c19"], "stages in the Gear Bot assembly")
put("task_minutes", W[rx("c14", r"a (five)-minute")], ["c14", "c19"], "length of the Gear Bot assembly")
put("cameras", W[rx("c17", r"with (four) RealSense")], ["c17"], "cameras on the robot: top, bottom, left wrist, right wrist")
put("arms", 2, ["c17"], "bimanual means two arms; the robot is drawn with two")
assert "bimanual" in C["c17"]["quote"]
put("imitation_success", int(rx("c22", r"in (\d+) of")), ["c22"], "one-shot imitation trials that succeeded")
put("imitation_trials", int(rx("c22", r"of (\d+) trials")), ["c22"], "one-shot imitation trials run")
put("perturb_robottt_pct", int(rx("c24", r"succeeds in (\d+)%")), ["c24"], "trials succeeded under external perturbations")
put("perturb_baseline_pct", int(rx("c24", r"versus (\d+)%")), ["c24"], "best short-context baseline under perturbations")
put("short_context_steps", int(rx("c13", r"with (\d+)K timesteps")) * 1000, ["c13"], "the shorter pretraining context the paper compares, 1K timesteps")
put("single_step", 1, ["c12"], "the single-step context baseline, one timestep")
assert "single-step" in C["c12"]["quote"]
put("overall_gain_pct", int(rx("c12", r"by (\d+)%")), ["c12"], "overall performance gain over single-step context")
put("context_gain_pct", int(rx("c13", r"by (\d+)%")), ["c13"], "8K over 1K pretrained")
put("finalists", W[rx("c7", r"one of (six) finalists")], ["c7"], "Best Paper finalists")
put("orals", int(rx("c6", r"just (\d+) papers")), ["c6"], "papers selected for oral presentation")
put("submitted", int(rx("c3", r"record ([\d,]+) papers").replace(",", "")), ["c3"], "papers submitted")
put("accepted", int(rx("c3", r"and (\d+) accepted")), ["c3"], "papers accepted")
put("attendees_floor", int(rx("c2", r"nearly ([\d,]+) attendees").replace(",", "")), ["c2"], "nearly this many attendees, never more")
put("data_hours", [int(x) for x in re.findall(r"(\d+)", rx("c21", r"collect ([\d, and]+) hours"))], ["c21"], "hours of real robot data for the three tasks")
put("data_hours_longest", max(F["data_hours"]["value"]), ["c21"], "the longest of the per task recordings, by max, which sizes the shared reel flange")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
