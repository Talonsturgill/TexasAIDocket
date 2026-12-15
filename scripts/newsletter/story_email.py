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
TELEGRAM = "https://t.me/texas_ai_docket"
RUNS = REPO / "runs" / "carousel"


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


def slide_rows(date: str, runs_dir: Path | None = None) -> list[dict]:
    """Each slide's kicker, headline and body from the run's copy.json, in slide order.

    The deck's headlines carry its numbers ("72 Rubin GPUs and 36 Vera CPUs in one rack"), and the
    body under each one points back at them ("That is NVIDIA's count"). An email that prints only
    the bodies points at numbers the reader never sees, so the headlines travel with them."""
    path = (runs_dir or RUNS) / date / "copy.json"
    try:
        slides = json.loads(path.read_text(encoding="utf-8")).get("slides")
    except (OSError, ValueError):
        return []
    rows = list(slides.values()) if isinstance(slides, dict) else list(slides or [])
    out = []
    for i, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            continue
        out.append({"n": int(row.get("n") or i),
                    "kicker": " ".join(str(row.get("kicker") or "").split()),
                    "headline": " ".join(str(row.get("headline") or "").split()),
                    "body": " ".join(str(row.get("body") or "").split())})
    return sorted(out, key=lambda x: x["n"])


def caption_hook(date: str, runs_dir: Path | None = None) -> str:
    """The first line of the run's social caption, the line that already passed the caption checks."""
    try:
        text = json.loads(((runs_dir or RUNS) / date / "copy.json").read_text(encoding="utf-8")).get("caption")
    except (OSError, ValueError):
        return ""
    for line in str(text or "").split("\n"):
        line = " ".join(line.split())
        if line and not re.fullmatch(r"(?:#\w+\s*)+", line):
            return line
    return ""


