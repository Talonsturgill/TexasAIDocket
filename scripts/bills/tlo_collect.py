#!/usr/bin/env python3
"""tlo_collect.py: read every Texas bill's history from the Legislature's own bulk FTP once a day.

WHY THE FTP AND NOT THE WEB PAGES. Texas Legislature Online's robots file disallows automated reads
of `/BillLookup/`, `/Reports/`, `/Search/` and `/TLODOCS/`, which is where bill status, history and
text live on the web, and `knowledge/shared/SOURCES_REGISTRY.md` holds this project to that. The
Legislature publishes the same record for download at `ftp.legis.state.tx.us`, which its own FAQ
names as the place for downloading bills. It needs no account and no key. `crawl_boundary`
is asked about every path before it is read, so a rule added to the registry later wins here.

THE LAYOUT, as the Legislature publishes it:

    bills/<session>/billhistory/<kind>/<HB00001_HB00099>/<HB 1.xml>

One XML file per bill. The reader lists each range folder, keeps the listing line of every file as
its change token in `ledger/bills/index.json`, and downloads a file only when it is new or its
listing changed. The first run reads every bill once; a normal day reads the handful that moved.

EVERY FACT IS THE LEGISLATURE'S. Caption, authors, sponsors, committees, subjects and every action
are copied from the bill's history file, word for word. Nothing is inferred except the AI
classification, which `ai_classify` makes from the caption and the subjects and says why.

EXIT CODES, read by the workflow.
    0  read and written
    2  read nothing usable (the FTP refused, a listing or file had a shape this parser does not
       know, or the session folder does not exist yet). Nothing is written.
    1  a crash or a failed self-test

    tlo_collect.py --self-test      offline, against tests/fixtures/bills/tlo/
    tlo_collect.py --collect        reads ftp.legis.state.tx.us
"""
from __future__ import annotations

import argparse
import datetime as _dt
import ftplib
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "shared"))
import ai_classify  # noqa: E402
import crawl_boundary  # noqa: E402

REPO_ROOT = HERE.parents[1]
LEDGER_DIR = REPO_ROOT / "ledger" / "bills"
STATE_FILE = LEDGER_DIR / "tx.json"
INDEX_FILE = LEDGER_DIR / "index.json"
CHANGES_FILE = LEDGER_DIR / "changes.jsonl"
MOVED_FILE = LEDGER_DIR / "moved.json"
FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "bills" / "tlo"

HOST = "ftp.legis.state.tx.us"
SESSION = os.environ.get("BILLS_SESSION", "90R")
# Bills and joint resolutions. Simple and concurrent resolutions congratulate, memorialise and
# name days; none has ever been an AI measure here, and they are a third of the files.
KINDS = ("house_bills", "senate_bills", "house_joint_resolutions", "senate_joint_resolutions")
MAX_READS = int(os.environ.get("BILLS_MAX_READS", "12000"))

HOUSE_PREFIX = ("HB", "HJR", "HCR", "HR")
TYPE_NAMES = {"HB": "House Bill", "SB": "Senate Bill", "HJR": "House Joint Resolution",
              "SJR": "Senate Joint Resolution"}


class ShapeError(RuntimeError):
    """The FTP answered with something this parser does not recognise. Never write on it."""


# --------------------------------------------------------------------------- the FTP
# A listing line in either of the two formats FTP servers use. The name is everything after the
# size, because bill files have a space in their name ("HB 1.xml").
DOS_LINE = re.compile(r"^(\d\d-\d\d-\d\d\s+\d\d:\d\d[AP]M)\s+(<DIR>|\d+)\s+(.+?)\s*$")
UNIX_LINE = re.compile(r"^([dl-])\S{9}\s+\d+\s+\S+\s+\S+\s+(\d+)\s+(\w{3}\s+\d+\s+[\d:]+)\s+(.+?)\s*$")


