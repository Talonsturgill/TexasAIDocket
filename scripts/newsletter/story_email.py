#!/usr/bin/env python3
"""story_email.py emails each new Texas AI Docket story to the email list.

ONE STORY, ONE EMAIL, AT MOST ONE A DAY. A story is a daily article, the same runs the site
publishes under /articles/<date>/, read through `load_runs` so the completion gate that decides
whether a deck shipped also decides whether it is mailed. Nothing here can email a run the
site did not publish.

IT WAITS FOR THE PAGE. The email links to the article, so the article has to be live first. The
story is mailed only once texasaidocket.com serves its page with its title on it. Until then this
exits cleanly and the next trigger tries again.

ONLY RECENT STORIES. A story qualifies on its own day and the day after, in Texas time. The list
is new, the key can be added late, and the backstop can go quiet for a day. None of those may
turn into a burst of old stories landing in subscribers' inboxes at once.

THE LEDGER IS CLAIMED BEFORE THE SEND. ledger/newsletter/sent.json records every story mailed.
The workflow pushes the claim to main and only then sends, so a push that fails after a send can
never mail the same story twice. A send that fails releases its claim. A missed email is a
nuisance. A duplicate to every subscriber is not recoverable.

NO KEY, NO SEND, NO FAILURE. The key is read from the BUTTONDOWN_API_KEY repository secret. While
it is missing this prints SKIP and exits 0, so the job stays green until the owner adds it.

  python3 scripts/newsletter/story_email.py --pick            prints the date to mail, or nothing
  python3 scripts/newsletter/story_email.py --claim DATE      writes DATE to the ledger
  python3 scripts/newsletter/story_email.py --release DATE    removes an unsent claim
  python3 scripts/newsletter/story_email.py --send DATE       sends DATE's story
  python3 scripts/newsletter/story_email.py --send DATE --dry-run
  python3 scripts/newsletter/story_email.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as _dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parents[2]
LEDGER = REPO / "ledger" / "newsletter" / "sent.json"
SITE_URL = "https://texasaidocket.com"
API = "https://api.buttondown.com/v1/emails"
# Pinned so a later default can never change what a send means. Buttondown's versioning page
# names 2026-11-10 as current. On this version an about_to_send email needs the confirmation
# header below on a key's first send.
API_VERSION = "2026-11-10"
TEXAS = ZoneInfo("America/Chicago")
WINDOW_DAYS = 1
SPEC = {"version": 1, "writer": "scripts/newsletter/story_email.py",
        "note": "Every story emailed to the Texas AI Docket list. date is the article's date, "
                "claimed before the send so no story is ever mailed twice."}
UA = "TexasAIDocket-newsletter/1.0 (+https://texasaidocket.com/subscribe/)"


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def today_texas() -> _dt.date:
    return _dt.datetime.now(TEXAS).date()


def runs() -> list:
    sys.path.insert(0, str(REPO / "scripts" / "site"))
    from site_context import load_runs  # noqa: E402  heavy, so only when needed
    return load_runs()


def load_ledger(path: Path = LEDGER) -> dict:
    if not path.exists():
        return {"_spec": SPEC, "sent": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    data.setdefault("sent", [])
    return data


def save_ledger(data: dict, path: Path = LEDGER) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = {"_spec": SPEC, "sent": data.get("sent", [])}
    path.write_text(json.dumps(body, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def pick(all_runs: list, ledger: dict, today: _dt.date) -> dict | None:
    """The one story due today, or None."""
    sent = ledger.get("sent", [])
    if any(s.get("sent_on") == today.isoformat() for s in sent):
        return None
    done = {s.get("date") for s in sent}
    oldest = today - _dt.timedelta(days=WINDOW_DAYS)
    due = []
    for r in all_runs:
        try:
            d = _dt.date.fromisoformat(str(r.get("date") or ""))
        except ValueError:
            continue
        if oldest <= d <= today and r["date"] not in done and r.get("title"):
            due.append(r)
    due.sort(key=lambda r: r["date"], reverse=True)
    return due[0] if due else None


def article_url(date: str) -> str:
    return f"{SITE_URL}/articles/{date}/"


def is_live(r: dict, fetch=None) -> bool:
    """True once the site serves the article page with the story's title on it."""
    def _fetch(url):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    try:
        status, body = (fetch or _fetch)(article_url(r["date"]))
    except (urllib.error.URLError, OSError):
        return False
    return status == 200 and (html.escape(r["title"]) in body or r["title"] in body)


