#!/usr/bin/env python3
"""tlo_text.py: keep the latest text of every AI bill, from the Legislature's own bulk FTP.

WHY. A plain-English summary has to be written from what the bill says, and its caption is one
line. This reads the bill's own text so the daily routine can write `ledger/bills/summaries.json`
from it. No summary is written here. This only fetches and stores text.

THE LAYOUT mirrors the bill histories `tlo_collect.py` already reads:

    bills/<session>/billtext/html/<kind>/<HB00001_HB00099>/<HB00001I.htm>

One file per version. The letter after the number is the version, in the order a bill moves
(I introduced, H House committee report, E engrossed, S Senate committee report, F enrolled). The
newest version present is the one kept. The range folder for each AI bill is taken from the
history file's own path in `ledger/bills/index.json`, so only the folders that hold AI bills are
listed, and a file is downloaded again only when its listing line changes.

STRUCK AND ADDED LANGUAGE IS KEPT VISIBLE. Texas bills amend existing law by striking words and
underlining new ones. A summary written from flat text would describe struck words as law, so
struck text is stored as [[-struck-]] and underlined text as {{+added+}}.

EXIT CODES, read by the workflow.
    0  read and written
    2  nothing usable read (FTP refused, no tracker ledger, or a layout this does not know).
       Nothing is written.
    1  a crash or a failed self-test

    tlo_text.py --self-test      offline
    tlo_text.py --collect        reads ftp.legis.state.tx.us
"""
from __future__ import annotations

import argparse
import datetime as _dt
import ftplib
import hashlib
import html
import html.parser
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tlo_collect as tlo  # noqa: E402

TEXT_DIR = tlo.LEDGER_DIR / "text"
VERSION_ORDER = "IHESF"
VERSION_WORDS = {"I": "introduced", "H": "House committee report", "E": "engrossed",
                 "S": "Senate committee report", "F": "enrolled"}
FILE_RE = re.compile(r"^([A-Z]+)0*(\d+)([A-Z])\.html?$", re.I)
MAX_CHARS = 400_000