def parse_listing(lines: list[str]) -> list[tuple[str, bool, str]]:
    """[(name, is_dir, token)]. The token is the line's size and date, which change with the file."""
    out = []
    for raw in lines:
        if not raw.strip() or raw.startswith("total "):
            continue
        m = DOS_LINE.match(raw)
        if m:
            out.append((m.group(3), m.group(2) == "<DIR>", f"{m.group(2)} {m.group(1)}"))
            continue
        m = UNIX_LINE.match(raw)
        if m:
            out.append((m.group(4), m.group(1) == "d", f"{m.group(2)} {m.group(3)}"))
            continue
        raise ShapeError(f"unreadable listing line {raw!r}")
    return out


def ftp_url(path: str) -> str:
    return f"ftp://{HOST}/{urllib.parse.quote(path)}"


class Ftp:
    """The two operations the run needs, against the live server."""

    def __init__(self) -> None:
        self.conn = ftplib.FTP(HOST, timeout=60)
        self.conn.login()  # anonymous, which is how the Legislature publishes it

    def _check(self, path: str) -> None:
        why = crawl_boundary.forbidden(ftp_url(path))
        if why:
            raise ShapeError(f"the registry forbids {path}: {why}")

    def list(self, path: str) -> list[str]:
        self._check(path)
        lines: list[str] = []
        self.conn.retrlines(f"LIST {path}", lines.append)
        return lines

    def get(self, path: str) -> bytes:
        self._check(path)
        buf = bytearray()
        self.conn.retrbinary(f"RETR {path}", buf.extend)
        return bytes(buf)

    def close(self) -> None:
        try:
            self.conn.quit()
        except (ftplib.all_errors):
            pass


# --------------------------------------------------------------------------- parsing one bill
def bill_number(raw: str) -> tuple[str, str, int]:
    """'HB 1', 'HB00001' or '90(R) HB 1' -> ('HB 1', 'hb-1', 1)."""
    m = re.search(r"\b([HS](?:B|JR|CR|R))\s*0*(\d+)\s*$", str(raw or "").upper())
    if not m:
        raise ShapeError(f"unreadable bill number {raw!r}")
    prefix, n = m.group(1), int(m.group(2))
    return f"{prefix} {n}", f"{prefix.lower()}-{n}", n


def official_url(number: str, session_tag: str) -> str:
    """The bill's page at Texas Legislature Online. Linked for readers, never fetched."""
    prefix, n = number.split()
    return ("https://capitol.texas.gov/BillLookup/History.aspx?"
            + urllib.parse.urlencode({"LegSess": session_tag, "Bill": f"{prefix}{n}"}))


def _iso(us_date: str) -> str:
    """'11/10/2026' -> '2026-11-10'."""
    s = str(us_date or "").strip()
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if not m:
        raise ShapeError(f"unreadable date {s!r}")
    return _dt.date(int(m.group(3)), int(m.group(1)), int(m.group(2))).isoformat()


def _clean(s) -> str:
    return " ".join(str(s or "").split())


def _names(s) -> list[dict]:
    """The history file lists people as 'Capriglione | Hull'."""
    return [{"name": n} for n in (_clean(x) for x in str(s or "").split("|")) if n]


HEARING = re.compile(r"scheduled for public hearing", re.I)
ANY_DATE = re.compile(r"\b(\d{1,2}/\d{1,2}/\d{4})\b")
ANY_TIME = re.compile(r"\b(\d{1,2}:\d{2})\s*([AP])\.?M\.?", re.I)


def _hearing(action: dict) -> dict | None:
    """A hearing is an action that says it scheduled one AND names the day. An action that says
    'scheduled' without a date is history, not a hearing this page can put a date on."""
    text = f"{action['action']} {action.get('comment', '')}"
    if not HEARING.search(text):
        return None
    d = ANY_DATE.search(action.get("comment", "")) or ANY_DATE.search(action["action"])
    if not d:
        return None
    t = ANY_TIME.search(text)
    hhmm = ""
    if t:
        h, mnt = (int(x) for x in t.group(1).split(":"))
        h = h % 12 + (12 if t.group(2).upper() == "P" else 0)
        hhmm = f"{h:02d}:{mnt:02d}"
    return {"date": _iso(d.group(1)), "time": hhmm, "location": "", "description": action["action"]}


