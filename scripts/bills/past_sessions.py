#!/usr/bin/env python3
"""past_sessions.py: keep the full record of past regular sessions, so a bill's odds rest on what
actually happened to bills before it.

WHY. The tracker gives each live bill a base-rate estimate (`odds.py`). A base rate is only as
honest as the record under it, so this keeps that record in the repository, one gzipped JSON line
per bill, copied from the Legislature's own bill history files at `ftp.legis.state.tx.us`. Anyone
can recount every figure on the site from these files.

    past_sessions.py --collect --session 89R      read every House and Senate bill of 89R
    past_sessions.py --self-test                   offline, against tests/fixtures/bills/tlo/

Only bills. Joint resolutions go to the voters, not the governor, so "became law" means something
else for them, and they are left out of the record and of every rate built on it.

THE SHAPE, one line per bill in `ledger/bills/past/<session>.jsonl.gz`:

    {"number": "HB 149", "caption": "...", "subjects": [...], "authors": [...],
     "coauthors": [...], "sponsors": [...], "companions": [...],
     "actions": [["H001", "2024-12-23", "Filed", ""], ...]}

Every value is the file's own text. Nothing is inferred here. Stages and outcomes are read from
these actions by `odds.py`, where the rules can be tested and changed without reading the FTP again.

EXIT CODES. 0 written. 2 read nothing usable, nothing written. 1 a crash or a failed self-test.
"""
from __future__ import annotations

import argparse
import ftplib
import gzip
import json
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tlo_collect as tlo  # noqa: E402

PAST_DIR = tlo.REPO_ROOT / "ledger" / "bills" / "past"
KINDS = ("house_bills", "senate_bills")


def record(xml_bytes: bytes, path: str) -> dict:
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise tlo.ShapeError(f"{path}: not XML ({exc})") from None
    if root.tag != "billhistory":
        raise tlo.ShapeError(f"{path}: root is <{root.tag}>, expected <billhistory>")
    number, _, _ = tlo.bill_number(root.get("bill") or Path(path).stem)
    actions = []
    for a in root.iter("action"):
        date, desc = a.findtext("date"), tlo._clean(a.findtext("description"))
        if not date or not desc:
            continue
        actions.append([tlo._clean(a.findtext("actionNumber")), tlo._iso(date), desc,
                        tlo._clean(a.findtext("comment"))])
    companions = []
    cnode = root.find("companions")
    for c in (list(cnode) if cnode is not None else []):
        txt = tlo._clean(c.text) or tlo._clean(c.get("bill"))
        if txt:
            companions.append(txt)
    return {"number": number,
            "caption": tlo._clean(root.findtext("caption")),
            "subjects": [tlo._clean(s.text) for s in root.iter("subject") if tlo._clean(s.text)],
            "authors": [n["name"] for n in tlo._names(root.findtext("authors"))],
            "coauthors": [n["name"] for n in tlo._names(root.findtext("coauthors"))],
            "sponsors": [n["name"] for n in tlo._names(root.findtext("sponsors"))],
            "companions": companions,
            "actions": actions}


TRIES = 6


def _patient(ftp, call, *args):
    """The Legislature's FTP drops long sessions now and then. Every listing and every file read
    gets a few tries on a fresh connection before the run gives up, so one stall does not cost a
    whole session's reading."""
    for attempt in range(TRIES):
        try:
            return call(*args)
        except (ftplib.error_temp, EOFError, OSError):
            if attempt == TRIES - 1:
                raise
            time.sleep(min(60, 5 * 2 ** attempt))
            try:
                ftp.reconnect()
            except (ftplib.Error, EOFError, OSError):
                pass


def collect(ftp, session: str, log=print) -> list[dict]:
    root = f"bills/{session}/billhistory"
    out: list[dict] = []
    for kind in KINDS:
        listing = _patient(ftp, lambda: ftp.list(f"{root}/{kind}"))
        ranges = [n for n, is_dir, _ in tlo.parse_listing(listing) if is_dir]
        for rng in sorted(ranges):
            listing = _patient(ftp, lambda: ftp.list(f"{root}/{kind}/{rng}"))
            names = [n for n, is_dir, _ in tlo.parse_listing(listing)
                     if not is_dir and n.lower().endswith(".xml")]
            for name in names:
                path = f"{root}/{kind}/{rng}/{name}"
                out.append(record(_patient(ftp, lambda: ftp.get(path)), path))
            log(f"{session} {kind}/{rng}: {len(out)} bills so far")
    if not out:
        raise tlo.ShapeError(f"no bill histories under {root}")
    out.sort(key=lambda r: (r["number"].split()[0], int(r["number"].split()[1])))
    return out


class Ftp(tlo.Ftp):
    def reconnect(self) -> None:
        self.close()
        tlo.Ftp.__init__(self)


def write(session: str, rows: list[dict]) -> Path:
    PAST_DIR.mkdir(parents=True, exist_ok=True)
    p = PAST_DIR / f"{session}.jsonl.gz"
    # mtime=0 so the same reading always makes the same bytes, and git sees no change.
    with gzip.GzipFile(p, "wb", mtime=0) as fh:
        for r in rows:
            fh.write((json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n").encode())
    return p


def load(session: str, base: Path = PAST_DIR) -> list[dict]:
    p = base / f"{session}.jsonl.gz"
    if not p.exists():
        return []
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def self_test() -> int:
    fails = 0

    def check(label, cond):
        nonlocal fails
        print(("ok    " if cond else "FAIL  ") + label)
        fails += 0 if cond else 1

    ftp = tlo.FixtureFtp(tlo.FIXTURE_DIR)
    rows = collect(ftp, "90R", log=lambda *_: None)
    check("reads House and Senate bills", {r["number"].split()[0] for r in rows} == {"HB", "SB"})
    check("keeps every action in order", all(r["actions"] and r["actions"][0][1] for r in rows))
    check("sorted by number", [r["number"] for r in rows] == sorted(
        (r["number"] for r in rows), key=lambda n: (n.split()[0], int(n.split()[1]))))
    try:
        record(b"<html/>", "x.xml")
        check("refuses a file that is not a bill history", False)
    except tlo.ShapeError:
        check("refuses a file that is not a bill history", True)
    print(f"past_sessions self-test: {'all passed' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--session")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not (a.collect and a.session):
        ap.error("--collect --session <tag>, or --self-test")
    try:
        ftp = Ftp()
        try:
            rows = collect(ftp, a.session)
        finally:
            ftp.close()
    except (tlo.ShapeError, ftplib.Error, OSError, EOFError) as exc:
        print(f"past_sessions: {exc}", file=sys.stderr)
        return 2
    p = write(a.session, rows)
    print(f"past_sessions: {len(rows)} bills of {a.session} written to {p.relative_to(tlo.REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