# House style for our own words. Quoted material is exempt, as it is on the site.
_STYLE = re.compile(r"[;—–]|(?<![0-9]):(?![0-9]|//)")


_QUOTED = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')


def lint(texts: list[str]) -> None:
    for t in texts:
        hit = _STYLE.search(_QUOTED.sub("", t))
        if hit:
            fail(f"house style, {hit.group(0)!r} in {t[:80]!r}")


def slide_image(r: dict, index: int, docs: Path) -> str | None:
    """The published 540 wide image of slide `index`, the size the article page uses inline."""
    files = r.get("files") or []
    if index >= len(files):
        return None
    stem = Path(files[index]).stem
    found = sorted((docs / "media" / "articles" / r["date"]).glob(f"{stem}-540-*.webp"))
    return f"{SITE_URL}/media/articles/{r['date']}/{found[0].name}" if found else None


def compose(r: dict, docs: Path | None = None) -> tuple[str, str]:
    """Subject and HTML body. Every word of the story is the published article's own.

    The style check here covers the words this script adds and the subject line. The story's
    prose already passed the site's own house style check when the article was published, and
    it quotes statutes and signs whose punctuation is theirs, not ours.

    Each paragraph sits under its own slide, as it does on the article page, because the prose
    was written to the picture ("each pillar stands for a tax year"). The first picture is the
    share image, a PNG, so the top of the email renders in every client. The rest are the
    site's own WebP files, and a client that cannot show one shows the slide's caption instead.
    """
    docs = docs or (REPO / "docs")
    url = article_url(r["date"])
    own = [r["title"]]
    parts = ["<!-- buttondown-editor-mode: fancy -->"]

    def img(src: str, alt: str) -> str:
        return (f'<p><a href="{html.escape(url)}"><img src="{html.escape(src)}" alt="{html.escape(alt)}" '
                f'width="540" style="max-width:100%;height:auto;"></a></p>')

    slides = list(r.get("prose") or [])
    if not any(slides) and r.get("tease"):
        slides = [[{"quote": False, "text": r["tease"]}]]
    for i, slide in enumerate(slides):
        src = f"{SITE_URL}/og/article-{r['date']}.png" if i == 0 else slide_image(r, i, docs)
        if src:
            parts.append(img(src, f"{r['title']}, slide {i + 1}"))
        words = []
        for b in slide or []:
            text = " ".join(str((b or {}).get("text") or "").split())
            if not text:
                continue
            words.append(html.escape(text))
        if words:
            parts.append(f"<p>{' '.join(words)}</p>")
    cta = "Read the story with every source and claim checked"
    tail = "You are getting this because you joined the Texas AI Docket email list"
    own += [cta, tail]
    parts.append(f'<p><a href="{html.escape(url)}"><strong>{cta}</strong></a></p>')
    parts.append(f'<p style="font-size:13px;color:#666;">{tail} at '
                 f'<a href="{SITE_URL}/">texasaidocket.com</a>.</p>')
    lint(own)
    return r["title"], "\n".join(parts)


