#!/usr/bin/env python3
"""Phase 20's checklist, decided in code. The session reads one short report and digs only where it says.

WHY THIS EXISTS (2026-12-17). Phase 20 ("NIGHTLY CHECK AND FIX") ran as an agent on December 17th
with 78 tool calls, reading Upload-Post history, the schedule, workflow runs and live pages item by
item, each call carrying about 100K tokens of the night's context. Most of that checklist is
mechanical: did each post land near its slot, did anything fail or stick, is X under its live cap,
are the Reels 40 to 80 seconds, did a track repeat, do the captions follow the coded rules. This
script reads everything once, through the repository's own helpers, and decides each item.

    python3 scripts/nightly_check.py --since 2026-12-16T04:00:00Z [--reel <edition-scratch>/deck_reel.mp4] [--json out.json]
    python3 scripts/nightly_check.py --self-test        # the decision logic on fixtures, no network

THE REPORT. One line per checklist item, under 2000 characters in all:
    OK          code read it and it holds
    FLAG        code read it and it does not hold, with the evidence (post, platform, time, error).
                A read that failed is FLAG "could not read", never OK: a check that can't read can't vouch.
    NEEDS EYES  code cannot decide it (how a Reel looks or sounds, a mailbox, a DM log). The line names
                the post or file to look at. Never guessed.
Exit 0 when every line is OK, 3 when any line is FLAG or NEEDS EYES, 2 when the check itself broke.

Read only. Network reads go through scripts/upload_post_rest.py (`read`), the durable delivery state
(upload_post_state.GitState), scripts/shared/livecheck.py (`get`), deck_delivery.released_on_main and
`gh api` for workflow runs. Nothing here posts, edits, deletes, queues or pushes. The caption audit
runs without --fix; the session runs the --fix audit only when the caption line is FLAG.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date as Date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (HERE, HERE / "shared", HERE / "velocity"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import music_rotation  # noqa: E402
import post_windows  # noqa: E402
import story_guard  # noqa: E402

REPOSITORY = "Talonsturgill/TexasAIDocket"
PROFILE = post_windows.PROFILE
TEXAS_LINKEDIN = "78748279"
PLATFORMS = story_guard.PLATFORMS              # every Texas platform; Threads is not one (owner, Dec 5)
DECK_REEL_PLATFORMS = ("instagram", "facebook", "youtube")
ROUNDUP_PLATFORMS = ("instagram", "facebook", "youtube", "bluesky", "linkedin", "tiktok", "telegram", "x")
VELOCITY_VIDEO = ("linkedin", "facebook", "instagram", "tiktok", "youtube")
VELOCITY_ART = ("x", "bluesky", "telegram")
VELOCITY_PIN = ("pinterest",)
SLOT_MINUTES = 30            # "published within about 30 minutes of its slot"
SLOT_SLACK = 5
REEL_SECONDS = (40, 80)
X_CAP = post_windows.X_ROLLING_CAP
FEDERAL_WINDOW = "2027-01-19"   # the federal comment window the "Open now" panel must show while open
IMAGE_TYPES = {"photo", "photos", "image", "images", "carousel"}
VIDEO_TYPES = {"video", "reel", "reels", "short", "shorts"}
# Velocity credits Broke For Free and Loyalty Freak Music from December 19th, 2026 (assets/velocity/tracks.json).
CREDIT = re.compile(r"[\u201c\"]([^\u201d\"\n]{2,60})[\u201d\"]\s*by\s+(?:Kevin MacLeod|Broke For Free|Loyalty Freak Music)", re.I)
COPYRIGHT = re.compile(r"copyright|rights manager|muted|audio removed|content id", re.I)
DECK_EDITION = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VELOCITY_EDITION = re.compile(r"^velocity-(\d{4}-\d{2}-\d{2})-(\d)$")
WEEKLY_EDITION = re.compile(r"^weekly-(\d{4}-\d{2}-\d{2})$")
LINE_EVIDENCE = 150
REPORT_LIMIT = 2000


# ---------------------------------------------------------------- small helpers

def parse(value):
    return post_windows.parse(value) if isinstance(value, str) else None


def central(moment: datetime) -> datetime:
    return post_windows.to_local(moment.astimezone(timezone.utc))


def hhmm(moment) -> str:
    return central(moment).strftime("%m-%d %H:%M CT") if moment else "?"


def short_id(value) -> str:
    return str(value or "?")[:12]


def media(row) -> str:
    return str(row.get("media_type") or "").lower()


def is_video(row) -> bool:
    return media(row) in VIDEO_TYPES


def caption(row) -> str:
    return str(row.get("post_caption") or row.get("post_title") or "")


def credit_title(text: str):
    m = CREDIT.search(text or "")
    return m.group(1).strip() if m else None


def track_ids() -> dict:
    """Credit title (lower case) -> track id, from both Texas libraries."""
    out = {}
    for rel in ("assets/reel/music.json", "assets/velocity/tracks.json"):
        try:
            for t in json.loads((ROOT / rel).read_text(encoding="utf-8")).get("tracks", []):
                if t.get("title") and t.get("id"):
                    out[t["title"].lower()] = t["id"]
        except (OSError, ValueError):
            continue
    return out


def local_library() -> set:
    try:
        return {t["id"] for t in json.loads((ROOT / "assets/reel/music.json").read_text())["tracks"]}
    except (OSError, ValueError, KeyError):
        return set()


def is_story_row(row) -> bool:
    url = str(row.get("post_url") or "")
    return "/stories/" in url


class Line:
    def __init__(self, key, name):
        self.key, self.name = key, name
        self.flags, self.eyes, self.notes = [], [], []

    def flag(self, text):
        self.flags.append(text)

    def eye(self, text):
        self.eyes.append(text)

    def note(self, text):
        self.notes.append(text)

    @property
    def status(self):
        return "FLAG" if self.flags else "NEEDS EYES" if self.eyes else "OK"

    def text(self, limit=LINE_EVIDENCE):
        body = "; ".join(self.flags + (["eyes: " + "; ".join(self.eyes)] if self.flags and self.eyes else [])
                         ) if self.flags else "; ".join(self.eyes) if self.eyes else "; ".join(self.notes)
        body = " ".join(body.split())
        if len(body) > limit:
            body = body[:limit - 3] + "..."
        return f"{self.key} {self.name}: {self.status}" + (f" {body}" if body else "")

    def as_dict(self):
        return {"key": self.key, "name": self.name, "status": self.status, "flags": self.flags,
                "eyes": self.eyes, "notes": self.notes}


# ---------------------------------------------------------------- the decision, pure

def prepare(d: dict) -> dict:
    """Derived views of the raw reads. Every list is None when its read failed."""
    since, now = d["since"], d["now"]
    hist = d.get("history")
    recs = d.get("records")
    by_id = {}
    if recs is not None:
        for r in recs:
            res = r.get("result") or {}
            for k in ("request_id", "job_id"):
                if res.get(k):
                    by_id[res[k]] = r
    texas = None
    if hist is not None:
        texas = []
        for row in hist:
            if not isinstance(row, dict) or row.get("profile_username") not in (None, PROFILE):
                continue
            at = parse(row.get("upload_timestamp"))
            if at is None:
                continue
            rec = by_id.get(row.get("request_id")) or by_id.get(row.get("job_id"))
            if (row.get("platform") == "linkedin" and rec is None
                    and TEXAS_LINKEDIN not in str(row.get("target_linkedin_page_id") or "")):
                continue  # the owner's personal LinkedIn shares the profile
            texas.append(dict(row, _at=at, _rec=rec))
        texas.sort(key=lambda r: r["_at"])
    window = None if texas is None else [r for r in texas if since <= r["_at"] <= now]
    return {"texas": texas, "window": window, "by_id": by_id}


def edition_of(row):
    rec = row.get("_rec")
    return (rec or {}).get("identity", {}).get("edition_id") if rec else None


def lane_of(row):
    """deck | velocity | roundup | alert | operator | film | oneoff."""
    e = edition_of(row)
    if e:
        if DECK_EDITION.match(e) or re.match(r"^\d{4}-\d{2}-\d{2}-", e):
            return "deck"
        if e.startswith("velocity-"):
            return "velocity"
        if e.startswith("weekly-"):
            return "roundup"
        if e.startswith("alert-"):
            return "alert"
        return "operator"
    client = str(row.get("client") or "")
    return "film" if client in ("", "None", "curl") else "oneoff"


def lyria_expected(row) -> bool:
    """Whether this post's lane had a Lyria turn (no credit owed) on its date."""
    lane, e = lane_of(row), edition_of(row) or ""
    try:
        if lane == "deck":
            return music_rotation.lyria_turn("deck", e[:10])
        if lane == "velocity":
            m = VELOCITY_EDITION.match(e)
            return bool(m) and music_rotation.lyria_turn("velocity", m.group(1), int(m.group(2)))
        if lane == "roundup":
            m = WEEKLY_EDITION.match(e)
            return bool(m) and music_rotation.lyria_turn("roundup", m.group(1))
        if lane == "film":
            day = central(row["_at"]).date()
            return any(music_rotation.lyria_turn("film", day - timedelta(days=k)) for k in (0, 1))
    except (ValueError, TypeError):
        return False
    return False


