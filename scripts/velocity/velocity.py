#!/usr/bin/env python3
"""Texas velocity lane: three fresh-story posts a day from the nightly Texas AI Docket run.

Owner, December 6th, 2026: "may as well have an automation that puts 3 posts per day on each brand".
Earlier the same week they asked for the best format per story ("you could just make, like, a really
good video or just really good, like, artwork... your call"), a fresh music track on every post with
"no two posts ever should use like the same track back to back", and no new automation beside the
nightly run. So this lane rides prompts/daily_routine.md ("Velocity lane") after the edition's own
delivery, and this file holds the mechanical parts the run should never improvise:

  plan       the three edition IDs (`velocity-<Central date>-<1..3>`), each post's track and part of
             the day, and the planned slot on every platform
  track      download a post's fresh track, refuse it unless the bytes are exactly the listed size,
             and write the track record the Reel credits
  reel       build the story video with scripts/deck_reel.py, crediting this post's own track
             (deck_reel's own rotation is for the deck and the roundup)
  check-copy every platform's copy against the owner's rules, before anything is uploaded
  recent     each story told in the last seven days on any platform, published or queued, with the
             names, places and beats the seven day story rule (scripts/story_guard.py) matches on,
             with the stories config/oneoff_reserved.json holds for one-off posts
  --self-test prove the rules above can go red

Tracks. assets/velocity/tracks.json lists fresh Kevin MacLeod tracks that no other Texas lane uses
(the deck, the roundup, the film and earlier one-offs use the seven in assets/reel/music.json plus
the film's own two). Post n on day d takes POOL[(3 * d + n - 1) % len(POOL)], so the three posts of a
day differ, the last post of a day differs from the first of the next, and the pool is walked in full
before any track comes round again. Because the pool is disjoint from every other lane, a velocity
Reel can never sit next to another Texas post with the same track. When a pick will not download,
the next pool track that the neighbouring posts are not using is tried, and only when none downloads
does it fall back to a local track scripts/music_rotation.py allows for one-offs that day.

Lyria (owner, December 6th, 2026, on the first beat: "it's approved. I don't want to use it for
every single post"). One of the day's three posts, the one scripts/music_rotation.py
`lyria_turn("velocity", day, n)` names, plays a fresh beat made for that video alone instead of its
MacLeod track, in a lane LinkedIn suits (velocity videos go to LinkedIn), with no credit. Its track
record still names the MacLeod track, which plays if no beat can be made.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from datetime import date as Date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import post_windows  # noqa: E402

POOL_FILE = REPO / "assets" / "velocity" / "tracks.json"
RESERVED_FILE = REPO / "config" / "oneoff_reserved.json"
LOCAL_MUSIC = REPO / "assets" / "reel" / "music.json"
POSTS = post_windows.VELOCITY_POSTS
VIDEO_PLATFORMS = ("linkedin", "facebook", "instagram", "tiktok", "youtube")
ART_PLATFORMS = ("telegram", "x", "bluesky")
PIN_PLATFORMS = ("pinterest",)
PLATFORMS = VIDEO_PLATFORMS + ART_PLATFORMS + PIN_PLATFORMS   # Texas skips Threads for good (owner, Dec 5)
# TELEGRAM FIRST (owner, December 6th, 2026: "Push it hard", Telegram gets breaking alerts first).
# Each post submits Telegram before any other platform, and its Telegram slot is that part of the
# day's earliest anywhere (scripts/post_windows.py VELOCITY_WINDOWS).
ORDER = ("telegram",) + tuple(p for p in PLATFORMS if p != "telegram")
LIMITS = {"x": 280, "bluesky": 300, "telegram": 900, "pinterest": 800, "linkedin": 3000,
          "facebook": 2200, "instagram": 2200, "tiktok": 2200, "youtube": 5000}


def pool() -> list[dict]:
    return json.loads(POOL_FILE.read_text())["tracks"]


def target_day(now: datetime) -> Date:
    """The Central date the posts go out. The run starts about 11 PM Central, so an evening run
    plans tomorrow; a run that slipped past midnight plans the day it is in."""
    local = post_windows.to_local(now.astimezone(timezone.utc))
    return local.date() + timedelta(days=1) if local.hour >= 18 else local.date()


def edition(day: Date, n: int) -> str:
    return f"velocity-{day.isoformat()}-{n}"


def pick_index(day: Date, n: int, size: int) -> int:
    return (POSTS * day.toordinal() + n - 1) % size


def picks(day: Date, n: int) -> list[str]:
    """Track IDs to try for post n on `day`, best first, never one a neighbouring post takes."""
    tracks = [t["id"] for t in pool()]
    own = pick_index(day, n, len(tracks))
    prev_day, next_day = day - timedelta(days=1), day + timedelta(days=1)
    neighbours = {tracks[pick_index(day, k, len(tracks))] for k in range(1, POSTS + 1) if k != n}
    neighbours.add(tracks[pick_index(prev_day, POSTS, len(tracks))])
    neighbours.add(tracks[pick_index(next_day, 1, len(tracks))])
    order = tracks[own:] + tracks[:own]
    return [order[0]] + [t for t in order[1:] if t not in neighbours]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def download(track: dict, cache: Path, fetch=None) -> Path | None:
    """The track's exact bytes from incompetech.com or its archive.org mirror, or None."""
    cache.mkdir(parents=True, exist_ok=True)
    dest = cache / f"{track['id']}.mp3"
    if dest.is_file() and dest.stat().st_size == track["size_bytes"]:
        return dest
    for url in (track.get("url"), track.get("mirror")):
        if not url:
            continue
        part = dest.with_suffix(".part")
        part.unlink(missing_ok=True)
        try:
            if fetch:
                fetch(url, part)
            else:
                subprocess.run(["curl", "-fsSL", "--max-time", "120", "--retry", "2", "-o", str(part), url],
                               check=True, capture_output=True)
        except (subprocess.CalledProcessError, OSError):
            continue
        if part.is_file() and part.stat().st_size == track["size_bytes"]:
            part.replace(dest)
            return dest
        part.unlink(missing_ok=True)
    return None