def parse_history(xml_bytes: bytes, session_tag: str, fetched_at: str, source_path: str) -> dict:
    """One bill history file in the shape the site reads. Every field traces to the file."""
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise ShapeError(f"{source_path}: not XML ({exc})") from None
    if root.tag != "billhistory":
        raise ShapeError(f"{source_path}: root is <{root.tag}>, expected <billhistory>")
    number, slug, _ = bill_number(root.get("bill") or Path(source_path).stem)
    caption = _clean(root.findtext("caption"))
    if not caption:
        raise ShapeError(f"{source_path}: no caption")
    prefix = number.split()[0]
    history = []
    for a in root.iter("action"):
        date, desc = a.findtext("date"), _clean(a.findtext("description"))
        if not date or not desc:
            continue
        code = _clean(a.findtext("actionNumber"))
        history.append({"date": _iso(date), "action": desc, "comment": _clean(a.findtext("comment")),
                        "chamber": {"H": "House", "S": "Senate", "E": "Executive"}.get(code[:1], ""),
                        "code": code})
    # The file lists actions in order; sorting on the date alone keeps same-day order stable.
    history.sort(key=lambda h: h["date"])
    hearings = sorted(filter(None, (_hearing(h) for h in history)), key=lambda h: (h["date"], h["time"]))
    committees = []
    cnode = root.find("committees")
    for c in (list(cnode) if cnode is not None else []):
        name = _clean(c.get("name"))
        if name:
            committees.append({"chamber": "House" if c.tag.lower() == "house" else "Senate",
                               "name": name, "status": _clean(c.get("status"))})
    subjects = [_clean(s.text) for s in root.iter("subject") if _clean(s.text)]
    last = history[-1] if history else {}
    return {
        "number": number, "slug": slug,
        "type": TYPE_NAMES.get(prefix, "Measure"),
        "chamber": "House" if prefix in HOUSE_PREFIX else "Senate",
        "caption": caption,
        "status": last.get("action") or "Filed",
        "status_date": last.get("date") or "",
        "last_action": last,
        "authors": _names(root.findtext("authors")),
        "coauthors": _names(root.findtext("coauthors")),
        "sponsors": _names(root.findtext("sponsors")),
        "cosponsors": _names(root.findtext("cosponsors")),
        "committee": committees[-1]["name"] if committees else "",
        "committees": committees,
        "history": history, "hearings": hearings,
        "subjects": subjects,
        "classification": ai_classify.classify(caption, "", subjects),
        "official_url": official_url(number, session_tag),
        "source": ftp_url(source_path),
        "last_update": _clean(root.get("lastUpdate")),
        "fetched_at": fetched_at,
    }


def next_hearing(b: dict, today: str) -> dict | None:
    return next((h for h in b.get("hearings") or [] if h["date"] >= today), None)


# --------------------------------------------------------------------------- the run
def what_moved(old: dict | None, new: dict) -> list[str]:
    if old is None:
        return ["filed"]
    out = []
    if (old.get("last_action") or {}) != (new.get("last_action") or {}):
        out.append("action")
    if old.get("committees") != new.get("committees"):
        out.append("committee")
    if [h["date"] for h in old.get("hearings") or []] != [h["date"] for h in new.get("hearings") or []]:
        out.append("hearing")
    if old.get("caption") != new.get("caption"):
        out.append("caption")
    return out


