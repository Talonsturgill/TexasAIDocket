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
  owed       exit 4 while tonight's three editions are not all claimed and no `short` record names
             a real cause (called by `paid_outputs.py verify`, the run's last command)
  short      record why fewer than three went out (no_story, held or outage, with a note)
  build      the post's whole free rebuild in one call (scripts/velocity/build.py): scenes, textcheck,
             plates, stills, track, reel, video_fix, dailies; `stills` and `scene-plan` beside it
  publish    the approved post to every platform in one call (scripts/velocity/publish.py): captions.json
             through check-copy, the pin, one manifest per platform, every dry run, then each upload
             through scripts/upload_post_rest.py (Telegram first) and platform coverage; safe to rerun
  facts      check a post's fact pack (claims.json): three or more claims, each with its id, the
             fact, the URL it was read at and the source's own words, and the story's stakes, who
             and fresh source date; the research pass writes it, the post agent starts from it
  recent     each story told in the last seven days on any platform, published or queued, with the
             names, places and beats the seven day story rule (scripts/story_guard.py) matches on,
             with the stories config/oneoff_reserved.json holds for one-off posts
  --self-test prove the rules above can go red

Tracks. assets/velocity/tracks.json lists licensed beats that no other Texas lane uses (T, December
17th, 2026: real publicly usable tracks, modern hip-hop, vibey, electro disco, boom bap, soul trap, with
the attribution in the end credits). Post n on day d takes POOL[(3 * d + n - 1) % len(POOL)], so the
three posts of a day differ, the last post of a day differs from the first of the next, and the pool is
walked in full before any track comes round again. Because the pool is disjoint from every other lane,
a velocity Reel can never sit next to another Texas post with the same track. When a pick will not
download, the next pool track that the neighbouring posts are not using is tried, and only when none
downloads does it fall back to a local track scripts/music_rotation.py allows for one-offs that day.
deck_reel.py renders the credit over the video's last 1.6 s, so every platform's copy carries it.

Lyria. Velocity played one fresh Lyria beat a day until scripts/music_rotation.py VELOCITY_LYRIA_END
(December 19th, 2026); from then every velocity post plays a licensed track.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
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
LIMITS = {"x": 280, "bluesky": 300, "telegram": 900, "pinterest": 500, "linkedin": 3000,   # Pinterest: Upload-Post maxLength 500
          "facebook": 2200, "instagram": 2200, "tiktok": 2200, "youtube": 5000}


# HERO-POST DEPTH ON EVERY POST (owner, December 7th, 2026, on the three a day: "when I give you tasks
# that include doing multiple posts... your quality drops like 50%", and "every single post that you do,
# I don't care if it's big or small... it has to be just brilliantly polished, it can't just be slop").
# LinkedIn is the hero platform: a LinkedIn commenter on the sister brand the day before said people cover data
# centers "without just doing AI videos", which the owner read as a video with AI tells. So each
# velocity post is held to the daily film's standard (story-specific illustration, a new picture
# every few seconds, no text-card slideshow), and the checks below make that the floor in code:
#   * DEPTH: the reporting depth of the caption on the platforms people read (LinkedIn most);
#   * SCENES: enough pictures for the video, short words on them, and no picture used twice;
#   * REVIEW: an independent reviewer passed every scene and the hero art at full size, naming no
#     AI tell from AI_TELLS. `approve` writes approved.json with each file's SHA-256, and the upload
#     helper refuses any velocity media that file does not name.
DEPTH = {"linkedin": (900, 3), "facebook": (300, 2), "instagram": (250, 2)}
SCENES = (6, 10)
# THE FILM'S LENGTH IS SET BEFORE A WORD IS PAID FOR (December 11th, 2026). The first velocity films ran
# 39 to 64 s against playbook L3's 20 to 35, and each cut down cost new paid takes. The voiced lines
# (velocity.py timeline) may hold at most VOICED_WORDS words, which the velocity voice reads in about
# 27 s; with the gaps, the payoff pause and the payoff hold the film lands near 33 s.
VOICED_WORDS = 80
SENTENCE_WORDS = 16       # playbook S4, one new fact per sentence; a caption page holds a short sentence
# Review is bounded (December 11th, 2026: a redraw loop has no end unless the code gives it one). The
# independent reviewer looks at most REVIEW_ROUNDS times; after the last round only a wrong fact on screen
# or a real likeness still blocks a scene, and every other tell left is reported with the post.
REVIEW_ROUNDS = 2
# A torn, smeared, doubled or blurry face or eye blocks in every round (December 17th, 2026: T found the
# day's Texas film on LinkedIn with blurred eyes and torn faces, and LinkedIn tagged it). Never a craft note.
ALWAYS_BLOCKS = ("wrong_fact_on_screen", "real_likeness_or_brand_mark", "torn_or_blurry_face")
HEADLINE_WORDS = 8
KICKER_WORDS = 4
NEAR_DUPLICATE = 6.0  # mean absolute difference, 0 to 255, of two 48x60 greyscale thumbnails
AI_TELLS = ("warped_or_garbled_text", "generic_ai_face", "broken_anatomy_or_hands", "uncanny_motion",
            "filler_visual", "stock_or_template_look", "text_card_slide", "real_likeness_or_brand_mark",
            "wrong_fact_on_screen", "torn_or_blurry_face")


def depth_problems(platform: str, text) -> list[str]:
    if platform not in DEPTH or not isinstance(text, str):
        return []
    chars, paras = DEPTH[platform]
    found = []
    body = text.strip()
    if len(body) < chars:
        found.append(f"{platform} copy is {len(body)} characters; a velocity post carries hero-post "
                     f"reporting depth there ({chars} or more)")
    count = len([p for p in re.split(r"\n\s*\n", body) if p.strip()])
    if count < paras:
        found.append(f"{platform} copy has {count} paragraph{'s' if count != 1 else ''}; it needs {paras} or more")
    return found


def scene_files(folder: Path) -> list[Path]:
    return sorted(p for p in Path(folder).glob("scene-*.png") if not p.stem.endswith("-plate"))


def thumb(path: Path):
    from PIL import Image
    import numpy as np
    with Image.open(path) as im:
        return np.asarray(im.convert("L").resize((48, 60)), dtype=float)


def scene_problems(scenes: list[Path], copy: dict, plates_dir: Path | None) -> list[str]:
    """The video's floor before it renders: scene count, short words on each picture, no repeat."""
    found = []
    low, high = SCENES
    if not low <= len(scenes) <= high:
        found.append(f"the video has {len(scenes)} scenes; a velocity video has {low} to {high}, a new picture every few seconds")
    rows = copy.get("slides", []) if isinstance(copy, dict) else []
    if len(rows) != len(scenes):
        found.append(f"copy.json has {len(rows)} scene rows for {len(scenes)} scenes")
    for row in rows:
        n = row.get("n", "?")
        if len(str(row.get("headline", "")).split()) > HEADLINE_WORDS:
            found.append(f"scene {n} sets more than {HEADLINE_WORDS} words on the picture; the picture "
                         "tells it and the voice carries the rest")
        if len(str(row.get("kicker", "")).split()) > KICKER_WORDS:
            found.append(f"scene {n} kicker is over {KICKER_WORDS} words")
    pics = [(p, (Path(plates_dir) / (p.stem + "-plate.png")) if plates_dir else p) for p in scenes]
    missing = [str(plate.name) for _, plate in pics if not plate.is_file()]
    if missing:
        found.append("word-free plate missing for " + ", ".join(missing))
        return found
    thumbs = [(p.name, thumb(plate)) for p, plate in pics]
    for i in range(len(thumbs)):
        for j in range(i + 1, len(thumbs)):
            diff = float(abs(thumbs[i][1] - thumbs[j][1]).mean())
            if diff < NEAR_DUPLICATE:
                found.append(f"{thumbs[j][0]} is the same picture as {thumbs[i][0]} (difference {diff:.1f}); "
                             "every scene is its own drawing")
    return found


def review_problems(review: dict, scene_count: int) -> list[str]:
    """An independent reviewer's verdict on every scene and the hero art, at full size."""
    found = []
    if not isinstance(review, dict) or not str(review.get("reviewer", "")).strip():
        return ["review.json must name its reviewer, an agent that did not draw the post"]
    entries = list(review.get("scenes") or [])
    seen = {e.get("n") for e in entries if isinstance(e, dict)}
    if seen != set(range(1, scene_count + 1)):
        found.append(f"review.json covers scenes {sorted(x for x in seen if isinstance(x, int))}, not 1 to {scene_count}")
    hero = review.get("hero")
    if not isinstance(hero, dict):
        found.append("review.json has no verdict on the hero art")
    final = int(review.get("round") or 1) >= REVIEW_ROUNDS
    for label, entry in [(f"scene {e.get('n')}", e) for e in entries if isinstance(e, dict)] + \
                        ([("hero art", hero)] if isinstance(hero, dict) else []):
        tells = entry.get("ai_tells")
        if not isinstance(tells, list):
            found.append(f"{label} review lists no ai_tells (an empty list means none seen)")
            continue
        if final and not any(t in ALWAYS_BLOCKS for t in tells):
            continue        # the last review round: craft notes are reported, never a hold
        if entry.get("verdict") != "pass":
            found.append(f"{label} did not pass review: {entry.get('note', 'no note')}")
        if tells:
            found.append(f"{label} shows AI tells: " + ", ".join(map(str, tells)))
        if entry.get("story_specific") is not True:
            found.append(f"{label} is not drawn for this story")
    unknown = {t for e in entries + ([hero] if isinstance(hero, dict) else []) if isinstance(e, dict)
               for t in (e.get("ai_tells") or []) if t not in AI_TELLS}
    if unknown:
        found.append("unknown AI tells " + ", ".join(sorted(map(str, unknown))) + "; use the names in AI_TELLS")
    return found


APPROVED = "approved.json"
APPROVED_MEDIA = ("reel.mp4", "reel_facebook.mp4", "reel_pinterest.mp4", "pin.png")


def approve(folder: Path, edition_id: str) -> dict:
    """Check the post's scenes and its review, then record the SHA-256 of every file it may upload."""
    folder = Path(folder)
    copy = json.loads((folder / "copy.json").read_text())
    scenes = scene_files(folder)
    problems = scene_problems(scenes, copy, folder)
    problems += story_stakes_problems(copy, velocity_day(edition_id))
    review_path = folder / "review.json"
    problems += review_problems(json.loads(review_path.read_text()) if review_path.is_file() else {}, len(scenes))
    heroes = sorted(p for p in folder.glob("hero.*") if p.suffix.lower() in {".png", ".jpg", ".jpeg"})
    if len(heroes) != 1:
        problems.append(f"the post needs exactly one hero.png or hero.jpg, found {len(heroes)}")
    if not (folder / "reel.mp4").is_file():
        problems.append("reel.mp4 is missing")
    if problems:
        raise SystemExit("velocity: not approved\n- " + "\n- ".join(problems))
    files = {p.name: sha256(p) for p in [*(folder / n for n in APPROVED_MEDIA), *heroes, *scenes] if p.is_file()}
    record = {"edition_id": edition_id, "approved_at": datetime.now(timezone.utc).isoformat(),
              "reviewer": json.loads(review_path.read_text())["reviewer"], "files": files}
    (folder / APPROVED).write_text(json.dumps(record, indent=1))
    return record


STILL_CAUSES = {
    "held_twice": "the review room or a gate refused the video twice, with a fix round between",
    "voice": "the voice could not be made (the provider refused or failed after its retries)",
    "render": "the video could not be rendered or mixed after its retries",
}
FALLBACK = "fallback.json"
FIX_BUILDS = 3
STILL_PLATFORMS = ("instagram", "facebook", "tiktok", "linkedin")   # YouTube takes no photo post


def still(folder: Path, edition_id: str, cause: str, note: str, now: datetime | None = None) -> dict:
    """The bottom rung (owner, December 9th, 2026: no exit from the loop). A post whose video cannot
    be made tonight goes out as its reviewed pictures: the hero art and every scene the reviewer
    passed, with the copy that passed check-copy. It needs no voice, render or room, so the night
    always has a way to finish. The pictures still pass an independent review; only the video is
    dropped, and YouTube waits for a remade video. Writes approved.json (pictures only) and the
    fallback.json the upload helper reads."""
    folder = Path(folder)
    if cause not in STILL_CAUSES:
        raise SystemExit(f"velocity: still --cause must be one of {sorted(STILL_CAUSES)}")
    if len(note.strip()) < SHORT_NOTE_MIN:
        raise SystemExit(f"velocity: still --note names what failed and what was tried ({SHORT_NOTE_MIN} characters or more)")
    if cause == "held_twice":
        # VIDEO FIRST, IN CODE (owner, December 11th, 2026: "the purpose of this automation is to make a
        # damn video"). That night all three posts went out as stills because the room could not release
        # a video. The room now always releases one by its last round (director_room.LANE_MAX_ROUNDS), so
        # held_twice is only for a sealed film the sound and motion check refused on FIX_BUILDS builds.
        import director_room
        plan = folder / "scene_plan.json"
        sealed = plan.is_file() and director_room.approved(plan)[0]
        builds = len(list(folder.glob("fix*.json"))) + len(list((folder / "fixes").glob("*.json")))
        if not sealed:
            raise SystemExit("velocity: still refused. The room releases a video by its last round; finish the "
                             "room (director_room.py approve), render the film and send it. A still is never the "
                             "answer to a room that has not ended.")
        if builds < FIX_BUILDS:
            raise SystemExit(f"velocity: still refused. A sealed film goes through the sound and motion fix loop "
                             f"at least {FIX_BUILDS} times (keep each fix.json in fixes/) before a still is allowed.")
    copy_path = folder / "copy.json"
    stakes = story_stakes_problems(json.loads(copy_path.read_text()) if copy_path.is_file() else {},
                                   velocity_day(edition_id))
    if stakes:
        raise SystemExit("velocity: still refused\n- " + "\n- ".join(stakes))
    review_path = folder / "review.json"
    review = json.loads(review_path.read_text()) if review_path.is_file() else {}
    if not str(review.get("reviewer", "")).strip():
        raise SystemExit("velocity: a still needs review.json from an agent that did not draw the post")
    heroes = sorted(p for p in folder.glob("hero.*") if p.suffix.lower() in {".png", ".jpg", ".jpeg"})
    hero = review.get("hero")
    problems = []
    if len(heroes) != 1:
        problems.append(f"the post needs exactly one hero.png or hero.jpg, found {len(heroes)}")
    if not (isinstance(hero, dict) and hero.get("verdict") == "pass" and hero.get("ai_tells") == []
            and hero.get("story_specific") is True):
        problems.append("the hero art did not pass review clean; redraw it, a still goes out only on reviewed art")
    if problems:
        raise SystemExit("velocity: still refused\n- " + "\n- ".join(problems))
    passed = {e.get("n") for e in review.get("scenes") or [] if isinstance(e, dict) and e.get("verdict") == "pass"
              and e.get("ai_tells") == [] and e.get("story_specific") is True}
    scenes = [p for i, p in enumerate(scene_files(folder), 1) if i in passed]
    photos = [heroes[0], *scenes][:10]
    files = {p.name: sha256(p) for p in [*photos, *(folder / n for n in ("pin.png",))] if p.is_file()}
    when = (now or datetime.now(timezone.utc)).isoformat(timespec="seconds")
    (folder / APPROVED).write_text(json.dumps({"edition_id": edition_id, "approved_at": when, "still": True,
                                               "reviewer": review["reviewer"], "files": files}, indent=1))
    record = {"edition_id": edition_id, "lane": "velocity", "rung": "still", "passed": False, "at": when,
              "cause": cause, "reason": STILL_CAUSES[cause] + ": " + note.strip(),
              "platforms": {pl: "photos" for pl in STILL_PLATFORMS}, "waits_for_the_video": ["youtube"],
              "photos": {p.name: files[p.name] for p in photos}}
    (folder / FALLBACK).write_text(json.dumps(record, indent=1) + "\n")
    return record


def pool() -> list[dict]:
    return json.loads(POOL_FILE.read_text())["tracks"]


def target_day(now: datetime) -> Date:
    """The Central date the posts go out. The run starts about 11 PM Central, so an evening run
    plans tomorrow; a run that slipped past midnight plans the day it is in."""
    local = post_windows.to_local(now.astimezone(timezone.utc))
    # December 11th, 2026: the 7 PM Central velocity routine fired at 5:49 PM and planned that same day. Any run
    # from 3 PM on plans tomorrow; a run that slipped past midnight still plans the day it is in.
    return local.date() + timedelta(days=1) if local.hour >= 15 else local.date()


def velocity_day(edition_id: str) -> Date | None:
    m = re.fullmatch(r"velocity-(\d{4}-\d{2}-\d{2})-\d", str(edition_id))
    return Date.fromisoformat(m.group(1)) if m else None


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
    """The track's exact bytes from its URL, or its mirror when it has one, or None."""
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
    """One line naming the track, its author, where it is from and its licence (deck_reel.credit_lines
    gives the two lines the video and the captions carry)."""
    import deck_reel
    first, second = deck_reel.credit_lines(track)
    return f"{first}, {second[0].lower()}{second[1:]}"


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
    problems += depth_problems(platform, text)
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


# THE STORY MATTERS (owner, December 9th, 2026: "make that part of the requirement... the story
# matters. It's relevance matters. Timing matters."). The sister brand's best post of the week was a
# plain photo about a power line and what it means for local power bills (25,177 people on
# Facebook against 9 to 21 for its other photo posts); its weakest were policy stories that said
# nothing about who pays or gains. So every velocity post names, in `copy.json` under `story`, what
# it touches in Texans' lives, who in Texas is affected and how, and the date of its newest source.
# check-copy, approve and still all refuse a post without them. The slot side of timing is already
# code: the upload helper schedules every velocity post only inside VELOCITY_WINDOWS
# (scripts/post_windows.py), the Central-time hours each platform's Texas audience is online.
STAKES = {
    "money": "what Texans pay, earn, owe or are taxed",
    "power": "the grid, power bills, outages, data center load",
    "jobs": "hiring, layoffs, wages, the work people do",
    "schools": "students, teachers, school districts, universities",
    "land_water": "land, water, ranches, farms, where things get built",
    "local_fight": "a vote, lawsuit, permit or city or county fight people are taking sides in",
}
STORY_FRESH_DAYS = 7      # the widened pass; the first pass looks at the last 72 hours
WHO_MIN = 40


def _texas_names() -> set[str]:
    try:
        data = json.loads((REPO / "assets" / "geo" / "tx-gazetteer.json").read_text())
    except (OSError, ValueError):
        return set()
    places = data.get("places")
    names = places.keys() if isinstance(places, dict) else (p.get("name", "") for p in places or [] if isinstance(p, dict))
    return {n.split(" (")[0].lower() for n in names if len(n.split(" (")[0]) >= 4}


def story_stakes_problems(copy: dict, day: Date | None = None, names: set[str] | None = None) -> list[str]:
    story = copy.get("story") if isinstance(copy, dict) else None
    if not isinstance(story, dict):
        return ["copy.json has no `story` {stakes, who, source_date}: name what this story touches in "
                "Texans' lives (" + ", ".join(STAKES) + "), who in Texas is affected and how, and the "
                "date of its newest source"]
    found = []
    stakes = story.get("stakes")
    if not isinstance(stakes, list) or not stakes or any(s not in STAKES for s in stakes):
        found.append("story.stakes is one or more of " + ", ".join(STAKES) + "; a story that touches none "
                     "of them is not a velocity story, pick another")
    who = str(story.get("who") or "").strip()
    low = who.lower()
    names = _texas_names() if names is None else names
    if len(who) < WHO_MIN:
        found.append(f"story.who is one plain sentence ({WHO_MIN} characters or more) on who in Texas is "
                     "affected and how")
    elif "texa" not in low and not any(re.search(r"\b" + re.escape(n) + r"\b", low) for n in names):
        found.append("story.who names no Texans and no Texas place")
    try:
        src = Date.fromisoformat(str(story.get("source_date")))
    except ValueError:
        found.append("story.source_date is the newest source's date, YYYY-MM-DD")
    else:
        today = day or datetime.now(timezone.utc).date()
        if src > today:
            found.append(f"story.source_date {src} is after {today}")
        elif (today - src).days > STORY_FRESH_DAYS:
            found.append(f"the newest source is {(today - src).days} days old; a velocity story is from "
                         f"the last {STORY_FRESH_DAYS} days")
    return found


# THE FACT PACK (December 17th, 2026, measured on the night's run). The one research pass had already
# read every source of the three stories, and then each velocity-post agent searched and fetched the
# same story again before its script: sixteen to twenty research turns a post, and the pages it read
# stayed in its context for the 250 turns after them, re-read on every one. So the research pass now
# writes each pick's `claims.json` from the sources it read (every number, name, date and quote with
# its URL and the source's own words, the story's stakes, who and source date), `velocity.py facts`
# refuses a pack that is not complete, and the post agent starts from it and writes only the take.
# The fact rules are the same; they are kept once, by the agent that read the sources.
FACT_MIN_CLAIMS = 3
QUOTE_MIN = 12
_URL = re.compile(r"^https?://[^/\s]+\.[^/\s]+")


def fact_pack_problems(pack: dict, edition_id: str, day: Date | None = None,
                       names: set[str] | None = None) -> list[str]:
    if not isinstance(pack, dict):
        return ["claims.json is not a JSON object"]
    found = []
    if pack.get("edition_id") != edition_id:
        found.append(f"claims.json edition_id is {pack.get('edition_id')!r}, not {edition_id}")
    claims = pack.get("claims")
    if not isinstance(claims, list) or len(claims) < FACT_MIN_CLAIMS:
        found.append(f"claims.json holds {len(claims) if isinstance(claims, list) else 0} claims; a post needs "
                     f"{FACT_MIN_CLAIMS} or more, each read in its source today")
    else:
        seen = set()
        for i, c in enumerate(claims, 1):
            if not isinstance(c, dict):
                found.append(f"claim {i} is not an object")
                continue
            cid = str(c.get("id") or "").strip()
            label = cid or f"claim {i}"
            if not cid or cid in seen:
                found.append(f"{label}: every claim has its own id (c1, c2, ...)")
            seen.add(cid)
            if len(str(c.get("claim") or "").strip()) < 10:
                found.append(f"{label}: `claim` is the fact itself, in a sentence")
            if not _URL.match(str(c.get("source") or "").strip()):
                found.append(f"{label}: `source` is the URL it was read at")
            if len(str(c.get("quote") or "").strip()) < QUOTE_MIN:
                found.append(f"{label}: `quote` is the source's own words for it ({QUOTE_MIN} characters or more)")
    if not isinstance(pack.get("cut", []), list):
        found.append("`cut` is a list of the claims left out and why")
    found += [p.replace("copy.json", "claims.json") for p in story_stakes_problems(pack, day, names)]
    return found


def facts_report(folder: Path, edition_id: str) -> dict:
    path = folder / "claims.json"
    try:
        pack = json.loads(path.read_text())
    except (OSError, ValueError) as e:
        return {"ok": False, "problems": [f"{path}: {e}"]}
    problems = fact_pack_problems(pack, edition_id)
    claims = pack.get("claims") if isinstance(pack.get("claims"), list) else []
    hosts = {re.sub(r"^https?://(www\.)?", "", str(c.get("source", ""))).split("/")[0]
             for c in claims if isinstance(c, dict)}
    return {"ok": not problems, "claims": len(claims), "sources": len(hosts - {""}),
            "take": bool(str(pack.get("take") or "").strip()), "problems": problems}


def lane_copy_check(copy: dict, today: Date | None = None) -> dict[str, list[str]]:
    """check-copy for a velocity post: the copy rules plus the reserved one-off stories. The one-off
    posts themselves run check_copy alone (the story kit), since they are the stories held."""
    out = check_copy(copy)
    held = reserved_hits(copy, today)
    if held:
        out["reserved"] = held
    stakes = story_stakes_problems(copy, today)
    if stakes:
        out["stakes"] = stakes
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
    """The seven day story rule (owner, December 7th, 2026) for a velocity post, before it is built,
    per platform (owner, December 8th, 2026: "It should be per platform on the deduplication checks"):
    each platform's copy is checked against the last seven days on that same platform, published or
    queued. The pick is refused only when every platform it would post on has told the story; the
    platforms that repeat are skipped at publish by upload_post_rest.story_gate. Returns the reasons
    it is refused (empty when it may run). See scripts/story_guard.py."""
    import story_guard
    import upload_post_rest as rest
    targets = {story_guard.norm_platform(k): str(v) for k, v in copy.get("platforms", {}).items() if v}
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
    refused = []
    for platform, text in sorted(targets.items()) or [(None, "")]:
        result = story_guard.check(text, items, now, exclude_ids=own, platform=platform)
        allowed, reason = story_guard.decide(result, edition, major)
        if allowed and major and result["verdict"] != "CLEAR":
            story_guard.log_override({"at": now.isoformat(), "edition_id": edition, "platform": platform,
                                      "verdict": result["verdict"], "reason": major.strip(),
                                      "matches": [m["day"] + " " + m["headline"][:80] for m in result["matches"][:5]]})
        if allowed:
            return []
        refused.append("story: " + reason)
    return refused


# ---------------------------------------------------------------- reel

def script_problems(rows: list[dict]) -> list[str]:
    """The voiced script's length and sentences, checked before any take is paid for."""
    import deck_reel
    import reel_voice
    with deck_reel.styled("velocity"):
        lines = deck_reel.voiced_lines(rows)
    words = sum(len(l.split()) for l in lines if l)
    out = []
    if words > VOICED_WORDS:
        out.append(f"the voiced script is {words} words; a velocity film reads at most {VOICED_WORDS} "
                   "(about 33 s with its pauses, playbook L3). Cut words before anything is voiced")
    for l in lines:
        for snt in reel_voice.sentences(l):
            if len(snt.split()) > SENTENCE_WORDS:
                out.append(f"{snt[:60]!r} is {len(snt.split())} words; one fact a sentence, at most {SENTENCE_WORDS}")
    # The designed effects' count against the film's planned length, before a take is paid for (December
    # 11th, 2026: the first simulated film paid for its six takes and only then failed A6 on its effects).
    import sfx as sfxlib
    # The shortest the film is likely to run, so the effects allowed here are never more than the render allows.
    est = 0.85 * (words / reel_voice.WORDS_PER_SECOND + 0.2 * len([l for l in lines if l]) + 2.4)
    cues = [{"kind": c.get("kind"), "at": None, "reason": c.get("reason")} for r in rows for c in r.get("sfx") or []]
    out += [p for p in sfxlib.cue_problems(cues, est) if "closer than" not in p]
    for i, r in enumerate(rows, 1):
        for c in r.get("sfx") or []:
            on = str(c.get("on", "")).strip()
            if on.lower() != "@cut" and on and lines[i - 1] and \
                    deck_reel.norm_word(on.split()[0]) not in {deck_reel.norm_word(w) for w in lines[i - 1].split()}:
                out.append(f"scene {i} cues a {c.get('kind')} on {on!r}, which its voiced line does not say")
    return out


def budget(rows: list[dict], edition: str | None) -> dict:
    """What a build of these rows would pay for, against what this post has left (paid_outputs EDITION_CAPS)."""
    import deck_reel
    import paid_outputs
    import reel_voice
    with deck_reel.styled("velocity"):
        lines = [l for l in deck_reel.voiced_lines(rows) if l]
    new = [l for l in lines if reel_voice.kept_take(l) is None]
    left = paid_outputs.remaining("tts", edition)
    return {"edition": edition, "lines": len(lines), "new_takes_needed": len(new), "tts_left": left,
            "music_left": paid_outputs.remaining("music", edition), "lines_without_a_take": new,
            "fits": len(new) <= left}


def reel(slides, out, copy, plates_dir, track: dict, pinterest_out=None, mix: dict | None = None,
         room_plan=None, edition: str | None = None) -> dict:
    """Build the story video with deck_reel.py in the velocity style, crediting this post's own track
    (or, on the day's Lyria turn, playing a fresh beat with no credit)."""
    import deck_reel
    copy_doc = json.loads(Path(copy).read_text()) if copy else {}
    problems = scene_problems([Path(x) for x in slides], copy_doc, Path(plates_dir) if plates_dir else None)
    rows = sorted(copy_doc.get("slides", []), key=lambda r: r.get("n", 0)) if isinstance(copy_doc, dict) else []
    problems += script_problems(rows) if rows else []
    if problems:
        raise SystemExit("velocity: the video is under the hero-post bar\n- " + "\n- ".join(problems))
    edition = edition or track.get("edition_id")
    if edition:
        os.environ["PAID_EDITION"] = edition      # this post's own share of the run's paid calls
    b = budget(rows, edition)
    if not b["fits"]:
        kept = sorted(__import__("reel_voice").kept_lines())
        raise SystemExit(
            f"velocity: this build needs {b['new_takes_needed']} new voice takes and {edition} has {b['tts_left']} "
            "left (scripts/paid_outputs.py EDITION_CAPS). Nothing was paid for. Put back a wording that already "
            "has a kept take (velocity.py takes lists them; a kept take costs nothing) or fold the change into "
            "fewer lines, then build again. The video always renders from kept takes.\n- needs a take: "
            + "\n- needs a take: ".join(b["lines_without_a_take"]) + f"\n({len(kept)} kept wordings on this machine)")
    record = dict(track)
    record.setdefault("licence", "CC BY 4.0")
    deck_reel.pick_track = lambda day, lane="deck", registry=None: record
    result = deck_reel.build([Path(s) for s in slides], Path(out), Path(copy) if copy else None,
                             Path(plates_dir) if plates_dir else None, None, None,
                             Path(pinterest_out) if pinterest_out else None, "deck",
                             lyria=bool(track.get("lyria")), lyria_platform="linkedin", mix=mix,
                             room_plan=Path(room_plan) if room_plan else None, style="velocity")
    # THE UPLOAD GATE, NOW (December 11th, 2026). scripts/upload_post_rest.py refuses a velocity video that
    # scripts/video_gate.py refuses, and the first simulated film passed video_fix.py while the gate would
    # have refused it at upload on four counts. So every build reports the gate's verdict on the exact
    # file. Only the room's seal and the judge's review are still to come at this point; anything else
    # listed here is a work order for this build.
    import video_gate
    gate = video_gate.check(Path(out), kind="main")
    later = {"director_room_before_render", "cut_review_ship"}
    result["upload_gate"] = {"blocking_now": [f"[{k}] {w}" for k, w in gate["problems"] if k not in later],
                             "after_the_room_and_review": sorted({k for k, _ in gate["problems"] if k in later}),
                             # The finished file as the gate heard it: loudness, true peak, the loudest
                             # short-term moment and the voice's lead over the music, in the run's own log.
                             "finished_mix": (gate.get("facts") or {}).get("finished_mix")}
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



# ---------------------------------------------------------------- owed: three a night, in code

# THREE A NIGHT IS CHECKED IN CODE, NOT IN PROSE (owner, December 8th, 2026: "If it has a goal and
# it's supposed to output 3 stories per day, and it did not, you need to figure out what the gap is,
# and why."). The prompt has said "the lane ships three every night" since December 6th, and still
# the December 7th run claimed only velocity-2026-12-07-1, the December 8th run claimed none (its
# one search pass found one six day old story and the prompt let it post fewer), and nothing failed.
# The sister brand had the same gap until its wrap refused a night with no velocity record (its
# PR 646). Here the end of run check (`paid_outputs.py verify`, the run's last command) refuses
# a night where any of the three editions has no durable delivery claim. The lane stays isolated:
# this runs after the edition, the merge and the Gmail draft, so it can never delay them.
#
# NO EXIT FROM THE LOOP (owner, December 9th, 2026: "I've told you a million times that it is a
# requirement to put up three quality posts per day. And you keep on finding like an exit from the
# loop that does not include getting the job done."). A `short` record names what was tried, for the
# daily check, and it never clears the night: holding, skipping or posting fewer is not an end state.
# Each cause has its next rung (`LADDER`), and the bottom rung, a still post of the painted plate
# with every platform's copy, needs no voice, render or review room, so it always exists.
SHORT_CAUSES = {
    "no_story": "the widened pass (seven days, the record, alerts, stories on one platform only) found "
                "no story the seven day rule allows; the note lists each story considered and why",
    "held": "built and held by a gate (sound, picture, room, review, story rule); the note names the "
            "post, the gate and what it refused",
    "outage": "a provider or tool failed after its retries; the note names it and the error it returned",
}
SHORT_NOTE_MIN = 60
SHORT_FILE = "short.json"
LADDER = {
    "no_story": "widen to the stories that matter to Texans now (their money, power and the grid, jobs, "
                "schools, land and water, a local fight) from the last seven days, the record's items and "
                "alerts, and stories that reached only some platforms; the seven day rule still holds",
    "held": "fix exactly what the gate named and rebuild that post; on a second refusal post the same "
            "story as a still (`velocity.py still <folder> --cause held_twice`): its reviewed pictures and "
            "every platform's copy, YouTube waiting for a remade video",
    "outage": "a voice, render or model failure goes out as a still (`velocity.py still <folder> --cause "
              "voice|render`); an Upload-Post failure is retried through the helper's paced slot; a "
              "platform cap moves that platform's copy to its next paced slot and never drops the post",
}
STILL_RUNG = ("Bottom rung, always available: `velocity.py still` posts the story's reviewed pictures "
              "with every platform's copy, and needs no voice, render or review room.")


def short_path(day: Date, root: Path | None = None) -> Path:
    return (root or REPO) / "out" / "velocity" / day.isoformat() / SHORT_FILE


def short_problems(doc) -> list[str]:
    if not isinstance(doc, dict):
        return ["short.json is not an object"]
    errs = []
    if doc.get("cause") not in SHORT_CAUSES:
        errs.append(f"cause must be one of {sorted(SHORT_CAUSES)}; a story judged weak, thin or not "
                    "strong enough is never a cause")
    if len(str(doc.get("note") or "").strip()) < SHORT_NOTE_MIN:
        errs.append(f"the note names what was tried and why each missing post could not be made "
                    f"({SHORT_NOTE_MIN} characters or more)")
    return errs


def owed(day: Date, records, root: Path | None = None) -> dict:
    """What `day` still owes. `records(edition_id)` returns the durable delivery claims of one edition
    (upload_post_state.GitState.records); an edition with any claim was made and sent."""
    made, missing = [], []
    for n in range(1, POSTS + 1):
        eid = edition(day, n)
        (made if records(eid) else missing).append(eid)
    result = {"day": day.isoformat(), "owed": POSTS, "made": made, "missing": missing,
              "refused": bool(missing)}
    if missing:
        try:
            doc = json.loads(short_path(day, root).read_text())
        except (OSError, ValueError):
            doc = None
        result["short"] = doc
        cause = doc.get("cause") if isinstance(doc, dict) and not short_problems(doc) else None
        steps = [LADDER[cause]] if cause else [f"{c}: {LADDER[c]}" for c in LADDER]
        result["next"] = steps + [STILL_RUNG]
        result["why"] = (f"velocity short: {len(made)} of {POSTS}. {', '.join(missing)} have no delivery "
                         "claim. A short record explains, it never clears the night. Go back to the "
                         "Velocity lane now and make them. Next: " + " ".join(result["next"]))
    return result


def write_short(day: Date, cause: str, note: str, root: Path | None = None) -> list[str]:
    doc = {"day": day.isoformat(), "cause": cause, "note": note.strip(),
           "at": datetime.now(timezone.utc).isoformat()}
    errs = short_problems(doc)
    if errs:
        return errs
    path = short_path(day, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, indent=1))
    return []