def local_fallback(day: Date, avoid: set[str]) -> dict:
    import music_rotation
    tracks = {t["id"]: t for t in json.loads(LOCAL_MUSIC.read_text())["tracks"]}
    for tid in music_rotation.oneoff_choices(day):
        if tid in tracks and tid not in avoid and (REPO / tracks[tid]["file"]).is_file():
            out = dict(tracks[tid])
            out["file"] = str((REPO / tracks[tid]["file"]).resolve())
            out["fallback"] = ("no fresh velocity track downloaded; local library track, log it in "
                               "scripts/music_rotation.py OTHER_USES under its UTC posting date")
            return out
    raise SystemExit("velocity: no fresh track downloaded and no local one-off track is free today")


def resolve_track(day: Date, n: int, cache: Path, fetch=None) -> dict:
    by_id = {t["id"]: t for t in pool()}
    tried = []
    for tid in picks(day, n):
        got = download(by_id[tid], cache, fetch)
        if got is not None:
            out = dict(by_id[tid], file=str(got.resolve()), sha256=sha256(got))
            if tried:
                out["note"] = "first choice did not download: " + ", ".join(tried)
            return out
        tried.append(tid)
    return local_fallback(day, set())


def credit(track: dict) -> str:
    return (f"Music “{track['title']}” by {track['artist']}, incompetech.com, "
            "licensed under CC BY 4.0")


# ---------------------------------------------------------------- copy

def copy_problems(platform: str, text) -> list[str]:
    import upload_post_rest as rest
    label = platform + " copy"
    if platform == "pinterest":
        # A pin is written for Pinterest search (owner, December 6th, 2026): its own title and
        # description, checked here exactly as the helper checks them at upload.
        if not isinstance(text, dict) or set(text) != {"title", "description"}:
            return ["pinterest copy must be {\"title\": ..., \"description\": ...}"]
        problems = []
        for key in ("title", "description"):
            problems += [p.replace(label, "pinterest " + key) for p in copy_problems_text(platform, text[key])]
        return problems + rest.pinterest_copy_problems(text["title"], text["description"])
    return copy_problems_text(platform, text)


