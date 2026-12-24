#!/usr/bin/env python3
"""The deck and its Reel are delivered every night a deck is released. Never skipped.

The owner, December 16th, 2026: "I need for Texas to not skip its reel." And December 7th:
"We don't skip days... ever."

What happened. The December 15th run released the Kodiak deck (PR 681, merged), wrote the Gmail
draft and stopped. At 07:59 UTC it wrote "Social delivery needs a manifest, the deck Reel with voice
and music, and copy for each platform. That's more than this run has left, so I'm leaving it out
and will say so in the report." No Reel and no post went anywhere, and no step failed. Three things
let it happen. Delivery was prose with no phase number. The prompt said the run ends after Phase
19's draft. And nothing in code looked at whether a released deck had reached a single platform.

This file is that check. A deck counts as released when `runs/carousel/<date>/carousel.pdf` is on
origin/main (the merge put it there). A released deck is owed until the durable delivery state
(`upload_post_state.GitState`) holds a claim for it on every platform in `REQUIRED`: Instagram and
Facebook (the Reel, or the photo carousel the same day when the Reel is held), LinkedIn (the PDF),
TikTok and X (the Reel when there is one). A claim of any outcome counts, FAILED included, because a claim means the
run tried that platform and reported it; a platform left untried is what this refuses.

Two editions are checked, never more: the run's own edition and the one released the day before
it. The day before is the catch up. A deck released and never delivered (December 15th) is owed to
the next night's run, and only that night's, so an old backlog is never revived.

    deck_delivery.py owed [--date YYYY-MM-DD]   exit 0 when nothing is owed, 5 when a released deck
                                                 is owed somewhere, 6 when it can't read (a check that
                                                 can't read can't vouch)
    deck_delivery.py self-test

The nightly run's last command, `paid_outputs.py verify`, asks this too, and the Stop hook in
.claude/hooks/delivery_owed.py refuses to let an unattended run end while a deck is owed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "Talonsturgill/TexasAIDocket"
REQUIRED = ("instagram", "facebook", "linkedin", "tiktok", "x")
RELEASE_FILE = "runs/carousel/{date}/carousel.pdf"
PRIVATE_REF = "refs/deck-delivery/main"
OWED, UNREADABLE = 5, 6

try:
    from zoneinfo import ZoneInfo
    CENTRAL = ZoneInfo("America/Chicago")
except Exception:  # noqa: BLE001
    CENTRAL = dt.timezone(dt.timedelta(hours=-6))


def edition_date(now: dt.datetime | None = None, root: Path = ROOT) -> dt.date:
    """The run's edition: `docket-<date>` from out/paid/RUN_ID when wake wrote it, else the Central
    date (an 11 PM Central run is that day's edition; one that slipped past midnight, the day before)."""
    try:
        rid = (root / "out" / "paid" / "RUN_ID").read_text(encoding="utf-8").strip()
        if rid.startswith("docket-"):
            return dt.date.fromisoformat(rid[len("docket-"):len("docket-") + 10])
    except (OSError, ValueError):
        pass
    local = (now or dt.datetime.now(dt.timezone.utc)).astimezone(CENTRAL)
    return local.date() if local.hour >= 12 else local.date() - dt.timedelta(days=1)


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=120)


def released_on_main(root: Path = ROOT):
    """A function date -> bool reading origin/main as it is now. Fetched into a private ref so the
    working tree and the run's own branches are never touched."""
    got = _git(root, "fetch", "--quiet", "--no-tags", "origin", f"+refs/heads/main:{PRIVATE_REF}")
    ref = PRIVATE_REF if got.returncode == 0 else "origin/main"
    if _git(root, "rev-parse", "--verify", "--quiet", ref + "^{commit}").returncode != 0:
        raise RuntimeError("origin/main could not be read")

    def released(day: dt.date) -> bool:
        path = RELEASE_FILE.format(date=day.isoformat())
        return _git(root, "cat-file", "-e", f"{ref}:{path}").returncode == 0
    return released


def durable_records(root: Path = ROOT):
    sys.path.insert(0, str(root / "scripts"))
    import upload_post_state
    state = upload_post_state.GitState(root, REPOSITORY)
    return state.records


def owed(day: dt.date, released, records) -> dict:
    """What the run of `day` still owes. `released(date)` says whether that deck is on main and
    `records(edition_id)` returns its durable delivery claims."""
    out = {"day": day.isoformat(), "editions": [], "refused": False}
    for edition, catch_up in ((day, False), (day - dt.timedelta(days=1), True)):
        if not released(edition):
            continue
        claims = records(edition.isoformat())
        if catch_up and claims:
            continue   # the day before was delivered by its own run
        have = {c["identity"]["platform"] for c in claims}
        missing = [p for p in REQUIRED if p not in have]
        if missing:
            out["editions"].append({"edition": edition.isoformat(), "catch_up": catch_up,
                                    "missing": missing})
    if out["editions"]:
        out["refused"] = True
        parts = []
        for e in out["editions"]:
            what = "yesterday's released deck, never delivered" if e["catch_up"] else "tonight's released deck"
            parts.append(f"{e['edition']} ({what}) has no delivery claim on {', '.join(e['missing'])}")
        out["why"] = ("DECK DELIVERY OWED. " + "; ".join(parts) + ". Go to PHASE 19b now and deliver "
                      "it: the deck Reel to Instagram, Facebook and YouTube, the PDF to LinkedIn, the "
                      "photos to TikTok, and every other connected platform. If the Reel truly cannot "
                      "pass after its fix loop, the photo carousel goes to Instagram and Facebook the "
                      "same night. Time or room left is never a reason to skip it. The owner: \"We "
                      "don't skip days... ever.\"")
    return out