def unread(line, what, err=None):
    line.flag(f"could not read {what}" + (f" ({str(err)[:60]})" if err else ""))


def check_film(d, v):
    line = Line("1", "film")
    if v["window"] is None or d.get("records") is None:
        unread(line, "Upload-Post history" if v["window"] is None else "delivery state", d.get("errors", {}).get("history"))
        return line
    film = [r for r in v["window"] if lane_of(r) == "film" and r.get("platform") != "threads"]
    if not [r for r in film if is_video(r)]:
        line.flag("no film video in the window")
        return line
    failed = [r for r in film if r.get("success") is False]
    for r in failed:
        line.flag(f"{r.get('platform')} failed {hhmm(r['_at'])} {r.get('error_code') or r.get('error_message') or ''}".strip())
    landed = {r.get("platform") for r in film if r.get("success") is not False}
    missing = [p for p in PLATFORMS if p not in landed]
    if missing:
        line.flag("film missing on " + ",".join(missing))
    noq = []
    for r in film:
        if r.get("success") is False or not caption(r).strip():
            continue
        lines = [x for x in caption(r).split("\n") if x.strip() and not story_guard.MUSIC_LINE.search(x)
                 and not x.strip().startswith("#") and "texasaidocket" not in x.lower()]
        if not lines or "?" not in " ".join(lines[-2:]):
            noq.append(r.get("platform"))
    if noq:
        line.flag("no closing viewer question on " + ",".join(sorted(set(noq))))
    show = next((r for r in film if is_video(r) and r.get("platform") in ("instagram", "youtube") and r.get("post_url")), None)
    line.eye("art direction, watch " + (show["post_url"] if show else "the film's Instagram post"))
    line.note(f"{len(film)} film posts")
    return line


def check_deck_reels(d, v):
    line = Line("2", "deck Reels")
    if v["window"] is None or d.get("records") is None:
        unread(line, "Upload-Post history" if v["window"] is None else "delivery state")
        return line
    reels = [r for r in v["window"] if lane_of(r) == "deck" and r.get("platform") in DECK_REEL_PLATFORMS]
    if not reels:
        line.flag("no deck post on Instagram, Facebook or YouTube in the window")
        return line
    have = {r["platform"] for r in reels if is_video(r) and r.get("success") is not False}
    for p in DECK_REEL_PLATFORMS:
        if p not in have:
            line.flag(f"no deck Reel on {p}")
    for r in reels:
        if not is_video(r) or r.get("success") is False:
            continue
        dur = (r.get("prevalidation_metadata") or {}).get("duration")
        if isinstance(dur, (int, float)):
            if not REEL_SECONDS[0] <= dur <= REEL_SECONDS[1]:
                line.flag(f"{r['platform']} Reel {dur:.0f}s, outside 40 to 80 ({short_id(r.get('request_id'))})")
        else:
            line.eye(f"{r['platform']} Reel length not in history, {r.get('post_url') or short_id(r.get('request_id'))}")
        if not lyria_expected(r) and not credit_title(caption(r)):
            line.flag(f"{r['platform']} Reel on a library turn carries no music credit ({short_id(r.get('request_id'))})")
    show = next((r for r in reels if r.get("platform") == "instagram" and is_video(r) and r.get("post_url")), None)
    line.eye("voice over ducked music, headline size, end credit card: " + (show["post_url"] if show else "the Instagram deck Reel"))
    return line


