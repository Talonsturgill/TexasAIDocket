#!/usr/bin/env python3
"""Figures for the December 31st, 2026 carousel (tx-2026-0464, the EMS AI disclosure line).
Every value is read out of a claim by a regex, or computed here with the rule stated. Nothing is typed.
RULE for days: the plain difference between two dates. RULE for the close: issue date plus the printed window.
RULE for the list: the printed items run A to Z then AA on, so EE is its own place in that sequence."""
import datetime as D, json, re, string, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
CL = {c["id"]: c for c in json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "claims.json"))["claims"]}
def find(cid, pat, key="quote"):
    m = re.search(pat, CL[cid][key], re.S)
    if not m: raise SystemExit(f"no match in {cid} for {pat}: {CL[cid][key][:300]}")
    return m
F = {"_note": "Every value is extracted from a claim by compute.py, or computed from claims by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}
issue = D.date.fromisoformat(find("c10", r"issue-\w+-(\d{4}-\d\d-\d\d)", "url").group(1))
eff = D.datetime.strptime(find("c19", r"eff\. (\w+ \d+, \d{4})").group(1), "%B %d, %Y").date()
put("law_days", (issue - eff).days, ["c19", "c10"], "days from the effective date to the Texas Register issue date")
win = int(find("c10", r"no later than (\d+) days").group(1)); close = issue + D.timedelta(days=win)
put("window_days", win, ["c10"], "days after the issue date, as printed")
put("close_date", close.isoformat(), ["c10"], "issue date plus the printed window"); put("close_weekday", close.strftime("%A"), ["c10"], "weekday of the close, by the calendar")
m = find("c38", r"from (\d+)% to (\d+)%"); put("caught_before", int(m.group(1)), ["c38"], "sensitivity percent without the tool, as printed"); put("caught_with", int(m.group(2)), ["c38"], "sensitivity percent with the tool, as printed")
put("patients", int(find("c38", r"more than ([\d,]+) patients").group(1).replace(",", "")), ["c38"], "patients in the study, at least, as printed")
m = find("c39", r"from ([\d.]+)% to ([\d.]+)%"); put("false_before", float(m.group(1)), ["c39"], "false positive activation percent before, as printed"); put("false_with", float(m.group(2)), ["c39"], "false positive activation percent with the tool, as printed")
U = string.ascii_uppercase; seq = list(U) + [a * 2 for a in U]
put("list_items", seq.index(find("c5", r"Item \((\w+)\)", "text").group(1)) + 1, ["c5", "c7"], "place of item EE in the printed list, lettered A to Z then AA on")
put("providers", int(find("c32", r"(\d+) EMS Providers").group(1)), ["c32"], "EMS providers, as printed"); put("dispatch_seconds", float(find("c34", r"every ([\d.]+) seconds").group(1)), ["c34"], "seconds between EMS dispatches, as printed")
kinds = re.split(r",\s*(?:or )?|\s+or to\s+", find("c9", r"does not apply to EMS provider (license renewals.*?) in the state").group(1).replace("or to municipalities", "or to municipalities"))
kinds = [k.strip() for k in kinds if k.strip()]; put("kinds_listed", len(kinds), ["c9"], "renewals plus each kind of applicant paragraph (8) names: " + "; ".join(kinds))
put("keys_total", len(kinds) + 1, ["c9"], "the kinds paragraph (8) names plus one for every other first license")
json.dump(F, open(HERE / "figures.json", "w"), indent=1); print({k: v["value"] for k, v in F.items() if k != "_note"}); print(kinds)
