#!/usr/bin/env python3
"""moved.py — the AI bills that were filed or moved lately, for the daily routine to cover.

WHAT THIS IS. `scripts/bills/tlo_collect.py` reads the Legislature's own bill history files every
day and appends one line to `ledger/bills/changes.jsonl` for each AI bill that was filed or moved
on that reading. This reads that trail and joins each line to the bill as the ledger holds it now,
so the routine gets the bill's caption, status, authors, committee, next hearing, its official
page on capitol.texas.gov and its page on this site in one list. No fetch, no network.

WHAT A LINE IS NOT. A filed or moved bill is a CANDIDATE for the docket, never an admitted item.
Filing is not passage, a referral is not a hearing, and nothing here says whether a bill will
pass. The Legislature's bill history is the primary source and the routine cites it.

THE FIRST READING IS NOT NEWS. The first reading of a session reports every AI bill already
prefiled as "filed" that day. Those are the tracker's back catalogue, so on the baseline reading
(the earliest date in the trail) a line counts only when the bill's own last action falls inside
the window.

    moved.py --fresh 2 --today 2026-12-03    bills filed or moved in the last two days, as JSON
    moved.py --self-test                     prove the window and the baseline can go red
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER_DIR = ROOT / "ledger" / "bills"
SITE = "https://texasaidocket.com"
WHAT = {
    "filed": "filed",
    "action": "a new action in its history",
    "committee": "its committee assignment changed",
    "hearing": "a hearing was set or changed",
    "caption": "its caption changed",
}
TIER_WORDS = {
    "core": "artificial intelligence",
    "synthetic_media": "deepfakes and synthetic media",
    "adjacent": "data centers, biometrics or autonomous vehicles",
}


def load_changes(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_ledger(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def fresh(changes: list[dict], bills: dict, days: int, today: str) -> list[dict]:
    """One entry per bill that was filed or moved in the window, oldest reading first.

    `bills` maps slug to the bill as the ledger holds it now. A bill that moved on more than one
    reading in the window is listed once, with every kind of move it made.
    """
    if not changes:
        return []
    t = dt.date.fromisoformat(today)
    start = (t - dt.timedelta(days=days)).isoformat()
    baseline = min(c["date"] for c in changes)

    def counts(c: dict) -> bool:
        if c["date"] < start or c["date"] > today:
            return False
        if c["date"] == baseline:
            return ((c.get("last_action") or {}).get("date") or "") >= start
        return True

    by_slug: dict[str, dict] = {}
    for c in sorted((c for c in changes if counts(c)), key=lambda c: (c["date"], c["slug"])):
        b = bills.get(c["slug"])
        if b is None:
            continue
        hit = by_slug.setdefault(c["slug"], {"first_reading": c["date"], "moved": []})
        hit["last_reading"] = c["date"]
        for m in c.get("moved") or []:
            if m not in hit["moved"]:
                hit["moved"].append(m)

    out = []
    for slug, hit in by_slug.items():
        b = bills[slug]
        nh = next((h for h in b.get("hearings") or [] if h.get("date", "") >= today), None)
        tier = (b.get("classification") or {}).get("tier", "")
        out.append({
            "number": b["number"],
            "slug": slug,
            "read_on": hit["last_reading"],
            "moved": hit["moved"],
            "moved_words": [WHAT.get(m, m) for m in hit["moved"]],
            "caption": b.get("caption", ""),
            "status": b.get("status", ""),
            "status_date": b.get("status_date", ""),
            "last_action": b.get("last_action") or {},
            "authors": [a.get("name", "") for a in b.get("authors") or []],
            "committee": b.get("committee", ""),
            "next_hearing": nh,
            "tier": tier,
            "tier_words": TIER_WORDS.get(tier, ""),
            "why_ai": (b.get("classification") or {}).get("reasons") or [],
            "official_url": b.get("official_url", ""),
            "page": f"{SITE}/bills/{slug}/",
        })
    out.sort(key=lambda r: (r["read_on"], r["number"]))
    return out


def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        if not cond:
            print(f"FAIL {name}")
            fails += 1

    def bill(slug, number, tier="core", hearings=()):
        return {"number": number, "slug": slug, "caption": f"Relating to {number}.", "status": "Filed",
                "classification": {"ai": True, "tier": tier, "reasons": ["artificial intelligence"]},
                "authors": [{"name": "Doe, Jane"}], "hearings": list(hearings),
                "official_url": f"https://capitol.texas.gov/BillLookup/History.aspx?LegSess=90R&Bill={number.replace(' ', '')}"}

    bills = {"hb-1": bill("hb-1", "HB 1"), "hb-2": bill("hb-2", "HB 2"),
             "sb-3": bill("sb-3", "SB 3", hearings=[{"date": "2027-02-10", "time": "08:00"}]),
             "hb-4": bill("hb-4", "HB 4")}
    changes = [
        # the baseline reading: one old prefiling, one filed inside the window
        {"date": "2026-11-30", "slug": "hb-1", "number": "HB 1", "moved": ["filed"],
         "last_action": {"date": "2026-11-09", "action": "Filed"}},
        {"date": "2026-11-30", "slug": "hb-2", "number": "HB 2", "moved": ["filed"],
         "last_action": {"date": "2026-11-29", "action": "Filed"}},
        # normal readings
        {"date": "2026-12-01", "slug": "sb-3", "number": "SB 3", "moved": ["filed"],
         "last_action": {"date": "2026-11-20", "action": "Filed"}},
        {"date": "2026-12-02", "slug": "sb-3", "number": "SB 3", "moved": ["action", "hearing"],
         "last_action": {"date": "2026-12-02", "action": "Scheduled for public hearing"}},
        {"date": "2026-12-02", "slug": "gone", "number": "HB 9", "moved": ["filed"],
         "last_action": {"date": "2026-12-02", "action": "Filed"}},
    ]
    got = fresh(changes, bills, 2, "2026-12-01")
    expect("the baseline's old prefilings are not news", "hb-1" not in [r["slug"] for r in got])
    expect("a bill filed inside the window on the baseline is", "hb-2" in [r["slug"] for r in got])
    expect("a normal reading counts whatever its action date", "sb-3" in [r["slug"] for r in got])
    later = fresh(changes, bills, 2, "2026-12-02")
    sb3 = next(r for r in later if r["slug"] == "sb-3")
    expect("one entry per bill, every kind of move", sb3["moved"] == ["filed", "action", "hearing"])
    expect("moves are put in words", "a hearing was set or changed" in sb3["moved_words"])
    expect("the next hearing is carried", (sb3["next_hearing"] or {}).get("date") == "2027-02-10")
    expect("the page link is the site's", sb3["page"] == f"{SITE}/bills/sb-3/")
    expect("a slug the ledger no longer holds is dropped", "gone" not in [r["slug"] for r in later])
    expect("no reading from the future", fresh(changes, bills, 2, "2026-11-29") == [])
    expect("the window closes", fresh(changes, bills, 1, "2026-12-09") == [])
    expect("no trail, no list", fresh([], bills, 7, "2026-12-01") == [])
    print(f"moved self-test: {'ok' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--fresh", type=int, metavar="DAYS", default=2)
    ap.add_argument("--today", default=dt.date.today().isoformat())
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    doc = load_ledger(LEDGER_DIR / "tx.json")
    raw = doc.get("bills") or {}
    bills = raw if isinstance(raw, dict) else {b["slug"]: b for b in raw}
    rows = fresh(load_changes(LEDGER_DIR / "changes.jsonl"), bills, a.fresh, a.today)
    # EACH BILL SAYS WHETHER A STORY ALREADY NAMED IT (owner, 2026-12-02). A covered bill is
    # news again only for what moved since the story, which `moved` already names.
    sys.path.insert(0, str(ROOT / "scripts" / "site"))
    import coverage
    tag = coverage.session_tag(doc)
    for r in rows:
        st = coverage.bill_status(bills[r["slug"]], tag)
        r["coverage"] = (st or {}).get("status", "uncovered")
        r["covered_by"] = [{k: x[k] for k in ("kind", "date", "title", "url")}
                           for x in (st or {}).get("stories", [])]
    print(json.dumps(rows, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