class _Text(html.parser.HTMLParser):
    """Bill HTML to plain text, keeping struck and added language marked."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "head"):
            self.skip += 1
        elif tag in ("s", "strike", "del"):
            self.out.append("[[-")
        elif tag in ("u", "ins"):
            self.out.append("{{+")
        elif tag in ("p", "br", "div", "tr", "li", "h1", "h2", "h3"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "head"):
            self.skip = max(0, self.skip - 1)
        elif tag in ("s", "strike", "del"):
            self.out.append("-]]")
        elif tag in ("u", "ins"):
            self.out.append("+}}")
        elif tag in ("p", "div", "tr", "li"):
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def to_text(raw: bytes) -> str:
    p = _Text()
    p.feed(raw.decode("utf-8", errors="replace") if raw[:3] == b"\xef\xbb\xbf" or b"charset=utf-8" in raw[:2000].lower()
           else raw.decode("cp1252", errors="replace"))
    s = html.unescape("".join(p.out)).replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" *\n *", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    s = s.replace("[[--]]", "").replace("{{++}}", "")
    return s.strip()[:MAX_CHARS]


def text_folder(history_path: str) -> str | None:
    """bills/90R/billhistory/house_bills/HB00100_HB00199/HB 167.xml
    -> bills/90R/billtext/html/house_bills/HB00100_HB00199"""
    parts = history_path.split("/")
    if len(parts) < 5 or parts[2] != "billhistory":
        return None
    return "/".join(parts[:2] + ["billtext", "html"] + parts[3:-1])


def listed_on(token: str) -> str:
    """The date in a listing token ("2121 11-10-26  02:00AM" or "2048 Nov 10 09:15"), as ISO, or ""."""
    m = re.search(r"(\d\d)-(\d\d)-(\d\d)", token)
    return f"20{m.group(3)}-{m.group(1)}-{m.group(2)}" if m else ""


def newest(listing: list[tuple[str, bool, str]], prefix: str, number: int) -> tuple[str, str, str] | None:
    """(file name, version letter, listing token) of the newest version of one bill."""
    best = None
    for name, is_dir, token in listing:
        m = FILE_RE.match(name)
        if is_dir or not m or m.group(1).upper() != prefix or int(m.group(2)) != number:
            continue
        v = m.group(3).upper()
        rank = VERSION_ORDER.index(v) if v in VERSION_ORDER else -1
        if best is None or rank > best[0]:
            best = (rank, name, v, token)
    return best[1:] if best else None


def run(ftp, bills: dict, history_files: dict, stored: dict, now: str) -> tuple[dict, int, list[str]]:
    """Returns ({slug: record}, files read, problems). `stored` is {slug: record} already on disk."""
    folders: dict[str, list[str]] = {}
    for path, f in history_files.items():
        if f.get("slug") in bills:
            folder = text_folder(path)
            if folder:
                folders.setdefault(folder, []).append(f["slug"])
    out: dict = {}
    reads, problems = 0, []
    for folder, slugs in sorted(folders.items()):
        try:
            listing = tlo.parse_listing(ftp.list(folder))
        except ftplib.error_perm:
            problems.append(f"no text folder {folder}")
            continue
        for slug in sorted(slugs):
            b = bills[slug]
            prefix, num = b["number"].split()[0], int(b["number"].split()[1])
            hit = newest(listing, prefix, num)
            if not hit:
                problems.append(f"no text file for {b['number']} in {folder}")
                continue
            name, version, token = hit
            path = f"{folder}/{name}"
            old = stored.get(slug)
            if old and old.get("path") == path and old.get("token") == token:
                out[slug] = old
                continue
            text = to_text(ftp.get(path))
            reads += 1
            if len(text) < 80:
                problems.append(f"{b['number']} text too short to be a bill")
                continue
            out[slug] = {"slug": slug, "number": b["number"], "version": version,
                         "version_words": VERSION_WORDS.get(version, version),
                         "path": path, "source": tlo.ftp_url(path), "token": token,
                         "listed_on": listed_on(token),
                         "read_at": now, "sha256": hashlib.sha256(text.encode()).hexdigest(),
                         "text": text}
    return out, reads, problems


def load_stored() -> dict:
    out = {}
    if TEXT_DIR.is_dir():
        for p in TEXT_DIR.glob("*.json"):
            try:
                r = json.loads(p.read_text(encoding="utf-8"))
                out[r["slug"]] = r
            except (OSError, ValueError, KeyError):
                continue
    return out


# Every file under ledger/ carries a _spec envelope, and port_audit's schema gate fails any pull
# request while one does not. These files first shipped without it, so the envelope is set on
# every write rather than trusted from what was read back.
SPEC = {"version": 1, "writer": "scripts/bills/tlo_text.py",
        "note": "One AI bill's latest text as the Legislature published it. text is the bill as "
                "read, sha256 is of that text, and summaries.py writes from it."}


def write(records: dict) -> None:
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    for slug, r in records.items():
        body = {"_spec": SPEC, **{k: v for k, v in r.items() if k != "_spec"}}
        (TEXT_DIR / f"{slug}.json").write_text(json.dumps(body, indent=1, ensure_ascii=False) + "\n",
                                               encoding="utf-8")


# --------------------------------------------------------------------------- self-test
class FakeFtp:
    def __init__(self, tree: dict[str, dict[str, tuple[str, bytes]]]) -> None:
        self.tree, self.gets = tree, 0

    def list(self, path):
        if path not in self.tree:
            raise ftplib.error_perm("550 The system cannot find the path specified.")
        return [f"{stamp}  {len(body):>14} {name}" for name, (stamp, body) in sorted(self.tree[path].items())]

    def get(self, path):
        folder, name = path.rsplit("/", 1)
        self.gets += 1
        return self.tree[folder][name][1]


def self_test() -> int:
    bad = []

    def check(label, cond):
        print(("ok    " if cond else "FAIL  ") + label)
        if not cond:
            bad.append(label)

    body = (b"<html><head><style>p{}</style></head><body><p>AN ACT relating to artificial intelligence.</p>"
            b"<p>SECTION 1. A person may <s>not</s> <u>never</u> deploy a system&nbsp;that harms.</p>"
            b"<p>" + b"More words of the bill. " * 10 + b"</p></body></html>")
    folder = "bills/90R/billtext/html/house_bills/HB00100_HB00199"
    tree = {folder: {"HB00167I.htm": ("11-10-26  02:00AM", body),
                     "HB00167H.htm": ("02-10-27  02:00AM", body.replace(b"harms", b"harms anyone")),
                     "HB00168I.htm": ("11-10-26  02:00AM", body)}}
    bills = {"hb-167": {"number": "HB 167"}, "hb-199": {"number": "HB 199"}}
    hist = {"bills/90R/billhistory/house_bills/HB00100_HB00199/HB 167.xml": {"slug": "hb-167"},
            "bills/90R/billhistory/house_bills/HB00100_HB00199/HB 199.xml": {"slug": "hb-199"},
            "bills/90R/billhistory/house_bills/HB00100_HB00199/HB 168.xml": {"slug": None}}
    ftp = FakeFtp(tree)
    out, reads, problems = run(ftp, bills, hist, {}, "2026-12-01T13:00:00Z")
    r = out.get("hb-167") or {}
    check("the newest version is kept", r.get("version") == "H" and r.get("path", "").endswith("HB00167H.htm"))
    check("struck and added words stay marked", "[[-not-]]" in r.get("text", "") and "{{+never+}}" in r.get("text", ""))
    check("style and head are dropped", "p{}" not in r.get("text", ""))
    check("a non-breaking space reads as a space", "system that harms anyone" in r.get("text", ""))
    check("a bill with no text file is a problem, not a crash", any("HB 199" in p for p in problems))
    check("a bill outside the tracker is never read", "hb-168" not in out and reads == 1)
    _, reads2, _ = run(FakeFtp(tree), bills, hist, out, "2026-12-02T13:00:00Z")
    check("an unchanged listing costs no download", reads2 == 0)
    tree[folder]["HB00167E.htm"] = ("03-01-27  02:00AM", body)
    out3, reads3, _ = run(FakeFtp(tree), bills, hist, out, "2026-12-03T13:00:00Z")
    check("a new version is read again", reads3 == 1 and out3["hb-167"]["version"] == "E")
    check("the listing date is kept", out3["hb-167"]["listed_on"] == "2027-03-01")
    check("the history path maps to the text folder",
          text_folder("bills/90R/billhistory/senate_bills/SB00001_SB00099/SB 33.xml")
          == "bills/90R/billtext/html/senate_bills/SB00001_SB00099")
    print("tlo_text self-test: all passed" if not bad else f"tlo_text self-test: {len(bad)} failure(s)")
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
    doc, index = tlo._load(tlo.STATE_FILE), tlo._load(tlo.INDEX_FILE)
    bills, files = doc.get("bills") or {}, index.get("files") or {}
    if not bills or not files:
        print("tlo_text: no tracker ledger yet, nothing to read")
        return 2
    now = _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    try:
        ftp = tlo.Ftp()
        try:
            out, reads, problems = run(ftp, bills, files, load_stored(), now)
        finally:
            ftp.close()
    except (tlo.ShapeError, OSError, EOFError, ftplib.Error) as exc:
        print(f"tlo_text: read failed, nothing written: {exc}")
        return 2
    for p in problems[:20]:
        print(f"tlo_text: {p}")
    if not out:
        print("tlo_text: no bill text found; the layout may differ, nothing written")
        return 2
    write(out)
    print(f"tlo_text: {len(out)} of {len(bills)} AI bills have text, {reads} downloaded, {len(problems)} problem(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