def check_scheduling(d, v):
    line = Line("3", "scheduling")
    now, since = d["now"], d["since"]
    if v["texas"] is None or d.get("records") is None or d.get("schedule") is None:
        what = "Upload-Post history" if v["texas"] is None else "delivery state" if d.get("records") is None else "schedule"
        unread(line, what)
        return line
    landed = {}
    for r in v["texas"]:
        for k in ("request_id", "job_id"):
            if r.get(k):
                landed.setdefault(r[k], r)
    pending_ids = set()
    for job in (d["schedule"].get("scheduled_posts") or []) if isinstance(d["schedule"], dict) else []:
        if not isinstance(job, dict) or job.get("profile_username") not in (None, PROFILE):
            continue
        at = parse(job.get("scheduled_date"))
        for k in ("job_id", "request_id", "id"):
            if job.get(k):
                pending_ids.add(job[k])
        if at is not None and at < now - timedelta(minutes=SLOT_MINUTES):
            plats = job.get("platforms") or job.get("platform") or []
            plats = [plats] if isinstance(plats, str) else plats
            line.flag(f"stuck: {','.join(plats)} due {hhmm(at)} still pending ({short_id(job.get('job_id') or job.get('id'))})")
    checked = 0
    for rec in d["records"]:
        res = rec.get("result") or {}
        ident = rec.get("identity") or {}
        slot = parse(res.get("scheduled_for")) or parse(res.get("provider_scheduled_date"))
        started = parse(rec.get("started_at"))
        when = slot or started
        if when is None or not since <= when <= now or ident.get("platform") == "threads":
            continue
        if res.get("state") in ("FAILED", "BLOCKED"):
            line.flag(f"{ident.get('platform')} {ident.get('edition_id')} {res.get('state')} {res.get('error_code') or ''}".strip())
            continue
        if slot is None or slot > now - timedelta(minutes=SLOT_MINUTES):
            continue
        checked += 1
        row = landed.get(res.get("request_id")) or landed.get(res.get("job_id"))
        if row is None:
            if res.get("job_id") in pending_ids or res.get("request_id") in pending_ids:
                continue  # already listed as stuck from the schedule
            line.flag(f"{ident.get('platform')} {ident.get('edition_id')} due {hhmm(slot)} not in history")
            continue
        late = (row["_at"] - slot).total_seconds() / 60
        if late > SLOT_MINUTES + SLOT_SLACK:
            line.flag(f"{ident.get('platform')} {ident.get('edition_id')} {late:.0f} min late (slot {hhmm(slot)})")
    for r in v["window"]:
        if r.get("success") is False and r.get("platform") != "threads":
            line.flag(f"failed {r.get('platform')} {hhmm(r['_at'])} {r.get('error_code') or r.get('error_message') or ''} "
                      f"({short_id(r.get('request_id'))})".strip())
    line.note(f"{checked} slots checked, {len(v['window'])} posts")
    return line


def check_x(d, v):
    line = Line("4", "X")
    if v["texas"] is None:
        unread(line, "Upload-Post history")
        return line
    now = d["now"]
    day = [r for r in v["texas"] if r.get("platform") == "x" and now - timedelta(hours=24) < r["_at"] <= now]
    if len(day) > X_CAP:
        line.flag(f"{len(day)} X attempts in the last 24 hours, cap {X_CAP}")
    for r in day:
        if r.get("success") is False:
            line.flag(f"X failed {hhmm(r['_at'])} {r.get('error_code') or r.get('error_message') or ''}".strip())
    seen = {}
    for r in day:
        if r.get("success") is False:
            continue
        first = " ".join(caption(r).strip().split("\n", 1)[0].lower().split())
        if first and first in seen:
            line.flag(f"X duplicate at {hhmm(seen[first])} and {hhmm(r['_at'])}: {first[:40]}")
        seen.setdefault(first, r["_at"])
    line.note(f"{len(day)} of {X_CAP} by the live count")
    return line


def check_small_platforms(d, v):
    line = Line("5", "Bluesky Pinterest Telegram")
    if v["window"] is None:
        unread(line, "Upload-Post history")
        return line
    for p in ("bluesky", "pinterest", "telegram"):
        ok = [r for r in v["window"] if r.get("platform") == p and r.get("success") is not False]
        if not ok:
            line.flag(f"nothing landed on {p}")
    tg = [r for r in v["window"] if r.get("platform") == "telegram" and r.get("success") is not False]
    nolink = [r for r in tg if "texasaidocket.com" not in caption(r).lower() and "texas ai docket" not in caption(r).lower()]
    for r in nolink[:2]:
        line.flag(f"Telegram post {hhmm(r['_at'])} carries no story link")
    nobold = [r for r in tg if "<b>" not in caption(r) and r not in nolink]
    if nobold:
        line.eye(f"bold headline not visible in history text for {len(nobold)} Telegram post(s), open "
                 + (nobold[0].get("post_url") or short_id(nobold[0].get("request_id"))))
    pins = [r for r in v["window"] if r.get("platform") == "pinterest" and r.get("success") is not False]
    unknown = []
    for r in pins:
        link = r.get("pinterest_link") or r.get("link")
        if link is None:
            unknown.append(r)
        elif "texasaidocket.com" not in str(link):
            line.flag(f"pin {hhmm(r['_at'])} links to {str(link)[:40]}")
    if unknown:
        line.eye(f"{len(unknown)} pin link(s) not in history, open " + (unknown[0].get("post_url") or short_id(unknown[0].get("request_id"))))
    return line


def check_bills(d, v):
    line = Line("6", "BILLS")
    if v["window"] is None or d.get("records") is None:
        unread(line, "Upload-Post history" if v["window"] is None else "delivery state")
        return line
    import upload_post_rest
    n = 0
    for r in v["window"]:
        rec = r.get("_rec")
        if (not rec or r.get("platform") != "instagram" or r.get("success") is False
                or (rec.get("identity") or {}).get("placement") != "feed"):
            continue
        started = parse(rec.get("started_at")) or r["_at"]
        due = upload_post_rest.bills_ask(central(started).date()) is not None
        has = bool(re.search(r"\bBILLS\b", caption(r)))
        n += 1
        if due and not has:
            line.flag(f"Instagram {edition_of(r)} on a BILLS day has no BILLS ask")
        if has and not due:
            line.flag(f"Instagram {edition_of(r)} carries the BILLS ask off its day")
    line.eye("BILLS auto-DM rule active and every BILLS comment DMed (Upload-Post list_autodm_rules, get_autodm_logs)")
    line.note(f"{n} Instagram feed posts")
    return line


def check_roundup(d, v):
    line = Line("7", "weekly roundup")
    if d.get("records") is None or v["window"] is None:
        unread(line, "delivery state" if d.get("records") is None else "Upload-Post history")
        return line
    today = central(d["now"] - timedelta(hours=4)).date()
    friday = music_rotation.week_friday(today)
    eid = "weekly-" + friday.isoformat()
    claims = [r for r in d["records"] if (r.get("identity") or {}).get("edition_id") == eid]
    if not claims:
        if today.weekday() == 6:  # Sunday: the catch up is over
            line.flag(f"{eid} has no delivery claim and the weekend catch up ends today")
        else:
            line.note("not due" if today.weekday() not in (4, 5) else f"{eid} not posted yet, catch up allowed")
        return line
    have = {(c.get("identity") or {}).get("platform") for c in claims}
    missing = [p for p in ROUNDUP_PLATFORMS if p not in have]
    if missing:
        line.flag(f"{eid} missing on " + ",".join(missing))
    for c in claims:
        res = c.get("result") or {}
        if res.get("state") in ("FAILED", "BLOCKED"):
            line.flag(f"{eid} {c['identity'].get('platform')} {res['state']}")
    for r in v["window"]:
        if edition_of(r) == eid and r.get("success") is False:
            line.flag(f"{eid} {r.get('platform')} failed {r.get('error_code') or ''}".strip())
    show = next((r for r in v["window"] if edition_of(r) == eid and r.get("platform") == "instagram"), None)
    line.eye("three to five sourced moves, " + ((show or {}).get("post_url") or eid + " Instagram post"))
    return line


