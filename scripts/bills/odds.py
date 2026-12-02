#!/usr/bin/env python3
"""odds.py: how often past Texas bills in the same spot became law, so each live bill carries an
honest base rate and not a guess.

WHAT IT IS. A count, not a model. For a live bill it asks one question of the record kept by
`past_sessions.py`: of the past regular-session bills from the same chamber that stood at the same
stage on the same day of their session, how many became law? The answer is printed as a count
("12 of 1,480") so a reader can see the size of the group, and the method page lists every rule.

    odds.py --self-test     prove the rules can go red, on invented bills
    odds.py --check         the kept record is whole and the rules still read it sanely
    odds.py --show          today's table for the live session, as JSON

WHY THE SAME DAY. A bill still sitting in committee in May is in far worse shape than one sitting
there in February, though both stand at "referred". Lining each past bill up by days since its own
session opened takes that calendar effect out of the count. Before a session opens, the same rule
compares a prefiled bill with past bills prefiled by the same point.

WHAT IT KNOWS. Chamber, stage and date. Nothing about what the bill says, who wrote it, who backs it
or the politics of the year. The bill page says so next to the figure.

THE STAGES, each read from the Legislature's own action descriptions. A later stage implies the
earlier ones, because a bill reported out of committee was referred to one even when a file skips
the line.

    filed        "Filed", or the Senate's "Received by the Secretary of the Senate"
    referred     "Referred to ..."
    heard        "Considered in public hearing", "Considered in formal meeting", "Testimony taken ..."
    reported     "Reported favorably ...", "Reported from committee ...", "Recommended ... Local ..."
    passed_one   "Reported engrossed", "Received from the House", "Received from the Senate",
                 "House passage reported", "Senate passage reported"
    passed_both  "Reported enrolled", "Sent to the Governor", "Transmitted to the Governor"

BECAME LAW. "Signed by the Governor" (a line-item veto still makes it law), "Filed without the
Governor's signature", or an "Effective ..." line. A veto is not law. Joint resolutions are not in
the record, because voters decide them.

COMPANIONS. Texas often passes one of two identical bills, one from each chamber, and lays the
other aside. The laid-aside bill did not become law, and the count says so. The page adds how many
in the same group saw their matching bill become law instead, read from "Companion considered in
lieu of" and "Laid out in lieu of companion" lines.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import past_sessions as past  # noqa: E402
import ai_classify  # noqa: E402

PAST = ("87R", "88R", "89R")
MIN_N = 30            # below this many past bills, the page prints no figure at all
LAST_DAY = 180        # 140 days of session, then the governor's 20 days and a margin

STAGES = ("filed", "referred", "heard", "reported", "passed_one", "passed_both")
STAGE_WORDS = {
    "filed": "filed and not yet sent to a committee",
    "referred": "sent to a committee and not yet heard",
    "heard": "heard in committee and not yet voted out",
    "reported": "voted out of committee and not yet passed by its chamber",
    "passed_one": "passed by one chamber and not yet by the other",
    "passed_both": "passed by both chambers and waiting on the governor",
}
_RULES = {
    "filed": re.compile(r"^(Filed$|Received by the Secretary of the Senate)"),
    "referred": re.compile(r"^Referred to "),
    "heard": re.compile(r"^(Considered in public hearing|Considered in formal meeting|Testimony taken)"),
    "reported": re.compile(r"^(Reported favorably|Reported from committee|Recommended (to be sent to Local|for local))"),
    "passed_one": re.compile(r"^(Reported engrossed|Received from the (House|Senate)|(House|Senate) passage reported)"),
    "passed_both": re.compile(r"^(Reported enrolled|Sent to the Governor|Transmitted to the Governor)"),
}
_LAW = re.compile(r"^(Signed by the Governor|Filed without the Governor's signature|Effective )")
_IN_LIEU = re.compile(r"^(Companion considered in lieu of|Laid out in lieu of companion)")
_BILL = re.compile(r"\b([HS]B)\s*0*(\d+)\b")


def session_start(tag: str) -> dt.date:
    """Noon on the second Tuesday in January of an odd year (Texas Constitution, art. 3, sec. 5).
    The 90th Legislature meets in 2027, and each one before it two years earlier."""
    n = int(re.match(r"(\d+)", tag).group(1))
    year = 2027 - 2 * (90 - n)
    d = dt.date(year, 1, 1)
    first_tue = d + dt.timedelta(days=(1 - d.weekday()) % 7)
    return first_tue + dt.timedelta(days=7)


def year_of(tag: str) -> int:
    return session_start(tag).year


def stage_dates(actions) -> dict:
    """The first date each stage was reached, with later stages filling in earlier ones.
    `actions` are (date, description) pairs."""
    first: dict[str, str] = {}
    for date, desc in sorted(actions):
        for s, rule in _RULES.items():
            if s not in first and rule.search(desc):
                first[s] = date
    for i in range(len(STAGES) - 2, -1, -1):
        later = first.get(STAGES[i + 1])
        if later and (STAGES[i] not in first or first[STAGES[i]] > later):
            first[STAGES[i]] = later
    return first


def stage_on(first: dict, day: str) -> str | None:
    """The furthest stage reached on or before `day`, or None if the bill was not yet filed."""
    best = None
    for s in STAGES:
        if s in first and first[s] <= day:
            best = s
    return best


def became_law(actions) -> bool:
    return any(_LAW.search(desc) for _, desc in actions)


def law_date(actions) -> str | None:
    """The day a bill became law, or None. A past bill already law by a given day is no longer a
    bill waiting in that spot, so the count leaves it out from then on."""
    days = [d for d, desc in actions if _LAW.search(desc) and not desc.startswith("Effective ")]
    days = days or [d for d, desc in actions if _LAW.search(desc)]
    return min(days) if days else None


def _norm(number: str) -> str:
    m = _BILL.search(number or "")
    return f"{m.group(1)} {int(m.group(2))}" if m else ""


class Record:
    """Every past bill reduced to what the count needs: chamber, stage dates, outcome."""

    def __init__(self, sessions: dict[str, list[dict]]):
        self.bills = []
        for tag, rows in sessions.items():
            law = {}
            for r in rows:
                law[_norm(r["number"])] = became_law((a[1], a[2]) for a in r["actions"])
            for r in rows:
                acts = [(a[1], a[2]) for a in r["actions"]]
                own = law[_norm(r["number"])]
                twins = {_norm(a[3]) for a in r["actions"] if _IN_LIEU.search(a[2]) and _norm(a[3])}
                self.bills.append({
                    "session": tag, "start": session_start(tag),
                    "chamber": r["number"].split()[0],
                    "first": stage_dates(acts), "law": own, "law_on": law_date(acts),
                    "twin_law": (not own) and any(law.get(t) for t in twins),
                    "ai": ai_classify.classify(r.get("caption") or "", "", r.get("subjects") or [])["ai"],
                })
        self.sessions = sorted(sessions)
        self._tables: dict[int, dict] = {}

    @classmethod
    def load(cls, tags=PAST, base: Path = past.PAST_DIR) -> "Record":
        return cls({t: rows for t in tags if (rows := past.load(t, base))})

    def table(self, offset: int) -> dict:
        """Counts for every chamber and stage, `offset` days from each past session's start."""
        if offset in self._tables:
            return self._tables[offset]
        out: dict = self._tables.setdefault(offset, {})
        for b in self.bills:
            day = (b["start"] + dt.timedelta(days=offset)).isoformat()
            s = stage_on(b["first"], day)
            if s is None or (b["law_on"] and b["law_on"] <= day):
                continue
            c = out.setdefault((b["chamber"], s), {"n": 0, "law": 0, "twin_law": 0, "ai_n": 0,
                                                    "ai_law": 0, "by_session": {}})
            c["n"] += 1
            c["law"] += b["law"]
            c["twin_law"] += b["twin_law"]
            c["ai_n"] += b["ai"]
            c["ai_law"] += b["ai"] and b["law"]
            ps = c["by_session"].setdefault(b["session"], [0, 0])
            ps[0] += 1
            ps[1] += b["law"]
        return out


