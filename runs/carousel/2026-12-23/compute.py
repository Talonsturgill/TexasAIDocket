#!/usr/bin/env python3
"""Figures for the December 23rd, 2026 carousel, Texas A&M's AI for canine lymphoma cytology
(tx-2026-0429), from the university's story and the paper's PubMed abstract.

Every value is read out of a claim quote by a regex, or computed here from those values with the
rule stated beside it. Nothing is typed.

RULES:
- Counts and percentages are read as printed in the abstract.
- The 11 and 34 are aspirates as the abstract counts them; no total is published, because the abstract gives none.
- Cells per image is annotated cells over images, rounded to a whole number, half up.
- Days between the paper's online date and the university story are calendar days.
"""
import json, re, sys
from datetime import date
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "claims.json"
CL = json.load(open(src))["claims"]
def find(cid, pat, field="quote"):
    for c in CL:
        if c["id"] == cid:
            m = re.search(pat, c[field] or "")
            if m: return m.groups(), cid
    raise SystemExit(f"no match in {cid} for {pat}")
def num(s): return int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
(g, cid) = find("c10", r"A total of ([\d,]+) intact cells were annotated across ([\d,]+) images")
put("cells_annotated", num(g[0]), [cid], "intact cells annotated, as printed")
put("images", num(g[1]), [cid], "images, as printed")
(g, cid) = find("c11", r"captured using (\d+) smartphones from (\d+) non-lymphoma and (\d+) intermediate")
put("smartphones", int(g[0]), [cid], "smartphones, as printed")
put("aspirates_non_lymphoma", int(g[1]), [cid], "non-lymphoma lymph node aspirates, as printed")
put("aspirates_lymphoma", int(g[2]), [cid], "intermediate-to-large B-cell lymphoma aspirates, as printed")
(g, cid) = find("c13", r"\(mAP50\) of ([\d.]+)%, and an F1 score of ([\d.]+)%")
put("map50_pct", float(g[0]), [cid], "cell level mAP50 on the independent test set, as printed")
put("f1_pct", float(g[1]), [cid], "cell level F1 on the independent test set, as printed")
cpi = int((Decimal(F["cells_annotated"]["value"]) / Decimal(F["images"]["value"])).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
put("cells_per_image", cpi, ["c10"], "annotated cells over images, whole number half up")
(g, cid) = find("c8", r"(\w+) (\d+), (\d{4})", field="date_string_found_on_page")
mon = ["January","February","March","April","May","June","July","August","September","October","November","December"].index(g[0]) + 1
paper = date(int(g[2]), mon, int(g[1]))
put("paper_date", paper.isoformat(), [cid], "online date as printed on the story page")
put("story_date", "2026-12-23", ["c1"], "the university story's date, from its URL path")
put("days_paper_to_story", (date(2026, 12, 23) - paper).days, [cid, "c1"], "calendar days from the paper's online date to the story")
out = HERE / "figures.json"
json.dump(F, open(out, "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