def check_coverage_record(d, v):
    line = Line("8", "coverage record")
    status = d.get("live_status")
    today = central(d["now"] - timedelta(hours=4)).date().isoformat()
    if not isinstance(status, dict):
        unread(line, "live status.json", d.get("errors", {}).get("live_status"))
    elif status.get("built") != today:
        line.flag(f"live status.json built {status.get('built')}, today is {today}")
    line.eye("no covered lead presented as new, today's admitted items in ledger/docket.json")
    return line


OPEN_LIST = re.compile(r'<ol class="open-now-list">(.*?)</ol>', re.S)
DATETIME = re.compile(r'<time datetime="(\d{4}-\d{2}-\d{2})"')


def check_open_now(d, v):
    line = Line("9", "Open now panel")
    html = d.get("live_home")
    today = central(d["now"]).date().isoformat()
    if not isinstance(html, str):
        unread(line, "live homepage", d.get("errors", {}).get("live_home"))
        return line
    m = OPEN_LIST.search(html)
    if not m:
        line.flag("live homepage has no open-now list")
        return line
    dates = DATETIME.findall(m.group(1))
    if not dates:
        line.flag("open-now list is empty")
    past = [x for x in dates if x < today]
    if past:
        line.flag("closed deadlines shown: " + ",".join(past))
    if today <= FEDERAL_WINDOW and FEDERAL_WINDOW not in dates:
        line.flag(f"the federal window to {FEDERAL_WINDOW} is not shown")
    line.note(f"{len(dates)} deadlines, all open")
    return line


def check_views(d, v):
    line = Line("10", "view tracker")
    views = d.get("views")
    if not isinstance(views, dict):
        unread(line, "out/views")
        return line
    age = views.get("scorecard_age_h")
    if age is None:
        line.flag("out/views/scorecard.json missing")
    elif age > 26:
        line.flag(f"scorecard is {age:.0f} h old")
    if views.get("confidence") in (None, "none"):
        line.flag(f"directive confidence {views.get('confidence')}, so it holds no real per-post views")
    line.eye("the film run read the directive (TexasAIDispatch run record)")
    return line


def check_pinterest_silence(d, v):
    line = Line("11", "Pinterest silence")
    if v["window"] is None:
        unread(line, "Upload-Post history")
        return line
    for r in v["window"]:
        text = " ".join(str(r.get(k) or "") for k in ("error_code", "error_message", "status_message"))
        if COPYRIGHT.search(text):
            line.flag(f"{r.get('platform')} {hhmm(r['_at'])} {text.strip()[:60]}")
    pins = [r for r in v["window"] if r.get("platform") == "pinterest" and is_video(r) and r.get("success") is not False]
    if pins:
        line.eye(f"{len(pins)} video pin(s) silent, listen to " + (pins[0].get("post_url") or short_id(pins[0].get("request_id"))))
    return line


def live_latest(html):
    m = re.search(r"Our latest article</h2>.*?href=\"articles/(\d{4}-\d{2}-\d{2})/", html or "", re.S)
    return m.group(1) if m else None


def live_revised(html):
    m = re.search(r"Revised ([A-Z][a-z]+ \d{1,2})(?:st|nd|rd|th), (\d{4})", html or "")
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1) + " " + m.group(2), "%B %d %Y").date().isoformat()
    except ValueError:
        return None


def check_homepage(d, v):
    line = Line("12", "homepage freshness")
    html, main_html, articles = d.get("live_home"), d.get("main_home"), d.get("main_articles")
    today = central(d["now"] - timedelta(hours=4)).date().isoformat()
    if not isinstance(html, str):
        unread(line, "live /index.html", d.get("errors", {}).get("live_home"))
        return line
    if not articles:
        unread(line, "main's docs/articles", d.get("errors", {}).get("main"))
        return line
    newest = max(articles)
    latest, revised = live_latest(html), live_revised(html)
    behind = []
    if latest != newest:
        behind.append(f"live latest article {latest}, newest on main {newest}")
    if revised not in (today, newest):
        behind.append(f"live Revised {revised}, today {today}")
    if behind:
        for b in behind:
            line.flag(b)
        if isinstance(main_html, str) and live_latest(main_html) == newest:
            runs = d.get("runs")
            if runs is None:
                line.flag("main is current, so the deploy did not run; workflow runs unreadable")
            else:
                g = next((r for r in runs if r.get("name") == "guards" or str(r.get("path", "")).endswith("guards.yml")), None)
                pg = next((r for r in runs if r.get("name") == "pages" or str(r.get("path", "")).endswith("pages.yml")), None)
                line.flag("main is current, deploy did not run: guards " + (f"{g.get('conclusion') or g.get('status')} {str(g.get('head_sha'))[:7]}" if g else "none")
                          + ", pages " + (f"{pg.get('conclusion') or pg.get('status')}" if pg else "none"))
        else:
            line.flag("main's docs/index.html is behind too: fix the build")
    return line


def video_sequence(window):
    """Texas videos in posting order, one per story (its platform copies merged), with the track."""
    names = track_ids()
    seq = []
    for r in window:
        if not is_video(r) or r.get("success") is False or r.get("platform") in ("pinterest", "threads") or is_story_row(r):
            continue
        title = credit_title(caption(r))
        track = names.get(title.lower(), title.lower()) if title else "lyria"
        head = " ".join(caption(r).strip().split("\n", 1)[0].lower().split())[:60]
        key = edition_of(r) or head
        if seq and seq[-1]["key"] == key:
            seq[-1]["tracks"].add(track)
            continue
        if any(s["key"] == key for s in seq):
            continue
        seq.append({"key": key, "at": r["_at"], "tracks": {track}, "lane": lane_of(r), "row": r})
    return seq


def check_tracks(d, v):
    line = Line("13", "fresh tracks")
    if v["window"] is None:
        unread(line, "Upload-Post history")
        return line
    seq = video_sequence(v["window"])
    for s in seq:
        real = s["tracks"] - {"lyria"}
        if len(real) > 1:
            line.flag(f"{s['key'][:30]} credits different tracks on different platforms: {','.join(sorted(real))}")
    for a, b in zip(seq, seq[1:]):
        same = (a["tracks"] & b["tracks"]) - {"lyria"}
        if same:
            line.flag(f"{','.join(same)} back to back: {a['key'][:24]} {hhmm(a['at'])}, {b['key'][:24]} {hhmm(b['at'])}")
        if a["tracks"] == {"lyria"} == b["tracks"]:
            line.flag(f"two Lyria turns back to back: {a['key'][:24]}, {b['key'][:24]}")
    for s in seq:
        if s["tracks"] == {"lyria"} and not lyria_expected(s["row"]):
            line.flag(f"{s['key'][:30]} ({s['lane']}) has no credit off its Lyria turn")
    if seq:
        line.eye("each credit names the track actually heard, listen to " + (seq[-1]["row"].get("post_url") or seq[-1]["key"][:30]))
    line.note(" > ".join(f"{s['lane']}:{'/'.join(sorted(s['tracks']))}" for s in seq)[:120])
    return line