def send(subject: str, body: str, key: str, opener=None) -> str:
    req = urllib.request.Request(
        API, method="POST",
        data=json.dumps({"subject": subject, "body": body, "status": "about_to_send"}).encode(),
        headers={"Authorization": f"Token {key}",
                 "Content-Type": "application/json",
                 "X-API-Version": API_VERSION,
                 "X-Buttondown-Live-Dangerously": "true",
                 "User-Agent": UA})
    try:
        with (opener or urllib.request.urlopen)(req, timeout=60) as resp:
            if resp.status not in (200, 201):
                fail(f"Buttondown returned {resp.status}")
            data = json.loads(resp.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", "replace")[:300]
        fail(f"Buttondown returned {err.code} {detail}")
    return str(data.get("id") or "")



def api_get(path: str, key: str, opener=None) -> dict:
    """One read from the Buttondown API, or {} when it can't be read."""
    req = urllib.request.Request(
        "https://api.buttondown.com/v1/" + path,
        headers={"Authorization": f"Token {key}", "X-API-Version": API_VERSION,
                 "User-Agent": UA})
    try:
        with (opener or urllib.request.urlopen)(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8") or "{}")
    except (urllib.error.URLError, OSError, ValueError) as err:
        print(f"could not read {path.split('?')[0]}, {getattr(err, 'code', err)}")
        return {}


def report(key: str, opener=None) -> list[str]:
    """How many people are on the list, and how the last few emails did. Counts only, no addresses."""
    lines = []
    for kind, label in (("regular", "confirmed subscribers"),
                        ("unactivated", "waiting to confirm")):
        data = api_get(f"subscribers?type={kind}&page_size=1", key, opener)
        if "count" in data:
            lines.append(f"{label} {data['count']}")
    emails = api_get("emails?ordering=-publish_date&page_size=5", key, opener)
    for e in emails.get("results", [])[:5]:
        stats = api_get(f"emails/{e.get('id')}/analytics", key, opener) if e.get("id") else {}
        nums = " ".join(f"{k} {stats[k]}" for k in
                        ("recipients", "deliveries", "opens", "clicks", "unsubscriptions")
                        if k in stats)
        lines.append(f"{str(e.get('publish_date') or '')[:10]} {e.get('status')} "
                     f"{str(e.get('subject') or '')[:70]} | {nums or 'no stats yet'}")
    return lines

def find(date: str) -> dict:
    for r in runs():
        if r.get("date") == date:
            return r
    fail(f"no published story dated {date}")
    return {}


def main() -> None:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pick", action="store_true")
    g.add_argument("--claim")
    g.add_argument("--release")
    g.add_argument("--send")
    g.add_argument("--self-test", action="store_true")
    g.add_argument("--report", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if args.report:
        key = (os.environ.get("BUTTONDOWN_API_KEY") or "").strip()
        if not key:
            print("SKIP, no BUTTONDOWN_API_KEY secret yet")
            return
        for line in report(key):
            print(line)
        return
    today = today_texas()
    if args.pick:
        r = pick(runs(), load_ledger(), today)
        if not r:
            print("no new story to email", file=sys.stderr)
            return
        if not is_live(r):
            print(f"the {r['date']} story is not live on the site yet", file=sys.stderr)
            return
        print(r["date"])
        return
    if args.claim:
        led = load_ledger()
        if any(s.get("date") == args.claim for s in led["sent"]):
            fail(f"{args.claim} is already claimed")
        led["sent"].append({"date": args.claim, "title": find(args.claim)["title"],
                            "sent_on": today.isoformat()})
        save_ledger(led)
        return
    if args.release:
        led = load_ledger()
        led["sent"] = [s for s in led["sent"] if s.get("date") != args.release]
        save_ledger(led)
        return
    subject, body = compose(find(args.send))
    key = (os.environ.get("BUTTONDOWN_API_KEY") or "").strip()
    if args.dry_run:
        print(f"DRY RUN\nsubject {subject}\n---\n{body}")
        return
    if not key:
        print("SKIP, no BUTTONDOWN_API_KEY secret yet")
        return
    email_id = send(subject, body, key)
    print(f"sent {args.send} to the list, Buttondown email {email_id or 'created'}")


def self_test() -> None:
    import tempfile
    failures = []

    def check(label, cond):
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            failures.append(label)

    day = _dt.date(2026, 12, 2)
    rs = [{"date": "2026-12-02", "title": "Today's story", "prose": [[{"quote": False, "text": "One."}]]},
          {"date": "2026-12-01", "title": "Yesterday", "prose": []},
          {"date": "2026-11-29", "title": "Old", "prose": []}]
    check("picks today's story", (pick(rs, {"sent": []}, day) or {}).get("date") == "2026-12-02")
    check("falls back to yesterday when today is mailed",
          pick(rs, {"sent": [{"date": "2026-12-02", "sent_on": "2026-12-01"}]}, day)["date"] == "2026-12-01")
    check("never two in one day", pick(rs, {"sent": [{"date": "2026-12-01", "sent_on": "2026-12-02"}]}, day) is None)
    check("never an old story", pick(rs[2:], {"sent": []}, day) is None)
    check("never a story twice", pick(rs[:1], {"sent": [{"date": "2026-12-02", "sent_on": "x"}]}, day) is None)
    r = rs[0]
    check("live when the page carries the title", is_live(r, lambda u: (200, "<h1>Today&#x27;s story</h1>")))
    check("not live on a 404", not is_live(r, lambda u: (404, "")))
    check("not live without the title", not is_live(r, lambda u: (200, "<h1>Other</h1>")))
    subject, body = compose(r)
    check("subject is the title", subject == "Today's story")
    check("body is forced to HTML", body.startswith("<!-- buttondown-editor-mode: fancy -->"))
    check("body links the article", "https://texasaidocket.com/articles/2026-12-02/" in body)
    check("body carries the prose", "<p>One.</p>" in body)
    check("the first picture is the share PNG", "/og/article-2026-12-02.png" in body)
    quoted = {"date": "2026-12-02", "title": "Q", "prose": [[{"quote": False, "text": "Sec. 1. Use; transcription."}]]}
    try:
        compose(quoted)
        check("published prose is mailed as published", True)
    except SystemExit:
        check("published prose is mailed as published", False)
    bad = {"date": "2026-12-02", "title": "A title; with a semicolon", "prose": []}
    try:
        compose(bad)
        check("our own words are held to house style", False)
    except SystemExit:
        check("our own words are held to house style", True)
    check("a quotation inside our sentence keeps its own punctuation",
          _STYLE.search(_QUOTED.sub("", 'The sign reads "Red Zone: Restricted" today')) is None)
    check("clock times and links pass", _STYLE.search("at 10:30 see https://x.y") is None)
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "sent.json"
        save_ledger({"sent": [{"date": "2026-12-02"}]}, p)
        back = json.loads(p.read_text())
        check("ledger carries its spec", back.get("_spec") == SPEC and back["sent"][0]["date"] == "2026-12-02")

    class Resp:
        status = 201
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return b'{"id": "em_1"}'
    seen = {}
    def opener(req, timeout=0):
        seen.update(dict(req.header_items()), data=json.loads(req.data))
        return Resp()
    check("send returns the email id", send("S", "B", "k", opener) == "em_1")
    check("send queues it for every subscriber", seen["data"]["status"] == "about_to_send")
    check("send pins the API version", seen.get("X-api-version") == API_VERSION)
    check("send confirms a live send", seen.get("X-buttondown-live-dangerously") == "true")
    check("send uses the documented token header", seen.get("Authorization") == "Token k")

    pages = {
        "subscribers?type=regular&page_size=1": {"count": 3, "results": [{"email_address": "a@b.c"}]},
        "subscribers?type=unactivated&page_size=1": {"count": 1},
        "emails?ordering=-publish_date&page_size=5": {"results": [
            {"id": "em_1", "status": "sent", "publish_date": "2026-12-02T17:20:00Z", "subject": "TSMC"}]},
        "emails/em_1/analytics": {"recipients": 3, "deliveries": 3, "opens": 2, "clicks": 1},
    }
    class Page(Resp):
        def __init__(self, body): self.body = body
        def read(self): return json.dumps(self.body).encode()
    def reader(req, timeout=0):
        path = req.full_url.split("/v1/", 1)[1]
        if path not in pages:
            raise urllib.error.URLError("missing")
        return Page(pages[path])
    out = report("k", reader)
    check("report counts the list", out[:2] == ["confirmed subscribers 3", "waiting to confirm 1"])
    check("report reads each email's numbers",
          out[2] == "2026-12-02 sent TSMC | recipients 3 deliveries 3 opens 2 clicks 1")
    check("report never prints an address", "@" not in "\n".join(out))
    pages.pop("emails/em_1/analytics")
    check("report survives a missing read", report("k", reader)[2].endswith("no stats yet"))
    if failures:
        fail(f"{len(failures)} self-test check(s) failed")
    print("story_email self-test ok")


if __name__ == "__main__":
    main()