def offset_of(tag: str, today: str) -> int:
    return (dt.date.fromisoformat(today) - session_start(tag)).days


def estimate(rec: Record, chamber: str, history: list[dict], session: str, today: str) -> dict | None:
    """The base rate for one live bill, or None when the record is too thin to say anything."""
    off = offset_of(session, today)
    if off > LAST_DAY:
        return None
    acts = [(h["date"], h["action"]) for h in history or []]
    if became_law(acts):
        return None
    s = stage_on(stage_dates(acts), today)
    if s is None:
        return None
    c = rec.table(off).get((chamber, s))
    if not c or c["n"] < MIN_N:
        return {"stage": s, "offset": off, "n": c["n"] if c else 0, "thin": True}
    return dict(c, stage=s, offset=off, thin=False)


def problems(rec: Record) -> list[str]:
    bad = []
    missing = [t for t in PAST if t not in rec.sessions]
    if missing:
        bad.append(f"record is missing {', '.join(missing)}")
    for tag in rec.sessions:
        bs = [b for b in rec.bills if b["session"] == tag]
        laws = sum(b["law"] for b in bs)
        # Every regular session since 2011 has filed 6,000 to 9,000 bills and made 1,000 to 1,500
        # of them law. A reading far outside that means a broken file or a broken rule.
        if not 5000 <= len(bs) <= 12000:
            bad.append(f"{tag}: {len(bs)} bills, expected 5,000 to 12,000")
        if not 700 <= laws <= 2000:
            bad.append(f"{tag}: {laws} became law, expected 700 to 2,000")
        no_stage = sum(1 for b in bs if "filed" not in b["first"])
        if no_stage > len(bs) // 100:
            bad.append(f"{tag}: {no_stage} bills have no filed date")
        unreached = sum(1 for b in bs if b["law"] and "passed_both" not in b["first"])
        if unreached:
            bad.append(f"{tag}: {unreached} laws never reached passed_both, a stage rule is wrong")
    return bad


