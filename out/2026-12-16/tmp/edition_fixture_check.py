"""Pre-ship stand-in for article_check --date 2026-12-16: same functions, run built from out/."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts/site"))
sys.path.insert(0, str(ROOT / "scripts/carousel"))
import article_check as ac
from site_pages.article_edition import render
out = ROOT / "out/2026-12-16"
claims = json.loads((out / "claims.json").read_text())["claims"]
copy = json.loads((out / "copy.json").read_text())
n = len(copy["slides"])
run = {"date": "2026-12-16", "title": copy["document_title"], "claims": claims,
       "files": [f"slide-{i:02d}.webp" for i in range(1, n + 1)], "prose": [],
       "slide_claims": sorted({c for s in copy["slides"].values() for c in s.get("claims", [])}),
       "edition": json.loads((ROOT / "ledger/articles/2026-12-16.json").read_text())}
items = json.loads((ROOT / "ledger/docket.json").read_text())["items"]
edition = run["edition"]
errors = []
try:
    render(run, "2026-12-16", items, edition)
except Exception as exc:
    errors.append(f"render: {type(exc).__name__}: {exc}")
errors += ac.house_style_problems(edition)
# span numeral check against the run's claims (same logic, claims read from out/)
by_id = {c["id"]: c for c in claims}
for field, text in ac.prose_fields(edition):
    if field.endswith(".id") or ".claims" in field:
        continue
    for label, cid in ac.SPAN_ID.findall(text):
        c = by_id[f"c{cid}"]
        said = f'{c.get("quote") or ""} {c.get("text") or ""}'.replace(",", "")
        for num in ac.NUMERAL.findall(ac.TOKEN.sub("", label)):
            if num.replace(",", "") not in said:
                errors.append(f"{field}: {label!r} c{cid} prints {num}")
print("\n".join(errors) or "fixture check: clean")
sys.exit(1 if errors else 0)
