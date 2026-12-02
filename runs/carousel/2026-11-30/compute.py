#!/usr/bin/env python3
"""Figures for the November 30th, 2026 carousel, Rice's stretchable skin sensor (tx-2026-0266).

Every value is read out of a claim quote by a regex, or computed here from values so read.

RULES, stated so they are choices rather than accidents:
- acc_all_floor is c12's "more than 95%", a FLOOR. Never print it without "more than"
- acc_single is c13's "approximately 72%", APPROXIMATE. Never print it without "about" or "approximately"
- no difference is computed between a floor and an approximate value, because the result would
  carry both uncertainties and the release states neither bound
- plates_right and plates_total are c14's 98 out of 100. plates_wrong is their difference
- objects is c11's eight objects and stimuli. named_objects counts the list the quote prints,
  with heated and unheated plates counted as two, and is asserted equal to objects
- channels is c12's three sensing channels. layers is c7's two layers
- cycles is c9's 50,000 cycles of mechanical loading
- dimple_block is a drawing rule (1,000 dimples to a block), dimple_blocks is cycles over it
- rack_seats is a drawing rule, 100 seats to a rack
- single_wrong_per100 is 100 minus acc_single, a drawing ratio for one frame, approximate like its input
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
def num(s): return int(s.replace(",", ""))
WORDS = {"two": 2, "three": 3, "eight": 8}
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed here from values so extracted."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("acc_all_floor", int(rx("c12", r"more than (\d+)% accuracy")), ["c12"], "percent correct with all three channels, a floor (more than)")
put("acc_single", int(rx("c13", r"approximately (\d+)% accuracy")), ["c13"], "percent correct with one mixed signal, approximate")
put("plates_right", int(rx("c14", r"in (\d+) out of")), ["c14"], "plate measurements told apart correctly")
put("plates_total", int(rx("c14", r"out of (\d+) measurements")), ["c14"], "plate measurements in the test")
put("plates_wrong", F["plates_total"]["value"] - F["plates_right"]["value"], ["c14"], "plate measurements not told apart, total minus right")
put("objects", WORDS[rx("c11", r"using (\w+) different objects")], ["c11"], "objects and stimuli tested, the word mapped to its numeral")
lst = rx("c11", r"including (.+)\.$")
named = [x.strip() for x in re.split(r",| and ", lst.replace("heated and unheated metal plates", "heated metal plate, unheated metal plate")) if x.strip()]
assert len(named) == F["objects"]["value"], named
put("named_objects", len(named), ["c11"], "items the quote lists, heated and unheated plates counted apart: " + "; ".join(named))
put("channels", WORDS[rx("c12", r"all (\w+) sensing channels")], ["c12"], "sensing channels, the word mapped to its numeral")
put("layers", WORDS[rx("c7", r"in (\w+) layers")], ["c7"], "stacked layers of sensing elements")
put("cycles", num(rx("c9", r"after ([\d,]+) cycles")), ["c9"], "mechanical loading cycles survived")
put("single_wrong_per100", 100 - F["acc_single"]["value"], ["c13"], "of every 100, the share the one-signal model missed, approximate like its input")
put("acc_all_wrong_ceiling", 100 - F["acc_all_floor"]["value"], ["c12"], "of every 100, at most this many missed with three channels (fewer than), from the floor")
lst5 = rx("c5", r"has been (.+)\.$")
causes = [x.strip() for x in re.split(r",| or ", lst5) if x.strip()]
put("causes", len(causes), ["c5"], "possible causes c5 lists for one resistance change: " + "; ".join(causes))
put("dimple_block", 1000, ["c9"], "drawing rule, dimples grouped into blocks of this many so the field reads at feed size, a rule and never a count")
put("dimple_blocks", F["cycles"]["value"] // F["dimple_block"]["value"], ["c9"], "cycles over dimple_block, whole blocks")
assert F["dimple_blocks"]["value"] * F["dimple_block"]["value"] == F["cycles"]["value"]
put("rack_seats", 100, ["c12", "c13", "c14"], "drawing rule, one rack or stack stands for 100 tests, matching c14's own 100 and the percent base of c12 and c13")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