def check_velocity(d, v):
    line = Line("14", "velocity lane")
    if v["texas"] is None or d.get("records") is None:
        unread(line, "Upload-Post history" if v["texas"] is None else "delivery state")
        return line
    day = central(d["now"] - timedelta(hours=4)).date().isoformat()
    rows = {}
    for r in v["texas"]:
        m = VELOCITY_EDITION.match(edition_of(r) or "")
        if m and m.group(1) == day:
            rows.setdefault(int(m.group(2)), []).append(r)
    claims = {}
    for c in d["records"]:
        m = VELOCITY_EDITION.match((c.get("identity") or {}).get("edition_id") or "")
        if m and m.group(1) == day:
            claims.setdefault(int(m.group(2)), set()).add(c["identity"]["platform"])
    bands = {1: (5, 13), 2: (11, 18), 3: (16, 24)}
    local = local_library()
    names = track_ids()
    used_local = set()
    for n in (1, 2, 3):
        got = [r for r in rows.get(n, []) if r.get("success") is not False]
        if not claims.get(n):
            line.flag(f"velocity-{day}-{n} has no delivery claim")
            continue
        by = {r.get("platform"): r for r in got}
        for p in VELOCITY_VIDEO + VELOCITY_ART + VELOCITY_PIN:
            r = by.get(p)
            if r is None:
                line.flag(f"velocity-{day}-{n} not landed on {p}")
            elif p in VELOCITY_VIDEO and not is_video(r):
                line.flag(f"velocity-{day}-{n} {p} is {media(r) or '?'}, not video")
            elif p in VELOCITY_ART and is_video(r):
                line.flag(f"velocity-{day}-{n} {p} is video, not one image")
            elif r is not None:
                h = central(r["_at"]).hour
                if not bands[n][0] <= h < bands[n][1]:
                    line.flag(f"velocity-{day}-{n} {p} at {hhmm(r['_at'])}, outside its slot band")
        for r in rows.get(n, []):
            if r.get("success") is False:
                line.flag(f"velocity-{day}-{n} {r.get('platform')} failed {r.get('error_code') or ''}".strip())
            t = credit_title(caption(r))
            tid = names.get(t.lower()) if t else None
            if tid in local and tid not in music_rotation.OTHER_USES.get(central(r["_at"]).date().isoformat(), []):
                used_local.add(tid)
    for tid in sorted(used_local):
        line.flag(f"local fallback track {tid} used, add it to music_rotation.py OTHER_USES")
    return line


def check_facebook_music(d, v):
    line = Line("15", "Facebook music")
    if v["window"] is None:
        unread(line, "Upload-Post history")
        return line
    fb = [r for r in v["window"] if r.get("platform") == "facebook" and is_video(r)
          and r.get("success") is not False and not is_story_row(r)]
    for r in fb:
        if not credit_title(caption(r)) and not lyria_expected(r):
            line.flag(f"Facebook video {hhmm(r['_at'])} ({lane_of(r)}) has no credit off its Lyria turn")
    line.eye(f"search Upload-Post Facebook data and the owner's mail since {hhmm(d['since'])} for a copyright or Rights Manager notice")
    return line


def check_reel_voice(d, v):
    line = Line("16", "Reel voice")
    reel = d.get("reel")
    if not isinstance(reel, dict):
        line.eye("pass --reel <edition-scratch>/deck_reel.mp4 to read tonight's render and gate records")
        return line
    if reel.get("error"):
        unread(line, "the Reel records", reel["error"])
        return line
    for name, rec in reel.get("renders", {}).items():
        voiced = bool(rec.get("script")) and "voice" in (rec.get("stems") or {})
        if not voiced:
            line.flag(f"{name} has no Gemini voice (fell back to music only)")
        if "pinterest" in name and rec.get("music") not in ("none", None):
            line.flag(f"{name} carries music {rec.get('music')}")
        if "pinterest" not in name and rec.get("music") in ("none", None):
            line.flag(f"{name} has no music")
    if not any("pinterest" in n for n in reel.get("renders", {})):
        line.flag("no Pinterest render record beside the Reel")
    gate = reel.get("gate")
    if not isinstance(gate, dict):
        line.flag("no .gate.json beside the Reel, the watch and listen check never ran on it")
    elif not gate.get("ok"):
        line.flag("gate refused: " + "; ".join(" ".join(map(str, p)) for p in gate.get("problems", [])[:2]))
    return line


def check_captions(d, v):
    line = Line("17", "caption gate")
    found = d.get("captions")
    if found is None:
        unread(line, "caption audit", d.get("errors", {}).get("captions"))
        return line
    for e in found[:3]:
        line.flag(f"{e.get('platform')} {short_id(e.get('post_id'))} {e.get('at', '')[:16]} {'; '.join(e.get('problems', []))[:60]}")
    if len(found) > 3:
        line.flag(f"and {len(found) - 3} more")
    line.note("every Texas post judged")
    return line


def check_story_rule(d, v):
    line = Line("18", "seven day story rule")
    items, overrides = d.get("coverage"), d.get("overrides") or []
    if items is None:
        unread(line, "seven days of coverage", d.get("errors", {}).get("coverage"))
        return line
    since, now = d["since"], d["now"]
    posted = [i for i in items if i.get("source") == "posted"]
    excused = {(o.get("platform"), str(o.get("at", ""))[:10]) for o in overrides}
    for item in posted:
        if not since <= item["at"] <= now or story_guard.norm_platform(item.get("platform")) not in PLATFORMS:
            continue
        p = story_guard.norm_platform(item["platform"])
        start = central(item["at"]).replace(hour=0, minute=0, second=0, microsecond=0)
        earlier = [i for i in posted if i["at"] < start]
        res = story_guard.check(item["text"], earlier, item["at"], platform=p)
        if res["verdict"] == "CLEAR":
            continue
        if (p, central(item["at"]).date().isoformat()) in excused or (p, item["at"].date().isoformat()) in excused:
            continue
        if re.search(r"(?i)\bwhat moved\b|\bweekly roundup\b", item["text"]):
            continue
        first = res["matches"][0]
        line.flag(f"{p} {hhmm(item['at'])} {res['verdict']} repeat of {first['day']}: {first['headline'][:40]}")
    line.eye("receipts carry story_check, skips and story_major passes logged (run receipt dir, ledger/story_guard/overrides.jsonl)")
    return line


def check_coverage(d, v):
    line = Line("C", "every story on every platform")
    short = d.get("platform_short")
    if short is None:
        unread(line, "platform coverage", d.get("errors", {}).get("coverage"))
        return line
    for s in short[:3]:
        line.flag(f"{s['headline'][:40]} missing {','.join(s['missing'])}")
    return line


def check_threads(d, v):
    line = Line("T", "Threads")
    if v["window"] is None:
        unread(line, "Upload-Post history")
        return line
    went = [r for r in v["window"] if r.get("platform") == "threads" and r.get("success") is not False]
    for r in went[:2]:
        line.flag(f"a Texas post went to Threads {hhmm(r['_at'])} ({short_id(r.get('request_id'))})")
    return line