def _squash(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def prose_by_slide(r: dict, rows: list[dict]) -> dict[int, list]:
    """Which slide each paragraph of the published prose came from.

    `load_runs` keeps only the slides that carry prose, so the paragraph list is shorter than the
    deck whenever a slide is a chart or a label. Each paragraph is matched back to the slide whose
    own words hold it. If any paragraph cannot be placed, the old order (paragraph i under slide
    i) is kept, because a wrong pairing is worse than none."""
    prose = list(r.get("prose") or [])
    keyed = {row["n"]: _squash(" ".join((row["headline"], row["body"]))) for row in rows}
    out: dict[int, list] = {}
    for block in prose:
        first = next((_squash(str((b or {}).get("text") or "")) for b in block or [] if (b or {}).get("text")), "")
        probe = first[:48]
        hit = next((n for n, words in keyed.items() if probe and probe in words and n not in out), None)
        if hit is None:
            return {i + 1: block for i, block in enumerate(prose)}
        out[hit] = block
    return out


def preheader(r: dict, runs_dir: Path | None = None) -> str:
    """The inbox preview line: the caption's hook, else the deck's tease, held to house style."""
    for text in (caption_hook(r["date"], runs_dir), r.get("tease") or ""):
        if text and not _STYLE.search(_QUOTED.sub("", text)) and len(text) <= 200:
            return text
    return ""


def related(r: dict) -> list:
    """The same three stories the article page links under "Keep reading"."""
    sys.path.insert(0, str(REPO / "scripts" / "site"))
    try:
        import related_stories  # noqa: E402
        from site_context import LEDGER as ITEMS, dk, load_runs  # noqa: E402
        return related_stories.pick_all(load_runs(), dk.load(ITEMS)).get(r["date"], [])
    except Exception as err:  # a missing list must never stop the story going out
        print(f"WARN: no related stories for {r['date']}, {err}", file=sys.stderr)
        return []


def compose(r: dict, docs: Path | None = None, more: list | None = None,
            runs_dir: Path | None = None) -> tuple[str, str]:
    """Subject and HTML body. Every word of the story is the published article's own.

    The style check here covers the words this script adds and the subject line. The story's
    prose already passed the site's own house style check when the article was published, and
    it quotes statutes and signs whose punctuation is theirs, not ours.

    Each paragraph sits under its own slide, as it does on the article page, because the prose
    was written to the picture ("each pillar stands for a tax year"). The first picture is the
    share image, a PNG, so the top of the email renders in every client. The rest are the
    site's own WebP files, and a client that cannot show one shows the slide's alt text instead.

    December 7th, 2026. Each slide's headline is printed above its paragraph and is the image's alt
    text with its kicker, so the email reads whole with images off. A hidden preheader carries the
    caption's hook into the inbox preview, and the footer points to the Telegram channel.
    """
    docs = docs or (REPO / "docs")
    url = article_url(r["date"])
    own = [r["title"]]
    parts = ["<!-- buttondown-editor-mode: fancy -->"]
    pre = preheader(r, runs_dir)
    if pre:
        parts.append('<div style="display:none;max-height:0;max-width:0;overflow:hidden;opacity:0;'
                     f'mso-hide:all;font-size:1px;line-height:1px;">{html.escape(pre)}</div>')

    def img(src: str, alt: str) -> str:
        return (f'<p><a href="{html.escape(url)}"><img src="{html.escape(src)}" alt="{html.escape(alt)}" '
                f'width="540" style="max-width:100%;height:auto;"></a></p>')

    rows = slide_rows(r["date"], runs_dir)
    if rows:
        placed = prose_by_slide(r, rows)
        slides = [(row, placed.get(row["n"]) or []) for row in rows]
    else:
        prose = list(r.get("prose") or [])
        if not any(prose) and r.get("tease"):
            prose = [[{"quote": False, "text": r["tease"]}]]
        slides = [(None, block) for block in prose]
    files = list(r.get("files") or [])
    for i, (row, slide) in enumerate(slides):
        index = i
        if row is not None:
            stem = f"slide-{row['n']:02d}"
            index = next((k for k, f in enumerate(files) if Path(f).stem == stem), None)
        if i == 0:
            src = f"{SITE_URL}/og/article-{r['date']}.png"
        else:
            src = slide_image(r, index, docs) if index is not None else None
        headline = (row or {}).get("headline") or ""
        kicker = (row or {}).get("kicker") or ""
        if src:
            alt = ". ".join(x.rstrip(".") for x in (kicker, headline) if x) or f"{r['title']}, slide {i + 1}"
            parts.append(img(src, alt))
        if headline:
            parts.append(f"<p><strong>{html.escape(headline)}</strong></p>")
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
    channel = "Get each new record the moment it lands on the Texas AI Docket channel on Telegram"
    own += [cta, tail, channel]
    parts.append(f'<p><a href="{html.escape(url)}"><strong>{cta}</strong></a></p>')
    more = [o for o in (more or []) if o.get("date") and o.get("title") and o["date"] != r["date"]][:3]
    if more:
        head = "Keep reading"
        own.append(head)
        links = "".join(f'<li><a href="{html.escape(article_url(o["date"]))}">{html.escape(o["title"])}</a></li>'
                        for o in more)
        parts.append(f"<p><strong>{head}</strong></p><ul>{links}</ul>")
    parts.append(f'<p><a href="{TELEGRAM}">{channel}</a></p>')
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
    story = find(args.send)
    subject, body = compose(story, more=related(story))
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
    global RUNS
    failures = []
    empty = tempfile.TemporaryDirectory()
    RUNS = Path(empty.name)   # the fixtures below never read a real run's copy.json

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
    check("no list when nothing is related", "Keep reading" not in body)
    _, body = compose(r, more=[rs[1], rs[2], r, {"date": "2026-11-20", "title": "Fourth"},
                               {"date": "2026-11-19", "title": "Fifth"}])
    check("keep reading links three other stories",
          body.count("<li>") == 3 and "/articles/2026-12-01/" in body and "<li><a href=\"https://texasaidocket.com/articles/2026-12-02/" not in body)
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

    # December 7th, 2026: headlines, alt text, preheader and the Telegram line.
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        run_dir = base / "runs" / "2026-12-02"
        run_dir.mkdir(parents=True)
        (run_dir / "copy.json").write_text(json.dumps({
            "caption": "As little as 14 days at a prepared site.\n\nMore words here.\n\n#Houston #Foxconn",
            "slides": {"S1": {"n": 1, "kicker": "Made in Houston", "headline": "Foxconn will build the boxes",
                              "body": "NVIDIA said so on December 1st."},
                       "S2": {"n": 2, "kicker": "The rack", "headline": "72 GPUs in one rack", "body": ""},
                       "S3": {"n": 3, "kicker": "Fort Worth", "headline": "500 jobs at Wistron",
                              "body": "Those jobs came first."}}}))
        media = base / "docs" / "media" / "articles" / "2026-12-02"
        media.mkdir(parents=True)
        for n in (2, 3):
            (media / f"slide-0{n}-540-abc.webp").write_bytes(b"x")
        run = {"date": "2026-12-02", "title": "Foxconn will build the boxes", "tease": "NVIDIA said so.",
               "files": ["slide-01.webp", "slide-02.webp", "slide-03.webp"],
               "prose": [[{"quote": False, "text": "NVIDIA said so on December 1st."}],
                         [{"quote": False, "text": "Those jobs came first."}]]}
        _, body = compose(run, docs=base / "docs", runs_dir=base / "runs")
        check("every slide headline is in the email", all(f"<strong>{h}</strong>" in body for h in
              ("Foxconn will build the boxes", "72 GPUs in one rack", "500 jobs at Wistron")))
        check("a paragraph sits under the headline it points at",
              body.index("500 jobs at Wistron") < body.index("Those jobs came first.")
              and body.index("72 GPUs in one rack") < body.index("500 jobs at Wistron"))
        check("alt text is the slide's kicker and headline, never a slide number",
              'alt="The rack. 72 GPUs in one rack"' in body and ", slide " not in body)
        check("each image is its own slide's file", body.index("slide-02-540") < body.index("72 GPUs")
              < body.index("slide-03-540") < body.index("500 jobs"))
        check("the preheader is the caption's hook, hidden, first",
              body.split("\n")[1].startswith('<div style="display:none')
              and "As little as 14 days at a prepared site.</div>" in body)
        check("the footer links the Telegram channel", f'<a href="{TELEGRAM}">' in body
              and "on Telegram" in body)
        bad = dict(run, date="2026-12-02")
        (run_dir / "copy.json").write_text(json.dumps({"caption": "Why it counts: a vote.", "slides": {}}))
        check("a preheader that breaks house style falls back to the tease",
              preheader(bad, base / "runs") == "NVIDIA said so.")
        moved = {"date": "2026-12-02", "prose": [[{"text": "Nowhere in the deck."}], [{"text": "Two."}]]}
        check("an unplaced paragraph keeps the old order",
              prose_by_slide(moved, [{"n": 1, "headline": "A", "body": "B"}]) == {1: moved["prose"][0],
                                                                                    2: moved["prose"][1]})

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
