#!/usr/bin/env python3
"""county_coverage.py — which Texas counties the record names, and which to look in today.

WHY THIS EXISTS (owner, 2026-12-01). The map said "113 of 254 counties are named by the record",
and the owner's words were that this is nowhere near good enough: the more counties the record
covers, the more Texans the site applies to. The count was correct. It was low because the daily
routine only ever found decisions where the feeds it polls already point, which is Austin,
Houston, Dallas and the agencies, so a county nobody wrote about stayed dark forever.

This prints the counties no admitted item names, in a stated priority order, and a small daily
WORKLIST the routine's Phase 4 spends a fixed search budget on. A county on the list is a place
to LOOK, never a reason to admit something. The admission bar is the same one every item meets.

THE ORDER IS COMPUTED FROM THE GAZETTEER, NEVER TYPED. No population table ships in this repo,
and typing one would be the generated-not-computed shape the house forbids. The OMB delineation
already in `assets/geo/tx-places.json` is a cited proxy for where people live: a county in a
metropolitan area first, then a micropolitan one, then the rest. Inside a tier the order is
alphabetical, so the list is the same on every machine.

THE WORKLIST ROTATES, so a county with nothing on the record is not searched every single day.
It draws from the highest tier that still has an uncovered county, starting at an offset taken
from the date, so over a few weeks every county in that tier gets its turn and a county that
gains an item simply drops out.

    county_coverage.py                         summary and the full uncovered list
    county_coverage.py --worklist 3 --today D  the three counties to search on day D, as JSON
    county_coverage.py --self-test             prove the order, the rotation and the count
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCKET = ROOT / "ledger" / "docket.json"
PLACES = ROOT / "assets" / "geo" / "tx-places.json"
TIERS = ("metropolitan", "micropolitan", None)
TIER_WORDS = {"metropolitan": "in a metro area", "micropolitan": "in a micro area",
              None: "in no statistical area"}


def counties(places: dict) -> list[dict]:
    return [p for p in places.get("places", []) if p.get("kind") == "county"]


def named(docket: dict) -> dict:
    """County name to the number of admitted items that name it."""
    items = docket if isinstance(docket, list) else docket.get("items", [])
    out: dict = {}
    for it in items:
        for c in (it.get("geography") or {}).get("counties") or []:
            key = str(c).strip()
            out[key] = out.get(key, 0) + 1
    return out


def tier_of(county: dict):
    return (county.get("metro") or {}).get("type")


def uncovered(places: dict, docket: dict) -> list[dict]:
    """Every county no item names, in priority order."""
    have = {k.lower() for k in named(docket)}
    rank = {t: i for i, t in enumerate(TIERS)}
    rows = [c for c in counties(places) if c["name"].lower() not in have]
    return sorted(rows, key=lambda c: (rank.get(tier_of(c), len(TIERS)), c["name"]))


def worklist(rows: list[dict], n: int, today: str) -> list[dict]:
    """Up to n counties from the highest tier that still has one, rotated by the date."""
    if n <= 0 or not rows:
        return []
    for t in TIERS:
        pool = [c for c in rows if tier_of(c) == t]
        if pool:
            break
    start = (dt.date.fromisoformat(today).toordinal() * n) % len(pool)
    picked = [pool[(start + i) % len(pool)] for i in range(min(n, len(pool)))]
    return [{
        "county": c["name"],
        "full_name": c["full_name"],
        "area": (c.get("metro") or {}).get("cbsa_name"),
        "tier": TIER_WORDS[tier_of(c)],
        # No page link. The site builds a county page only once an item names the county, so
        # every county on this list has no page yet, and its first admitted item creates one.
    } for c in picked]


def summary(places: dict, docket: dict) -> dict:
    total = len(counties(places))
    rows = uncovered(places, docket)
    by_tier = {TIER_WORDS[t]: sum(1 for c in rows if tier_of(c) == t) for t in TIERS}
    return {"counties": total, "named": total - len(rows), "unnamed": len(rows),
            "unnamed_by_tier": by_tier}


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--worklist", type=int, default=None,
                    help="print this many counties to search today, as JSON")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    places, docket = _load(PLACES), _load(DOCKET)
    rows = uncovered(places, docket)
    if a.worklist is not None:
        print(json.dumps(worklist(rows, a.worklist, a.today), indent=1))
        return 0
    s = summary(places, docket)
    print(f"county_coverage: {s['named']} of {s['counties']} counties are named by the record")
    for tier, n in s["unnamed_by_tier"].items():
        print(f"  {n} unnamed {tier}")
    for c in rows:
        print(f"  - {c['name']} ({TIER_WORDS[tier_of(c)]})")
    return 0


def _self_test() -> int:
    fails = []

    def check(label, cond, extra=""):
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}" + ("" if cond or not extra
                                                            else f"  {extra}"))
        if not cond:
            fails.append(label)

    def county(name, t):
        return {"kind": "county", "id": f"county-{name.lower()}", "name": name,
                "full_name": f"{name} County",
                "metro": {"type": t, "cbsa_name": f"{name}, TX"} if t else None}

    places = {"places": [county("Zavala", None), county("Anderson", "micropolitan"),
                         county("Travis", "metropolitan"), county("Ellis", "metropolitan"),
                         county("Bee", "micropolitan"), county("King", None)]}
    docket = {"items": [{"geography": {"counties": ["Travis"]}},
                        {"geography": {"statewide": True, "counties": []}},
                        {"geography": {"counties": ["travis", "Bee"]}}]}

    rows = uncovered(places, docket)
    check("a named county is covered, whatever its case", "Travis" not in [c["name"] for c in rows])
    check("a statewide item lights no county", len(rows) == 4, [c["name"] for c in rows])
    check("metro counties come first, then micro, then the rest",
          [c["name"] for c in rows] == ["Ellis", "Anderson", "King", "Zavala"],
          [c["name"] for c in rows])
    s = summary(places, docket)
    check("the count is computed from the record", (s["named"], s["unnamed"]) == (2, 4), s)

    w = worklist(rows, 3, "2026-12-01")
    check("the worklist draws from the highest tier left", [x["county"] for x in w] == ["Ellis"], w)
    check("no entry links a county page that does not exist yet",
          w and "page" not in w[0], w)

    rest = [c for c in rows if c["name"] in ("King", "Zavala")]
    days = {tuple(x["county"] for x in worklist(rest, 1, f"2026-12-0{d}")) for d in range(1, 5)}
    check("the worklist rotates by date inside a tier", len(days) > 1, days)
    check("an empty worklist is allowed", worklist([], 3, "2026-12-01") == [])
    check("zero asks for nothing", worklist(rows, 0, "2026-12-01") == [])

    real = summary(_load(PLACES), {"items": []})
    check("the gazetteer carries all 254 Texas counties", real["counties"] == 254, real)

    if fails:
        print(f"\ncounty_coverage self-test: {len(fails)} FAILED", file=sys.stderr)
        return 1
    print("\ncounty_coverage self-test: all passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