def copy_problems_text(platform: str, text: str) -> list[str]:
    import upload_post_rest as rest
    label = platform + " copy"
    if not isinstance(text, str):
        return [label + " must be text"]
    problems = rest.public_copy_problems(label, text, LIMITS[platform])
    if rest.follow_line_free(text) != text:
        problems.append(label + " carries a follow-for-more line")
    if re.search(r"\bfollow (?:us|for more)\b|\bstay tuned\b", text, re.I):
        problems.append(label + " asks for a follow")
    # Owner, December 6th, 2026: sources go in the first comment, never as a line in the post.
    # YouTube's description is the one place a sources line belongs.
    if platform != "youtube" and rest.split_sources(text)[1]:
        problems.append(label + " carries a sources line (sources go in the first comment)")
    return problems


def check_copy(copy: dict) -> dict[str, list[str]]:
    """copy is {"platforms": {platform: text}}; returns problems per platform (empty when clean)."""
    texts = copy.get("platforms", {})
    out = {}
    for platform in PLATFORMS:
        text = texts.get(platform)
        out[platform] = ["missing " + platform + " copy"] if not text else copy_problems(platform, text)
    seen = {}
    for platform, text in texts.items():
        text = " ".join(text.values()) if isinstance(text, dict) else text
        key = re.sub(r"\W+", " ", (text or "").lower()).strip()
        if key and key in seen:
            out.setdefault(platform, []).append(f"{platform} copy is word for word the {seen[key]} copy")
        seen.setdefault(key, platform)
    return out


# ---------------------------------------------------------------- reserved one-off stories

def reserved(today: Date | None = None, path: Path | None = None) -> list[dict]:
    """Stories config/oneoff_reserved.json holds for one-off posts, while it has not expired.
    Owner, December 6th, 2026: these are built and posted by hand, so the lane never takes them."""
    path = path or RESERVED_FILE
    if not path.is_file():
        return []
    data = json.loads(path.read_text())
    today = today or datetime.now(timezone.utc).date()
    if today > Date.fromisoformat(data["expires"]):
        return []
    return [dict(s, expires=data["expires"]) for s in data["stories"]]


