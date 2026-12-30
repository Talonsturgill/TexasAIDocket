#!/usr/bin/env python3
"""Figures for the December 29th, 2026 carousel (tx-2026-0455, UT Austin's ClearDay).
Every value is read out of a claim quote by a regex, or computed here with the rule stated. Nothing is typed.
RULES: in every hundred papers, per100_none and per100_all are the printed shares rounded to the nearest whole paper and
per100_some is what is left of one hundred. some is the sample minus those meeting none and those meeting all six.
criteria counts the names in the printed list. deadline_year is the year in the rule's second date."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = {c["id"]: c for c in json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]}
def find(cid, pat):
    m = re.search(pat, CL[cid]["quote"], re.S)
    if not m: raise SystemExit(f"no match in {cid} for {pat}: {CL[cid]['quote'][:300]}")
    return m
n = lambda s: int(s.replace(",", ""))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
put("pdfs", n(find("c30", r"over ([\d,]+) PDFs").group(1)), ["c30"], "scholarly PDFs in the study, as printed")
m = find("c32", r"\((\d+), ([\d.]+)%\) meet 0 out of (\d)")
put("met_none", n(m.group(1)), ["c32"], "PDFs meeting zero criteria, as printed"); put("met_none_pct", float(m.group(2)), ["c32"], "percent, as printed")
put("criteria", int(m.group(3)), ["c32"], "accessibility criteria tested, as printed")
if len(re.split(r", and |, ", find("c31", r"criteria: (.+)").group(1))) != F["criteria"]["value"]: raise SystemExit("criteria list does not count to six")
m = find("c33", r"\((\d+) papers, ([\d.]+)%\)")
put("met_all", n(m.group(1)), ["c33"], "papers meeting all six, as printed"); put("met_all_pct", float(m.group(2)), ["c33"], "percent, as printed")
m = find("c35", r"only (\d+) PDFs \(([\d.]+)%\)")
put("alt_pass", n(m.group(1)), ["c35"], "PDFs passing the alt text check, as printed"); put("alt_pass_pct", float(m.group(2)), ["c35"], "percent, as printed")
put("alt_nondescript_pct", int(find("c36", r"(\d+)%").group(1)), ["c36"], "percent of passing papers with extracted alt text that only said a word like Image, as printed")
put("librarians", int(find("c11", r"interviewed (\d+) academic librarians").group(1)), ["c11"], "librarians interviewed, as printed")
W = {"three": 3}
put("outputs", W[find("c24", r"offers (three) output").group(1)], ["c24"], "output options, printed as a word")
put("deadline_year", int(find("c28", r"to April \d+, (\d{4})").group(1)), ["c28"], "year of the moved compliance date")
put("doc_years", int(find("c15", r"spent (\d+) years").group(1)), ["c15"], "Vanessa Ayala's years in document accessibility")
put("columns", {"two": 2}[find("c27", r"(two) columns merged").group(1)], ["c27"], "columns that merged, printed as a word")
from datetime import date
RUN = date(2026, 12, 29)
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]
dm = find("c14", r"in (\w+) (\d{4})")
put("months_left", (int(dm.group(2)) - RUN.year) * 12 + MONTHS.index(dm.group(1)) + 1 - RUN.month, ["c14"], "calendar months after the run's own month, through the deadline's month")
F["met_some"] = {"value": F["pdfs"]["value"] - F["met_none"]["value"] - F["met_all"]["value"], "from": ["c30","c32","c33"], "basis": "pdfs minus met_none minus met_all, meaning one to five criteria"}
a, b = round(F["met_none_pct"]["value"]), round(F["met_all_pct"]["value"])
put("windows", 20, ["c36"], "figure windows on the drawn sheet, the drawing's scale, each one twentieth")
put("windows_stamped", round(F["alt_nondescript_pct"]["value"] * 20 / 100), ["c36"], "alt_nondescript_pct of twenty windows, rounded to a whole window")
put("per100", 100, ["c30"], "one hundred papers, the scale of the drawing")
put("per100_none", a, ["c32"], "met_none_pct rounded to the nearest whole paper in one hundred")
put("per100_all", b, ["c33"], "met_all_pct rounded to the nearest whole paper in one hundred")
put("per100_some", 100 - a - b, ["c30","c32","c33"], "one hundred minus the other two")
if round(100*F["met_some"]["value"]/F["pdfs"]["value"]) != 100-a-b: raise SystemExit("the hundred does not agree with the counts")
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print({k: v["value"] for k, v in F.items() if k != "_note"})
