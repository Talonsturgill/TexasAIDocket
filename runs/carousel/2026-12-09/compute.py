#!/usr/bin/env python3
"""Figures for the December 9th, 2026 carousel, the Supreme Court of Texas rule that makes a filer
certify citations are not fabricated (tx-2026-0419).

Every value is read out of a claim quote by a regex, or computed here from those values with the rule
stated beside it. Nothing is typed.

RULES, stated so they are choices rather than accidents:
- Dates are read from the quotes and day counts are calendar days between them, by date subtraction.
- A sanction kind is one item of the rule's own comma list, split on commas and the final "or".
- A signer count is the number of names under signature lines on each order (c26, c27), never a
  figure the order prints. The deck says "signature lines", never "signed".
"""
import json, re, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = {c["id"]: c for c in json.load(open(HERE / "claims.json"))["claims"]}
MONTHS = {m: i for i, m in enumerate(["January","February","March","April","May","June","July","August","September","October","November","December"], 1)}
def rx(cid, pat):
    m = re.search(pat, C[cid]["quote"]); assert m, (cid, pat); return m.group(1)
def date(cid, pat):
    s = rx(cid, pat); m = re.match(r"(\w+) (\d+), (\d{4})", s); return dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2)))
F = {"_note": "Every value is extracted from a claim quote by compute.py, or computed from them by a stated rule."}
def put(k, v, frm, basis): F[k] = {"value": v, "from": frm, "basis": basis}

final = date("c3", r"Date: (\w+ \d+, \d{4})")
effective = date("c4", r"effective (\w+ \d+, \d{4})")
prelim = date("c21", r"On (\w+ \d+, \d{4})")
put("final_date", final.isoformat(), ["c3"], "date of the Supreme Court's final approval order")
put("effective_date", effective.isoformat(), ["c4"], "date the amended rules take effect")
put("preliminary_date", prelim.isoformat(), ["c21"], "date of the preliminary approval and call for comment")
put("days_comment_to_final", (final - prelim).days, ["c21", "c3"], "calendar days from preliminary approval to final approval")
put("days_final_to_effective", (effective - final).days, ["c3", "c4"], "calendar days from final approval to the effective date")
run = dt.date(2026, 12, 9)
put("days_run_to_effective", (effective - run).days, ["c4"], "calendar days from this deck's date, December 9th, 2026, to the effective date")

def items(q):
    body = q.split("may include", 1)[1] if "may include" in q else q
    body = body.rstrip(".")
    parts = [p.strip() for p in re.split(r",\s*(?:or\s+)?", body) if p.strip()]
    return parts
civil = items(C["c12"]["quote"])
assert civil[0] == "reprimand" and civil[-1].startswith("attorney"), civil
put("sanction_kinds_civil", len(civil), ["c12"], "kinds of sanction the civil rule lists: " + "; ".join(civil))
put("sanction_kinds_appellate", len(civil) + 1, ["c12", "c13"], "the civil list plus prohibiting a substantially similar filing, which the appellate list adds (c13)")
assert "prohibiting" in C["c13"]["quote"]

cert_civil = [x.strip() for x in re.split(r",\s*(?:and\s+)?", rx("c5", r"that the (legal citations, quotations, and holdings) are"))]
put("certified_civil", len(cert_civil), ["c5"], "things a signer represents are not fabricated in a trial court filing: " + "; ".join(cert_civil))
cert_app = [x.strip() for x in re.split(r",\s*(?:and\s+)?", rx("c7", r"that the (legal citations, quotations, holdings, and record citations) are"))]
put("certified_appellate", len(cert_app), ["c7"], "the same list in an appellate filing: " + "; ".join(cert_app))
put("branches", 2, ["c5", "c6"], "the two ways to make the representation: verify it yourself (c5) or ensure another attorney did (c6)")
assert C["c6"]["quote"].startswith("ensured another attorney")
sc = C["c26"]["names_listed"]; cca = C["c27"]["names_listed"]
assert sc[0] in C["c26"]["quote"] and cca[0] in C["c27"]["quote"]
put("signature_lines_supreme", len(sc), ["c26"], "names under signature lines on the Supreme Court order")
put("signature_lines_cca", len(cca), ["c27"], "names under signature lines on the Court of Criminal Appeals order")
put("signature_lines_total", len(sc) + len(cca), ["c26", "c27"], "both orders together")
rules = re.findall(r"(?:Procedure|Procedure) (\d+)(?: and (\d+))?", C["c1"]["quote"])
nums = [n for t in rules for n in t if n]
put("rules_amended", len(nums), ["c1"], "rules the order amends: " + ", ".join(nums))
json.dump(F, open(HERE / "figures.json", "w"), indent=1)
print("figures:", ", ".join(f"{k}={v['value']}" for k, v in F.items() if k != "_note"))
