#!/usr/bin/env python3
"""Figures for the December 12th, 2026 carousel, UT Austin diffusion research in Google products (tx-2026-0423).

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES:
- A task is one item of c11's comma list, split on commas and the final "and".
- A framework is one item of c13's "both X and Y".
- The years from paper to post are the post's year (c2) minus the paper's year (c3), whole years.
- 30 seconds is read as printed from Shakkottai's quote (c10). "Minutes to hours" (c9) carries no single
  number and is never turned into one.
"""
import json, re, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
months = {m: i for i, m in enumerate(["January","February","March","April","May","June","July","August","September","October","November","December"], 1)}
m = re.search(r"(\w+) (\d+), (\d{4})", C["c2"]["quote"]); post = dt.date(int(m.group(3)), months[m.group(1)], int(m.group(2)))
put("post_date", post.isoformat(), ["c2"], "date of the department's news post")
paper = int(rx("c3", r"in (\d{4})")); put("paper_year", paper, ["c3"], "year the research was published, per the department")
put("years_paper_to_post", post.year - paper, ["c2", "c3"], "post year minus paper year, whole years")
put("seconds_after", int(rx("c10", r"reduce it to (\d+) seconds")), ["c10"], "seconds Shakkottai says the team reduced the work to")
tasks = [p.strip() for p in re.split(r",\s*(?:and\s+)?|\s+and\s+", C["c11"]["quote"].split("algorithms for image ")[1]) if p.strip()]
assert tasks[0] == "inpainting" and tasks[-1] == "motion-blur correction", tasks
put("task_count", len(tasks), ["c11"], "image tasks the team built algorithms for: " + "; ".join(tasks))
fw = re.search(r"both (\w+) and (\w+)", C["c13"]["quote"]); put("framework_count", 2 if fw else 0, ["c13"], "frameworks the methods were built in: " + ", ".join(fw.groups()))
words = {"one":1,"two":2,"three":3,"four":4,"five":5}
put("papers", words[rx("c16", r"produced (\w+) co-authored papers")], ["c16"], "co-authored papers from the collaboration, written as a word in the source")
put("trending_rank", words[rx("c15", r"number (\w+) trending")], ["c15"], "Hugging Face trending rank, as Shakkottai states it")
put("calendar_years", post.year - paper + 1, ["c2", "c3"], "calendar years from the paper's year to the post's year, both counted")
names = set(re.findall(r"(Shakkottai|Dimakis|Caramanis)", C["c6"]["quote"])) | set(re.findall(r"(Rout)", C["c4"]["quote"]))
put("researchers_named", len(names), ["c4", "c6"], "researchers the department names on the early project: " + ", ".join(sorted(names)))
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
