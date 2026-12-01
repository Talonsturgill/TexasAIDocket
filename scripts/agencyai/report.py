#!/usr/bin/env python3
"""report.py — a plain summary of the agency AI register, for a run log or a job summary.

    report.py            markdown on stdout, read from ledger/agencyai/records.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "site"))
import agency_ai as ag  # noqa: E402


def main() -> int:
    data = ag.load()
    pub = ag.published(data)
    held = ag.held(data)
    buys = [r for r in pub if r["kind"] == "purchase"]
    t = ag.totals(buys)
    print("## Agency AI register\n")
    for k, v in (data.get("status") or {}).items():
        if isinstance(v, dict):
            print(f"- source {k}: {'ok' if v.get('ok') else 'FAILED'} "
                  f"{v.get('lines_read', '')} lines read, {v.get('rows', '')} rows "
                  f"{v.get('error', '')}")
    print(f"\n{len(pub)} published rows, {len(held)} held for review. "
          f"{t['rows']} purchase orders from {t['agencies']} agencies, "
          f"{ag.money(t['amount'])} reported.\n")
    print("| agency | brands | vendor | reported | first order | matched |")
    print("|---|---|---|---|---|---|")
    for r in sorted(buys, key=lambda r: -(r.get("amount") or 0))[:25]:
        print(f"| {r['agency']} | {', '.join(r.get('brands') or [])} | {r.get('vendor') or ''} "
              f"| {ag.money(r.get('amount'))} | {r.get('date') or ''} "
              f"| {', '.join(r['ai']['matched'][:3])} |")
    if held:
        print("\nHeld (weak words only, never published):\n")
        for r in held[:10]:
            print(f"- {r['agency']}: {r['title']} ({', '.join(r['ai']['matched'][:3])})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