def run(ftp, today: str, now: str, state: dict, index: dict) -> tuple[dict, dict, list]:
    """One pass. `ftp` has .list(path) -> listing lines and .get(path) -> bytes, injected so the
    self-test runs offline. Returns (ledger, file index, moved)."""
    root = f"bills/{SESSION}/billhistory"
    old_bills = state.get("bills") or {}
    old_files = index.get("files") or {}
    files: dict = {}
    bills: dict = {}
    moved: list = []
    reads = 0
    for kind in KINDS:
        try:
            ranges = [n for n, is_dir, _ in parse_listing(ftp.list(f"{root}/{kind}")) if is_dir]
        except ftplib.error_perm:
            continue  # a kind with no bills filed yet has no folder
        for rng in sorted(ranges):
            for name, is_dir, token in parse_listing(ftp.list(f"{root}/{kind}/{rng}")):
                if is_dir or not name.lower().endswith(".xml"):
                    continue
                path = f"{root}/{kind}/{rng}/{name}"
                seen = old_files.get(path)
                if seen and seen["token"] == token:
                    files[path] = seen
                    if seen.get("slug") and seen["slug"] in old_bills:
                        bills[seen["slug"]] = old_bills[seen["slug"]]
                    continue
                if reads >= MAX_READS:
                    raise ShapeError(f"more than {MAX_READS} files changed in one day")
                reads += 1
                b = parse_history(ftp.get(path), SESSION, now, path)
                files[path] = {"token": token, "slug": b["slug"] if b["classification"]["ai"] else None}
                if not b["classification"]["ai"]:
                    continue
                bills[b["slug"]] = b
                why = what_moved(old_bills.get(b["slug"]), b)
                if why:
                    moved.append({"date": today, "slug": b["slug"], "number": b["number"],
                                  "moved": why, "last_action": b["last_action"]})
    if not files:
        raise ShapeError(f"no bill histories under {root}; the session folder may not exist yet")
    out = {"session": {"tag": SESSION, "name": session_name(SESSION)},
           "source": f"ftp://{HOST}/{root}/",
           "read_at": now, "bills_in_session": len(files), "files_read_today": reads,
           "bills": dict(sorted(bills.items()))}
    return out, {"session": SESSION, "files": dict(sorted(files.items()))}, moved


def session_name(tag: str) -> str:
    m = re.fullmatch(r"(\d+)R", tag)
    if not m:
        return f"Texas Legislature, session {tag}"
    n = int(m.group(1))
    suf = "th" if 11 <= n % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf} Legislature Regular Session"


SPECS = {
    "tx": "Every AI bill in the session, one record per bill, copied from the Legislature's bill "
          "history files on its bulk FTP. Rewritten in full on each reading.",
    "index": "Every bill history file in the session and its listing line, which is how a file is "
             "read again only when it changed. slug is set for the AI bills kept in tx.json.",
    "moved": "The AI bills that were filed or moved on this reading, for the daily routine to cover.",
}


def _spec(kind: str, today: str) -> dict:
    return {"version": 1, "generated": today, "source": f"ftp://{HOST}/bills/{SESSION}/billhistory/",
            "writer": "scripts/bills/tlo_collect.py", "note": SPECS[kind]}


