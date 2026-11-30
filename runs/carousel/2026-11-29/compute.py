#!/usr/bin/env python3
"""Figures for the November 29th, 2026 carousel, Horizon opens to early users (tx-2026-0256).

Every value is read out of a claim quote (or a TOP500 field printed beside it) by a regex, or
computed here from values so read.

RULES, stated so they are choices rather than accidents:
- gpus_phase1 is c2's 4,000 GPUs, the first phase. tacc_gpus is c7's "nearly 5,500", a ceiling
  the university gives as approximate, so no difference or share is computed from it
- top500_rank is c3's No. 24, hpl_pf is c4's 132 petaflops, rpeak_pf and cores are the TOP500 row
  as printed in c30
- hpl_share_pct is hpl over rpeak as printed by TOP500, times 100, rounded half up to a whole number
- gpu_peak_pf and combined_pf are c10's 140 and 180, a projection for the combined machine
- cpu_year is c5's early 2027. dc_mw is c6's 20 megawatt data center
- frontera_x is c8's 10 times, the university's DESIGN claim, never a measurement
- eff_x is c9's up to 6x, no baseline named
- read_tbps is c11's more than 12TB/s
- nsf_fy2026 is c29's FY 2026 obligation in whole dollars, nsf_fy2026_m in millions for type
- frontera_years is c21's "more than seven years", a floor
- gpu_per_mw is gpus_phase1 over dc_mw, an illustrative drawing ratio for one frame, whole number
"""
import json, re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = json.load(open(HERE / "claims.json"))["claims"]
C = {c["id"]: c for c in CL}
def rx(cid, pat, field="quote"):
    m = re.search(pat, C[cid][field]); assert m, (cid, pat); return m.group(1)
def num(s): return int(s.replace(",", ""))
def r0(x): return int(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
F = {"_note": "Every value is extracted from a claim quote or a TOP500 field printed in c30 by compute.py, or computed here from values so extracted."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("gpus_phase1", num(rx("c2", r"its ([\d,]+) graphic processing unit")), ["c2"], "GPUs in Horizon's first phase")
put("tacc_gpus", num(rx("c7", r"nearly ([\d,]+) GPUs")), ["c7"], "TACC GPUs in total with Horizon, given as nearly")
put("top500_rank", int(rx("c3", r"No\. (\d+) on")), ["c3"], "rank on the November 2026 TOP500")
put("top500_year", int(rx("c3", r"November (\d{4}) TOP500")), ["c3"], "TOP500 list year")
put("hpl_pf", int(rx("c4", r"delivering (\d+) petaflops")), ["c4"], "HPL petaflops")
t5 = C["c30"]["fields_as_printed"]
put("rpeak_pf", float(t5["rpeak_pflops"]), ["c30"], "TOP500 Rpeak petaflops as printed")
put("cores", num(t5["cores"]), ["c30"], "TOP500 cores as printed")
put("hpl_share_pct", r0(F["hpl_pf"]["value"] / F["rpeak_pf"]["value"] * 100), ["c4", "c30"], "HPL over Rpeak, percent, half up")
put("gpu_peak_pf", int(rx("c10", r"^(\d+) GPU peak")), ["c10"], "GPU peak petaflops")
put("combined_pf", int(rx("c10", r"\((\d+) petaflops projected")), ["c10"], "projected petaflops with CPUs added")
put("cpu_year", int(rx("c5", r"early (\d{4})")), ["c5"], "year CPUs are added, early")
put("dc_mw", int(rx("c6", r"new (\d+) megawatt")), ["c6"], "data center megawatts")
put("frontera_x", int(rx("c8", r"deliver (\d+) times")), ["c8"], "design claim, times Frontera's simulation performance")
put("eff_x", int(rx("c9", r"Up to (\d+)x")), ["c9"], "up to times more energy efficient, no baseline")
put("read_tbps", int(rx("c11", r"more than (\d+)TB/s")), ["c11"], "read bandwidth floor, TB/s")
put("nsf_fy2026", num(rx("c29", r"\$([\d,]+)\.00")), ["c29"], "NSF FY 2026 obligation to the construction award, dollars")
put("nsf_fy2026_m", r0(F["nsf_fy2026"]["value"] / 1e6), ["c29"], "the same in millions, half up")
put("frontera_retired_year", int(rx("c21", r"October (\d{4})")), ["c21"], "Frontera retirement year")
put("gpu_per_mw", r0(F["gpus_phase1"]["value"] / F["dc_mw"]["value"]), ["c2", "c6"], "first phase GPUs per megawatt of the building, illustrative drawing ratio")
WORDS = {"five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
put("frontera_years_floor", WORDS[rx("c21", r"more than (\w+) years")], ["c21"], "more than N years, the word in the quote mapped to its numeral, a floor")
put("list_size", int(rx("c3", r"TOP(\d+) list")), ["c3"], "entries on the TOP500, read from the list's own name")
put("tile_block", 100, ["c2"], "drawing rule, GPUs grouped into one deeper grouted block of the watershed, a rule and never a count")
put("tile_blocks", F["gpus_phase1"]["value"] // F["tile_block"]["value"], ["c2"], "gpus_phase1 over tile_block, whole blocks")
put("slugs", F["nsf_fy2026_m"]["value"], ["c29"], "one slug per $1,000,000 of the FY 2026 obligation, drawing rule")
put("glass_forms", F["frontera_x"]["value"], ["c8"], "empty glass forms beside the one Frontera block, the design multiple")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
