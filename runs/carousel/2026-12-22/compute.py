#!/usr/bin/env python3
"""Figures for the extra edition in the December 22nd, 2026 slot, Texas A&M's DreAMS treatment
planning tool (tx-2026-0436), from the university's story and the paper's Crossref record.

Every value is read out of a claim quote by a regex, or computed here from those values with the
rule stated beside it. Nothing is typed.

RULES:
- Percentages are read as printed. The university prints "less than 20%" and "more than 60%", and
  the figures keep those as a ceiling and a floor, never as exact shares.
- patients_per_hundred_floor is the printed floor applied to 100 patients, a whole number.
- remainder_per_hundred_ceiling is 100 minus that floor.
- Counts of authors, institutions, data sources, conditions and remaining steps are counts of the
  claims or of the named things in one claim's quote, counted here.
- Days between the paper's date and the university story are calendar days.
"""
import json, re, sys
from datetime import date
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "claims.json"
CL = json.load(open(src))["claims"]
BY = {c["id"]: c for c in CL}
def find(cid, pat, field="quote"):
    m = re.search(pat, BY[cid][field] or "")
    if m: return m.groups(), cid
    raise SystemExit(f"no match in {cid} for {pat}")
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

(g, cid) = find("c89", r"less than (\d+)% for more than (\d+)% of high-risk patients")
put("risk_ceiling_pct", int(g[0]), [cid], "predicted 10-year risk ceiling, printed as less than this percent")
put("patients_share_floor_pct", int(g[1]), [cid], "share of high risk patients, printed as more than this percent")
put("patients_per_hundred_floor", int(g[1]) * 100 // 100, [cid], "the printed floor applied to 100 patients, whole number")
put("remainder_per_hundred_ceiling", 100 - int(g[1]), [cid], "100 minus the printed floor, the most patients per hundred who miss the target")
(g, cid) = find("c111", r"improvement of at least (\d+)% over alternative approaches")
put("improvement_floor_pct", int(g[0]), [cid], "improvement over alternative approaches, printed as at least this percent")
(g, cid) = find("c129", r"in over (\d+)%")
put("abstract_share_floor_pct", int(g[0]), [cid], "the abstract's share of high risk patients, printed as over this percent")
(g, cid) = find("c130", r"by over (\d+)%")
put("abstract_improvement_floor_pct", int(g[0]), [cid], "the abstract's margin over benchmarks, printed as over this percent")
(g, cid) = find("c99", r"in his early (\d+)s")
put("patient_decade", int(g[0]), [cid], "the example patient's decade of age, printed as early in this decade")
co = [c for c in ("c118", "c119", "c120") if re.search(r"Dr\. ", BY[c]["quote"])]
put("coauthors", len(co), co, "co-authors named beside the lead researcher, one claim each, counted")
put("authors", len(co) + 1, co + ["c123"], "co-authors plus the lead researcher")
put("institutions", len(co) + 1, co + ["c123"], "one institution per named author, counted")
(g, cid) = find("c110", r"data from (a clinical trial) and (a national health survey)")
put("data_sources", len(g), [cid], "data sources named in the proof of concept, counted")
(g, cid) = find("c117", r"patients with (Type 2 diabetes) and (hypertension)")
put("project_conditions", len(g), [cid], "conditions the larger NIH project names, counted")
steps = [c for c, p in (("c90", r"developing a survey"), ("c114", r"connecting DreAMS to patient records"), ("c135", r"developing a way for physicians to easily review"), ("c115", r"evaluating its impact")) if re.search(p, BY[c]["quote"])]
put("steps_before_clinic", len(steps), steps, "steps the university names on the way to clinical practice, one claim each, counted. Its sentence says the process will also involve them, so the list may not be complete")
(g, cid) = find("c122", r"(\w+) (\d+), (\d{4})")
mon = ["January","February","March","April","May","June","July","August","September","October","November","December"].index(g[0]) + 1
paper = date(int(g[2]), mon, int(g[1]))
put("paper_date", paper.isoformat(), [cid], "the paper's date as printed in the university's citation line")
m = re.search(r"/news/(\d{4})/(\d{2})/(\d{2})/", BY["c89"]["url"])
story = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
put("story_date", story.isoformat(), ["c89"], "the university story's date, from its URL path")
put("days_paper_to_story", (story - paper).days, [cid, "c89"], "calendar days from the paper's date to the story")
out = HERE / "figures.json"
json.dump(F, open(out, "w"), indent=1)
print(json.dumps({k: v["value"] for k, v in F.items() if k != "_note"}))