def write(out: dict, index: dict, moved: list, today: str) -> None:
    LEDGER_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps({"_spec": _spec("tx", today), **out}, indent=1,
                                     ensure_ascii=False) + "\n", encoding="utf-8")
    INDEX_FILE.write_text(json.dumps({"_spec": _spec("index", today), **index}, indent=0,
                                     ensure_ascii=False) + "\n", encoding="utf-8")
    MOVED_FILE.write_text(json.dumps({"_spec": _spec("moved", today), "date": today, "moved": moved},
                                     indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if moved:
        with CHANGES_FILE.open("a", encoding="utf-8") as fh:
            for m in moved:
                fh.write(json.dumps(m, ensure_ascii=False, separators=(",", ":")) + "\n")


def _load(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# --------------------------------------------------------------------------- self-test
class FixtureFtp:
    """The fixture folder served the way the FTP serves it, in the DOS listing format."""

    def __init__(self, base: Path, stamp: str = "11-10-26  09:15AM") -> None:
        self.base, self.stamp, self.overrides = base, stamp, {}

    def list(self, path: str) -> list[str]:
        d = self.base / path
        if not d.is_dir():
            raise ftplib.error_perm("550 The system cannot find the path specified.")
        lines = []
        for p in sorted(d.iterdir()):
            stamp = self.overrides.get(str(p.relative_to(self.base)), self.stamp)
            size = "<DIR>" if p.is_dir() else str(p.stat().st_size)
            lines.append(f"{stamp}  {size:>14} {p.name}")
        return lines

    def get(self, path: str) -> bytes:
        return (self.base / path).read_bytes()


def self_test() -> int:
    bad = []

    def check(label, cond):
        print(("ok    " if cond else "FAIL  ") + label)
        if not cond:
            bad.append(label)

    ftp = FixtureFtp(FIXTURE_DIR)
    out, index, moved = run(ftp, "2026-11-30", "2026-11-30T13:00:00Z", {}, {})
    b = out["bills"]
    check("every history file is indexed", out["bills_in_session"] == 3)
    check("only the AI measures are kept", sorted(b) == ["hb-9001", "sb-9002"])
    hb = b.get("hb-9001") or {}
    check("authors and coauthors split on the bar",
          [p["name"] for p in hb.get("authors", [])] == ["Doe"]
          and [p["name"] for p in hb.get("coauthors", [])] == ["Roe", "Poe"])
    check("actions read in order with ISO dates",
          [h["date"] for h in hb.get("history", [])] == ["2026-11-10", "2026-11-20"])
    check("a dated hearing action becomes a hearing",
          next_hearing(hb, "2026-11-30") == {"date": "2027-02-10", "time": "08:00", "location": "",
                                             "description": hb["history"][-1]["action"]})
    check("the committee is read", hb.get("committee") == "Delivery of Government Efficiency")
    check("the official page is linked", "BillLookup/History.aspx" in hb.get("official_url", ""))
    check("the first run files both", sorted(m["slug"] for m in moved) == ["hb-9001", "sb-9002"])
    check("the session is named", out["session"]["name"] == "90th Legislature Regular Session")

    out2, index2, moved2 = run(ftp, "2026-12-01", "2026-12-01T13:00:00Z", out, index)
    check("an unchanged listing costs no reads", out2["files_read_today"] == 0 and not moved2)
    check("an unchanged day keeps every bill", sorted(out2["bills"]) == sorted(b))

    key = f"bills/{SESSION}/billhistory/house_bills/HB09001_HB09099/HB 9001.xml"
    ftp.overrides[key] = "12-01-26  10:00AM"
    out3, _, moved3 = run(ftp, "2026-12-01", "2026-12-01T13:00:00Z", out, index)
    check("a changed listing is read again", out3["files_read_today"] == 1)
    check("a re-read with no new action is not reported as moved", not moved3)

    hb_old = json.loads(json.dumps(hb))
    hb_old["last_action"] = hb_old["history"][0]
    check("a new action is reported", "action" in what_moved(hb_old, hb))

    for raw, why in ((b"<notbills/>", "a wrong root"), (b"<billhistory bill='90(R) HB 1'/>", "no caption"),
                     (b"not xml", "not XML")):
        try:
            parse_history(raw, "90R", "x", "x/HB 1.xml")
            check(f"{why} fails closed", False)
        except ShapeError:
            check(f"{why} fails closed", True)
    try:
        parse_listing(["something the parser has never seen"])
        check("an unknown listing line fails closed", False)
    except ShapeError:
        check("an unknown listing line fails closed", True)
    check("a unix listing line parses",
          parse_listing(["-rw-r--r--   1 ftp ftp   2048 Nov 10 09:15 HB 1.xml"])
          == [("HB 1.xml", False, "2048 Nov 10 09:15")])
    check("the boundary is consulted and finds no rule against the bulk FTP",
          crawl_boundary.forbidden(ftp_url(key)) is None)
    print("tlo_collect self-test: all passed" if not bad else f"tlo_collect self-test: {len(bad)} failure(s)")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--collect", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.collect:
        ap.error("--collect or --self-test")
    now = _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0)
    today = now.astimezone(ZoneInfo("America/Chicago")).date().isoformat()
    try:
        ftp = Ftp()
        try:
            out, index, moved = run(ftp, today, now.isoformat().replace("+00:00", "Z"),
                                    _load(STATE_FILE), _load(INDEX_FILE))
        finally:
            ftp.close()
    except (ShapeError, OSError, EOFError, ftplib.Error) as exc:
        print(f"tlo: read failed, nothing written: {exc}")
        return 2
    write(out, index, moved, today)
    print(f"tlo: {out['bills_in_session']} bill histories in {SESSION}, {len(out['bills'])} AI bills, "
          f"{out['files_read_today']} read, {len(moved)} moved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
