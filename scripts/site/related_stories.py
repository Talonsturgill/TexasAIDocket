#!/usr/bin/env python3
"""related_stories.py picks the three published stories a reader of one story should read next.

WHY (owner, December 6th, 2026). Every article page linked out to the Docket records it rests on
and to its sources, and never to another article. A reader who finished one story had nowhere on
the site to go, and a crawler that landed on one story found the other ninety-odd only through the
articles index. The owner said yes to linking every story to about three related ones so the
archive reads as one publication and each new story passes some of its weight to the old ones.

COMPUTED FROM THE RECORD, NEVER WRITTEN BY HAND. Two stories are related by what the record says
about them, read from fields the site already publishes:

  the Docket records each article names in `related`     strongest, the same decision
  those records' topic, decider and counties or metro     the same beat, agency or place
  the article's own section and the words of its title     the same subject in other words

Ties go to the story nearest in date, then the newer one, so the pick is deterministic and the
site freshness gate (which rebuilds and compares bytes) holds. When fewer than three share
anything, the nearest stories in time fill the list, so every page always carries three.

Because the pick reads every published run, an older page gains links to newer stories as they
ship. That is the point: the new story is linked from the old ones the day it lands.

    python3 scripts/site/related_stories.py --self-test
"""
from __future__ import annotations

import datetime as _dt
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
COUNT = 3

# Words that say nothing about what a story is about. Kept short on purpose: a word only counts
# when two titles share it, so a common word that slips through costs one point, never a link.
STOP = set("""
a about after against all also an and are as at be been before but by can could does for from
had has have how in into is it its more new no not of on one only or our out over says than
that the their them then there these they this those through to under up was what when where
which who why will with would texas texan texans ai artificial intelligence system systems
""".split())
WORD = re.compile(r"[a-z][a-z0-9]+")


def _words(text: str) -> set:
    return {w for w in WORD.findall((text or "").lower()) if len(w) > 2 and w not in STOP}


def _edition(run: dict, root: Path) -> dict:
    if isinstance(run.get("edition"), dict):
        return run["edition"]
    path = root / "ledger" / "articles" / f'{run["date"]}.json'
    try:
        return json.loads(path.read_text("utf-8"))
    except (OSError, ValueError):
        return {}


def profile(run: dict, by_id: dict, root: Path = REPO_ROOT) -> dict:
    """What one story is about, as sets of plain keys."""
    edition = _edition(run, root)
    records = [str(r.get("id")) for r in edition.get("related") or [] if r.get("id")]
    topics, deciders, places = set(), set(), set()
    for rid in records:
        item = by_id.get(rid) or {}
        if item.get("topic"):
            topics.add(item["topic"])
        name = ((item.get("decider") or {}).get("name") or "").strip().lower()
        if name:
            deciders.add(name)
        geo = item.get("geography") or {}
        places |= {f"county:{c}" for c in geo.get("counties") or []}
        if geo.get("metro"):
            places.add(f"metro:{geo['metro']}")
    return {"records": set(records), "topics": topics, "deciders": deciders, "places": places,
            "section": _words(edition.get("section") or ""), "title": _words(run.get("title") or "")}


def score(a: dict, b: dict) -> int:
    return (6 * len(a["records"] & b["records"]) + 3 * len(a["topics"] & b["topics"])
            + 3 * len(a["deciders"] & b["deciders"]) + 2 * len(a["places"] & b["places"])
            + 2 * len(a["section"] & b["section"]) + len(a["title"] & b["title"]))


def pick_all(runs: list, items: list, n: int = COUNT, root: Path = REPO_ROOT) -> dict:
    """{date: [up to n related runs, best first]} for every run."""
    by_id = {item["id"]: item for item in items}
    prof = {r["date"]: profile(r, by_id, root) for r in runs}
    day = {r["date"]: _dt.date.fromisoformat(r["date"]) for r in runs}
    out = {}
    for run in runs:
        me = run["date"]
        ranked = sorted((r for r in runs if r["date"] != me),
                        key=lambda r: (-score(prof[me], prof[r["date"]]),
                                       abs((day[me] - day[r["date"]]).days),
                                       -day[r["date"]].toordinal()))
        out[me] = ranked[:n]
    return out


def _self_test() -> int:
    fails = 0

    def ok(name, cond):
        nonlocal fails
        print(("PASS " if cond else "FAIL ") + name)
        fails += not cond

    items = [{"id": "tx-1", "topic": "power-and-the-grid", "decider": {"name": "PUCT"},
              "geography": {"counties": ["Travis"]}},
             {"id": "tx-2", "topic": "schools", "decider": {"name": "TEA"}, "geography": {}},
             {"id": "tx-3", "topic": "power-and-the-grid", "decider": {"name": "ERCOT"},
              "geography": {"counties": ["Travis"]}}]

    def run(date, title, section, related):
        return {"date": date, "title": title,
                "edition": {"section": section, "related": [{"id": x} for x in related]}}

    runs = [run("2026-12-05", "Grid rule for data centers", "Power and data centers", ["tx-1"]),
            run("2026-12-04", "Schools test a tutor", "Education", ["tx-2"]),
            run("2026-12-03", "A second grid filing", "Power and the grid", ["tx-1"]),
            run("2026-12-02", "Austin load forecast", "Utility regulation", ["tx-3"]),
            run("2026-11-01", "Lunar lander", "Research", [])]
    picks = pick_all(runs, items)
    ok("every story gets three", all(len(v) == 3 for v in picks.values()))
    ok("a story never links itself", all(r["date"] != d for d, v in picks.items() for r in v))
    ok("the same record ranks first", picks["2026-12-05"][0]["date"] == "2026-12-03")
    ok("the same beat and county ranks next", picks["2026-12-05"][1]["date"] == "2026-12-02")
    ok("an unrelated story is filled by date, nearest first", picks["2026-11-01"][0]["date"] == "2026-12-02")
    ok("the pick is deterministic", pick_all(runs, items) == picks)
    ok("two stories leave a short list", len(pick_all(runs[:2], items)["2026-12-05"]) == 1)
    return 1 if fails else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(_self_test())
    print(__doc__)