def check(day: dt.date | None = None, root: Path = ROOT) -> tuple[int, dict]:
    day = day or edition_date(root=root)
    try:
        res = owed(day, released_on_main(root), durable_records(root))
    except Exception as error:  # noqa: BLE001
        return UNREADABLE, {"day": day.isoformat(), "refused": True,
                            "why": f"deck delivery: the release or the delivery state could not be read "
                                   f"({str(error)[:200]}). A check that can't read can't vouch. Run "
                                   "`python3 scripts/deck_delivery.py owed` again and report its answer."}
    return (OWED if res["refused"] else 0), res


def self_test() -> int:
    fails: list[str] = []

    def ok(label: str, cond: bool) -> None:
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            fails.append(label)

    def claims(*platforms, state="SCHEDULED"):
        return [{"identity": {"platform": p}, "result": {"state": state}} for p in platforms]

    d15, d16, d17 = dt.date(2026, 12, 15), dt.date(2026, 12, 16), dt.date(2026, 12, 17)
    full = claims("instagram", "facebook", "linkedin", "tiktok", "x", "telegram", "pinterest")

    # December 15th, 2026, replayed: the deck merged and the run stopped after the draft.
    res = owed(d15, lambda d: d == d15, lambda e: [])
    ok("the December 15th run, merged and delivered nowhere, is refused",
       res["refused"] and res["editions"][0]["missing"] == list(REQUIRED) and "PHASE 19b" in res["why"])
    ok("the refusal names the skip excuse as no reason", "never a reason to skip" in res["why"])
    res = owed(d16, lambda d: d in (d15, d16), lambda e: full if e == "2026-12-16" else [])
    ok("the next night owes the December 15th deck as a catch up",
       res["refused"] and res["editions"] == [{"edition": "2026-12-15", "catch_up": True, "missing": list(REQUIRED)}])
    res = owed(d17, lambda d: d in (d15, d17), lambda e: full if e == "2026-12-17" else [])
    ok("two days back is never revived", not res["refused"])
    ok("a delivered night owes nothing",
       not owed(d16, lambda d: True, lambda e: full)["refused"])
    ok("no deck released means nothing owed (a held edition is reported elsewhere)",
       not owed(d16, lambda d: False, lambda e: [])["refused"])
    part = claims("instagram", "facebook", "linkedin")
    res = owed(d16, lambda d: d == d16, lambda e: part)
    ok("a night that reached only some platforms names the rest",
       res["refused"] and res["editions"][0]["missing"] == ["tiktok", "x"])
    ok("a claim that FAILED still counts as tried and reported",
       not owed(d16, lambda d: d == d16, lambda e: claims(*REQUIRED, state="FAILED"))["refused"])
    res = owed(d16, lambda d: True, lambda e: part if e == "2026-12-15" else full)
    ok("yesterday's deck that its own run delivered in part is left to Phase 20's coverage check",
       not res["refused"])

    import tempfile
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        code, res = check(d16, root)
        ok("a check that can't read refuses (exit 6)", code == UNREADABLE and res["refused"])
        (root / "out" / "paid").mkdir(parents=True)
        (root / "out" / "paid" / "RUN_ID").write_text("docket-2026-12-15\n")
        ok("the edition is the run's own docket id", edition_date(root=root) == d15)
    ok("an 11:02 PM Central run is that day's edition",
       edition_date(dt.datetime(2026, 12, 17, 5, 2, tzinfo=dt.timezone.utc), Path("/nonexistent")) == d16)
    ok("a run past midnight Central is the day before's edition",
       edition_date(dt.datetime(2026, 12, 17, 8, 0, tzinfo=dt.timezone.utc), Path("/nonexistent")) == d16)
    print(f"deck_delivery self-test: {'FAIL ' + str(len(fails)) if fails else 'all passed'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd")
    o = sub.add_parser("owed")
    o.add_argument("--date", help="the run's edition date (default: out/paid/RUN_ID, else Central today)")
    o.add_argument("--json", action="store_true")
    sub.add_parser("self-test")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test or a.cmd == "self-test":
        return self_test()
    if a.cmd == "owed":
        code, res = check(dt.date.fromisoformat(a.date) if a.date else None)
        if a.json:
            print(json.dumps(res))
        elif res["refused"]:
            print("::error::" + res["why"], file=sys.stderr)
        else:
            print(f"deck delivery: nothing owed for {res['day']}.")
        return code
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