def check_workflows(d, v):
    line = Line("W", "workflow runs")
    runs = d.get("runs")
    if runs is None:
        unread(line, "workflow runs", d.get("errors", {}).get("runs"))
        return line
    failed = [r for r in runs if r.get("conclusion") in ("failure", "timed_out", "startup_failure")
              and (parse(r.get("created_at")) or d["now"]) >= d["since"]]
    latest = {}
    for r in runs:
        latest.setdefault(r.get("name"), r)
    for r in failed:
        if latest.get(r.get("name")) is r:   # a later run of the same workflow that passed clears it
            line.flag(f"{r.get('name')} {r.get('conclusion')} {hhmm(parse(r.get('created_at')))} run {r.get('id')}")
    return line


def check_paid(d, v):
    line = Line("P", "paid outputs and owed posts")
    paid = d.get("paid")
    if not isinstance(paid, dict):
        unread(line, "paid outputs ledger")
    elif paid.get("entries") and not paid.get("published"):
        line.flag(f"PAID AND PUBLISHED NOTHING: {paid['entries']} paid outputs, 0 published")
    deck = d.get("deck_owed")
    if not isinstance(deck, dict):
        unread(line, "deck delivery", d.get("errors", {}).get("deck"))
    elif deck.get("refused"):
        line.flag("deck owed: " + "; ".join(f"{e['edition']} on {','.join(e['missing'])}" for e in deck.get("editions", [])))
    vel = d.get("velocity_owed")
    if not isinstance(vel, dict):
        unread(line, "velocity owed", d.get("errors", {}).get("velocity"))
    elif vel.get("refused"):
        line.flag("velocity owed: " + ",".join(vel.get("missing", [])))
    return line


CHECKS = (check_film, check_deck_reels, check_scheduling, check_x, check_small_platforms, check_bills,
          check_roundup, check_coverage_record, check_open_now, check_views, check_pinterest_silence,
          check_homepage, check_tracks, check_velocity, check_facebook_music, check_reel_voice,
          check_captions, check_story_rule, check_coverage, check_threads, check_workflows, check_paid)


def decide(d: dict) -> list:
    v = prepare(d)
    out = []
    for fn in CHECKS:
        try:
            out.append(fn(d, v))
        except Exception as error:  # noqa: BLE001 - one broken check never hides the others
            line = Line(fn.__name__.replace("check_", ""), "check")
            line.flag(f"the check itself broke: {type(error).__name__} {str(error)[:60]}")
            out.append(line)
    return out


def render(lines: list) -> str:
    head = "Nightly check (code): " + ", ".join(f"{sum(l.status == s for l in lines)} {s}"
                                                for s in ("OK", "FLAG", "NEEDS EYES"))
    limit = LINE_EVIDENCE
    while True:
        text = "\n".join([head] + [l.text(limit) for l in lines])
        if len(text) <= REPORT_LIMIT or limit <= 40:
            return text[:REPORT_LIMIT]
        limit -= 10


# ---------------------------------------------------------------- the reads

def gather(since: datetime, now: datetime, reel: Path | None = None) -> dict:
    d = {"since": since, "now": now, "errors": {}}
    import upload_post_rest as rest
    cache = {}

    def reader(route, query):
        key = (route, tuple(sorted(query.items())))
        if key not in cache:
            cache[key] = rest.read(route, query)
        return cache[key]

    # Upload-Post history, newest first, back to 25 hours before the window (X's rolling 24 hours).
    try:
        rows, stop = [], min(since, now - timedelta(hours=25))
        for page in range(1, 31):
            code, resp = reader("history", {"page": str(page), "limit": "100"})
            batch = resp.get("history") if isinstance(resp, dict) else None
            if not 200 <= code < 300 or not isinstance(batch, list):
                raise RuntimeError(f"history page {page} HTTP {code}")
            rows += batch
            stamps = [parse(r.get("upload_timestamp")) for r in batch if isinstance(r, dict)]
            stamps = [s for s in stamps if s]
            if not batch or (stamps and min(stamps) < stop):
                break
        d["history"] = rows
    except Exception as error:  # noqa: BLE001
        d["history"], d["errors"]["history"] = None, str(error)
    try:
        q = {"profile_username": PROFILE, "from": post_windows.iso(since - timedelta(days=2)),
             "to": post_windows.iso(now + timedelta(days=2)), "limit": "100"}
        code, resp = reader("schedule", q)
        d["schedule"] = resp if 200 <= code < 300 and isinstance(resp, dict) else None
        if d["schedule"] is None:
            d["errors"]["schedule"] = f"HTTP {code}"
    except Exception as error:  # noqa: BLE001
        d["schedule"], d["errors"]["schedule"] = None, str(error)
    try:
        import upload_post_state
        d["records"] = upload_post_state.GitState(ROOT, REPOSITORY).records()
    except Exception as error:  # noqa: BLE001
        d["records"], d["errors"]["records"] = None, str(error)
    # The caption gate's own judge, read only (no --fix, no live edits).
    try:
        import caption_gate
        d["captions"] = caption_gate.audit(reader, lambda fields: (False, "read only"),
                                           since.strftime("%Y-%m-%dT%H:%M:%S"), fix=False)
    except Exception as error:  # noqa: BLE001
        d["captions"], d["errors"]["captions"] = None, str(error)
    # Seven days of coverage: the story rule and the every-platform check.
    try:
        items = story_guard.coverage(reader, now)
        d["coverage"] = items
        import platform_coverage
        d["platform_short"] = platform_coverage.report(items, now, (now - since).total_seconds() / 3600)["short"]
    except Exception as error:  # noqa: BLE001
        d["coverage"] = d["platform_short"] = None
        d["errors"]["coverage"] = str(error)
    try:
        path = story_guard.OVERRIDES
        d["overrides"] = [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []
    except (OSError, ValueError):
        d["overrides"] = []
    # The live site, through livecheck's own fetch.
    try:
        import livecheck
        base = livecheck.site_url()
        code, body = livecheck.get(base + "/index.html")
        d["live_home"] = body.decode("utf-8", "replace") if code == 200 else None
        if code != 200:
            d["errors"]["live_home"] = f"HTTP {code}"
        code, body = livecheck.get(base + "/status.json")
        d["live_status"] = json.loads(body) if code == 200 else None
        if code != 200:
            d["errors"]["live_status"] = f"HTTP {code}"
    except Exception as error:  # noqa: BLE001
        d.setdefault("live_home", None)
        d.setdefault("live_status", None)
        d["errors"]["live_home"] = d["errors"]["live_status"] = str(error)[:80]
    # origin/main, fetched into deck_delivery's private ref, and the deck owed on it.
    import deck_delivery
    try:
        released = deck_delivery.released_on_main(ROOT)
        ref = deck_delivery.PRIVATE_REF
        ls = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "--name-only", ref + ":docs/articles"],
                            capture_output=True, text=True, timeout=60)
        d["main_articles"] = [x for x in ls.stdout.split() if re.fullmatch(r"\d{4}-\d{2}-\d{2}", x)] or None
        show = subprocess.run(["git", "-C", str(ROOT), "show", ref + ":docs/index.html"],
                              capture_output=True, text=True, timeout=60)
        d["main_home"] = show.stdout if show.returncode == 0 else None
        records = d.get("records")
        if records is None:
            raise RuntimeError("delivery state unreadable")
        by_edition = lambda e: [r for r in records if (r.get("identity") or {}).get("edition_id") == e]  # noqa: E731
        d["deck_owed"] = deck_delivery.owed(deck_delivery.edition_date(root=ROOT), released, by_edition)
    except Exception as error:  # noqa: BLE001
        d.setdefault("main_articles", None)
        d.setdefault("main_home", None)
        d["deck_owed"] = None
        d["errors"]["main"] = d["errors"]["deck"] = str(error)[:80]
    try:
        import velocity
        records = d.get("records")
        if records is None:
            raise RuntimeError("delivery state unreadable")
        d["velocity_owed"] = velocity.owed(velocity.target_day(now), lambda e: [
            r for r in records if (r.get("identity") or {}).get("edition_id") == e])
    except Exception as error:  # noqa: BLE001
        d["velocity_owed"], d["errors"]["velocity"] = None, str(error)[:80]
    try:
        import paid_outputs
        d["paid"] = {"entries": len(paid_outputs.read_ledger()), "published": paid_outputs.published_count()}
    except Exception as error:  # noqa: BLE001
        d["paid"], d["errors"]["paid"] = None, str(error)[:80]
    # Workflow runs on main, newest first.
    try:
        got = subprocess.run(["gh", "api", f"repos/{REPOSITORY}/actions/runs?branch=main&per_page=60",
                              "--jq", ".workflow_runs"], capture_output=True, text=True, timeout=90)
        if got.returncode:
            raise RuntimeError(got.stderr.strip()[:80] or f"gh exit {got.returncode}")
        d["runs"] = json.loads(got.stdout)
    except Exception as error:  # noqa: BLE001
        d["runs"], d["errors"]["runs"] = None, str(error)[:80]
    # The view scorecard this run's directive step wrote.
    views = ROOT / "out" / "views"
    try:
        card = views / "scorecard.json"
        age = (now.timestamp() - card.stat().st_mtime) / 3600 if card.exists() else None
        directive = json.loads((views / "directive.json").read_text()) if (views / "directive.json").exists() else {}
        d["views"] = {"scorecard_age_h": age, "confidence": directive.get("confidence")}
    except (OSError, ValueError) as error:
        d["views"], d["errors"]["views"] = None, str(error)[:80]
    if reel:
        d["reel"] = read_reel(Path(reel))
    return d


