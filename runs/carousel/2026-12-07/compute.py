#!/usr/bin/env python3
"""Figures for the December 7th, 2026 carousel, Galveston police testing Veritone Investigate on
cold case homicides (tx-2026-0414).

Every value is read out of a claim quote by a regex. Nothing is computed from two claims.

RULES, stated so they are choices rather than accidents:
- "roughly 100 unsolved homicides" is the station's approximate count. It is never an exact count,
  and a frame that draws 100 files says it is drawn to that rough count.
- "four cold-case homicides so far" is the count uploaded as of the November 23rd report only.
- "hundreds of manhours" is the chief's claim in the vendor's release. It is never a number and
  never a measured saving.
- No contract amount, date or funding is published. None was found in a primary record.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
W = {"four": 4}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("unsolved_rough", int(rx("c8", r"roughly (\d+) unsolved")), ["c8"], "unsolved homicides at the Galveston Police Department, a rough count reported by the station")
put("uploaded", W[rx("c9", r"uploaded (four) cold")], ["c9"], "cold case homicides uploaded to the platform as of the November 23rd report")
put("evidence_kinds", 4, ["c3"], "kinds of evidence the release lists: audio, video, images and text documents")
assert all(k in C["c3"]["quote"] for k in ("audio", "video", "images", "text documents"))
put("ai_tasks", 4, ["c4"], "AI tasks the release lists: transcribe, translate, recognize text, detect objects")
assert all(k in C["c4"]["quote"] for k in ("transcribe", "translate", "recognize text", "detect objects"))
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