def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        print(("ok    " if cond else "FAIL  ") + name)
        fails += 0 if cond else 1

    expect("the 90th Legislature opens 12 January 2027", session_start("90R") == dt.date(2027, 1, 12))
    expect("the 89th opened 14 January 2025", session_start("89R") == dt.date(2025, 1, 14))
    expect("the 88th opened 10 January 2023", session_start("88R") == dt.date(2023, 1, 10))
    expect("the 87th opened 12 January 2021", session_start("87R") == dt.date(2021, 1, 12))

    f = stage_dates([("2025-01-02", "Filed"), ("2025-03-01", "Referred to State Affairs"),
                     ("2025-04-01", "Reported favorably w/o amendment(s)")])
    expect("a report implies a hearing date no later than itself", f.get("heard") == "2025-04-01")
    expect("stage on a day before referral is filed", stage_on(f, "2025-02-01") == "filed")
    expect("stage before filing is none", stage_on(f, "2025-01-01") is None)
    expect("Senate filing reads as filed",
           stage_on(stage_dates([("2025-01-05", "Received by the Secretary of the Senate")]), "2025-01-06") == "filed")
    expect("a veto is not law", not became_law([("2025-06-20", "Vetoed by the Governor")]))
    expect("a line-item veto is still law", became_law([("2025-06-20", "Signed by the Governor/line item veto")]))
    expect("filed without signature is law", became_law([("2025-06-20", "Filed without the Governor's signature")]))
    expect("an effective date is law", became_law([("2025-09-01", "Effective on 9/1/25")]))
    expect("sent to the governor alone is not law", not became_law([("2025-06-01", "Sent to the Governor")]))

    def bill(num, acts):
        return {"number": num, "caption": "Relating to roads.", "subjects": [], "actions": acts}
    rows = [bill("HB 1", [["H001", "2024-11-20", "Filed", ""], ["H100", "2025-02-20", "Referred to Transportation", ""],
                          ["H506", "2025-05-01", "Companion considered in lieu of", "SB 1"]]),
            bill("SB 1", [["S001", "2024-11-20", "Received by the Secretary of the Senate", ""],
                          ["S100", "2025-05-30", "Sent to the Governor", ""],
                          ["S200", "2025-06-10", "Signed by the Governor", ""]]),
            bill("HB 2", [["H001", "2025-03-01", "Filed", ""]])]
    rec = Record({"89R": rows})
    t = rec.table(-50)
    expect("a bill prefiled by day -50 is counted", t[("HB", "filed")]["n"] == 1)
    expect("a bill filed in March is not counted before the session",
           all(c["n"] <= 1 for c in t.values()))
    expect("a bill already signed drops out of the count", ("SB", "passed_both") not in rec.table(160))
    expect("a laid-aside bill is not law", t[("HB", "filed")]["law"] == 0)
    expect("its companion's law is counted apart", t[("HB", "filed")]["twin_law"] == 1)
    expect("the Senate twin is law", t[("SB", "filed")]["law"] == 1)
    est = estimate(rec, "HB", [{"date": "2026-11-20", "action": "Filed"}], "90R", "2026-11-23")
    expect("an estimate on a thin record says so and prints nothing", est and est["thin"])
    expect("no estimate once the session is long over",
           estimate(rec, "HB", [{"date": "2026-11-20", "action": "Filed"}], "90R", "2027-08-01") is None)
    expect("a short record fails the check", problems(rec) != [])
    print(f"odds self-test: {'all passed' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    rec = Record.load()
    if a.check:
        bad = problems(rec)
        for b in bad:
            print(f"odds: {b}")
        print(f"odds: {len(rec.bills)} past bills in {', '.join(rec.sessions) or 'no session'}, "
              f"{len(bad)} problem(s)")
        return 1 if bad else 0
    if a.show:
        off = offset_of("90R", a.today)
        t = rec.table(off)
        print(json.dumps({"offset": off, "cells": {f"{c} {s}": v for (c, s), v in sorted(t.items())}}, indent=1))
        return 0
    ap.error("--self-test, --check or --show")


if __name__ == "__main__":
    sys.exit(main())