def reserved_hits(copy: dict, today: Date | None = None, path: Path | None = None) -> list[str]:
    """A post whose words or first comment name a reserved story: its primary URL, or at least three
    of its keywords (all of them when it has fewer)."""
    text = " ".join(str(v) for v in copy.get("platforms", {}).values() if v)
    text += " " + " ".join(str(copy.get(k) or "") for k in ("first_comment", "site_page", "sources"))
    hits = []
    for story in reserved(today, path):
        words = [k for k in story["keywords"] if re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", text, re.I)]
        if story["primary_url"] in text or len(words) >= min(3, len(story["keywords"])):
            hits.append(f"reserved for a one-off post until {story['expires']}: {story['slug']} "
                        f"({', '.join(words) or story['primary_url']})")
    return hits


def lane_copy_check(copy: dict, today: Date | None = None) -> dict[str, list[str]]:
    """check-copy for a velocity post: the copy rules plus the reserved one-off stories. The one-off
    posts themselves run check_copy alone (the story kit), since they are the stories held."""
    out = check_copy(copy)
    held = reserved_hits(copy, today)
    if held:
        out["reserved"] = held
    return out


# ---------------------------------------------------------------- recent posts (dedupe)

def recent(days: int, reader=None) -> list[dict]:
    import upload_post_rest as rest
    reader = reader or rest.transport
    since = datetime.now(timezone.utc) - timedelta(days=days)
    seen, out = set(), []
    for page in range(1, 6):
        code, response = rest.read("history", {"page": str(page), "limit": "100"}, reader)
        history = response.get("history") if isinstance(response, dict) else None
        if not 200 <= code < 300 or not isinstance(history, list):
            raise SystemExit("velocity: history unreadable, so recent posts are unknown")
        oldest = None
        for e in history:
            if not isinstance(e, dict) or e.get("profile_username") != post_windows.PROFILE:
                continue
            moment = post_windows.parse(e.get("upload_timestamp"))
            if moment is None:
                continue
            oldest = moment if oldest is None else min(oldest, moment)
            text = (e.get("post_title") or e.get("post_caption") or "").strip()
            if moment >= since and text and text[:80] not in seen:
                seen.add(text[:80])
                out.append({"at": post_windows.iso(moment), "platform": e.get("platform"), "text": text[:400]})
        if not history or (oldest and oldest < since):
            break
    return out


def story_check(copy: dict, edition: str | None = None, major: str | None = None, reader=None,
                now: datetime | None = None) -> list[str]:
    """The seven day story rule (owner, December 7th, 2026) for a velocity post, before it is built:
    the story and its topic must not appear in the last seven days on any platform, published or
    queued. Returns the reasons it is refused (empty when it may run). See scripts/story_guard.py."""
    import story_guard
    import upload_post_rest as rest
    texts = [str(v) for v in copy.get("platforms", {}).values() if v]
    text = max(texts, key=len) if texts else ""
    now = now or datetime.now(timezone.utc)
    reader = reader or rest.transport
    try:
        items = story_guard.coverage(lambda route, query: rest.read(route, query, reader), now)
    except (RuntimeError, OSError, ValueError) as error:
        return ["story: seven days of posts unreadable (" + str(error) + "), so this story is unchecked; run again"]
    items += story_guard.ledger_items(story_guard.central_day(now))
    own = set()
    if edition:
        try:
            from upload_post_state import GitState
            for entry in GitState(REPO, "Talonsturgill/TexasAIDocket").records(edition):
                result = entry.get("result") or {}
                own.update(v for v in (result.get("request_id"), result.get("job_id")) if v)
        except Exception:  # noqa: BLE001 - no state means nothing of this edition was sent yet
            pass
    result = story_guard.check(text, items, now, exclude_ids=own)
    allowed, reason = story_guard.decide(result, edition, major)
    if allowed and major and result["verdict"] != "CLEAR":
        story_guard.log_override({"at": now.isoformat(), "edition_id": edition, "verdict": result["verdict"],
                                  "reason": major.strip(), "matches": [m["day"] + " " + m["headline"][:80]
                                                                       for m in result["matches"][:5]]})
    return [] if allowed else ["story: " + reason]


# ---------------------------------------------------------------- reel

def reel(slides, out, copy, plates_dir, track: dict, pinterest_out=None) -> dict:
    """Build the story video with deck_reel.py, crediting this post's own track (or, on the day's
    Lyria turn, playing a fresh beat with no credit)."""
    import deck_reel
    record = dict(track)
    record.setdefault("licence", "CC BY 4.0")
    deck_reel.pick_track = lambda day, lane="deck", registry=None: record
    result = deck_reel.build([Path(s) for s in slides], Path(out), Path(copy) if copy else None,
                             Path(plates_dir) if plates_dir else None, None, None,
                             Path(pinterest_out) if pinterest_out else None, "deck",
                             lyria=bool(track.get("lyria")), lyria_platform="linkedin")
    music = result.get("music") if isinstance(result, dict) else None
    if isinstance(music, dict) and music.get("source") == "lyria" and track.get("lyria"):
        return result
    if not isinstance(music, dict) or music.get("id") != track["id"] or not music.get("credit"):
        raise SystemExit("velocity: the Reel did not carry this post's track and its credit")
    return result


# ---------------------------------------------------------------- plan

def lyria_turn(day: Date, n: int) -> bool:
    import music_rotation
    return music_rotation.lyria_turn("velocity", day, n)


def plan(now: datetime, day: Date | None = None) -> dict:
    day = day or target_day(now)
    by_id = {t["id"]: t for t in pool()}
    posts = []
    for n in range(1, POSTS + 1):
        eid = edition(day, n)
        first = picks(day, n)[0]
        slots = {}
        for p in PLATFORMS:
            moment = (post_windows.plan_velocity_x(eid, now)[0] if p == "x"
                      else post_windows.plan_velocity(p, eid, now))
            slots[p] = post_windows.describe(moment) if moment else "no slot"
        posts.append({"edition_id": eid, "track": first, "track_title": by_id[first]["title"],
                      "lyria": lyria_turn(day, n),
                      "planned_slots_before_pending_posts": slots})
    return {"day": day.isoformat(), "posts": posts, "submit_order": list(ORDER),
            "routing": {"video": list(VIDEO_PLATFORMS), "art": list(ART_PLATFORMS),
                        "pin_2x3": list(PIN_PLATFORMS)}}


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    fails = []

    def ok(label, cond):
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            fails.append(label)

    tracks = pool()
    ids = [t["id"] for t in tracks]
    local = {t["id"] for t in json.loads(LOCAL_MUSIC.read_text())["tracks"]}
    import music_rotation
    ok("the velocity pool shares no track with the deck, roundup, film or one-off library",
       not (set(ids) & (local | set(music_rotation.ORDER) | {"lightless_dawn", "sallie_gooden_1923"})))
    ok("every pool track has an incompetech URL, a mirror, an exact size and the CC BY 4.0 licence",
       all(t.get("url", "").startswith("https://incompetech.com/") and t.get("mirror", "").startswith("https://archive.org/")
           and isinstance(t.get("size_bytes"), int) and t["size_bytes"] > 100000 and t.get("licence") == "CC BY 4.0"
           and t.get("artist") == "Kevin MacLeod" for t in tracks))
    ok("pool IDs are unique", len(set(ids)) == len(ids))
    seq = [picks(Date(2026, 12, 1) + timedelta(days=d), n)[0] for d in range(120) for n in range(1, POSTS + 1)]
    ok("no two velocity posts in a row ever share a track (120 days)", all(a != b for a, b in zip(seq, seq[1:])))
    ok("the pool is walked in full before a track comes back",
       all(len(set(seq[i:i + len(ids)])) == len(ids) for i in range(0, len(seq) - len(ids))))
    for d in range(30):
        day = Date(2026, 12, 6) + timedelta(days=d)
        for n in range(1, POSTS + 1):
            others = {picks(day, k)[0] for k in range(1, POSTS + 1) if k != n}
            if set(picks(day, n)[1:]) & others:
                fails.append("fallback order offers a neighbour's track")
    ok("a fallback never takes a neighbouring post's track", "fallback order offers a neighbour's track" not in fails)
    ok("an 11:30 PM Central run plans tomorrow",
       target_day(datetime(2026, 12, 7, 5, 30, tzinfo=timezone.utc)) == Date(2026, 12, 7))
    ok("a run that slipped past midnight plans the day it is in",
       target_day(datetime(2026, 12, 7, 7, 0, tzinfo=timezone.utc)) == Date(2026, 12, 7))

    with tempfile.TemporaryDirectory() as t:
        cache = Path(t)
        first = {x["id"]: x for x in tracks}[picks(Date(2026, 12, 7), 1)[0]]

        def short(url, dest):
            dest.write_bytes(b"x" * 10)

        ok("a download of the wrong size is refused", download(first, cache / "a", short) is None)

        def exact_mirror_only(url, dest):
            if "archive.org" not in url:
                raise OSError("blocked")
            dest.write_bytes(b"\0" * first["size_bytes"])

        got = download(first, cache / "b", exact_mirror_only)
        ok("the mirror is used when incompetech is unreachable, at the exact size",
           got is not None and got.stat().st_size == first["size_bytes"])
        second_id = picks(Date(2026, 12, 7), 1)[1]
        size = {x["id"]: x for x in tracks}[second_id]["size_bytes"]

        def only_second(url, dest):
            if second_id.replace("_", " ").lower() not in url.replace("%20", " ").lower():
                raise OSError("blocked")
            dest.write_bytes(b"\0" * size)

        got = resolve_track(Date(2026, 12, 7), 1, cache / "c", only_second)
        ok("a pick that will not download moves to the next free pool track", got["id"] == second_id and "note" in got)

        def none(url, dest):
            raise OSError("blocked")

        fb = resolve_track(Date(2026, 12, 7), 1, cache / "d", none)
        ok("with no network the lane still has a credited local track, flagged for the log",
           fb["id"] in local and "fallback" in fb and Path(fb["file"]).is_file())

    clean = {"platforms": {p: f"Austin put an AI model on its permit desk this week, and {p} readers get it first."
                           for p in PLATFORMS}}
    clean["platforms"]["pinterest"] = {
        "title": "How Austin uses AI to review Texas building permits",
        "description": ("Austin put an AI model on its permit desk to sort building permits faster. What the "
                        "city of Austin tool checks, who reviews its calls and what Texas homeowners and "
                        "builders should know before they file.")}
    ok("clean copy passes", not any(check_copy(clean).values()))
    bad = json.loads(json.dumps(clean))
    bad["platforms"]["x"] = "Austin's permit desk — now with AI: a pattern emerges"
    bad["platforms"]["bluesky"] = "Follow for a new Texas AI story every day."
    bad["platforms"]["telegram"] = bad["platforms"]["linkedin"]
    del bad["platforms"]["tiktok"]
    res = check_copy(bad)
    ok("an em dash, a colon and the word pattern are refused", len(res["x"]) >= 3)
    ok("a follow line is refused", bool(res["bluesky"]))
    ok("the same words on two platforms are refused", bool(res["telegram"]))
    ok("a missing platform is refused", bool(res["tiktok"]))
    pin = json.loads(json.dumps(clean))
    pin["platforms"]["pinterest"] = "Austin permits meet AI."
    ok("Pinterest copy must be a title and a description", bool(check_copy(pin)["pinterest"]))
    pin["platforms"]["pinterest"] = {"title": "AI permits", "description": "Short."}
    ok("a Pinterest title and description that miss the search check are refused",
       len(check_copy(pin)["pinterest"]) >= 2)
    srcd = json.loads(json.dumps(clean))
    srcd["platforms"]["linkedin"] += "\n\nSources are the Bryan ISD board agenda and Community Impact."
    srcd["platforms"]["instagram"] += " Source is the district agenda."
    srcd["platforms"]["youtube"] += "\n\nSources are the Bryan ISD board agenda and Community Impact."
    res = check_copy(srcd)
    ok("a sources line in a LinkedIn or Instagram post is refused", bool(res["linkedin"]) and bool(res["instagram"]))
    ok("a sources line in the YouTube description passes", not res["youtube"])

    p = plan(datetime(2026, 12, 7, 5, 30, tzinfo=timezone.utc))
    ok("the plan names three posts with three different tracks", len({x["track"] for x in p["posts"]}) == POSTS)
    ok("exactly one of the day's three posts plays a fresh Lyria beat",
       sum(x["lyria"] for x in p["posts"]) == 1)
    ok("the plan routes every platform but Threads", "threads" not in json.dumps(p["routing"])
       and all(p["posts"][0]["planned_slots_before_pending_posts"][k] != "no slot" for k in PLATFORMS))
    ok("Telegram is submitted first", p["submit_order"][0] == "telegram" and sorted(p["submit_order"]) == sorted(PLATFORMS))
    now = datetime(2026, 12, 7, 5, 30, tzinfo=timezone.utc)
    first = True
    for x in p["posts"]:
        eid = x["edition_id"]
        tg = post_windows.plan_velocity("telegram", eid, now)
        rest_ = [post_windows.plan_velocity_x(eid, now)[0]] + [post_windows.plan_velocity(k, eid, now)
                                                             for k in PLATFORMS if k not in {"telegram", "x"}]
        first = first and all(tg < moment for moment in rest_)
    ok("each velocity post reaches Telegram before any other platform", first)

    live = json.loads(RESERVED_FILE.read_text())
    ok("the reserved list names a slug, keywords and a primary URL for every story, with an expiry",
       bool(live["stories"]) and Date.fromisoformat(live["expires"]) > Date(2026, 12, 6)
       and all(x.get("slug") and len(x.get("keywords", [])) >= 3 and x.get("primary_url", "").startswith("https://")
               for x in live["stories"]))
    ok("a reserved story is listed before it expires and dropped after",
       len(reserved(Date(2026, 12, 7))) == len(live["stories"])
       and reserved(Date.fromisoformat(live["expires"]) + timedelta(days=1)) == [])
    conroe = json.loads(json.dumps(clean))
    conroe["platforms"]["x"] = "Conroe voters get the last word on Flock license plate cameras in May."
    ok("a velocity post on a reserved story is refused by check-copy",
       bool(lane_copy_check(conroe, Date(2026, 12, 7)).get("reserved")))
    # The seven day story rule (owner, December 7th, 2026): yesterday's story, or its beat, is refused.
    told = [{"profile_username": "default", "platform": "linkedin", "success": True,
             "upload_timestamp": "2026-12-07T15:00:00Z", "request_id": "r1",
             "post_title": "Kodiak sand trucks with nobody in the cab haul frac sand on Permian Basin roads."}]
    def told_reader(path):
        if path.startswith("/uploadposts/schedule"):
            return 200, {"scheduled_posts": []}
        return 200, {"history": told if "page=1" in path else []}
    at = datetime(2026, 12, 8, 13, tzinfo=timezone.utc)
    import story_guard
    ledger, story_guard.TOPICS = story_guard.TOPICS, Path(tempfile.mkdtemp()) / "none.json"
    try:
        again = story_check({"platforms": {"linkedin": "Kodiak trucks with nobody in the cab now run Permian Basin sand at night."}},
                            reader=told_reader, now=at)
        beat = story_check({"platforms": {"linkedin": "Waabi's autonomous trucks now haul cement to a West Texas campus."}},
                           reader=told_reader, now=at)
        fresh = story_check({"platforms": {"linkedin": "Galveston police test AI on cold case homicides."}},
                            reader=told_reader, now=at)
        blind = story_check({"platforms": {"linkedin": "Galveston police test AI on cold case homicides."}},
                            reader=lambda path: (500, {}), now=at)
    finally:
        story_guard.TOPICS = ledger
    ok("yesterday's story is refused by check-copy", bool(again) and "story told on 2026-12-07" in again[0])
    ok("yesterday's beat (autonomous trucks) is refused too", bool(beat) and "topic told" in beat[0])
    ok("a new story passes the story rule", fresh == [])
    ok("an unreadable week of posts refuses the pick rather than guessing", bool(blind))
    ok("the same copy passes the plain copy rules a one-off post runs", not any(check_copy(conroe).values()))
    ok("a reserved story is matched by its primary URL alone",
       bool(reserved_hits({"platforms": {}, "first_comment": live["stories"][0]["primary_url"]}, Date(2026, 12, 7))))
    ok("an unrelated story is not held", not reserved_hits(clean, Date(2026, 12, 7)))

    print(f"{'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    pl = sub.add_parser("plan")
    pl.add_argument("--date", help="Central date the posts go out (default: from the clock)")
    tr = sub.add_parser("track")
    tr.add_argument("--edition", required=True)
    tr.add_argument("--cache", type=Path, default=Path("out/velocity/music"))
    tr.add_argument("--out", type=Path, required=True, help="where to write the track record JSON")
    rl = sub.add_parser("reel")
    rl.add_argument("slides", nargs="+")
    rl.add_argument("--track-json", type=Path, required=True)
    rl.add_argument("--copy", type=Path, required=True)
    rl.add_argument("--plates-dir", type=Path)
    rl.add_argument("--out", type=Path, required=True)
    rl.add_argument("--pinterest-out", type=Path, required=True)
    cc = sub.add_parser("check-copy")
    cc.add_argument("copy", type=Path)
    cc.add_argument("--edition", help="velocity-YYYY-MM-DD-N, so its own earlier deliveries never count against it")
    cc.add_argument("--major", help="why this repeat is a major new development (logged); 20 characters or more")
    rc = sub.add_parser("recent")
    rc.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    now = datetime.now(timezone.utc)
    if a.cmd == "plan":
        print(json.dumps(plan(now, Date.fromisoformat(a.date) if a.date else None), indent=1))
    elif a.cmd == "track":
        parts = post_windows.velocity_parts(a.edition)
        if not parts:
            ap.error("--edition must be velocity-YYYY-MM-DD-N")
        track = resolve_track(parts[0], parts[1], a.cache)
        track["credit"] = credit(track)
        track["lyria"] = lyria_turn(parts[0], parts[1])
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(track, indent=1))
        print(json.dumps(track))
    elif a.cmd == "reel":
        print(json.dumps(reel(a.slides, a.out, a.copy, a.plates_dir, json.loads(a.track_json.read_text()),
                              a.pinterest_out)))
    elif a.cmd == "check-copy":
        copy = json.loads(a.copy.read_text())
        res = lane_copy_check(copy)
        story = story_check(copy, a.edition, a.major)
        if story:
            res["story"] = story
        print(json.dumps(res, indent=1))
        return 1 if any(res.values()) else 0
    elif a.cmd == "recent":
        # One line per story told (any platform, published or queued) with the names, places and beats
        # the seven day story rule matches on, so the pick reads what check-copy will refuse.
        import story_guard
        import upload_post_rest as rest
        held = reserved(now.date())
        try:
            items = story_guard.coverage(lambda route, query: rest.read(route, query, rest.transport), now)
        except (RuntimeError, OSError, ValueError):
            print(json.dumps({"reserved_for_oneoffs": held}, indent=1))
            raise SystemExit("velocity: history unreadable, so recent posts are unknown")
        items += story_guard.ledger_items(story_guard.central_day(now))
        stories = story_guard.recent([i for i in items if i["at"] >= now - timedelta(days=a.days)])
        print(json.dumps({"reserved_for_oneoffs": held, "told": stories}, indent=1))
    else:
        ap.print_help()
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