def read_reel(reel: Path) -> dict:
    out = {"renders": {}}
    try:
        for p in sorted(reel.parent.glob("*.render.json")):
            out["renders"][p.name] = json.loads(p.read_text())
        gate = reel.with_name(reel.name + ".gate.json")
        out["gate"] = json.loads(gate.read_text()) if gate.exists() else None
        if not out["renders"]:
            out["error"] = f"no render records in {reel.parent}"
    except (OSError, ValueError) as error:
        out["error"] = str(error)[:80]
    return out


# ---------------------------------------------------------------- self-test

def fixture(broken: bool) -> dict:
    """One clean night, or the same night with one defect in every coded item."""
    now = datetime(2026, 12, 18, 4, 30, tzinfo=timezone.utc)          # 10:30 PM Central, Dec 17
    since = now - timedelta(hours=24)
    day = "2026-12-17"                                                 # a Thursday, a BILLS day
    deck = "2026-12-16"                                                # the deck posted this morning
    ct = lambda h, m=0: post_windows.to_utc(datetime(2026, 12, 17, h, m))  # noqa: E731
    hist, recs = [], []
    seq = [0]

    def post(platform, at, text, mtype="video", edition=None, slot=None, success=True, extra=None, client="curl"):
        seq[0] += 1
        rid = f"req{seq[0]:04d}"
        row = {"profile_username": "default", "platform": platform, "upload_timestamp": post_windows.iso(at),
               "post_caption": text, "media_type": mtype, "request_id": rid, "success": success,
               "post_url": f"https://{platform}.example/{rid}", "client": client,
               "target_linkedin_page_id": "urn:li:organization:78748279" if platform == "linkedin" else None}
        row.update(extra or {})
        hist.append(row)
        if edition:
            recs.append({"identity": {"repository": REPOSITORY, "edition_id": edition, "user": "default",
                                      "platform": platform, "placement": "feed", "segment_index": 0},
                         "started_at": post_windows.iso(since + timedelta(minutes=30)),
                         "state": "UNKNOWN", "result": {"state": "SCHEDULED", "request_id": rid,
                                                         "scheduled_for": post_windows.iso(slot or at)}})
        return row

    credit = lambda t: f"\n\nMusic \u201c{t}\u201d by Kevin MacLeod, incompetech.com"  # noqa: E731
    deck_track = music_rotation.slot("deck", deck)
    titles = {v: k for k, v in track_ids().items()}
    deck_title = titles.get(deck_track, deck_track).title()
    bills = "\n\nComment BILLS and we'll DM you a link."   # claimed Wednesday night, so never due
    film_track = next(t for t in music_rotation.ORDER if t != deck_track)
    film_title = titles.get(film_track, film_track).title()
    film_text = "Galveston police try AI on cold cases\n\nWhat would you ask the detectives?"
    for p in PLATFORMS:
        mtype = "video" if p not in ("x", "bluesky", "telegram") else "photo"
        text = film_text + ("" if broken and p == "youtube" else
                            credit(film_title) if mtype == "video" else "")
        if p == "telegram":
            text = "<b>Galveston police try AI on cold cases</b>\nWhat would you ask the detectives?\n<a href=\"https://texasaidocket.com/x\">Full record</a>"
        post(p, ct(6, 40), text, mtype, extra={"pinterest_link": "https://texasaidocket.com/a"} if p == "pinterest" else None)
    for p in DECK_REEL_PLATFORMS:
        dur = 95 if broken and p == "facebook" else 62
        text = "Round Rock switched its Flock cameras off" + credit(deck_title)
        if p == "instagram" and broken:
            text += bills
        post(p, ct(7, 30), text, "video", edition=deck, slot=ct(7, 15),
             extra={"prevalidation_metadata": {"duration": dur}})
    vel_tracks = {1: "Bossa Antigua", 2: "Fig Leaf Rag", 3: "Ghost Story"}
    for n, h in ((1, 9), (2, 12), (3, 18)):
        for p in VELOCITY_VIDEO + VELOCITY_ART + VELOCITY_PIN:
            if broken and n == 3 and p == "bluesky":
                continue
            mtype = "video" if p in VELOCITY_VIDEO else "photo"
            text = f"Velocity story {n} about Abilene water\n\nmore" + (credit(vel_tracks[1 if broken and n == 2 else n]) if mtype == "video" else "")
            if p == "telegram":
                text = f"<b>Velocity story {n}</b>\n<a href=\"https://texasaidocket.com/v\">Full record</a>"
            post(p, ct(h, 15), text, mtype, edition=f"velocity-{day}-{n}", slot=ct(h, 0),
                 extra={"pinterest_link": "https://texasaidocket.com/v"} if p == "pinterest" else None)
    xs = [r for r in hist if r["platform"] == "x"]
    if broken:
        for i in range(8):
            post("x", ct(13, i * 5), f"Extra X post {i}", "photo")
        post("tiktok", ct(14), "A refused upload", success=False, extra={"error_code": "rate_limited"})
        post("threads", ct(9), "Went to Threads", "photo")
        recs[0]["result"]["scheduled_for"] = post_windows.iso(ct(5, 0))   # landed 100 minutes late
    sched = {"scheduled_posts": [{"profile_username": "default", "platforms": ["linkedin"], "job_id": "job9",
                                  "scheduled_date": post_windows.iso(ct(20) if broken else now + timedelta(hours=8))}]}
    home = ('<h2 data-voice="house">Our latest article</h2><a class="cover" href="articles/{a}/">'
            '<ol class="open-now-list"><li><time datetime="{c}">x</time></li><li><time datetime="2027-01-19">'
            '</time></li></ol><span>Revised {r}, 2026</span>')
    live_home = home.format(a="2026-12-16" if broken else "2026-12-17", c="2026-12-16" if broken else "2026-12-20",
                            r="December 16th" if broken else "December 17th")
    d = {"since": since, "now": now, "errors": {}, "history": hist, "schedule": sched, "records": recs,
         "captions": [{"platform": "linkedin", "post_id": "li1", "at": "2026-12-17T13:00",
                       "problems": ["opens with a one-line headline"]}] if broken else [],
         "coverage": [], "platform_short": [{"headline": "Harmattan AI", "missing": ["x"]}] if broken else [],
         "overrides": [], "live_home": live_home, "live_status": {"built": deck if broken else day},
         "main_articles": ["2026-12-16", "2026-12-17"], "main_home": home.format(a="2026-12-17", c="2026-12-20", r="December 17th"),
         "runs": [{"name": "guards", "conclusion": "failure" if broken else "success", "id": 7,
                   "created_at": post_windows.iso(ct(12)), "head_sha": "abc1234"}],
         "views": {"scorecard_age_h": 30 if broken else 3, "confidence": "low"},
         "paid": {"entries": 3, "published": 0 if broken else 2},
         "deck_owed": {"refused": broken, "editions": [{"edition": day, "missing": ["x"]}] if broken else []},
         "velocity_owed": {"refused": False, "missing": []},
         "reel": {"renders": {"deck_reel.mp4.render.json": {"script": "Round Rock" if not broken else "", "stems": {"voice": "v.wav"} if not broken else {}, "music": "deep_haze"},
                              "deck_reel_pinterest.mp4.render.json": {"script": "Round Rock", "stems": {"voice": "v"}, "music": "none"}},
                  "gate": {"ok": True, "problems": []}}}
    del xs
    return d