def durable_records(edition_id: str) -> list:
    import upload_post_state
    return upload_post_state.GitState(REPO, "Talonsturgill/TexasAIDocket").records(edition_id)


def owed_now(now: datetime | None = None, day: Date | None = None, records=None) -> dict:
    return owed(day or target_day(now or datetime.now(timezone.utc)), records or durable_records)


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
    import deck_reel
    ok("every pool track has an https URL, an exact size, an artist and a licence the credit can name",
       all(t.get("url", "").startswith("https://archive.org/download/") and isinstance(t.get("size_bytes"), int)
           and t["size_bytes"] > 100000 and t.get("artist") and t.get("licence") in deck_reel.LICENCE_LINKS
           and " " not in t["url"] for t in tracks))
    ok("no pool track is a generated beat or a Kevin MacLeod track (velocity, December 18th, 2026)",
       all(t.get("artist") != "Kevin MacLeod" and "lyria" not in t["id"] for t in tracks))
    ok("every pool track's credit is two lines with the licence and its link, no colon or semicolon",
       all(len(deck_reel.credit_lines(t)) == 2 and "creativecommons.org" in deck_reel.credit_lines(t)[1]
           and not any(c in "".join(deck_reel.credit_lines(t)) for c in ":;") for t in tracks))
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
            if "mirror.example" not in url:
                raise OSError("blocked")
            dest.write_bytes(b"\0" * first["size_bytes"])

        got = download(dict(first, mirror="https://mirror.example/x.mp3"), cache / "b", exact_mirror_only)
        ok("a mirror is used when the main URL is unreachable, at the exact size",
           got is not None and got.stat().st_size == first["size_bytes"])
        second_id = picks(Date(2026, 12, 7), 1)[1]
        size = {x["id"]: x for x in tracks}[second_id]["size_bytes"]

        second_url = {x["id"]: x for x in tracks}[second_id]["url"]

        def only_second(url, dest):
            if url != second_url:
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
    # Hero-post depth (owner, December 7th, 2026): the feed bodies carry real reporting.
    para = ("Austin put an AI model on its permit desk this week. The city says the tool reads every residential "
            "site plan before a reviewer opens it and flags what is missing, so the first call to a builder "
            "comes with a full list instead of three rounds of corrections spread over six weeks.")
    why = ("For Texas builders that matters because a permit that sits is a crew that waits. The city says a "
           "person still signs every approval and the model only sorts and flags.")
    fair = ("The fair question is what happens when the flag is wrong. Austin says reviewers can overrule it "
            "and that it will publish error rates after the first quarter.")
    numbers = ("The city reviewed about 9,000 residential plans last year, and the model was trained on the "
               "rejection notes from those files rather than on anything a builder submitted for this one.")
    for p, extra in (("linkedin", f"\n\n{why}\n\n{numbers}\n\n{fair}\n\nWhat would you want a city to publish before you "
                                   "trusted a model with your permit?\n\n#TexasBuilders"),
                     ("facebook", f"\n\n{why}"), ("instagram", f"\n\n{why}")):
        clean["platforms"][p] = para.replace("this week", f"this week ({p})") + extra
    clean["platforms"]["pinterest"] = {
        "title": "How Austin uses AI to review Texas building permits",
        "description": ("Austin put an AI model on its permit desk to sort building permits faster. What the "
                        "city of Austin tool checks, who reviews its calls and what Texas homeowners and "
                        "builders should know before they file.")}
    ok("clean copy passes", not any(check_copy(clean).values()))
    thin = json.loads(json.dumps(clean))
    thin["platforms"]["linkedin"] = "Austin put an AI model on its permit desk this week."
    ok("a one-line LinkedIn caption is refused for depth", any("paragraph" in x or "characters" in x
                                                               for x in check_copy(thin)["linkedin"]))
    with tempfile.TemporaryDirectory() as tmp:
        from PIL import Image
        folder = Path(tmp)
        rows = []
        for i in range(6):
            art = Image.new("L", (48, 60), 0)
            art.paste(255, (i * 8, 0, i * 8 + 8, 60))  # each scene a different drawing
            art.save(folder / f"scene-{i + 1}-plate.png")
            (folder / f"scene-{i + 1}.png").write_bytes(b"x")
            rows.append({"n": i + 1, "kicker": "Austin permits", "headline": "The model reads every plan first"})
        ok("six distinct scenes with short words pass", scene_problems(scene_files(folder), {"slides": rows}, folder) == [])
        long = [dict(r) for r in rows]
        long[0]["headline"] = "The city of Austin now uses an AI model to read every single residential site plan"
        ok("a headline over eight words is refused", bool(scene_problems(scene_files(folder), {"slides": long}, folder)))
        (folder / "scene-3-plate.png").write_bytes((folder / "scene-2-plate.png").read_bytes())
        ok("two near-identical scenes are refused", any("duplicate" in x or "same" in x
                                                        for x in scene_problems(scene_files(folder), {"slides": rows}, folder)))
        ok("fewer than six scenes are refused", bool(scene_problems(scene_files(folder)[:4], {"slides": rows[:4]}, folder)))
        good = {"reviewer": "independent review agent",
                "scenes": [{"n": i + 1, "verdict": "pass", "ai_tells": [], "story_specific": True}
                           for i in range(6)],
                "hero": {"verdict": "pass", "ai_tells": [], "story_specific": True}}
        ok("a clean independent review passes", review_problems(good, 6) == [])
        tell = json.loads(json.dumps(good))
        tell["scenes"][2]["ai_tells"] = ["warped_or_garbled_text"]
        ok("a review that names an AI tell is refused", bool(review_problems(tell, 6)))
        unnamed = json.loads(json.dumps(good))
        unnamed["reviewer"] = ""
        ok("a review with no reviewer is refused", bool(review_problems(unnamed, 6)))
        missing = json.loads(json.dumps(good))
        del missing["hero"]
        ok("a review that skips the hero art is refused", bool(review_problems(missing, 6)))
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
    ok("exactly one of the day's three posts played a fresh Lyria beat before December 19th, 2026",
       sum(x["lyria"] for x in p["posts"]) == 1)
    later = plan(datetime(2026, 12, 19, 5, 30, tzinfo=timezone.utc))
    ok("from December 19th, 2026 no velocity post plays a generated beat", not any(x["lyria"] for x in later["posts"]))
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
        elsewhere = story_check({"platforms": {"x": "Kodiak trucks with nobody in the cab now run Permian Basin sand at night.",
                                               "linkedin": "Kodiak trucks with nobody in the cab now run Permian Basin sand at night."}},
                                reader=told_reader, now=at)
    finally:
        story_guard.TOPICS = ledger
    ok("yesterday's story is refused by check-copy", bool(again) and "story told on linkedin on 2026-12-07" in again[0])
    ok("yesterday's beat (autonomous trucks) is refused too", bool(beat) and "topic told" in beat[0])
    ok("a new story passes the story rule", fresh == [])
    ok("a story told only on LinkedIn still runs on X (per platform, owner December 8th)", elsewhere == [])
    ok("an unreadable week of posts refuses the pick rather than guessing", bool(blind))
    ok("the same copy passes the plain copy rules a one-off post runs", not any(check_copy(conroe).values()))
    ok("a reserved story is matched by its primary URL alone",
       bool(reserved_hits({"platforms": {}, "first_comment": live["stories"][0]["primary_url"]}, Date(2026, 12, 7))))
    ok("an unrelated story is not held", not reserved_hits(clean, Date(2026, 12, 7)))


    # The story matters (owner, December 9th): stakes, who and freshness, replaying the week's posts.
    day = Date(2026, 12, 10)
    names = {"abilene", "austin", "galveston"}
    grid = {"story": {"stakes": ["power", "money"], "source_date": "2026-12-08",
                      "who": "Households on the ERCOT grid around Abilene, whose bills carry the new data center's load."}}
    ok("a story with a stake, a Texan who and a fresh source passes", story_stakes_problems(grid, day, names) == [])
    ok("a post with no story block is refused", bool(story_stakes_problems({"platforms": {}}, day, names)))
    novelty = {"story": {"stakes": ["innovation"], "source_date": "2026-12-08",
                         "who": "AI researchers everywhere get a new benchmark to argue about this week."}}
    bad = story_stakes_problems(novelty, day, names)
    ok("a novelty story with no Texas stake is refused (stakes and who)",
       any("stakes" in b for b in bad) and any("no Texans" in b for b in bad))
    stale = json.loads(json.dumps(grid)); stale["story"]["source_date"] = "2026-11-30"
    ok("a ten day old source is refused", any("days old" in b for b in story_stakes_problems(stale, day, names)))
    ok("a place name alone counts as Texas", story_stakes_problems(
        {"story": {"stakes": ["local_fight"], "source_date": "2026-12-09",
                   "who": "Galveston residents split on police using AI on cold cases at Tuesday's council vote."}},
        day, names) == [])

    with tempfile.TemporaryDirectory() as tmp:
        root, d = Path(tmp), Date(2026, 12, 8)
        none_made = owed(d, lambda eid: [], root)
        ok("a night with no velocity claim is refused (December 8th: 0 of 3, nothing failed)",
           none_made["refused"] and none_made["missing"] == [edition(d, n) for n in (1, 2, 3)])
        one_made = owed(Date(2026, 12, 7), lambda eid: [{"x": 1}] if eid.endswith("-1") else [], root)
        ok("one of three is refused too (December 7th: only velocity-2026-12-07-1 claimed)",
           one_made["refused"] and "1 of 3" in one_made["why"])
        ok("three claimed editions pass", not owed(d, lambda eid: [{"x": 1}], root)["refused"])
        ok("a weak-story excuse is not a cause", bool(write_short(d, "weak", "x" * 80, root)))
        ok("a cause with no note is refused", bool(write_short(d, "no_story", "none found", root)))
        ok("a real cause with its note is written",
           write_short(d, "no_story", "Widened to seven days, the record and one-platform stories; "
                                      "Harmattan told on every platform Dec 8, Galveston told Dec 7.", root) == [])
        rec = owed(d, lambda eid: [], root)
        ok("a short night with a real cause recorded is still refused (no exit, December 9th)",
           rec["refused"] and rec["short"]["cause"] == "no_story")
        ok("the refusal names the widened state-stakes pass and the still bottom rung",
           "matter to Texans" in rec["why"] and STILL_RUNG in rec["next"])
        write_short(d, "held", "Post two was held twice by the review room for the picture; the plate "
                    "and copy are ready to go as a still.", root)
        ok("a held post's next rung is rework, then the still",
           "second refusal" in owed(d, lambda eid: [], root)["why"])

    with tempfile.TemporaryDirectory() as tmp:
        from PIL import Image
        post = Path(tmp)
        for name, shade in (("hero.png", 40), ("scene-01.png", 90), ("scene-02.png", 160)):
            Image.new("RGB", (40, 50), (shade, shade, shade)).save(post / name)
        clean = {"verdict": "pass", "ai_tells": [], "story_specific": True}
        review = {"reviewer": "velocity-reviewer", "hero": clean,
                  "scenes": [{"n": 1, **clean}, {"n": 2, "verdict": "fail", "ai_tells": ["warped hands"], "story_specific": True}]}
        (post / "review.json").write_text(json.dumps(review))
        (post / "copy.json").write_text(json.dumps({"story": {
            "stakes": ["power", "money"], "source_date": "2026-12-08",
            "who": "Households on the ERCOT grid around Abilene, whose bills carry the new data center's load."}}))
        note = "Gemini voice returned 402 three times; the reel cannot be voiced tonight, so the pictures go."
        try:
            still(post, "velocity-2026-12-09-2", "weak", note)
            ok("a still with an unknown cause is refused", False)
        except SystemExit:
            ok("a still with an unknown cause is refused", True)
        rec = still(post, "velocity-2026-12-09-2", "voice", note)
        ok("a voice failure (no reel.mp4 at all) still posts its reviewed pictures",
           not (post / "reel.mp4").exists() and set(rec["photos"]) == {"hero.png", "scene-01.png"})
        ok("a picture the reviewer failed never goes out as a still", "scene-02.png" not in rec["photos"])
        ok("the still waits on YouTube only", rec["waits_for_the_video"] == ["youtube"]
           and set(rec["platforms"]) == set(STILL_PLATFORMS))
        review["hero"] = {"verdict": "pass", "ai_tells": ["plastic skin"], "story_specific": True}
        (post / "review.json").write_text(json.dumps(review))
        try:
            still(post, "velocity-2026-12-09-2", "voice", note)
            ok("a still on hero art with AI tells is refused", False)
        except SystemExit:
            ok("a still on hero art with AI tells is refused", True)
        # Video first (December 11th, 2026): held_twice is refused while the room has not sealed a film.
        review["hero"] = clean
        (post / "review.json").write_text(json.dumps(review))
        try:
            still(post, "velocity-2026-12-09-2", "held_twice", note)
            ok("held_twice is refused before the room has sealed a film", False)
        except SystemExit as exc:
            ok("held_twice is refused before the room has sealed a film", "finish the room" in str(exc))
    # Review is bounded: after REVIEW_ROUNDS only a wrong fact or a real likeness still blocks.
    clean = {"verdict": "pass", "ai_tells": [], "story_specific": True}
    craft = {"verdict": "redo", "ai_tells": ["broken_anatomy_or_hands"], "story_specific": True, "note": "hand"}
    fact = {"verdict": "redo", "ai_tells": ["wrong_fact_on_screen"], "story_specific": True, "note": "17 not 18"}
    r1 = {"reviewer": "r", "hero": clean, "scenes": [{"n": 1, **clean}, {"n": 2, **craft}]}
    ok("a craft redo blocks in review round one", review_problems(r1, 2) != [])
    ok("the same craft note is reported, never a hold, in the last round",
       review_problems({**r1, "round": REVIEW_ROUNDS}, 2) == [])
    ok("a wrong fact on screen blocks in every round",
       review_problems({**r1, "round": REVIEW_ROUNDS, "scenes": [{"n": 1, **clean}, {"n": 2, **fact}]}, 2) != [])
    face = {"verdict": "redo", "ai_tells": ["torn_or_blurry_face"], "story_specific": True, "note": "eyes smeared"}
    ok("a torn or blurry face blocks in every round, the last one too",
       review_problems({**r1, "round": REVIEW_ROUNDS, "scenes": [{"n": 1, **clean}, {"n": 2, **face}]}, 2) != [])
    # The script's length is set before any take is paid for.
    long_rows = [{"n": i, "headline": "", "body": "Austin approved a new rule for data centers on Thursday night downtown."}
                 for i in range(1, 9)]
    ok("a script over the voiced word cap is refused before voicing",
       any("words; a velocity film reads at most" in p for p in script_problems(long_rows)))
    ok("a sentence over the cap is refused",
       any("one fact a sentence" in p for p in script_problems(
           [{"n": 1, "headline": "", "body": " ".join(["word"] * (SENTENCE_WORDS + 3)) + "."}])))
    short_rows = [{"n": 1, "headline": "", "body": "The login went dark.",
                   "sfx": [{"kind": "thud", "on": "dark", "reason": "the screen goes black on the word"}]},
                  {"n": 2, "headline": "", "body": "A phone line still works.",
                   "sfx": [{"kind": "tick", "on": "fax", "reason": "a key press on the line"}]}]
    ok("an effect cued on a word the line does not say is refused before voicing",
       any("does not say" in p for p in script_problems(short_rows)))

    # The fact pack the research pass writes for each pick (December 17th, 2026).
    eid = "velocity-2026-12-10-2"
    pack = {"edition_id": eid, "take": "", "cut": [],
            "story": {"stakes": ["power", "money"], "source_date": "2026-12-08",
                      "who": "Households on the ERCOT grid around Abilene, whose bills carry the new data center's load."},
            "claims": [{"id": f"c{k}", "claim": f"The council approved phase {k} of the campus on Tuesday.",
                        "source": "https://www.abilenetx.gov/agenda/2026-12-08",
                        "quote": f"Item {k}: motion to approve phase {k} carried 5 to 2."} for k in (1, 2, 3)]}
    ok("a complete fact pack passes", fact_pack_problems(pack, eid, day, names) == [])
    ok("a pack for another edition is refused", bool(fact_pack_problems(pack, "velocity-2026-12-10-3", day, names)))
    thin = json.loads(json.dumps(pack)); thin["claims"] = thin["claims"][:2]
    ok("a pack with two claims is refused", any("claims" in p for p in fact_pack_problems(thin, eid, day, names)))
    noquote = json.loads(json.dumps(pack)); noquote["claims"][1]["quote"] = ""
    ok("a claim with no quote from its source is refused",
       any(p.startswith("c2: `quote`") for p in fact_pack_problems(noquote, eid, day, names)))
    nourl = json.loads(json.dumps(pack)); nourl["claims"][0]["source"] = "Abilene city agenda"
    ok("a claim whose source is not a URL is refused",
       any(p.startswith("c1: `source`") for p in fact_pack_problems(nourl, eid, day, names)))
    dup = json.loads(json.dumps(pack)); dup["claims"][2]["id"] = "c1"
    ok("two claims with one id are refused", any("own id" in p for p in fact_pack_problems(dup, eid, day, names)))
    oldpack = json.loads(json.dumps(pack)); oldpack["story"]["source_date"] = "2026-11-30"
    ok("a pack whose newest source is ten days old is refused",
       any("days old" in p for p in fact_pack_problems(oldpack, eid, day, names)))
    nostory = json.loads(json.dumps(pack)); del nostory["story"]
    ok("a pack with no story block is refused, and says claims.json",
       any("claims.json has no `story`" in p for p in fact_pack_problems(nostory, eid, day, names)))
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "claims.json").write_text(json.dumps(nourl))
        rep = facts_report(Path(tmp), eid)
        ok("facts reads the folder's claims.json and reports what it refuses",
           rep["ok"] is False and rep["claims"] == 3 and rep["problems"])
        rep = facts_report(Path(tmp) / "missing", eid)
        ok("a folder with no claims.json is refused", rep["ok"] is False)
    print(f"{'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


def tools():
    """scripts/velocity/build.py: build, stills and scene-plan, the post agent's mechanical tooling."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("velocity_build", HERE / "build.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def publisher():
    """scripts/velocity/publish.py: the approved post to every platform, the publishing step's tooling."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("velocity_publish", HERE / "publish.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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
    rl.add_argument("--fix", type=Path, help="scripts/video_fix.py's fix.json: the remake's mix (and kept beat)")
    rl.add_argument("--plan", type=Path, help="the director's room plan approved for this Reel")
    rl.add_argument("--edition", help="velocity-YYYY-MM-DD-N (default: the track record's)")
    tl = sub.add_parser("timeline", help="voice the script once and write every scene's start, hold, word "
                                         "times and effect times (rig the scenes to these, assets/js/txcue.js)")
    tl.add_argument("--copy", type=Path, required=True)
    tl.add_argument("--edition", required=True)
    tl.add_argument("--out", type=Path, required=True)
    bg = sub.add_parser("budget", help="what a build would pay for against this post's share; never spends")
    bg.add_argument("--copy", type=Path, required=True)
    bg.add_argument("--edition", required=True)
    tk = sub.add_parser("takes", help="every wording that already has a kept voice take (free to reuse)")
    st = sub.add_parser("still", help="the bottom rung: post this edition as its reviewed pictures")
    st.add_argument("folder", type=Path)
    st.add_argument("--edition", required=True)
    st.add_argument("--cause", required=True, choices=sorted(STILL_CAUSES))
    st.add_argument("--note", required=True)
    cc = sub.add_parser("check-copy")
    cc.add_argument("copy", type=Path)
    cc.add_argument("--edition", help="velocity-YYYY-MM-DD-N, so its own earlier deliveries never count against it")
    cc.add_argument("--major", help="why this repeat is a major new development (logged); 20 characters or more")
    ap_ = sub.add_parser("approve", help="check the scenes and review.json, then record approved.json")
    ap_.add_argument("folder", type=Path)
    ap_.add_argument("--edition", required=True)
    ow = sub.add_parser("owed", help="exit 4 while tonight's three editions are not all claimed; prints the next rung")
    ow.add_argument("--date", help="Central date the posts go out (default: from the clock)")
    sh = sub.add_parser("short", help="record what was tried for a missing post (a record, never a pass)")
    sh.add_argument("--date", help="Central date the posts go out (default: from the clock)")
    sh.add_argument("--cause", required=True, choices=sorted(SHORT_CAUSES))
    sh.add_argument("--note", required=True)
    fc = sub.add_parser("facts", help="check a post's fact pack (claims.json) before any line is voiced")
    fc.add_argument("folder", type=Path)
    fc.add_argument("--edition", required=True)
    rc = sub.add_parser("recent")
    rc.add_argument("--days", type=int, default=7)
    tools().add_parsers(sub)        # build, stills, scene-plan (scripts/velocity/build.py)
    publisher().add_parsers(sub)    # publish (scripts/velocity/publish.py)
    a = ap.parse_args()
    if a.self_test:
        return self_test() or tools().self_test() or publisher().self_test()
    now = datetime.now(timezone.utc)
    if a.cmd in ("build", "stills", "scene-plan"):
        return tools().dispatch(a)
    if a.cmd == "publish":
        return publisher().dispatch(a)
    if a.cmd == "plan":
        print(json.dumps(plan(now, Date.fromisoformat(a.date) if a.date else None), indent=1))
    elif a.cmd == "track":
        parts = post_windows.velocity_parts(a.edition)
        if not parts:
            ap.error("--edition must be velocity-YYYY-MM-DD-N")
        track = resolve_track(parts[0], parts[1], a.cache)
        track["credit"] = credit(track)
        track["lyria"] = lyria_turn(parts[0], parts[1])
        track["edition_id"] = a.edition
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(track, indent=1))
        print(json.dumps(track))
    elif a.cmd == "reel":
        print(json.dumps(reel(a.slides, a.out, a.copy, a.plates_dir, json.loads(a.track_json.read_text()),
                              a.pinterest_out, json.loads(a.fix.read_text()).get("mix") if a.fix else None,
                              a.plan, a.edition)))
    elif a.cmd in ("timeline", "budget"):
        rows = sorted(json.loads(a.copy.read_text())["slides"], key=lambda r: r.get("n", 0))
        if a.cmd == "budget":
            print(json.dumps(budget(rows, a.edition), indent=1))
            return 0
        bad = script_problems(rows)
        if bad:
            raise SystemExit("velocity: the script is not ready to voice; nothing was paid for\n- " + "\n- ".join(bad))
        os.environ["PAID_EDITION"] = a.edition
        b = budget(rows, a.edition)
        if not b["fits"]:
            raise SystemExit(f"velocity: voicing needs {b['new_takes_needed']} new takes and {a.edition} has "
                             f"{b['tts_left']} left; nothing was paid for. Reuse kept wordings (velocity.py takes).")
        import deck_reel
        tl = deck_reel.film_timeline(rows)
        tl["edition"] = a.edition
        tl["budget_after"] = budget(rows, a.edition)
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(tl, indent=1))
        print(json.dumps({k: tl[k] for k in ("seconds", "wpm", "aligned", "accuracy")} | {"out": str(a.out)}))
    elif a.cmd == "takes":
        import reel_voice
        print(json.dumps(sorted(reel_voice.kept_lines()), indent=1))
    elif a.cmd == "still":
        print(json.dumps(still(a.folder, a.edition, a.cause, a.note), indent=1))
    elif a.cmd == "approve":
        if not post_windows.velocity_parts(a.edition):
            ap.error("--edition must be velocity-YYYY-MM-DD-N")
        print(json.dumps(approve(a.folder, a.edition), indent=1))
    elif a.cmd == "check-copy":
        copy = json.loads(a.copy.read_text())
        res = lane_copy_check(copy)
        story = story_check(copy, a.edition, a.major)
        if story:
            res["story"] = story
        print(json.dumps(res, indent=1))
        return 1 if any(res.values()) else 0
    elif a.cmd == "owed":
        res = owed_now(now, Date.fromisoformat(a.date) if a.date else None)
        print(json.dumps(res, indent=1))
        if res["refused"]:
            print("::error::" + res["why"], file=sys.stderr)
            return 4
    elif a.cmd == "short":
        errs = write_short(Date.fromisoformat(a.date) if a.date else target_day(now), a.cause, a.note)
        if errs:
            print("\n".join(errs), file=sys.stderr)
            return 1
        print(f"velocity: short record written for {a.date or target_day(now).isoformat()}")
    elif a.cmd == "facts":
        rep = facts_report(a.folder, a.edition)
        print(json.dumps(rep, indent=1))
        return 0 if rep["ok"] else 1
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
