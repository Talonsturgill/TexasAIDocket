#!/usr/bin/env python3
"""Figures for the December 4th, 2026 carousel, ERCOT's Batch Zero voltage ride-through tests (tx-2026-0409).

Every value is read out of a claim quote by a regex, or computed here from values so read.

RULES, stated so they are choices rather than accidents:
- ~260 is ERCOT's approximate count of projects tested. It is kept approximate ("about 260") and is never
  multiplied by a share, because the shares are of tested LCLs and the slide does not say every project
  was an LCL or that the base is exactly 260. No count of passing or failing projects is computed.
- The drawing unit is a field of 100 loads. pass_per_100 is the 31% share and fail_per_100 is 100 minus it,
  asserted equal to the chart's own 69%.
- The two deficiency shares (68% load loss, 24% slow recovery) are shares of deficiencies and some loads
  failed for several reasons (c8), so they are never added or set against the 100 field.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed here from values so extracted."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("projects_tested_approx", int(rx("c2", r"~(\d+) LL")), ["c2"], "large load projects tested, approximate, ERCOT's ~")
put("pass_pct", int(rx("c4", r"that (\d+)% of the tested")), ["c4"], "share of tested LCLs that rode through, preliminary")
put("fail_pct_chart", int(rx("c5", r"^(\d+)%")), ["c5"], "chart label for the fail share")
put("load_loss_pct", int(rx("c6", r"^(\d+)%")), ["c6"], "share of deficiencies from full or partial load loss")
put("slow_recovery_pct", int(rx("c7", r"^(\d+)%")), ["c7"], "share of deficiencies from slow recovery")
put("pass_per_100", F["pass_pct"]["value"], ["pass_pct"], "loads that ride through in a drawn field of 100")
put("fail_per_100", 100 - F["pass_pct"]["value"], ["pass_pct"], "loads that do not ride through in a drawn field of 100")
assert F["fail_per_100"]["value"] == F["fail_pct_chart"]["value"]
put("cooling_grace_days", int(rx("c15", r"within (\d+) days")), ["c15"], "days of grace NOGRR 289 would give cooling load, pending")
put("models_due", "February 1st, 2027", ["c13"], "tentative date updated models are due, from 2/1/2027")
assert rx("c13", r"^(\d+/\d+/\d{4})") == "2/1/2027"
put("energize_first", rx("c14", r"in (Q4 2027)"), ["c14"], "tentative first initial energization, as printed")
put("update_windows", {"One": 1}[rx("c17", r"^(One) update window")], ["c17"], "update windows ERCOT gives a project, from the slide heading")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