def self_test() -> int:
    failed = []

    def ok(label, cond):
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            failed.append(label)

    clean = {l.key: l for l in decide(fixture(False))}
    bad = {l.key: l for l in decide(fixture(True))}
    for key in ("3", "4", "5", "6", "9", "11", "12", "14", "15", "16", "17", "C", "T", "W", "P"):
        if key in ("6", "11", "15"):
            ok(f"clean night: line {key} has no FLAG", clean[key].status != "FLAG")
        else:
            ok(f"clean night: line {key} OK", clean[key].status == "OK")
    for key in ("1", "2", "3", "4", "6", "8", "9", "10", "12", "13", "14", "16", "17", "C", "T", "W", "P"):
        ok(f"broken night: line {key} is FLAG", bad[key].status == "FLAG")
    ok("film art direction is left to eyes on a clean night", clean["1"].status == "NEEDS EYES")
    ok("a Reel at 95 s is flagged with its platform", any("facebook Reel 95s" in f for f in bad["2"].flags))
    ok("a post 100 minutes past its slot is late", any("min late" in f for f in bad["3"].flags))
    ok("a pending post past its slot is stuck", any(f.startswith("stuck") for f in bad["3"].flags))
    ok("X over the cap of 10 is flagged with the count", any("X attempts" in f for f in bad["4"].flags))
    ok("the same track back to back is flagged", any("back to back" in f for f in bad["13"].flags))
    ok("a velocity post missing on Bluesky is named", any("bluesky" in f for f in bad["14"].flags))
    ok("live behind a current main says the deploy did not run", any("deploy did not run" in f for f in bad["12"].flags))
    # An unreadable history is never OK.
    blind = fixture(False)
    blind["history"] = None
    blind["errors"]["history"] = "HTTP 502"
    lines = {l.key: l for l in decide(blind)}
    ok("an unreadable history makes every history line FLAG could not read",
       all(lines[k].status == "FLAG" and "could not read" in lines[k].flags[0]
           for k in ("1", "2", "3", "4", "5", "13", "14", "T")))
    blind2 = fixture(False)
    blind2.update(records=None, live_home=None, runs=None, captions=None, coverage=None, platform_short=None)
    lines = {l.key: l for l in decide(blind2)}
    ok("unreadable state, site, runs, captions and coverage are FLAG, never OK",
       all(lines[k].status == "FLAG" for k in ("6", "7", "9", "12", "17", "18", "C", "W")))
    text = render(decide(fixture(True)))
    ok("the report stays under 2000 characters", len(text) <= REPORT_LIMIT)
    ok("the report has one line per check", len(text.splitlines()) == len(CHECKS) + 1)
    print(text)
    print("all passed" if not failed else f"{len(failed)} failed")
    return 1 if failed else 0


# ---------------------------------------------------------------- CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", help="ISO time, the start of the window (24 hours before this run woke)")
    ap.add_argument("--reel", type=Path, help="tonight's deck Reel, to read its render and gate records")
    ap.add_argument("--json", type=Path, help="write every line with its full evidence here")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    now = datetime.now(timezone.utc)
    since = parse(a.since) if a.since else now - timedelta(hours=24)
    if since is None:
        ap.error("--since must be an ISO time")
    try:
        data = gather(since.astimezone(timezone.utc), now, a.reel)
        lines = decide(data)
    except Exception as error:  # noqa: BLE001
        print(f"nightly_check: the check broke ({type(error).__name__}: {str(error)[:200]})", file=sys.stderr)
        return 2
    print(render(lines))
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps({"since": post_windows.iso(since), "now": post_windows.iso(now),
                                      "errors": data.get("errors"), "lines": [l.as_dict() for l in lines]},
                                     indent=1, ensure_ascii=False))
    return 0 if all(l.status == "OK" for l in lines) else 3


if __name__ == "__main__":
    sys.exit(main())
