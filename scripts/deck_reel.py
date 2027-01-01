#!/usr/bin/env python3
"""Turn the released deck into a vertical Reel that a reader can actually read.

Owner, November 30th, 2026: the daily deck also ships as a short vertical video with motion and
sound. It goes to Instagram, Facebook and YouTube Shorts; LinkedIn and TikTok keep the carousel.
Thirty days of analytics read that day showed image decks reaching 0 to 10 people each on
Instagram and Facebook while Reels from the same accounts reached about 1,200.

Owner, December 2nd, 2026, on the TSMC Brazos County Reel: no background music, and the text went
by so fast nobody could read it. The first version held each slide 3.2 seconds, set the slide at
full width so its body copy was about 27 px tall on a 1080 px frame, and laid a quiet synthesized
hum under it. This version fixes all three.

What it makes (the TYPESET Reel, used whenever clean plates exist):
- 1080x1920 at 30 fps. Each slide's art, rendered again with its words hidden
  (scripts/carousel/reel_plates.py), fills the lower frame with a slow push.
- The slide's own kicker and headline, word for word from copy.json, are set large in the upper
  frame, inside the area Instagram and Facebook leave clear of their buttons and caption. The
  headline is 60 to 96 px, with figures in the deck's accent colour.
- Every slide holds long enough to read its headline at a relaxed pace (about 3 words a second
  plus time to look at the art), never under 4.2 s. The cover holds longer and is fully set on the
  first frame, so the first frame works as the thumbnail.
- The body copy stays in the carousel and the caption. Nine slides of body copy at a pace a
  person can follow run past the 90 s Facebook allows a Reel. What the voice reads is shown,
  though, in the caption band below (December 7th, 2026).
- A licensed music track (assets/reel/music.json, Kevin MacLeod, CC BY 4.0), levelled to about
  -15 LUFS under a limiter, ends on the track's own ending (playbook A9, see below), and is
  credited, as its licence asks. Which track is scripts/music_rotation.py's answer for the date and lane (owner, December
  5th, 2026: "no two posts ever should use like the same track back to back"). The deck Reel and
  the weekly roundup Reel each have their own lane, and the daily film in TexasAIDispatch asks the
  same file, so no Texas post with music repeats the one before it. A track shorter than the Reel
  loops its body on bar lines rather than being skipped, because skipping is what used to shift the
  rotation.
- An end card carries the brand, the site and the music credit.

Owner, December 3rd, 2026: the Pinterest pin of the Lubbock deck Reel was muted for copyright.
Pinterest's audio matcher ties widely used library tracks to third-party claims and does not read
end cards. The owner wants the fix limited to Pinterest, and every other platform keeps the
MacLeod track with its credit, and Pinterest gets no music at all. So with --pinterest-out the
same frames are also written to a second file with no audio track and an end card with no music
credit. A sidecar `<file>.music.json` records the file's SHA-256 and that it carries no music, and
the Upload-Post helper refuses a Pinterest video without one.

Owner, December 6th, 2026: "idk why ur not using gemini tts and giving voice to the videos". Every
Reel this file makes is now narrated with Gemini TTS (scripts/reel_voice.py), in the daily film's
voice. Each slide's headline is read, plus its body's first sentence while the Reel stays near
VOICE_TARGET_SECONDS, word for word from copy.json. A slide holds until its line is done, the music
dips under the voice and comes back up between lines and on the end card, and the Pinterest copy
keeps the voice with no music (speech is not what Pinterest muted). If no voice can be made (no
GEMINI_API_KEY, the API down, a soundcheck that heard the wrong words twice), the Reel ships with
music only and the JSON line's `voice.reason` says why, so the run reports it.

Owner, December 6th, 2026, on the first Lyria beat: "it's approved. I don't want to use it for
every single post". On a Lyria turn (scripts/music_rotation.py `lyria_turn`, about one deck Reel in
three, never two in a row) the Reel plays a fresh beat made for it alone by scripts/facebook_music.py,
and its end card credits nothing. Every other Reel plays its rotation track with the CC BY credit,
and a beat that cannot be made falls back to that track. Every build also writes
`<out stem>_facebook.mp4` (or --facebook-out), which is the Reel itself with a sidecar saying what
it plays, so Facebook gets the same music as every other platform. Pinterest stays silent.

December 7th, 2026, growth review (findings 04-remotion move 1, 06-buildkit): the voice reads each
headline and often the body's first sentence, and a muted viewer saw only the headline, so the
body sentence was heard and never shown. A caption band now shows every spoken word, page by page,
in pages of at most two lines, with the word being spoken in the accent colour. Type is 50 px
Manrope, never under 44 px. The band stays inside the feed safe area measured in TexasAIDispatch
video-engine/src/lib/safearea.ts (bottom 26 percent and right 15 percent reserved), so it lives in
x 70 to 918 with its bottom edge at 1396 on the 1080x1920 frame, and a geometry check refuses the
build before a frame renders if any page would leave it. Timing comes from the voice (December
10th, below). The band is off when the Reel has no voice.
Every lane that renders through build() gets it: the deck Reel, the velocity lane and the roundup.

December 8th, 2026, analytics review (Upload-Post, last 30 days, Texas Instagram): every Reel whose
3-second skip rate was 30 percent or lower reached 675 to 1,383 views, every Reel above 31 percent
reached 26 to 185, and none of the 22 deck, velocity and roundup Reels got under 30 percent. Only
the daily film did, and it opens with the picture already moving. These Reels opened on a still
title card with a "01 / 09" slide counter, a push of 7 percent spread over the whole first slide,
and the caption band spelling out the headline that was already set large above it. So the opening
now works like the film's. The cover's art pulls back from OPEN_PULL larger to its framing over
OPEN_SECONDS, fastest on the first frame, so the picture moves before the first second ends (the
slow push carries on under it). No slide carries a counter. The cover's words are still fully set
on the first frame, so it still works as the thumbnail. Every lane gets this: the deck Reel, the
velocity lane and the roundup.

December 10th, 2026, film review of that day's velocity posts (playbook T1, H2, A2, L1 and A11, all
but A11 hard). The band left out the cover's headline, so the first post's captions began at 4.56 s
under a voice that began at 0.22 s, and letter-weighted timing ran the second post's captions up
to 3.2 s ahead of the voice wherever a figure was read ("$47,804" is seven letters and eight
spoken words). Now the band carries every spoken word, first to last, and its timing is the voice
as whisper.cpp hears the placed voice track (the aligner video_gate.py and the room's words.json
use), each caption word anchored to the word heard. Only a machine without the aligner falls back
to timing by syllables said inside each take, and the facts say which. Both posts' music was
silent for its first 0.9 and 1.75 s because the files open on silence, which the mix hid under the
voice, so the bed now starts at the music file's own first sound. The Reel used to end on a tail
where the last slide's words faded off and the band went dark, so it now cuts VOICE_TAIL after the
payoff's last word with the last slide set whole, and loops straight back to frame 0. The read ran
106 to 122 words a minute, so the voice is asked for a brisker pace (scripts/reel_voice.py), a
narrated slide holds for its line and a short gap, and the long pause comes before the payoff.

Later on December 10th, 2026, the judge of that day's first velocity post found 8 of its 19 captions
up 4 to 5 frames before their word (T1) and one page at 20.3 characters a second (T2): whisper.cpp's
word starts run early. So each word now starts where the placed voice track's level rises, searched
from one frame before the aligner's start (video_gate.word_onset, the same measure the gate judges T1
by on the voice stem), a page holds through its last word, and a page too fast to read moves words
to a neighbour with time to spare (pace_pages).
The same day's review found both beds cut at the Reel's end with a gain fade on a sustained groove
(playbook A9, a hard fail). The bed now plays from the music's first sound, joins the track's real
outro on a bar line with a short equal-power crossfade, and lands the final hit in the last 2 s, so
its last seconds are the file's own ending. A Lyria beat is asked for the Reel's measured length.

Without plates (the plate render failed), it falls back to the released slides whole, centred
over a blurred copy of themselves, with the same reading-pace holds and the same music.
It never edits the released artwork's content, never adds a claim, and never exceeds 88 seconds.

Usage:
  python3 scripts/deck_reel.py --out reel.mp4 --copy runs/carousel/<date>/copy.json \\
      --plates-dir <dir> --date YYYY-MM-DD slide-01.png slide-02.png ...
  python3 scripts/deck_reel.py --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from datetime import date as Date
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import facebook_music  # noqa: E402
import music_rotation  # noqa: E402
import reel_voice  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent / "shared"))
import map_check  # noqa: E402

FONTS = REPO / "assets" / "fonts"
MUSIC = REPO / "assets" / "reel" / "music.json"

W, H, FPS = 1080, 1920, 30
MAX_SECONDS = 88.0          # Facebook's Reels API takes 3 to 90 s; Instagram and Shorts take more
FADE = 0.5                  # cross-fade between slides
# No outro card and no fade at the end (playbook L1, December 9th, 2026, and December 10th, 2026).
# The Reel cuts VOICE_TAIL after the payoff's last word on the last slide, set whole: its art, its
# words and its caption are all on the last frame, so the replay jumps from a full picture to
# frame 0, never from an emptied one.
MIN_HOLD, MAX_HOLD = 4.2, 8.0
WORDS_PER_SECOND = 3.0      # relaxed reading pace for display type
LOOK_SECONDS = 1.8          # plus time to take in the art
COVER_EXTRA = 0.8
# FEED LOUDNESS (owner, December 18th, 2026: "when I go from a normal video... and I end up on one of our
# posts, I have to turn my phone down because it's just so fucking loud", and "the music is so loud... it's
# over the voice"). Every Reel was mastered to -14 LUFS, the music-streaming norm, and the upload gate held
# it there. A voice-led post with a bed under every word sits hot at -14 next to the feed around it, so a
# Reel is mastered to -16 LUFS integrated, the AES TD1008 figure for mixed programme, and the finished file
# is measured after the encoder: off by more than LUFS_TOL it is re-gained, and if it still misses, or its
# true peak is over TRUE_PEAK_MAX, the build stops rather than post a hot file.
LUFS = -16.0                # playbook A1 as amended December 18th, 2026
LUFS_TOL = 1.0
TRUE_PEAK_MAX = -1.0        # dBTP, on the finished AAC, not on the mix before it
VOICE_TARGET_SECONDS = 70.0   # a narrated Reel aims here; MAX_SECONDS is the hard platform cap
VOICE_LEAD = 0.15           # the line starts this long after its slide begins (H2, first word by 0.3 s)
# Playbook A11 (December 10th, 2026): the read runs 160 to 185 words a minute with a long pause
# before the payoff line. Each take is trimmed to 0.06 s of room at either end, so a gap of 0.25 s
# between two lines is heard as about 0.37 s, a breath and no more. The pause before the last line,
# the payoff, is the long one. A narrated slide holds for its line and its gap, nothing else, since
# the voice reads its headline and the band shows every word: a reading hold longer than the line
# was a dead gap in the read (the Reels of December 10th ran 106 to 122 words a minute).
VOICE_GAP = 0.25
PAYOFF_PAUSE = 0.8
VOICE_TAIL = 0.45           # L1, the cut lands this long after the payoff's last word
JCUT = 0.0                  # the velocity style: each line after the first starts this long before its cut

# THE VELOCITY STYLE (December 11th, 2026). The first Texas Velocity run's films were judged 37 to 78
# against a bar of 85, and on every round the same points were lost to this renderer rather than to
# the plans: a 0.5 s cross-fade at every scene change (R7, no J or L cuts), the art set at y 700 under
# a blurred band (T6, look not flat), a 0.45 s tail with no payoff hold (R3), no designed effects (A6),
# one fixed duck under a bed whose loudness moves 7 LU (A3, a hard fail on two films), the music's
# quiet intro at frame 0 (A2, a hard fail on two films), and a headline band repeating the caption
# (T6, P4). `build(..., style="velocity")` renders the film way: a hard cut with the next line's voice
# leading it (a J cut), a full-bleed 9:16 scene with no band and no headline, a named payoff hold, the
# scene's designed effects on their words, and a duck that holds every voiced 3 s window 12 to 15 LU
# over the music, measured the way the judge measures it.
VELOCITY_STYLE = {"FADE": 1.0 / 30, "JCUT": 0.12, "VOICE_TAIL": 1.6, "PAYOFF_PAUSE": 0.75, "VOICE_GAP": 0.08,
                  "OPEN_PULL": 0.06, "VOICE_TARGET_SECONDS": 34.0}
# December 18th, 2026: the music came up to 4 dB under the voice between lines and on the 1.6 s tail, and
# sat only 12 to 15 LU under it while it spoke, so on a phone it read as music over the voice. The bed now
# sits 20 dB under speech, comes up only to 10 dB under the voice between lines, and is carved in the
# speech band (SPEECH_CARVE) while the voice speaks. A remake may never lift it past the ceilings below.
DUCK_UNDER_VOICE_DB = -20.0  # music under speech, relative to the voice
MUSIC_BETWEEN_DB = -10.0     # music between lines and on the tail, relative to the voice
DUCK_CEILING_DB = -16.0      # no work order ducks the music less than this under speech
BETWEEN_CEILING_DB = -8.0    # nor lets it come up nearer the voice than this between lines
# A peaking cut in the music where speech is intelligible, faded in by the duck curve while the voice
# speaks: (centre Hz, width in octaves, gain dB).
SPEECH_CARVE = ((1000.0, 1.5, -3.0), (2800.0, 1.5, -6.0))
# Velocity Reels only (T, December 18th, 2026, evening): "it feels like the music is just as loud as the
# voice... it literally hurts my ears trying to listen to the voice". The house mix above left a dense
# beat 16 to 20 LU under speech and let it rise to 10 dB under the voice in every gap, which on a phone
# read as the music meeting the voice. A velocity bed now sits 22 to 26 LU under speech (hold_a3 holds
# every voiced 3 s window there) and comes up only to 18 dB under the voice between lines and on the tail.
# A work order may push it lower, never higher. scripts/mix_check.py refuses a velocity file under
# VELOCITY_VMR_MEDIAN_MIN / VELOCITY_VMR_P10_MIN / VELOCITY_BETWEEN_MIN, read from the finished file.
VELOCITY_DUCK_DB = -24.0
VELOCITY_BETWEEN_DB = -18.0
VELOCITY_A3_LU = (22.0, 26.0)
PAUSE_LIFT_MIN_S = 0.6       # a pause between lines this long never falls silent with the song
DECK_PAUSE_MIN_S = 0.3       # on a deck Reel, a pause between lines this long is held to an audible floor
DECK_PAUSE_FLOOR_DB = -28.0  # that floor, under the voice's own level: heard, never a swell
OUTRO_LIFT_MAX_DB = 12.0     # the most a song's quiet ending is raised after the last line

# Layout, in frame pixels. Instagram and Facebook draw their own chrome over the top ~200 px, the
# bottom ~450 px and down the right edge, so every word sits between y 230 and 700 and x 70 and
# 1010. The art fills the rest, where being covered costs nothing.
# Playbook T4 (December 9th, 2026): every word inside x 120 to 900 and y 240 to 1248.
MARGIN_X = 120
TEXT_RIGHT = 900
KICK_Y = 248
HEAD_Y = 316
HEAD_W = 780
KICK_PX = 48                # T5, any on-screen text at least 48 px
HEAD_MAX_H = 380
ART_TOP = 700
ART_FADE = 240

# The caption band (December 7th, 2026). Feed safe area from TexasAIDispatch safearea.ts: nothing
# below 74 percent of the height and nothing right of 85 percent of the width.
SAFE_BOTTOM = 1248                     # playbook T4, the band ends above y 1248
SAFE_RIGHT = 900                       # playbook T4, and inside x 120 to 900
CAP_LEFT = MARGIN_X
CAP_BOTTOM = SAFE_BOTTOM - 8           # 1240
CAP_PAD_X, CAP_PAD_Y = 26, 20
CAP_SIZE = 66                          # playbook T5, captions 60 to 72 px
CAP_MIN_SIZE = 60
CAP_LINE_H = 1.24
CAP_MAX_LINES = 2
CAP_MAX_WORDS = 7
CAP_HOLD = 0.6                         # a page stays this long after its last word
# T1 (December 10th, 2026): how far past the aligner's start a word's real start is looked for, inside
# a sentence and at its opening (snap_to_voice, video_gate.word_onset).
WORD_REACH = 0.2
SENTENCE_REACH = 0.8

# The opening (December 8th, 2026). The cover's art starts this much larger and settles into its
# framing over OPEN_SECONDS, eased out, so the picture is moving from the first frame.
OPEN_SECONDS = 1.3
OPEN_PULL = 0.22            # typeset: the plate under the headline
OPEN_PULL_WHOLE = 0.14      # whole slides: the released slide, words and all, so a gentler move


def font(name: str, size: int, axes: dict | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if axes:
        info = f.get_variation_axes()
        names = [a["name"].decode() if isinstance(a["name"], bytes) else a["name"] for a in info]
        f.set_variation_by_axes([axes.get(n, a["default"]) for n, a in zip(names, info)])
    return f


def head_font(size: int) -> ImageFont.FreeTypeFont:
    return font("Fraunces-Var.ttf", size, {"Optical Size": min(144, size), "Weight": 680,
                                           "Softness": 0, "Wonky": 0})


def mono_font(size: int) -> ImageFont.FreeTypeFont:
    return font("JetBrainsMono-Medium.ttf", size)


# ---------------------------------------------------------------- timing

NUMBERISH = re.compile(r"\d")


def effective_words(text: str) -> float:
    """Words, with a long figure counted as more than one. $354,128,128 takes longer than 'tax'."""
    n = 0.0
    for tok in text.split():
        digits = sum(c.isdigit() for c in tok)
        n += 1 + (max(0, digits - 4) / 3.0 if digits else 0)
    return n


def hold_for(headline: str, cover: bool) -> float:
    extra = COVER_EXTRA if cover else 0.0
    t = LOOK_SECONDS + effective_words(headline) / WORDS_PER_SECOND + extra
    return max(MIN_HOLD, min(MAX_HOLD + extra, t))


def total_seconds(holds: list[float]) -> float:
    return sum(holds) - FADE * (len(holds) - 1)


def plan(headlines: list[str]) -> list[float]:
    holds = [hold_for(h, i == 0) for i, h in enumerate(headlines)]
    if total_seconds(holds) > MAX_SECONDS:
        room = MAX_SECONDS + FADE * (len(holds) - 1)
        holds = [h * room / sum(holds) for h in holds]  # proportional, so the cap always holds
    return holds


def line_lead(i: int) -> float:
    """Where line i starts against its scene's start: VOICE_LEAD for the first line (H2), and in the
    velocity style JCUT before the cut for every later one, so the voice leads the picture (a J cut)."""
    return VOICE_LEAD if i == 0 or JCUT <= 0 else -JCUT


def voice_rooms(n: int) -> list[float]:
    """What each narrated slide holds beyond its line (A11, L1). A slide's line ends `room - FADE`
    before the next line starts, so every room but the last two is the fade plus VOICE_GAP, the one
    before the payoff is the fade plus PAYOFF_PAUSE, and the last is the lead and VOICE_TAIL, which
    puts the cut VOICE_TAIL after the payoff's last word."""
    rooms = [FADE + VOICE_GAP] * n
    if n >= 2:
        rooms[n - 2] = FADE + PAYOFF_PAUSE
    if n:
        rooms[-1] = line_lead(n - 1) + VOICE_TAIL
    for i in range(n - 1):      # a line that leads its cut keeps the gap before it as planned
        rooms[i] += line_lead(i) - line_lead(i + 1)
    return rooms


def voice_holds(read_holds: list[float], seconds: list[float]) -> list[float]:
    """A narrated slide holds for its line and its room; a silent slide keeps its reading hold."""
    return [s + r if s else h for h, s, r in zip(read_holds, seconds, voice_rooms(len(seconds)))]


# ---------------------------------------------------------------- music

def probe_seconds(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


def pick_track(day: Date, lane: str = "deck", registry: Path = MUSIC) -> dict:
    """The lane's licensed track for the date, from the one Texas rotation (music_rotation.py)."""
    tracks = {t["id"]: t for t in json.loads(registry.read_text())["tracks"]}
    tid = music_rotation.slot(lane, day)
    if tid not in tracks or not (REPO / tracks[tid]["file"]).is_file():
        raise SystemExit(f"deck_reel: the rotation names {tid!r}, which assets/reel/music.json does not carry")
    return tracks[tid]


def integrated_lufs(path: Path) -> float:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1]) if m else -70.0


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_music_sidecar(video: Path, voice: bool = False) -> Path:
    """Record that this file carries no music, so the Pinterest upload can check it."""
    side = video.with_name(video.name + ".music.json")
    side.write_text(json.dumps({"video_sha256": sha256_file(video), "source": "none", "voice": voice},
                               indent=1))
    return side


LICENCE_LINKS = {"CC BY 4.0": "creativecommons.org/licenses/by/4.0",
                 "CC BY 3.0": "creativecommons.org/licenses/by/3.0",
                 "CC0": "creativecommons.org/publicdomain/zero/1.0"}


def credit_lines(track: dict | None) -> list[str]:
    # No colons or semicolons in outgoing copy (owner's house rule). CC BY asks for the title, the
    # author, the source and the licence with its link; a CC0 track is credited anyway, as a courtesy and
    # so a platform's copyright flag can be answered from the video itself (T, December 18th, 2026).
    if not track or not track.get("artist"):
        return []
    licence = track.get("licence", "CC BY 4.0")
    # The MacLeod registry spells its licence as an id (cc-by-4.0), the velocity pool as its name.
    licence = {"cc-by-4.0": "CC BY 4.0", "cc-by-3.0": "CC BY 3.0", "cc0": "CC0"}.get(licence.lower(), licence)
    link = (track.get("licence_url") or LICENCE_LINKS.get(licence, "")).replace("https://", "").rstrip("/")
    first = f"Music \u201c{track['title']}\u201d by {track['artist']}, {track.get('source', 'incompetech.com')}"
    if licence == "CC0":
        return [first, f"Free to use under CC0, {link}"]
    return [first, f"Licensed under {licence}, {link}"]


CREDIT_TAIL_S = 1.6         # velocity: the credit shows over the last 1.6 s, the tail after the payoff (no outro card, L1)
CREDIT_BOTTOM = 1240        # the credit's bottom edge sits on the caption band's, CAP_BOTTOM (T4, y 240 to 1248)
CREDIT_SAFE_X = (120, 900)  # inside the feed safe area left to right (T4, video_gate SAFE_X)
CREDIT_PX = 48              # T5: any text other than a caption is at least 48 px (video_gate CAPTION_PX)


def credit_rows(lines: list[str], f, width: float) -> list[str]:
    """Wrap the credit to `width`, breaking a licence link at its slashes when one word is too long.
    December 24th, 2026: the credit was one 30 px line per sentence, about x 84 to 995, drawn over the
    last caption page, so every velocity film that night failed T4 and T5 on the credit alone."""
    words = []
    for w in " ".join(lines).split(" "):
        if f.getlength(w) <= width or "/" not in w:
            words.append(w)
            continue
        parts = w.split("/")
        chunk = parts[0]
        for part in parts[1:]:
            if f.getlength(chunk + "/" + part) <= width:
                chunk += "/" + part
            else:
                words.append(chunk + "/")
                chunk = part
        words.append(chunk)
    rows, row = [], ""
    for w in words:
        cand = (row + " " + w).strip() if row and not row.endswith("/") else row + w
        if row and f.getlength(cand) > width:
            rows.append(row)
            row = w
        else:
            row = cand
    if row:
        rows.append(row)
    return rows


def credit_overlay(track: dict | None) -> tuple[np.ndarray, np.ndarray, int, int] | None:
    """The music credit as rgb, alpha and its corner, for the last CREDIT_TAIL_S of a velocity Reel. T,
    December 18th, 2026: "we just got to put that attribution into the very end of the video, like the
    credits". It rides the Reel itself, so every platform's copy carries it, Facebook's included.
    Drawn at CREDIT_PX inside CREDIT_SAFE_X, so it meets T4 and T5 like any other text, and shown only
    once the last caption page is down (the render clears the band first, see `credit_from`)."""
    lines = credit_lines(track)
    if not lines:
        return None
    f = font("Manrope-Var.ttf", CREDIT_PX, {"Weight": 600})
    pad = 20
    inner = (CREDIT_SAFE_X[1] - CREDIT_SAFE_X[0]) - 2 * pad
    rows = [r for line in lines for r in credit_rows([line], f, inner)]
    lh = int(CREDIT_PX * 1.25)
    w = int(min(CREDIT_SAFE_X[1] - CREDIT_SAFE_X[0], max(f.getlength(r) for r in rows) + 2 * pad))
    h = lh * len(rows) + 2 * pad - (lh - CREDIT_PX)
    im = Image.new("RGBA", (w, h), (8, 10, 16, 190))
    d = ImageDraw.Draw(im)
    for i, row in enumerate(rows):
        d.text(((w - f.getlength(row)) / 2, pad + i * lh), row, font=f, fill=(236, 240, 248, 255))
    a = np.asarray(im).astype(np.float32)
    return a[:, :, :3], (a[:, :, 3:] / 255.0), CREDIT_SAFE_X[0] + (CREDIT_SAFE_X[1] - CREDIT_SAFE_X[0] - w) // 2, CREDIT_BOTTOM - h


def last_page_read(pages: list) -> float:
    """The earliest the last caption page may go down: after its last word is said, after it has been
    up long enough to read (T2's speed with a margin, and its floor). 0 with no pages."""
    import video_gate
    if not pages:
        return 0.0
    last = pages[-1]
    chars = len(" ".join(w.text for w in last.words))
    return max(last.words[-1].t1 + 0.04, last.t0 + chars / (video_gate.CAPTION_CPS_MAX * 0.9),
               last.t0 + video_gate.CAPTION_MIN_S)


def credit_room(pages: list, seconds: float) -> float:
    """How much longer the film must run so the credit gets its whole CREDIT_TAIL_S after the last page
    is read (December 24th, 2026: cutting the page short to make room read at 22 characters a second,
    and the credit still got only 1.43 s). Whole frames, 0 when it already fits."""
    need = last_page_read(pages) + CREDIT_TAIL_S + 1.0 / FPS - seconds
    return 0.0 if need <= 0 else math.ceil(need * FPS) / FPS


def credit_from(pages: list, seconds: float) -> float:
    """When the credit may come up: the last CREDIT_TAIL_S, and never while a caption page is on screen.
    The last page goes down at the start of the tail, never before it has been said and read."""
    start = seconds - CREDIT_TAIL_S
    if pages:
        last = pages[-1]
        last.t1 = min(last.t1, max(last_page_read(pages), start))
        start = max(start, last.t1)
    return start


BED_FLOOR_DB = -70.0        # under this a 10 ms window of the bed is silence, whatever the track
BED_BELOW_DB = 30.0         # and so is anything this far under the track's own loud level


def music_onset(x: np.ndarray, rate: int) -> float:
    """Seconds before the music itself makes a sound (H2, A2): the first 10 ms window that is above
    BED_FLOOR_DB and within BED_BELOW_DB of the track's loud level (its 95th percentile window).
    Judged on the music alone, never on a mix, where the voice would count as the first sound."""
    x = np.asarray(x, dtype=np.float64)
    x = x.mean(axis=1) if x.ndim == 2 else x
    win = max(1, int(rate * 0.01))
    n = len(x) // win
    if n == 0:
        return 0.0
    level = 20 * np.log10(np.sqrt(np.mean(x[:n * win].reshape(n, win) ** 2, axis=1)) + 1e-12)
    loud = level[level > BED_FLOOR_DB]
    if not len(loud):
        return n * win / rate
    on = np.flatnonzero(level > max(BED_FLOOR_DB, float(np.percentile(loud, 95)) - BED_BELOW_DB))
    return float(on[0] * win / rate) if len(on) else n * win / rate


def source_onset(src: Path, probe_seconds: float = 30.0) -> float:
    """Where the music file's first sound is. Lyria beats have opened on 0.88 s of silence and library
    tracks on longer (December 10th, 2026: the music of both velocity posts was silent until 0.9 and
    1.75 s), so the bed starts there, not at the file's first sample."""
    proc = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-t", f"{probe_seconds:.1f}", "-ac", "1",
                           "-ar", "48000", "-f", "s16le", "-"], capture_output=True)
    if proc.returncode != 0 or not proc.stdout:
        return 0.0
    x = np.frombuffer(proc.stdout, dtype="<i2").astype(np.float64) / 32768.0
    at = music_onset(x, 48000)
    return at if at < len(x) / 48000 - 1.0 else 0.0     # a file with no clear start plays from its top


# ---------------------------------------------------------------- the music's own ending (A9)
# Playbook A9 (hard): the last 2 s hold the track's real ending, never a fade of a sustained section.
# December 10th, 2026: velocity post 2 played a Lyria beat asked for "about 47 seconds" (it ran 67.7)
# from its first sound and cut it at 40.69 s with a 2.4 s gain fade on its sustained groove, and the
# library tracks (minutes long) were cut the same way. The bed now plays from the music's first sound,
# then at a bar line joins the track's real outro (its final bars through its natural decay) with a
# short equal-power crossfade on the downbeat, so the final hit lands in the Reel's last 2 s and the
# bed ends on the file's own ending. Tempo and bar lines come from an onset envelope with numpy alone
# (no librosa in this repo), so the same file and length always give the same bed.
ANALYSIS_RATE = 12000       # mono, for the beat grid and the ending
ANALYSIS_HOP = 120          # 10 ms frames
END_BELOW_DB = 45.0         # the natural decay is over where the track falls this far under its loud level
HIT_LEVEL_DB = 24.0         # the final hit is heard: within this of the loud level
OUTRO_BARS = 2              # the outro is the final bar and the bars before it
SPLICE_XFADE_S = 0.08       # equal-power crossfade that ends on the outro's downbeat
SPLICE_XFADE_FREE_S = 0.35  # with no beat grid the join is longer, on no beat
HIT_RING_S = (0.3, 1.6)     # the final hit lands this far before the cut: its ring, up to 1.6 s of it
MAX_STRETCH = 0.06          # the body's tempo may move this much (pitch kept) to land the hit exactly
END_DECLICK_S = 0.03
GRID_MIN_CONFIDENCE = 0.12
HIT_MAX_BEFORE_END_S = 4.0  # a "final hit" further than this before the sound ends is not the ending's


def decode_audio(src: Path, rate: int = 48000, channels: int = 2) -> np.ndarray:
    proc = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", str(channels), "-ar", str(rate),
                           "-f", "f32le", "-"], capture_output=True)
    if proc.returncode != 0:
        raise SystemExit(f"deck_reel: ffmpeg could not decode {src}: {proc.stderr.decode()[:200]}")
    return np.frombuffer(proc.stdout, dtype="<f4").reshape(-1, channels).astype(np.float32)


def analysis_mono(x: np.ndarray, rate: int) -> np.ndarray:
    """Mono at ANALYSIS_RATE, by averaging (the grid needs onsets, not fidelity)."""
    m = np.asarray(x, dtype=np.float32)
    m = m.mean(axis=1) if m.ndim == 2 else m
    k = max(1, rate // ANALYSIS_RATE)
    n = len(m) // k
    return m[:n * k].reshape(n, k).mean(axis=1)


def frame_levels(y: np.ndarray) -> np.ndarray:
    n = len(y) // ANALYSIS_HOP
    if n == 0:
        return np.zeros(0)
    return 20 * np.log10(np.sqrt(np.mean(y[:n * ANALYSIS_HOP].reshape(n, ANALYSIS_HOP).astype(np.float64) ** 2,
                                         axis=1)) + 1e-12)


ONSET_LAG_FRAMES = 3        # a 43 ms window sees an onset about 30 ms before its frame's time


def onset_envelope(y: np.ndarray, max_hz: float | None = None) -> np.ndarray:
    """Spectral flux per 10 ms frame: the summed rise of log magnitude across bins (up to `max_hz`, for
    the kick and bass alone). A gain change moves every bin together and slowly, so the envelope peaks
    on note and drum onsets, not on a fade. Frame i is the onset heard at i * 10 ms."""
    n_fft = 512
    top = n_fft // 2 + 1 if not max_hz else max(2, int(max_hz * n_fft / ANALYSIS_RATE) + 1)
    n = 1 + max(0, len(y) - n_fft) // ANALYSIS_HOP
    if len(y) < n_fft:
        return np.zeros(max(1, len(y) // ANALYSIS_HOP))
    win = np.hanning(n_fft).astype(np.float32)
    env = np.zeros(n)
    prev = None
    step = 2048
    for a in range(0, n, step):
        idx = (np.arange(a, min(n, a + step)) * ANALYSIS_HOP)[:, None] + np.arange(n_fft)[None, :]
        spec = np.log1p(1000.0 * np.abs(np.fft.rfft(y[idx] * win, axis=1)[:, :top]))
        d = np.diff(spec, axis=0, prepend=spec[:1] if prev is None else prev[None, :])
        env[a:a + len(spec)] = np.maximum(d, 0).sum(axis=1)
        prev = spec[-1]
    env[0] = 0.0
    return np.concatenate([np.zeros(ONSET_LAG_FRAMES), env])[:n]


def beat_grid(env: np.ndarray, bpm_hint: float | None = None, low: np.ndarray | None = None) -> dict | None:
    """The beat period, the beat phase and which beat of four is the downbeat, from the onset envelope.
    Autocorrelation picks the period (a log-normal prior at 120 BPM, or the beat's own asked-for BPM),
    a comb over the whole file refines it, and the beat and bar phases follow the kick and bass (`low`,
    the envelope under 200 Hz), since offbeat hats are often the loudest onsets of all.
    None when the music has no steady beat (a drone, a sine), and the join then falls on no beat."""
    fps = ANALYSIS_RATE / ANALYSIS_HOP
    e = np.asarray(env, dtype=np.float64)
    if len(e) < fps * 4 or e.max() <= 0:
        return None
    e = e - e.mean()
    spec = np.fft.rfft(e, 2 * len(e))
    ac = np.fft.irfft(np.abs(spec) ** 2)[:len(e)]
    if ac[0] <= 0:
        return None
    lo_bpm, hi_bpm = (bpm_hint * 0.94, bpm_hint * 1.06) if bpm_hint else (60.0, 180.0)
    lags = np.arange(int(fps * 60 / hi_bpm), int(math.ceil(fps * 60 / lo_bpm)) + 1)
    lags = lags[(lags > 1) & (lags < len(ac) - 1)]
    if not len(lags):
        return None
    bpms = 60 * fps / lags
    prior = np.exp(-0.5 * (np.log2(bpms / (bpm_hint or 120.0)) / (0.15 if bpm_hint else 1.0)) ** 2)
    best = int(lags[np.argmax(ac[lags] * prior)])
    confidence = float(ac[best] / ac[0])
    if confidence < GRID_MIN_CONFIDENCE:
        return None
    full = np.maximum(np.asarray(env, dtype=np.float64), 0)
    full = full / (full.mean() or 1.0)
    bass = np.maximum(np.asarray(low, dtype=np.float64), 0)[:len(full)] if low is not None else np.zeros(0)
    bass = np.concatenate([bass, np.zeros(len(full) - len(bass))]) if len(bass) < len(full) else bass
    bass = bass / (bass.mean() or 1.0)
    env_pos = full + 2.0 * bass
    n = len(env_pos)

    def comb(period: float, phase: float, every: int = 1, offset: int = 0) -> float:
        k = np.arange(offset, int((n - 1 - phase) / period) + 1, every)
        return float(env_pos[np.round(phase + k * period).astype(int)].sum()) if len(k) else 0.0

    # Refine the period to a hundredth of a frame, with its best phase, so the grid holds over minutes.
    cands = np.arange(best - 1.0, best + 1.0001, 0.02)
    scored = []
    for p in cands:
        phases = np.arange(0, int(p))
        sums = [comb(p, ph) for ph in phases]
        j = int(np.argmax(sums))
        scored.append((sums[j], -abs(p - best), p, float(phases[j])))
    _, _, period, phase = max(scored)
    if bass.any():
        env_pos = bass
    bars = [comb(period, phase, 4, b) for b in range(4)]
    down = int(np.argmax(bars))
    return {"bpm": round(60 * fps / period, 2), "beat_s": period / fps, "bar_s": 4 * period / fps,
            "downbeat_s": (phase + down * period) / fps, "confidence": round(confidence, 3)}


def downbeats(grid: dict | None, until: float) -> np.ndarray:
    if not grid:
        return np.zeros(0)
    first = grid["downbeat_s"] % grid["bar_s"]
    return first + grid["bar_s"] * np.arange(int(max(0.0, until - first) / grid["bar_s"]) + 1)


def snap_to_onset(env: np.ndarray, t: float, within: float = 0.07) -> float:
    """A grid line moved onto the strongest onset within `within` s, so the join lands on the hit itself."""
    fps = ANALYSIS_RATE / ANALYSIS_HOP
    a, b = max(0, int((t - within) * fps)), min(len(env), int((t + within) * fps) + 1)
    if b <= a:
        return t
    seg = env[a:b]
    return (a + int(np.argmax(seg))) / fps if seg.max() > 0 else t


def track_ending(y: np.ndarray, env: np.ndarray | None = None) -> dict:
    """Where the music's own ending is: `end_s`, the last moment above END_BELOW_DB under its loud level
    (the natural decay is over), and `hit_s`, the last strong onset still near full level (the final
    hit or chord). A file that just stops has its hit at its end."""
    fps = ANALYSIS_RATE / ANALYSIS_HOP
    level = frame_levels(y)
    if not len(level) or level.max() <= BED_FLOOR_DB:
        return {"end_s": len(y) / ANALYSIS_RATE, "hit_s": len(y) / ANALYSIS_RATE}
    loud = float(np.percentile(level[level > BED_FLOOR_DB], 95))
    on = np.flatnonzero(level > loud - END_BELOW_DB)
    end_i = int(on[-1]) + 1 if len(on) else len(level)
    env = onset_envelope(y) if env is None else env
    m = min(len(env), end_i, len(level))
    e = env[:m]
    peaks = np.flatnonzero((e[1:-1] > e[:-2]) & (e[1:-1] >= e[2:])) + 1 if m > 2 else np.zeros(0, int)
    hit_i = end_i
    if len(peaks):
        strong = peaks[e[peaks] >= 0.5 * np.percentile(e[peaks], 90)]
        heard = strong[level[strong] > loud - HIT_LEVEL_DB] if len(strong) else strong
        if len(heard):
            j = len(heard) - 1
            while j > 0 and heard[-1] - heard[j - 1] <= 0.15 * fps:   # the first onset of the final hit
                j -= 1
            hit_i = int(heard[j])
    if end_i - hit_i > HIT_MAX_BEFORE_END_S * fps:
        hit_i = end_i       # no hit near the end: a held sound that stops, or a long decay, lands its end
    return {"end_s": end_i / fps, "hit_s": min(hit_i, end_i) / fps, "loud_db": round(loud, 1)}


def bpm_from_prompt(prompt: str | None) -> float | None:
    m = re.search(r"(\d{2,3})\s*BPM", prompt or "")
    return float(m.group(1)) if m else None


def stretch(x: np.ndarray, rate: int, factor: float, n_out: int, tmp: Path) -> np.ndarray:
    """`x` played `factor` times faster with its pitch kept (ffmpeg atempo), exactly n_out frames long."""
    if abs(factor - 1.0) < 1e-4:
        y = x
    else:
        src, dst = tmp / "stretch_in.f32", tmp / "stretch_out.f32"
        np.ascontiguousarray(x, dtype="<f4").tofile(src)
        run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", str(x.shape[1]), "-i", str(src),
             "-af", f"atempo={factor:.6f}", "-f", "f32le", "-ar", str(rate), "-ac", str(x.shape[1]), str(dst)])
        y = np.fromfile(dst, dtype="<f4").reshape(-1, x.shape[1])
    if len(y) >= n_out:
        return y[:n_out]
    return np.concatenate([y, np.zeros((n_out - len(y), y.shape[1]), dtype=y.dtype)])


def equal_power_join(a: np.ndarray, b: np.ndarray, n_x: int) -> np.ndarray:
    """`a`, then `b`, overlapped by n_x frames with an equal-power (sine and cosine) crossfade."""
    n_x = max(0, min(n_x, len(a), len(b)))
    if n_x == 0:
        return np.concatenate([a, b])
    t = (np.arange(n_x) + 0.5) / n_x
    mid = a[-n_x:] * np.cos(t * np.pi / 2)[:, None] + b[:n_x] * np.sin(t * np.pi / 2)[:, None]
    return np.concatenate([a[:-n_x], mid, b[n_x:]])


LOUD_LEAD_DB = 14.0         # the bed's first second sits within this of the track's own loud level
LOUD_HALF_DB = 6.0          # and its first half second within this: the voice ducks the bed from word one


def loud_lead(level: np.ndarray, lead: float, loud: float | None, grid: dict | None, length: float) -> float:
    """Where the bed starts so the music is heard at frame 0 (A2). December 11th, 2026: two velocity
    films started their bed on the file's first sound, a quiet intro 30 dB under the groove, and the
    gate found the music silent at frame 0 (-48 dBFS over 0 to 0.5 s), a hard fail. The bed now starts
    at the first second within LOUD_LEAD_DB of the track's loud level, on the next downbeat when the
    grid is known, and never later than 40 percent into the file."""
    if loud is None or not len(level):
        return lead
    fps, win = 100, 100
    i = int(lead * fps)
    limit = min(length * 0.4, lead + 24.0)
    best = (-np.inf, i)         # the loudest opening heard so far, for a track that builds slowly
    while True:
        if i / fps >= limit or i + win > len(level):
            # December 30th, 2026: a track that builds for a minute never reached the mark inside the
            # window, and the bed fell back to its silent intro. The loudest opening in reach plays instead.
            i = best[1]
            break
        half_db = float(np.median(level[i:i + win // 2]))
        if half_db > best[0] + 0.5:
            best = (half_db, i)
        # The gate listens to the first half second, where the voice already ducks the bed (December 27th,
        # 2026: a near silent half second before a hit passed on the whole second's average).
        if (10 * np.log10(np.mean(10 ** (level[i:i + win] / 10)) + 1e-12) >= loud - LOUD_LEAD_DB
                and np.median(level[i:i + win // 2]) >= loud - LOUD_HALF_DB):
            break
        i += 10
    t = i / fps
    if t <= lead + 0.05:
        return lead
    if grid:
        bars = downbeats(grid, t + grid["bar_s"] + 0.1)
        nxt = bars[bars >= t - 0.02]
        if len(nxt) and nxt[0] - t <= grid["bar_s"]:
            half = level[int(nxt[0] * fps):int(nxt[0] * fps) + win // 2]    # never onto a downbeat that is quiet
            if len(half) and np.median(half) >= loud - LOUD_HALF_DB:
                t = float(nxt[0])
    return round(t, 3)


def plan_bed(x: np.ndarray, rate: int, seconds: float, bpm_hint: float | None = None) -> dict:
    """Where the bed starts, where its ending is, and the outros it may join (the final bar with up to
    OUTRO_BARS bars before it, longest first), all in the file's own seconds. Deterministic: the same
    file and length give the same plan."""
    y = analysis_mono(x, rate)
    env = onset_envelope(y)
    lead = music_onset(x, rate)
    lead = lead if lead < len(x) / rate - 1.0 else 0.0
    ending = track_ending(y, env)
    end, hit = ending["end_s"], ending["hit_s"]
    grid = beat_grid(env, bpm_hint, onset_envelope(y, 200.0))
    lead = min(loud_lead(frame_levels(y), lead, ending.get("loud_db"), grid, len(x) / rate),
               max(lead, hit - 3.0))
    ring = min(max(end - hit, HIT_RING_S[0]), HIT_RING_S[1])
    hit_at = seconds - ring                         # where the final hit lands in the Reel
    outros = []
    if grid:
        bars = downbeats(grid, end)
        final_bar = bars[bars <= hit + 0.07]
        final_bar = float(final_bar[-1]) if len(final_bar) else hit
        for k in range(OUTRO_BARS, -1, -1):        # as many bars before the final one as the Reel has room for
            cand = final_bar - k * grid["bar_s"]
            if cand >= lead + 1.0 and hit_at - (hit - cand) >= 1.0:
                outros.append(min(snap_to_onset(env, cand), hit))
        outros = outros or [min(snap_to_onset(env, final_bar), hit)]
    else:
        outros = [min(max(lead + 0.5, hit - 3.0), hit)]
    return {"lead_s": round(lead, 3), "end_s": round(end, 3), "hit_s": round(hit, 3), "hit_at_s": hit_at,
            "outros": outros, "grid": grid, "env": env, "loud_db": ending.get("loud_db")}


def join_plan(x: np.ndarray, rate: int, seconds: float, p: dict, outro: float, n_xf: int) -> dict:
    """The body for one outro (the file from its first sound up to the outro, looped on bar lines while
    it runs short) and the bar line of the body where it joins, the body's tempo nudged (pitch kept, at
    most MAX_STRETCH) so the final hit lands in the last 2 s."""
    grid, lead = p["grid"], p["lead_s"]
    target = max(0.5, p["hit_at_s"] - (p["hit_s"] - outro))   # the Reel's second for the outro's downbeat
    need = target * (1 + MAX_STRETCH) + 1.0
    loop_from = lead
    if grid:
        bars = downbeats(grid, outro)
        later = bars[bars >= lead]
        loop_from = float(later[0]) if len(later) and later[0] < outro - 1.0 else lead
    body = x[int(lead * rate):int(outro * rate)]
    marks = list(downbeats(grid, outro) - lead) if grid else []
    marks = [m for m in marks if 0 < m < len(body) / rate]
    loops = 0
    while len(body) / rate < need and outro - loop_from > 1.0 and loops < 40:
        piece = x[int(loop_from * rate):int(outro * rate)]
        start = len(body) / rate - n_xf / rate
        body = equal_power_join(body, piece, n_xf)
        if grid:
            marks += [start + m - loop_from for m in downbeats(grid, outro) if loop_from <= m < outro]
        loops += 1
    to_hit = p["hit_s"] - outro
    lo, hi = seconds - 2.0, seconds - HIT_RING_S[0]

    def landing(c: float) -> tuple[float, float]:
        f = min(max(c / target, 1 - MAX_STRETCH), 1 + MAX_STRETCH)
        f = 1.0 if abs(c - target) <= 0.02 else f
        return f, c / f + to_hit

    # The hit inside the last 2 s (and before the cut by HIT_RING_S[0]) first; failing that, early
    # rather than late, so the final hit is always heard; then the least change of tempo.
    def miss(c: float) -> tuple[float, float]:
        f, hit_at = landing(c)
        return (lo - hit_at if hit_at < lo else 2 * (hit_at - hi) + 10 if hit_at > hi else 0.0, abs(f - 1.0))

    if grid and marks:
        cands = sorted(set(round(m, 4) for m in marks if m > 0.5))
        cands = [snap_to_onset(p["env"], c + lead) - lead if c < (outro - lead) else c for c in cands]
        cands = [c for c in cands if c <= len(body) / rate] or [min(target, len(body) / rate)]
        cut = float(min(cands, key=miss))
    else:
        cut = min(target, len(body) / rate)
    factor, _ = landing(cut)
    return {"outro": outro, "body": body, "cut": cut, "factor": factor, "loops": loops, "miss": miss(cut)}


# ---------------------------------------------------------------- the velocity edit: on the beat, the drop on the payoff
# December 18th, 2026. T turned down a paid library ("I'm not paying $35 a month"), so the free tracks have
# to earn the sound with the edit. A velocity bed now opens on a beat of the track itself (a 12 ms declick,
# never a fade up), and when the track has a drop (two bars from a downbeat that come in well over the two
# bars before them, with the kick rising too) the bed starts where that drop hits in the pause before the
# payoff, just ahead of its first word, so the payoff lands on it. The duck under the voice and the track's
# own ending (A9) are unchanged. A track with no drop, or a drop that cannot land there, keeps the plan
# it had, opened on its beat.
DROP_RISE_DB = 4.0          # the two bars from the drop sit at least this far over the two bars before it
DROP_LOW_RISE_DB = 3.0      # and the kick and bass under 200 Hz rise at least this much with it
DROP_FULL_DB = 6.0          # and the drop's two bars are within this of the track's loud level
DROP_AHEAD_S = 0.3          # the drop hits this long before the payoff's first word, in the clear
OPEN_DECLICK_S = 0.012      # a bed that opens on a beat starts at full level after this declick


def low_power(y: np.ndarray, max_hz: float = 200.0) -> np.ndarray:
    """Power under `max_hz` per 10 ms frame (the kick and the bass), on the same frames as frame_levels."""
    n_fft = 512
    top = max(2, int(max_hz * n_fft / ANALYSIS_RATE) + 1)
    n = len(y) // ANALYSIS_HOP
    out = np.zeros(n)
    if len(y) < n_fft:
        return out
    win = np.hanning(n_fft).astype(np.float32)
    yp = np.concatenate([np.asarray(y, dtype=np.float32), np.zeros(n_fft, dtype=np.float32)])
    for a in range(0, n, 2048):
        idx = (np.arange(a, min(n, a + 2048)) * ANALYSIS_HOP)[:, None] + np.arange(n_fft)[None, :]
        out[a:a + len(idx)] = (np.abs(np.fft.rfft(yp[idx] * win, axis=1)[:, :top]) ** 2).sum(axis=1)
    return out


def find_drop(y: np.ndarray, grid: dict | None, lead: float, until: float, loud: float | None,
              env: np.ndarray | None = None) -> dict | None:
    """The track's strongest drop on a downbeat between `lead` + 2 bars and `until`, or None."""
    if not grid or loud is None:
        return None
    fps = ANALYSIS_RATE / ANALYSIS_HOP
    power = 10 ** (frame_levels(y) / 10)
    low = low_power(y)
    bar = grid["bar_s"]
    best = None
    for d in downbeats(grid, until):
        if d < lead + 2 * bar:
            continue
        a, b, c = int(round((d - 2 * bar) * fps)), int(round(d * fps)), int(round((d + 2 * bar) * fps))
        if c > min(len(power), len(low)):
            break
        before, after = float(power[a:b].mean()), float(power[b:c].mean())
        rise = 10 * math.log10((after + 1e-12) / (before + 1e-12))
        kick = 10 * math.log10((float(low[b:c].mean()) + 1e-12) / (float(low[a:b].mean()) + 1e-12))
        full = 10 * math.log10(after + 1e-12) >= loud - DROP_FULL_DB
        if rise >= DROP_RISE_DB and kick >= DROP_LOW_RISE_DB and full:
            score = rise + kick
            if best is None or score > best["score"]:
                at = snap_to_onset(env, float(d)) if env is not None else float(d)
                best = {"drop_s": round(at, 3), "rise_db": round(rise, 1), "low_rise_db": round(kick, 1),
                        "score": score}
    return best


def beat_lines(grid: dict, a: float, b: float) -> np.ndarray:
    first = grid["downbeat_s"] % grid["beat_s"]
    k0 = max(0, int(math.ceil((a - first) / grid["beat_s"] - 1e-6)))
    k1 = int(math.floor((b - first) / grid["beat_s"] + 1e-6))
    return first + grid["beat_s"] * np.arange(k0, k1 + 1)


def opens_loud(levels: np.ndarray, at: float, loud: float | None) -> bool:
    """The bed's first second at `at` is within LOUD_LEAD_DB of the track's loud level (A2)."""
    if loud is None:
        return True
    a = int(at * 100)
    seg = levels[a:a + 100]
    return bool(len(seg)) and 10 * np.log10(np.mean(10 ** (seg / 10)) + 1e-12) >= loud - LOUD_LEAD_DB


def pick_join(plans: list[dict]) -> int:
    return min(range(len(plans)), key=lambda i: (plans[i]["miss"][0] > 0, plans[i]["miss"][0], i))


def fit_drop(x: np.ndarray, rate: int, seconds: float, p: dict, drop: dict, window: tuple,
             levels: np.ndarray, n_xf: int) -> tuple[dict, dict, float] | None:
    """The plan whose bed starts on a beat so the drop lands inside `window` (lo, target, hi, Reel
    seconds) and before the join into the outro, or None. The body's tempo nudge (join_plan) moves the
    drop too, so the start is chosen again with the nudge known, at most three times."""
    lo, target, hi = window
    grid, d = p["grid"], drop["drop_s"]
    factor = 1.0
    for _ in range(3):
        want = d - target * factor
        cands = [float(c) for c in beat_lines(grid, want - 1.5 * grid["beat_s"], want + 1.5 * grid["beat_s"])
                 if c >= p["lead_s"] - 1e-6 and c < d - 1.0 and opens_loud(levels, c, p["loud_db"])]
        if not cands:
            return None
        start = min(cands, key=lambda c: abs((d - c) / factor - target))
        start = min(snap_to_onset(p["env"], start), d - 1.0)
        q = dict(p, lead_s=round(start, 3))
        land = (d - start) / factor
        q["outros"] = [o for o in p["outros"] if o > d + 0.5
                       and p["hit_at_s"] - (p["hit_s"] - o) >= land + 0.5 * grid["bar_s"]]
        if not q["outros"]:
            return None
        plans = [join_plan(x, rate, seconds, q, o, n_xf) for o in q["outros"]]
        jp = plans[pick_join(plans)]
        land = (d - start) / jp["factor"]
        if lo <= land <= hi and d - start < jp["cut"] and jp["miss"][0] == 0:
            return q, jp, land
        factor = jp["factor"]
    return None


def bed_with_ending(src: Path, seconds: float, tmp: Path, rate: int = 48000, bpm_hint: float | None = None,
                    fade_in: float = 0.0, on_beat: bool = False,
                    drop_window: tuple | None = None) -> tuple[np.ndarray, dict]:
    """The bed for a Reel `seconds` long: the file from its first sound, joined at a bar line into its
    real outro so the final hit lands in the last 2 s and the bed's last seconds are the file's own
    ending (A9). A file shorter than the Reel loops its body on bar lines before the outro."""
    x = decode_audio(src, rate)
    p = plan_bed(x, rate, seconds, bpm_hint)
    grid = p["grid"]
    xf = SPLICE_XFADE_S if grid else SPLICE_XFADE_FREE_S
    n_xf = int(round(xf * rate))
    jp, drop_facts, opened_on_beat = None, None, False
    if (on_beat or drop_window) and grid:
        y = analysis_mono(x, rate)
        levels = frame_levels(y)
        if drop_window:
            drop = find_drop(y, grid, p["lead_s"], p["hit_s"] - 2 * grid["bar_s"], p["loud_db"], p["env"])
            fit = fit_drop(x, rate, seconds, p, drop, drop_window, levels, n_xf) if drop else None
            if fit:
                p, jp, land = fit
                opened_on_beat = True
                drop_facts = {"source_s": drop["drop_s"], "rise_db": drop["rise_db"],
                              "low_rise_db": drop["low_rise_db"], "lands_at_s": round(land, 3),
                              "window_s": [round(v, 3) for v in drop_window]}
            else:
                drop_facts = {"lands_at_s": None, "why": "the track has no drop" if not drop
                              else "the drop cannot land in the payoff pause"}
        if not opened_on_beat:
            # Open on the track's own beat: the first beat at or after the planned start, on its hit.
            beats = beat_lines(grid, p["lead_s"] - 0.03, p["lead_s"] + grid["beat_s"] + 0.03)
            if len(beats):
                start = max(p["lead_s"], snap_to_onset(p["env"], beats[0]))
                p = dict(p, lead_s=round(start, 3), outros=[o for o in p["outros"] if o >= start + 1.0]
                         or p["outros"])
                opened_on_beat = True
    lead = p["lead_s"]
    if jp is None:
        # The longest outro that lands the hit in the last 2 s; a short Reel may need a shorter one.
        plans = [join_plan(x, rate, seconds, p, o, n_xf) for o in p["outros"]]
        jp = plans[pick_join(plans)]
    if opened_on_beat and fade_in > 0:
        fade_in = min(fade_in, OPEN_DECLICK_S)
    outro, body, cut, factor, loops = jp["outro"], jp["body"], jp["cut"], jp["factor"], jp["loops"]
    join_at = cut / factor                          # the Reel's second where the outro's downbeat plays
    head = stretch(body[:int(round(cut * rate))], rate, factor, int(round(join_at * rate)), tmp)
    tail_len = int(round(seconds * rate)) - len(head) + n_xf
    tail = x[max(0, int(round(outro * rate)) - n_xf):]
    tail = tail[:max(0, tail_len)]
    if len(tail) < tail_len:
        tail = np.concatenate([tail, np.zeros((tail_len - len(tail), x.shape[1]), dtype=x.dtype)])
    bed = equal_power_join(head, tail, n_xf)[:int(round(seconds * rate))]
    if fade_in > 0:
        k = min(len(bed), int(fade_in * rate))
        bed[:k] *= np.linspace(0.0, 1.0, k, dtype=bed.dtype)[:, None]
    k = min(len(bed), int(END_DECLICK_S * rate))
    bed[len(bed) - k:] *= np.linspace(1.0, 0.0, k, dtype=bed.dtype)[:, None]
    hit_at = join_at + (p["hit_s"] - outro)
    end_at = join_at + (p["end_s"] - outro)
    facts = {"lead_s": round(lead, 3), "source_seconds": round(len(x) / rate, 2),
             "source_end_s": p["end_s"], "source_hit_s": p["hit_s"], "outro_from_s": round(outro, 3),
             "join_at_s": round(join_at, 3), "hit_at_s": round(hit_at, 3), "ends_at_s": round(end_at, 3),
             "stretch": round(factor, 4), "loops": loops, "crossfade_s": xf,
             "grid": ({"bpm": grid["bpm"], "bar_s": round(grid["bar_s"], 4), "confidence": grid["confidence"]}
                      if grid else None),
             # real: the final hit in the last 2 s. early: a Reel too short to stretch to it, so the
             # ending plays out whole a little before the cut. Never late, where the hit would be lost.
             "ending": "real" if seconds - 2.0 <= hit_at <= seconds else "early" if hit_at < seconds else "late",
             "opens_on_beat": opened_on_beat, "fade_in_s": round(fade_in, 3), "drop": drop_facts}
    return bed, facts


def groove_fixture(path: Path, body: float = 30.0, bpm: float = 120.0, lead: float = 0.6, ring: float = 2.0,
                   rate: int = 48000, drop: float | None = None) -> dict:
    """A test track with a real ending: `lead` s of silence, a steady groove (an accented kick on each
    downbeat, a kick on every beat, hats between, a held chord) for `body` s, then a final hit on a
    downbeat that rings out over `ring` s. Seeded, so every self-test hears the same file."""
    beat = 60.0 / bpm
    n = int((lead + body + ring + 0.6) * rate)
    x = np.zeros(n)
    rng = np.random.default_rng(9)

    def add(at: float, sig: np.ndarray) -> None:
        a = int(at * rate)
        b = min(n, a + len(sig))
        if a < n:
            x[a:b] += sig[:b - a]
    kt = np.arange(int(0.3 * rate)) / rate
    kick = np.sin(2 * np.pi * (55 + 90 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 22)
    hat = rng.standard_normal(int(0.03 * rate)) * np.exp(-np.arange(int(0.03 * rate)) / rate * 120) * 0.12
    k = 0
    while k * beat < body - 1e-6:
        # With `drop` (seconds into the body, on a downbeat) the bars before it carry a light kick under
        # the hats and the chord, and the drop brings in the full kick and a bass: a build and its drop.
        soft = drop is not None and k * beat < drop - 1e-6
        add(lead + k * beat, kick * (0.9 if k % 4 == 0 else 0.5) * (0.4 if soft else 1.0))
        add(lead + k * beat + beat / 2, hat)
        if drop is not None and not soft:
            bt = np.arange(int(beat * rate)) / rate
            add(lead + k * beat, np.sin(2 * np.pi * 55.0 * bt) * np.exp(-bt * 3) * 0.35)
        k += 1
    held = np.arange(int(body * rate)) / rate
    chord = sum(np.sin(2 * np.pi * f * held) for f in (220.0, 277.2, 329.6)) * 0.04
    add(lead, chord)
    final = lead + body                                   # a downbeat: body is a whole number of bars
    rt = np.arange(int(ring * rate)) / rate
    tail = sum(np.sin(2 * np.pi * f * rt) for f in (110.0, 220.0, 277.2, 329.6)) * 0.12 * np.exp(-rt * 6.9 / ring)
    add(final, tail)
    add(final, kick)
    x = np.stack([x, x], axis=1) * 0.8
    write_wav(path, x, rate)
    return {"lead_s": lead, "hit_s": final, "end_s": final + ring, "bar_s": 4 * beat, "beat_s": beat,
            "drop_s": None if drop is None else lead + drop}


def render_audio(src: Path, seconds: float, out: Path, tmp: Path, fade_in: float = 0.15,
                 bpm_hint: float | None = None, on_beat: bool = False, drop_window: tuple | None = None) -> dict:
    """Render the bed for the Reel from the music file's first sound, so the music is in at frame 0
    (H2, A2), and ending on the file's own ending, joined into its outro on a bar line (A9).
    Returns the bed's facts: the seconds of leading silence cut, where the join and the final hit land."""
    raw = tmp / "music_raw.wav"
    # A fade in of 0 starts the bed at full level on frame 0 (a sound work order asks for it).
    bed, facts = bed_with_ending(Path(src), seconds, tmp, 48000, bpm_hint, fade_in, on_beat, drop_window)
    write_wav(raw, bed.astype(np.float64), 48000)
    gain = LUFS - integrated_lufs(raw)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
         f"aformat=sample_fmts=dbl,volume={gain:.2f}dB,alimiter=limit=0.70:level=false", "-c:a", "aac", "-b:a", "192k",
         str(out)])
    # The bed as played, before any ducking, so scripts/video_fix.py can judge its ending (A9).
    shutil.copyfile(raw, tmp / "stem_bed.wav")
    return facts


def read_wav(path: Path) -> tuple[np.ndarray, int]:
    import wave
    with wave.open(str(path), "rb") as w:
        rate, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
    return x.reshape(-1, ch), rate


def write_wav(path: Path, x: np.ndarray, rate: int) -> None:
    import wave
    x = x if x.ndim == 2 else x[:, None]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def lufs_of(x: np.ndarray, rate: int, tmp: Path) -> float:
    probe_wav = tmp / "lufs_probe.wav"
    write_wav(probe_wav, x, rate)
    return integrated_lufs(probe_wav)


def voice_activity(v: np.ndarray, rate: int) -> np.ndarray:
    """A smooth 0 to 1 curve that is 1 while the narrator speaks, for ducking the music."""
    win = int(rate * 0.02)
    n = len(v) // win + 1
    pad = np.zeros(n * win)
    pad[:len(v)] = v
    rms = np.sqrt(np.mean(pad.reshape(n, win) ** 2, axis=1) + 1e-12)
    on = (20 * np.log10(rms) > -42).astype(float)
    hold = int(0.3 / 0.02)                       # bridge the short breaths inside a line
    on = np.convolve(on, np.ones(2 * hold + 1), mode="same") > 0
    curve = np.zeros(n)
    level = 0.0
    for i, target in enumerate(on.astype(float)):
        k = 0.35 if target > level else 0.06     # quick dip, slow return
        level += (target - level) * k
        curve[i] = level
    return np.repeat(curve, win)[:len(v)]


A3_WINDOW_S = 3.0            # playbook A3, judged on 3 s windows while the voice speaks
A3_TARGET_LU = (16.0, 20.0)  # the voice over the music in every voiced window (12 to 15 until Dec 18th, 2026)
A3_RAISE_MAX_DB = 4.0        # hold_a3 lifts a buried bed by at most this (was 8)
A3_PREROLL_S = 0.09          # A4, the dip starts 60 to 120 ms before the phrase


def short_term(x: np.ndarray, rate: int, tmp: Path, name: str) -> tuple[np.ndarray, np.ndarray]:
    """ffmpeg ebur128's short-term loudness (3 s) every 0.1 s, the measure the judge reads A3 with."""
    wav = tmp / f"st_{name}.wav"
    write_wav(wav, x, rate)
    proc = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", str(wav), "-af", "ebur128=framelog=info",
                           "-f", "null", "-"], capture_output=True, text=True)
    ts, ss = [], []
    for line in proc.stderr.splitlines():
        m = re.search(r"t:\s*([\d.]+).*?S:\s*(-?inf|-?[\d.]+)", line)
        if m:
            ts.append(float(m.group(1)))
            ss.append(-120.0 if "inf" in m.group(2) else float(m.group(2)))
    return np.array(ts), np.array(ss)


def a3_windows(voice: np.ndarray, music: np.ndarray, act: np.ndarray, rate: int, tmp: Path) -> list:
    """[(end_s, voice minus music in LU)] for every 3 s window at least half voiced. The voice is measured
    as the stereo stem the gate and the judge read (a mono read sits 3 LU under its own stereo stem)."""
    if voice.ndim == 1:
        voice = np.repeat(voice[:, None], 2, axis=1)
    tv, sv = short_term(voice, rate, tmp, "v")
    tm, sm = short_term(music, rate, tmp, "m")
    k = min(len(tv), len(tm))
    out = []
    for t, a, b in zip(tv[:k], sv[:k], sm[:k]):
        if t < A3_WINDOW_S - 0.05:
            continue
        lo, hi = int((t - A3_WINDOW_S) * rate), int(t * rate)
        if hi > len(act) or np.mean(act[max(0, lo):hi] > 0.5) < 0.5:
            continue
        out.append((float(t), float(a - b)))
    return out


def hold_a3(voice: np.ndarray, music: np.ndarray, gain: np.ndarray, act: np.ndarray, rate: int,
            tmp: Path, rounds: int = 8, target: tuple[float, float] = A3_TARGET_LU) -> tuple[np.ndarray, dict]:
    """Move the music's gain under speech until every voiced 3 s window sits 16 to 20 LU under the
    voice (A3), measured with ebur128 as the judge does. December 11th, 2026: one fixed duck under a bed
    whose own loudness swings about 7 LU left windows at 7.2 to 8.8 LU (a hard fail) on two films and
    up to 36 LU (the music buried) on the third."""
    lo_t, hi_t = target
    mid = (lo_t + hi_t) / 2
    fps = 10
    wins = []
    for _ in range(rounds):
        wins = a3_windows(voice, music * gain[:, None], act, rate, tmp)
        off = [(t, d) for t, d in wins if not (lo_t + 0.3 <= d <= hi_t - 0.3)]
        if not off:
            break
        n_grid = int(len(voice) / rate * fps) + 1
        acc, cnt = np.zeros(n_grid), np.zeros(n_grid)
        for t, d in off:            # raise the music where the voice clears it by too much, lower it where too little
            a, b = int((t - A3_WINDOW_S) * fps), int(t * fps)
            acc[max(0, a):b] += d - mid
            cnt[max(0, a):b] += 1
        corr = np.where(cnt > 0, acc / np.maximum(cnt, 1), 0.0)
        corr = np.convolve(corr, np.ones(3) / 3, mode="same")
        corr = np.clip(corr, -10.0, A3_RAISE_MAX_DB)
        per_s = np.interp(np.arange(len(voice)) / rate, np.arange(n_grid) / fps, corr)
        gain = gain * 10 ** (per_s * np.clip(act, 0, 1) / 20)
    wins = wins or a3_windows(voice, music * gain[:, None], act, rate, tmp)
    ds = [d for _, d in wins]
    return gain, {"a3_windows": len(ds), "a3_min_lu": round(min(ds), 1) if ds else None,
                  "a3_max_lu": round(max(ds), 1) if ds else None,
                  "a3_in_band": round(float(np.mean([lo_t <= d <= hi_t for d in ds])), 2) if ds else None}


def final_loudness(path: Path) -> tuple[float, float]:
    """(integrated LUFS, true peak dBTP) of a finished file, as the upload gate reads it."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = err[err.rfind("Summary"):]
    i = re.search(r"I:\s*(-?[\d.]+|-inf)\s*LUFS", tail)
    p = re.search(r"Peak:\s*(-?[\d.]+|-inf)\s*dBFS", tail)
    lufs = float(i.group(1)) if i and i.group(1) != "-inf" else -120.0
    peak = float(p.group(1)) if p and p.group(1) != "-inf" else -120.0
    return lufs, peak


def master_to(x: np.ndarray, rate: int, out: Path, tmp: Path, name: str) -> dict:
    """Gain `x` to LUFS, limit it, encode it to AAC, then measure the encoded file and correct it once.
    Stops the build if the finished file is still off LUFS by more than LUFS_TOL or peaks over
    TRUE_PEAK_MAX, so a hot file never reaches the upload."""
    gain = LUFS - lufs_of(x, rate, tmp)
    wav = tmp / f"{name}.wav"
    lufs = peak = None
    # The mix is written at a safe peak and the gain applied in floating point ahead of the limiter. Writing
    # it pre-gained to 16-bit hard-clipped every word peak over full scale before the limiter saw it.
    pk = float(np.max(np.abs(x))) or 1.0
    head = 20 * math.log10(0.98 / pk)
    write_wav(wav, x * 10 ** (head / 20), rate)
    applied = gain
    for _ in range(3):
        applied = gain
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
             f"aformat=sample_fmts=dbl,volume={applied - head:.3f}dB,alimiter=limit=0.70:level=false",
             "-c:a", "aac", "-b:a", "192k", str(out)])
        lufs, peak = final_loudness(out)
        if abs(lufs - LUFS) <= 0.3 and peak <= TRUE_PEAK_MAX:
            break
        gain += LUFS - lufs
        if peak > TRUE_PEAK_MAX:
            gain -= peak - TRUE_PEAK_MAX + 0.2
    if abs(lufs - LUFS) > LUFS_TOL or peak > TRUE_PEAK_MAX:
        raise SystemExit(f"deck_reel: the finished {name} measures {lufs:.1f} LUFS and {peak:.1f} dBTP; it must be "
                         f"{LUFS:.0f} +-{LUFS_TOL:.0f} LUFS with true peak at or under {TRUE_PEAK_MAX:.0f} dBTP")
    return {"gain_db": applied, "lufs": round(lufs, 1), "true_peak": round(peak, 1)}


def carve(music: np.ndarray, rate: int, tmp: Path) -> np.ndarray:
    """The music with SPEECH_CARVE's peaking cuts, sample-aligned with the input."""
    src, dst = tmp / "carve_in.wav", tmp / "carve_out.wav"
    write_wav(src, music, rate)
    eq = ",".join(f"equalizer=f={f:.0f}:t=o:w={w}:g={g}" for f, w, g in SPEECH_CARVE)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", eq, "-c:a", "pcm_s16le", str(dst)])
    out, r = read_wav(dst)
    if r != rate or out.shape[1:] != music.shape[1:]:
        return music
    if len(out) < len(music):
        out = np.concatenate([out, np.zeros((len(music) - len(out),) + music.shape[1:])])
    return out[:len(music)]


def last_word_end(voice: np.ndarray, rate: int) -> int:
    """The sample where the narrator's last word ends (20 ms windows over -42 dB, as voice_activity)."""
    win = int(rate * 0.02)
    k = len(voice) // win
    rms = np.sqrt(np.mean(voice[:k * win].reshape(k, win) ** 2, axis=1) + 1e-12)
    on = np.flatnonzero(20 * np.log10(rms) > -42)
    return min(len(voice), (int(on[-1]) + 1) * win) if len(on) else len(voice)


def open_outro(duck: np.ndarray, end: int, rate: int) -> np.ndarray:
    """The duck curve with a prompt release after the last word. voice_activity bridges breaths and returns
    slowly, which is right between lines and left a one second ending mostly ducked under nobody."""
    out = duck.copy()
    ramp = 1.0 - np.clip(np.arange(len(duck) - end) / (0.25 * rate), 0.0, 1.0)
    out[end:] = np.minimum(out[end:], ramp)
    return out


def quiet_outro_lift(music: np.ndarray, end: int, m_lufs: float, rate: int, tmp: Path) -> tuple[np.ndarray, float]:
    """(gain curve, lift in dB) for the music after the last word, when the song's own ending is quieter
    than the song. The music is set by the whole song's loudness, so an ending recorded 8 dB down played
    8 dB under its target and all but vanished (December 27th, 2026). The lift brings the ending up to the
    song's own loudness and no further, so it lands at between_db under the voice and never over it. It holds
    one value to the last sample, so the song's own decay is untouched, and stops at OUTRO_LIFT_MAX_DB."""
    flat = np.ones(len(music))
    if len(music) - end < rate:
        return flat, 0.0
    tail = lufs_of(music[end:], rate, tmp)
    if not math.isfinite(tail) or tail < -70 or m_lufs < -70:
        return flat, 0.0
    lift = min(OUTRO_LIFT_MAX_DB, max(0.0, m_lufs - tail))
    ramp = np.clip((np.arange(len(music)) - end) / (0.25 * rate), 0.0, 1.0)
    return 10 ** (lift * ramp / 20), round(lift, 1)


def lift_quiet_bars(music: np.ndarray, voice: np.ndarray, gain: np.ndarray, target: float, rate: int,
                    min_pause: float = PAUSE_LIFT_MIN_S) -> np.ndarray:
    """The gain curve with each pause of `min_pause` or more between lines held up to `target` (an RMS
    in the music's own scale after gain) where the song itself drops out under it. A song's near silent bar
    met the one real pause of a read and left 0.7 s of dead air (December 27th, 2026). It rises and falls
    inside the pause, is back down before the next word, and never passes `target` or OUTRO_LIFT_MAX_DB."""
    out = gain.copy()
    runs = speech_runs(voice, rate, gap=min_pause)
    for (_, a), (b, _) in zip(runs, runs[1:]):
        i, j = int((a + 0.05) * rate), int((b - A3_PREROLL_S) * rate)
        win = int(0.1 * rate)
        power = np.mean(np.square(music[i:j] * gain[i:j, None]), axis=1)
        loud = max((float(np.mean(power[q:q + win])) for q in range(0, max(1, len(power) - win), win // 2)), default=0.0)
        if loud <= 1e-14 or loud >= target ** 2:
            continue
        lift = min(OUTRO_LIFT_MAX_DB, 10 * math.log10(target ** 2 / loud))
        t = np.arange(j - i) / rate
        shape = np.clip(np.minimum(t, t[-1] - t) / 0.12, 0.0, 1.0)
        out[i:j] *= 10 ** (lift * shape / 20)
    return out


def mix_voice(music_raw: Path, voice: np.ndarray, out: Path, tmp: Path,
              pinterest_out: Path | None = None, duck_db: float = DUCK_UNDER_VOICE_DB,
              between_db: float = MUSIC_BETWEEN_DB, adaptive: bool = False,
              sfx_track: np.ndarray | None = None) -> dict:
    """Voice on top, music ducked and carved under it, mastered to LUFS and measured after the encoder.
    `duck_db` and `between_db` default to the house mix; a sound work order (scripts/video_fix.py) lowers
    them, and neither may rise past DUCK_CEILING_DB or BETWEEN_CEILING_DB. `adaptive` (the velocity style)
    then holds every voiced 3 s window inside A3's 16 to 20 LU and starts each dip A3_PREROLL_S early (A4).
    `sfx_track`, the placed designed effects, is mixed on its own stem."""
    music, rate = read_wav(music_raw)
    if rate != reel_voice.RATE:
        raise SystemExit("deck_reel: the music bed was not rendered at 48 kHz")
    duck_db = min(float(duck_db), DUCK_CEILING_DB)
    between_db = min(float(between_db), BETWEEN_CEILING_DB)
    if adaptive:    # the velocity mix: the bed well under the voice, never only near it
        duck_db = min(duck_db, VELOCITY_DUCK_DB)
        between_db = min(between_db, VELOCITY_BETWEEN_DB)
    n = min(len(music), len(voice))
    music, voice = music[:n], voice[:n]
    v_lufs = lufs_of(voice, rate, tmp)
    m_lufs = lufs_of(music, rate, tmp)
    duck = voice_activity(voice, rate)
    if adaptive:
        k = int(A3_PREROLL_S * rate)
        duck = np.concatenate([duck[k:], np.full(k, duck[-1] if len(duck) else 0.0)])
        spoken_end = last_word_end(voice, rate)
        duck = open_outro(duck, spoken_end, rate)
    carved = carve(music, rate, tmp)
    music = music * (1 - duck[:, None]) + carved * duck[:, None]
    rel_db = between_db + (duck_db - between_db) * duck
    gain = 10 ** ((v_lufs - m_lufs + rel_db) / 20)
    a3 = {}
    if adaptive:    # a work order's deeper duck moves the held window with it, or hold_a3 undoes the order
        gain, a3 = hold_a3(voice, music, gain, open_outro(voice_activity(voice, rate), spoken_end, rate), rate, tmp,
                           target=tuple(x + VELOCITY_DUCK_DB - duck_db for x in VELOCITY_A3_LU))
    # Never louder than between_db under the voice's own level, whatever hold_a3 did.
    gain = np.minimum(gain, 10 ** ((v_lufs - m_lufs + between_db) / 20))
    if adaptive:
        # The finished voice is the mono read on both channels, which measures about 3 LU over v_lufs, so an
        # ending set from v_lufs sat 21 under the voice, not between_db. It is set from the voice as it plays.
        heard = lufs_of(np.repeat(voice[:, None], 2, axis=1), rate, tmp)
        lift, lift_db = quiet_outro_lift(music, spoken_end, m_lufs + heard - v_lufs, rate, tmp)
        gain = gain * lift
        a3["outro_lift_db"] = lift_db
        voiced = float(np.sqrt(np.mean(np.square(voice[np.abs(voice) > 0])))) if np.any(voice) else 0.0
        gain = lift_quiet_bars(music, voice, gain, voiced * 10 ** (between_db / 20), rate)
    else:
        # A deck Reel keeps its even bed, and only a pause the song itself drops out under is held up to a
        # quiet floor. No. 108's song died away exactly on the 0.38 s between slides 1 and 2, 58 dB down.
        voiced = float(np.sqrt(np.mean(np.square(voice[np.abs(voice) > 0])))) if np.any(voice) else 0.0
        gain = lift_quiet_bars(music, voice, gain, voiced * 10 ** (DECK_PAUSE_FLOOR_DB / 20), rate, DECK_PAUSE_MIN_S)
    fx = np.zeros(n)
    if sfx_track is not None and len(sfx_track):
        m = min(n, len(sfx_track))
        fx[:m] = sfx_track[:m] * 0.5 * float(np.max(np.abs(voice)) or 1.0)   # each hit peaks 6 dB under the voice
    mixed = music * gain[:, None] + voice[:, None] + fx[:, None]
    done = master_to(mixed, rate, out, tmp, "mix")
    # The stems as mixed, so scripts/video_gate.py and scripts/mix_check.py can rebuild the master from them.
    k = 10 ** (done["gain_db"] / 20)
    write_wav(tmp / "stem_voice.wav", np.repeat(voice[:, None], 2, axis=1) * k, rate)
    write_wav(tmp / "stem_music.wav", music * gain[:, None] * k, rate)
    if np.any(fx):
        write_wav(tmp / "stem_sfx.wav", np.repeat(fx[:, None], 2, axis=1) * k, rate)
    facts = {"music_under_voice_db": duck_db, "music_between_lines_db": between_db,
             "final_lufs": done["lufs"], "final_true_peak": done["true_peak"], **a3}
    if pinterest_out:
        vo = np.repeat((voice + fx)[:, None], 2, axis=1)
        p = master_to(vo, rate, pinterest_out, tmp, "voice_only")
        facts.update(pinterest_lufs=p["lufs"], pinterest_true_peak=p["true_peak"])
    return facts


def narrate(rows: list[dict], read_holds: list[float], synth=None, transcribe=None) -> tuple[dict | None, list[float], str]:
    """Voice every slide and stretch the holds to fit each line. Returns (voice, holds, reason)."""
    n = len(rows)
    budget = VOICE_TARGET_SECONDS + FADE * (n - 1) - sum(voice_rooms(n))
    lines = reel_voice.plan_lines(rows, max(0.0, budget))
    heads = reel_voice.plan_lines(rows, 0.0)
    reason = ""
    for attempt in range(2):
        try:
            v = reel_voice.voice_lines(lines, synth, transcribe)
        except reel_voice.VoiceUnavailable as e:
            return None, read_holds, str(e)
        acc = v.get("accuracy")
        if acc is not None and acc < reel_voice.ACCURACY_FLOOR:
            reason = f"the soundcheck heard {acc:.0%} of the words, under {reel_voice.ACCURACY_FLOOR:.0%}"
            # NO DEAD END (December 11th, 2026). The retry used to read the same kept takes again, hear the
            # same words, and give up, so the Reel shipped with no voice. Now each line is measured alone
            # and one retake is paid for each line under the floor; after that the best takes ship, voiced,
            # and the shortfall is reported. A voiced film with one soft word beats a silent one.
            if attempt == 0 and synth is None and transcribe is None:
                key = os.environ.get("GEMINI_API_KEY", "").strip()
                if key and reel_voice.retake_lines(lines, list(range(n)),
                                                   lambda x, r: reel_voice.gemini_transcribe(x, r, key)):
                    continue
            if attempt == 1 or synth is not None or transcribe is not None:
                v["soundcheck"] = reason + "; shipped with the best takes after one retake per line"
            else:
                continue
        # Never speed a read up. A Reel that would run past the cap reads headlines on its
        # longest slides instead, one slide at a time, measured again each time.
        for _ in range(n + 1):
            holds = voice_holds(read_holds, v["seconds"])
            if total_seconds(holds) <= MAX_SECONDS:
                return v, holds, ""
            longer = [i for i in range(n) if v["lines"][i] != heads[i]]
            if not longer:
                return None, read_holds, "even the headlines alone read longer than the Reel can run"
            i = max(longer, key=lambda k: v["seconds"][k])
            lines = list(v["lines"])
            lines[i] = heads[i]
            try:
                one = reel_voice.voice_lines([lines[i]], synth, None)
            except reel_voice.VoiceUnavailable as e:
                return None, read_holds, str(e)
            v["takes"][i], v["seconds"][i], v["lines"] = one["takes"][0], one["seconds"][0], lines
        return None, read_holds, "the narrated Reel would not fit under the cap"
    return None, read_holds, reason


def read_pace(v: dict, starts: list[float]) -> float | None:
    """Words a minute from the first word to the last as placed in the Reel, gaps included, which is
    how the room measures A11 (160 to 185)."""
    said = [(st + line_lead(i), st + line_lead(i) + s, len(l.split()))
            for i, (l, s, st) in enumerate(zip(v["lines"], v["seconds"], starts)) if l and s]
    if not said:
        return None
    span = said[-1][1] - said[0][0]
    return round(sum(n for *_, n in said) / span * 60, 1) if span > 0 else None


def payoff_window(v: dict, starts: list[float]) -> tuple | None:
    """Where a velocity bed's drop may land: inside the pause before the payoff line, from just after
    the line before it ends to just after the payoff's first word, aiming DROP_AHEAD_S ahead of it."""
    takes = v.get("takes") or []
    n = min(len(takes), len(starts))
    if n < 2 or not len(takes[n - 1]) or not len(takes[n - 2]):
        return None
    rate = reel_voice.RATE
    payoff = starts[n - 1] + line_lead(n - 1)
    before_ends = starts[n - 2] + line_lead(n - 2) + len(takes[n - 2]) / rate
    lo, hi = max(before_ends + 0.1, payoff - 0.9), payoff + 0.05
    if lo >= hi:
        return None
    return (lo, min(max(lo, payoff - DROP_AHEAD_S), hi), hi)


def voice_track(v: dict, starts: list[float], seconds: float) -> np.ndarray:
    rate = reel_voice.RATE
    track = np.zeros(int(round(seconds * rate)) + rate)
    for i, (take, st) in enumerate(zip(v["takes"], starts)):
        if len(take):
            a = int(round((st + line_lead(i)) * rate))
            track[a:a + len(take)] += take[:max(0, len(track) - a)]
    return track[:int(round(seconds * rate))]


# ---------------------------------------------------------------- pictures

def cover_fit(im: Image.Image, w: int, h: int) -> Image.Image:
    s = max(w / im.width, h / im.height)
    r = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x, y = (r.width - w) // 2, (r.height - h) // 2
    return r.crop((x, y, x + w, y + h))


def backdrop(art: Image.Image) -> np.ndarray:
    """The slide's own colours, blurred and darkened, darkest where the words sit."""
    bg = cover_fit(art.convert("RGB"), W // 4, H // 4).filter(ImageFilter.GaussianBlur(14))
    bg = np.asarray(bg.resize((W, H), Image.BICUBIC)).astype(np.float32)
    ys = np.arange(H, dtype=np.float32)[:, None, None]
    shade = 0.30 + 0.25 * np.clip((ys - ART_TOP + 120) / 600, 0, 1)
    return bg * shade


def ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def wrap(text: str, f: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if f.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_headline(text: str) -> tuple[ImageFont.FreeTypeFont, list[str], int]:
    for size in range(96, 58, -2):
        f = head_font(size)
        lines = wrap(text, f, HEAD_W)
        lh = int(size * 1.1)
        if len(lines) <= 4 and lh * len(lines) <= HEAD_MAX_H and all(f.getlength(l) <= HEAD_W for l in lines):
            return f, lines, lh
    f = head_font(60)
    return f, wrap(text, f, HEAD_W), 66


def readable_accent(hex_colour: str | None) -> tuple[int, int, int]:
    try:
        c = tuple(int(hex_colour.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    except Exception:
        c = (242, 181, 68)
    lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    if lum < 150:   # it has to read on the dark ground
        c = tuple(min(255, int(v * 150 / max(lum, 1))) for v in c)
    return c


def text_layers(kicker: str, headline: str, accent) -> list[tuple[Image.Image, int, int, float]]:
    """(rgba, x, y, appear_delay) for the kicker row and each headline line. No slide counter: a
    "01 / 09" in the first frame tells a viewer this is a slideshow before anything has happened."""
    ink, soft = (246, 248, 252, 255), (214, 226, 250, 235)
    out = []
    mf = mono_font(KICK_PX)
    kick = kicker.upper()
    if kick and sum(mf.getlength(ch) + 2.2 for ch in kick) <= TEXT_RIGHT - MARGIN_X:
        row = Image.new("RGBA", (W, KICK_PX + 18), (0, 0, 0, 0))
        d = ImageDraw.Draw(row)
        x = MARGIN_X
        for ch in kick:             # tracked mono, like the slide's own kicker
            d.text((x, 4), ch, font=mf, fill=soft)
            x += mf.getlength(ch) + 2.2
        out.append((row, 0, KICK_Y, 0.0))
    f, lines, lh = fit_headline(headline)
    for i, line in enumerate(lines):
        im = Image.new("RGBA", (W, lh + 30), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        x = MARGIN_X
        for word in line.split(" "):
            col = accent + (255,) if NUMBERISH.search(word) else ink
            dd.text((x + 2, 5), word, font=f, fill=(0, 0, 0, 120))   # keeps type crisp over art
            dd.text((x, 2), word, font=f, fill=col)
            x += f.getlength(word + " ")
        out.append((im, 0, HEAD_Y + i * lh, 0.12 + 0.11 * i))
    return out


def end_card(art: Image.Image, track: dict | None) -> np.ndarray:
    base = Image.fromarray(np.clip(backdrop(art) * 0.8, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(base)
    f1 = head_font(96)
    for i, word in enumerate(["Texas AI", "Docket"]):
        d.text(((W - f1.getlength(word)) / 2, 540 + i * 108), word, font=f1, fill=(246, 248, 252))
    f2 = mono_font(34)
    site = "texasaidocket.com"
    d.text(((W - f2.getlength(site)) / 2, 810), site, font=f2, fill=(214, 226, 250))
    f3 = font("Manrope-Var.ttf", 27, {"Weight": 500})
    for i, line in enumerate(credit_lines(track)):
        d.text(((W - f3.getlength(line)) / 2, 1110 + i * 40), line, font=f3, fill=(196, 206, 230))
    return np.asarray(base).astype(np.float32)


# ---------------------------------------------------------------- caption band

@dataclass
class Word:
    text: str
    t0: float
    t1: float


@dataclass
class Page:
    words: list
    lines: list            # word indices per line
    t0: float
    t1: float
    size: int = CAP_SIZE


def cap_font(size: int = CAP_SIZE) -> ImageFont.FreeTypeFont:
    return font("Manrope-Var.ttf", size, {"Weight": 760})


def speech_runs(take: np.ndarray, rate: int, floor_db: float = -40.0, gap: float = 0.12) -> list:
    """(start, end) seconds of speech inside one take; a pause of `gap` or more splits runs."""
    win = max(1, int(rate * 0.01))
    n = len(take) // win
    if n == 0:
        return []
    rms = np.sqrt(np.mean(take[:n * win].reshape(n, win) ** 2, axis=1) + 1e-12)
    on = 20 * np.log10(rms) > floor_db
    runs, start, quiet = [], None, 0
    need = int(gap / 0.01)
    for i, v in enumerate(on):
        if v:
            if start is None:
                start = i
            quiet = 0
        elif start is not None:
            quiet += 1
            if quiet >= need:
                runs.append((start * 0.01, (i - quiet + 1) * 0.01))
                start, quiet = None, 0
    if start is not None:
        runs.append((start * 0.01, (n - quiet) * 0.01))
    return [r for r in runs if r[1] - r[0] >= 0.05]


ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
        "sixteen seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def say_number(n: int) -> str:
    """A whole number as it is read aloud, "91336" as "ninety one thousand three hundred thirty six"."""
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + say_number(n % 100))
    for k, name in ((10 ** 12, "trillion"), (10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand")):
        if n >= k:
            return say_number(n // k) + " " + name + ("" if n % k == 0 else " " + say_number(n % k))
    return str(n)


def said(token: str) -> str:
    """A caption word as the narrator says it: "$47,804" is "forty seven thousand eight hundred four
    dollars", "8.1%" is "eight point one percent", "2025" is "twenty twenty five"."""
    t = token.strip("\"'()\u201c\u201d").rstrip(".,!?")
    m = re.fullmatch(r"(\$?)(\d[\d,]*)(?:\.(\d+))?(%?)([A-Za-z]*)", t)
    if not m or len(m.group(2).replace(",", "")) > 15:
        return t
    cur, whole, frac, pct, suffix = m.groups()
    n = int(whole.replace(",", ""))
    if not (cur or frac or pct or suffix) and "," not in whole and 1900 <= n <= 2099 and not 2000 <= n <= 2009:
        words = say_number(n // 100) + " " + ("hundred" if n % 100 == 0 else say_number(n % 100)
                                              if n % 100 >= 10 else "oh " + ONES[n % 100])
    else:
        words = say_number(n)
    if frac:
        words += " point " + " ".join(ONES[int(c)] for c in frac)
    if pct:
        words += " percent"
    if suffix:
        words += " " + suffix
    return words + (" dollars" if cur else "")


def syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 1
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(1, n)


def spoken_weight(token: str) -> float:
    """How long a caption word takes to say, in syllables of what is said (an acronym letter by letter)."""
    bare = token.strip("\"'()\u201c\u201d.,!?")
    if re.fullmatch(r"[A-Z]{2,5}s?", bare):
        return float(sum(c.isupper() for c in bare)) + 0.3
    return float(sum(syllables(w) for w in said(token).split())) + 0.3


def time_words(line: str, take: np.ndarray, rate: int, offset: float) -> list:
    """The fallback when no aligner can hear the take: spread a line's words over the take's speech
    time, weighted by the syllables actually said, skipping pauses. Letters were the weight until
    December 10th, 2026, and "$47,804" (seven letters, eight spoken words) put the band 3.2 s ahead
    of the voice. Measured against whisper.cpp on that day's two velocity reads this cut the mean
    error from 0.54 and 0.74 s to 0.37 and 0.41 s, which is still far outside T1's two frames, so a
    Reel is captioned from align_words() whenever the aligner is on the machine."""
    words = line.split()
    if not words:
        return []
    runs = speech_runs(take, rate) or [(0.0, len(take) / rate)]
    total = sum(b - a for a, b in runs)
    weights = np.array([spoken_weight(w) for w in words])
    edges = np.concatenate([[0], np.cumsum(weights)]) / weights.sum() * total

    def at(sp: float) -> float:
        for a, b in runs:
            if sp <= b - a + 1e-9:
                return a + sp
            sp -= b - a
        return runs[-1][1]

    return [Word(w, offset + at(edges[i]), offset + at(edges[i + 1])) for i, w in enumerate(words)]


def norm_word(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


ALIGN_PIECE_S = 3.5      # the most speech given to the aligner at once, unless one run is longer


def align_pieces(voice: np.ndarray, rate: int) -> list[tuple[float, float]]:
    """The read as back to back stretches of speech, cut only inside pauses and with no silence after them."""
    out: list[list[float]] = []
    for a, b in speech_runs(voice, rate):
        if out and b - out[-1][0] <= ALIGN_PIECE_S:
            out[-1][1] = b
        else:
            out.append([a, b])
    total = len(voice) / rate
    return [(max(0.0, a - 0.05), min(total, b + 0.05)) for a, b in out] or [(0.0, total)]


def hear_words(voice: np.ndarray, rate: int, tmp: Path) -> tuple[list | None, str]:
    """Word timestamps for the placed voice track from whisper.cpp (the aligner video_gate.py and the
    room's words.json use), as [(text, start, end)] in Reel seconds. (None, why) without it.
    It listens in pieces (December 27th, 2026): over a whole read its times drift, and it spread one last
    line across the silence after it, so "redefine" was captioned a second after it was said."""
    import video_gate
    exe, model = video_gate.whisper()
    if not exe or not model or not Path(model).is_file():
        return None, "no whisper.cpp aligner on this machine"
    heard: list = []
    for lo, hi in align_pieces(voice, rate):
        got, why = hear_piece(voice[int(lo * rate):int(hi * rate)], rate, tmp, exe, model)
        if got is None:
            return None, why
        heard += [(w, min(hi, lo + a), min(hi, lo + b)) for w, a, b in got]
    return heard, ""


def hear_piece(voice: np.ndarray, rate: int, tmp: Path, exe, model) -> tuple[list | None, str]:
    """One stretch of speech through whisper.cpp, timed from its own start."""
    wav, base = tmp / "align.wav", tmp / "align"
    base.with_suffix(".json").unlink(missing_ok=True)
    write_wav(tmp / "align48.wav", voice, rate)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp / "align48.wav"), "-ac", "1", "-ar", "16000", str(wav)])
    proc = subprocess.run([exe, "-m", model, "-f", str(wav), "-ml", "1", "-sow", "-oj", "-of", str(base),
                           "-np", "-t", str(min(8, os.cpu_count() or 4))], capture_output=True, text=True)
    out = base.with_suffix(".json")
    if proc.returncode != 0 or not out.is_file():
        return None, f"whisper.cpp failed ({(proc.stderr or '').strip()[-160:]})"
    try:
        return parse_whisper(json.loads(out.read_text(errors="replace"))), ""
    except (ValueError, TypeError, KeyError) as exc:
        return None, f"whisper.cpp wrote what could not be read ({str(exc)[:120]})"


def parse_whisper(doc: dict) -> list:
    """whisper.cpp's -oj output at one word a segment (-ml 1 -sow) as [(text, start, end)]."""
    heard = []
    for seg in doc.get("transcription") or []:
        text = (seg.get("text") or "").strip()
        off = seg.get("offsets") or {}
        if not norm_word(text) or text.startswith("[") or "from" not in off:
            continue
        heard.append((text, off["from"] / 1000.0, off.get("to", off["from"]) / 1000.0))
    return heard


def align_words(words: list, heard: list, min_share: float = 0.6) -> list | None:
    """Put each caption word at the time the voice says it (T1). Words the aligner heard exactly are
    anchored to its timestamps (the longest common run of words, in order). A caption word it wrote
    another way ("ten" heard as "10", "OpenAI" as "open AI") is placed across the heard words between
    its anchors, by syllables said. None when under `min_share` of the words anchor, which means the
    transcript is not this script and the modelled times stand."""
    a = [norm_word(w.text) for w in words]
    b = [norm_word(h[0]) for h in heard]
    n, m = len(a), len(b)
    if not n or not m:
        return None
    lcs = np.zeros((n + 1, m + 1), dtype=np.int32)
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            lcs[i, j] = lcs[i + 1, j + 1] + 1 if a[i] and a[i] == b[j] else max(lcs[i + 1, j], lcs[i, j + 1])
    pairs, i, j = [], 0, 0
    while i < n and j < m:
        if a[i] and a[i] == b[j]:
            pairs.append((i, j))
            i, j = i + 1, j + 1
        elif lcs[i + 1, j] >= lcs[i, j + 1]:
            i += 1
        else:
            j += 1
    if len(pairs) < min_share * n:
        return None
    t0 = [0.0] * n
    t1 = [0.0] * n
    for i, j in pairs:
        t0[i], t1[i] = heard[j][1], max(heard[j][1], heard[j][2])
    bounds = [(-1, -1)] + pairs + [(n, m)]
    for (i0, j0), (i1, j1) in zip(bounds, bounds[1:]):
        if j1 - j0 > 1:          # heard words nobody anchored sit between: they are these words, said
            lo, hi = heard[j0 + 1][1], heard[j1 - 1][2]
        else:
            lo = heard[j0][2] if j0 >= 0 else heard[0][1]
            hi = heard[j1][1] if j1 < m else heard[-1][2]
        hi = max(lo, hi)
        if i1 - i0 > 1:
            wts = np.array([spoken_weight(words[k].text) for k in range(i0 + 1, i1)])
            edges = lo + np.concatenate([[0], np.cumsum(wts)]) / wts.sum() * (hi - lo)
            for k in range(i0 + 1, i1):
                t0[k], t1[k] = float(edges[k - i0 - 1]), float(edges[k - i0])
        elif i0 >= 0 and i1 == i0 + 1 and j1 - j0 > 1:
            t1[i0] = max(t1[i0], hi)   # "$47,804" heard as "47,804 dollars": the word runs to its end
    return [Word(w.text, t0[k], max(t0[k], t1[k])) for k, w in enumerate(words)]


def cap_lines(texts: list, f: ImageFont.FreeTypeFont) -> list:
    """Greedy line breaks for one page, as word indices per line."""
    width = SAFE_RIGHT - CAP_LEFT - 2 * CAP_PAD_X
    out, row = [], []
    for i, t in enumerate(texts):
        trial = " ".join(texts[j] for j in row + [i])
        if row and f.getlength(trial) > width:
            out.append(row)
            row = [i]
        else:
            row.append(i)
    if row:
        out.append(row)
    return out



# Titles and abbreviations that end in a full stop without ending the sentence (December 24th, 2026:
# "Dr." was paged alone for 0.22 s and the cues after it ran 21 to 23 characters a second, because the
# pager read "Dr." as a sentence end and would neither break nor move words across it properly).
ABBREVIATIONS = {"dr.", "mr.", "mrs.", "ms.", "st.", "sen.", "rep.", "gov.", "lt.", "gen.", "prof.",
                 "jr.", "sr.", "no.", "vs.", "inc.", "co.", "corp.", "ft.", "mt.", "u.s.", "a.m.", "p.m."}


def ends_sentence(text: str) -> bool:
    """A word that ends a sentence: a closing . ! or ? (quotes and brackets after it allowed), never a
    title or abbreviation such as "Dr."."""
    t = text.strip()
    if not re.search(r"[.!?][\"')\u201d]*$", t):
        return False
    return re.sub(r"[\"')\u201d]+$", "", t).lower() not in ABBREVIATIONS


def paginate(words: list) -> list:
    f = cap_font()
    pages, cur = [], []

    def flush():
        if cur:
            ws = [words[i] for i in cur]
            pages.append(Page(ws, cap_lines([w.text for w in ws], f), ws[0].t0, ws[-1].t1))
            cur.clear()

    for i, w in enumerate(words):
        if cur and (len(cap_lines([words[j].text for j in cur + [i]], f)) > CAP_MAX_LINES
                    or len(cur) >= CAP_MAX_WORDS):
            flush()
        cur.append(i)
        if ends_sentence(w.text) or (re.search(r",$", w.text) and len(cur) >= 4):
            flush()
    flush()
    # A sentence's last word alone on a page is folded back on to the page before it when the two still
    # fit (December 24th, 2026): December 23rd's deck Reel put "form." on its own page, the voice ran
    # "every form" with no break, so no rise in the level marked the word and its page came up a quarter
    # second late (T1) for a flash of 0.7 s.
    k = 1
    while k < len(pages):
        a, b = pages[k - 1], pages[k]
        if len(b.words) == 1 and not ends_sentence(a.words[-1].text):
            ws = a.words + b.words
            if len(cap_lines([w.text for w in ws], f)) <= CAP_MAX_LINES:
                pages[k - 1:k + 1] = [Page(ws, cap_lines([w.text for w in ws], f), ws[0].t0, ws[-1].t1)]
                continue
        k += 1
    for p in pages:
        fit_page(p)
    return pages


def fit_page(p: Page) -> bool:
    """Set a page's lines and type size. A word too wide for the band at CAP_SIZE steps the page down,
    never under CAP_MIN_SIZE. False (and a size under the floor, which caption_problems refuses) when
    the page fits at no size."""
    width = SAFE_RIGHT - CAP_LEFT - 2 * CAP_PAD_X
    for size in range(CAP_SIZE, CAP_MIN_SIZE - 1, -2):
        fs = cap_font(size)
        lines = cap_lines([w.text for w in p.words], fs)
        if len(lines) <= CAP_MAX_LINES and all(
                fs.getlength(" ".join(p.words[i].text for i in r)) <= width for r in lines):
            p.size, p.lines = size, lines
            return True
    p.size = CAP_MIN_SIZE - 1
    return False


def page_cps(p: Page) -> float:
    """Reading speed as playbook T2 counts it: every character of the page, spaces included, over the
    seconds it is up."""
    return len(" ".join(w.text for w in p.words)) / max(1e-6, p.t1 - p.t0)


def past_breath(level: np.ndarray, thr: float, t: float, reach: float = 0.25) -> float:
    """Where the word starts when the rise at `t` is only a breath: the gate's own onset
    (video_gate.onset_after, which wants speech that lasts, not one loud 5 ms step) when it falls
    within `reach`, else `t`. On December 30th, 2026 a soft breath at 50.07 s put a page up 4.2 frames
    before "UT News" at 50.21 s, because the rise was read by speech_runs and the gate reads it by level."""
    import video_gate
    got = video_gate.onset_after(level, thr, t, t + reach)
    return got if got is not None else t


def snap_to_voice(words: list, voice: np.ndarray | None, rate: int) -> None:
    """T1, on the sound (December 10th, 2026). whisper.cpp's word starts run early: the first velocity
    post of that day had 8 of its 19 captions up 4 to 5 frames before their word. So each word starts
    where the voice track's level actually rises, searched from one frame before the aligner's start
    (video_gate.word_onset, the measure the gate judges T1 by), and never runs before the word ahead
    of it."""
    if voice is None or not len(voice):
        return
    import video_gate
    level, thr = video_gate.voice_level(np.asarray(voice), rate)
    rises = [a for a, _ in speech_runs(np.asarray(voice), rate)]
    last, opens = 0.0, True
    for w in words:
        # A word the aligner put right where speech starts is there already. Searched further, "They expect
        # about" crossed the next pause and came up 0.9 s late (December 27th, 2026).
        on = [a for a in rises if w.t0 - 1 / FPS <= a <= w.t0 + 0.1]
        if on:
            w.t0 = max(last, past_breath(level, thr, on[0]))
            w.t1 = max(w.t1, w.t0)
            last, opens = w.t0, ends_sentence(w.text)
            continue
        # A word that opens a sentence follows the pause the read leaves there, so a start the aligner
        # put on the last sentence's tail is searched further, out to the far side of that pause.
        reach = SENTENCE_REACH if opens else WORD_REACH
        w.t0 = max(last, video_gate.word_onset(level, thr, w.t0, reach=reach, after=reach + 0.15))
        w.t1 = max(w.t1, w.t0)
        last, opens = w.t0, ends_sentence(w.text)
    # The film's first sound is its first word's (January 1st, 2027: the voice started at 0.24 s and the
    # first caption came up at 0.31 s, 2.2 frames late, because the rise was taken for a breath).
    first = video_gate.onset_after(level, thr, 0.0, words[0].t0) if words else None
    if first is not None and words[0].t0 - first <= 0.1:
        words[0].t0 = first


def hold_pages(pages: list, end: float) -> None:
    """A page comes up on its first word, stays through its last word and CAP_HOLD after it (no
    flicker in short pauses) unless the next page comes first, and the last stays to the cut (L1)."""
    for p in pages:
        p.t0 = p.words[0].t0
    for a, b in zip(pages, pages[1:]):
        a.t1 = min(b.t0, max(a.words[-1].t1, a.t0) + CAP_HOLD)
    if pages:
        pages[-1].t1 = max(pages[-1].words[-1].t1, end)
    for p in pages:
        p.t1 = min(p.t1, end)


def pace_pages(pages: list, end: float, cps: float, floor: float = 0.5) -> None:
    """T2: no page reads faster than `cps` and none is up under `floor` seconds. A fast page first keeps the screen until the next page
    comes up. Still fast, up to three words move across one of its borders (its last words on to
    the next page, the next page's first words back to it, and the same at its other border), kept
    only when the faster of the two pages gets slower, and never so that a page opens on the end of
    the sentence before. So the split falls where the reading time is, and every page still starts on its first word
    as the voice says it (T1).

    A neighbour of three words or fewer may be taken whole, and a page may run past CAP_MAX_WORDS
    here: the hard limits are T2's two lines inside the band (fit_page), and CAP_MAX_WORDS only sets
    where paginate first breaks. Until December 10th, 2026 neither was allowed, so the first velocity
    post of that day ended on "What should the / district get in writing" at 20.9 characters a second
    with "first?" alone on the last page, held 0.85 s to the cut: moving its last words right sped it
    up, and the one move with room, "first?" back on to it, made eight words and emptied a page."""
    class _Ends:
        @staticmethod
        def search(text: str) -> bool:
            return ends_sentence(text)
    ends = _Ends()

    def settle() -> None:
        hold_pages(pages, end)
        for x, y in zip(pages, pages[1:]):
            if page_cps(x) > cps:
                x.t1 = y.t0

    def tries(i: int):
        """Word moves across page i's two borders, as (left words, right words, left index)."""
        for lo in (i, i - 1):
            if lo < 0 or lo + 1 >= len(pages):
                continue
            a, b = pages[lo].words, pages[lo + 1].words
            if ends.search(a[-1].text):
                continue
            for k in range(1, 4):
                if len(a) > k and not any(ends.search(w.text) for w in a[-k:-1]):
                    yield a[:-k], a[-k:] + b, lo       # the left page's last k words go right
                if len(b) >= k and not any(ends.search(w.text) for w in b[:k - 1]):
                    yield a + b[:k], b[k:], lo         # the right page's first k words go left (all: merged)

    for _ in range(4 * len(pages)):
        settle()
        fast = [i for i, p in enumerate(pages) if page_cps(p) > cps]
        if not fast:
            break
        moved = False
        for i in fast:
            for left, right, lo in tries(i):
                trial = [Page(list(ws), [], 0.0, 0.0) for ws in (left, right) if ws]
                if not all(fit_page(t) for t in trial):
                    continue
                keep = pages[lo:lo + 2]
                before = max(page_cps(q) for q in keep)
                pages[lo:lo + 2] = trial
                settle()
                if max(page_cps(q) for q in pages[lo:lo + len(trial)]) < before - 1e-9:
                    moved = True
                    break
                pages[lo:lo + len(trial)] = keep   # a merge put one page where two were
                settle()
            if moved:
                break
        if not moved:
            break
    if any(page_cps(q) > cps for q in pages):
        resplit_sentences(pages, end, cps, floor)
        settle()
    floor_pages(pages, end, cps, floor, tries, settle)
    fold_tails(pages, cps, settle)
    join_short_sentence(pages, cps, settle)
    if any(page_cps(q) > cps for q in pages):
        resplit_sentences(pages, end, cps, floor, share=True)
        settle()


def join_short_sentence(pages: list, cps: float, settle) -> None:
    """A short whole sentence said too fast for its own page shares the page before or after it when the
    two fit the band and read no faster than `cps` (January 1st, 2027: December 30th's deck Reel was
    refused whole for "They didn't keep it." at 22 characters a second, and no move above may cross a
    sentence's end)."""
    for p in [q for q in pages if page_cps(q) > cps]:
        i = next((n for n, q in enumerate(pages) if q is p), None)
        if i is None:
            continue
        for lo in (i - 1, i):
            if lo < 0 or lo + 1 >= len(pages):
                continue
            keep = pages[lo:lo + 2]
            one = Page(list(keep[0].words) + list(keep[1].words), [], 0.0, 0.0)
            if not fit_page(one):
                continue
            pages[lo:lo + 2] = [one]
            settle()
            if page_cps(one) <= cps:
                break
            pages[lo:lo + 1] = keep
            settle()


def fold_tails(pages: list, cps: float, settle) -> None:
    """A sentence's last word left alone on a page by the moves above goes back on to the page before
    it when the two fit the band and read no faster than `cps` (December 24th, 2026: build 5 of
    December 23rd's deck Reel still showed "form." alone, a quarter second after the voice said it)."""
    k = 1
    while k < len(pages):
        a, b = pages[k - 1], pages[k]
        if len(b.words) == 1 and ends_sentence(b.words[0].text) and not ends_sentence(a.words[-1].text):
            trial = Page(a.words + b.words, [], a.t0, b.t1)
            if fit_page(trial) and page_cps(trial) <= cps:
                keep = pages[k - 1:k + 1]
                pages[k - 1:k + 1] = [trial]
                settle()
                if page_cps(pages[k - 1]) <= cps:
                    continue
                pages[k - 1:k] = keep
                settle()
        k += 1


def resplit_sentences(pages: list, end: float, cps: float, floor: float, share: bool = False) -> None:
    """T2's last resort (December 24th, 2026). Word moves of up to three across one border could not
    slow the cues of December 23rd's deck Reel (\"Veterinary Pathobiology / says the study doesn't\" at
    23 characters a second, though the sentence as a whole read at 19). Each sentence that still holds
    a fast page is split again from scratch: every page starts on its first word as the voice says it
    (T1), fits the band (fit_page), is up at least `floor`, and the split chosen is the one whose
    fastest page is slowest. A page is counted up until the next one comes up, as settle() holds a fast
    page. Kept only when it beats the sentence's current fastest page. With `share`, a sentence still too
    fast alone is split together with the one before it (January 1st, 2027: a velocity post's "So the
    council will weigh special elections" read at 21 however it was split by itself)."""
    runs, cur = [], []
    for q in pages:
        cur.append(q)
        if ends_sentence(q.words[-1].text):
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    if share:
        k = 1
        while k < len(runs):
            if any(page_cps(q) > cps for q in runs[k]):
                runs[k - 1:k + 1] = [runs[k - 1] + runs[k]]
            else:
                k += 1
    out = []
    for k, run in enumerate(runs):
        if all(page_cps(q) <= cps for q in run):
            out += run
            continue
        words = [w for q in run for w in q.words]
        n = len(words)
        after = runs[k + 1][0].words[0].t0 if k + 1 < len(runs) else end
        best, pick = [math.inf] * (n + 1), [0] * (n + 1)
        best[n] = 0.0
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n + 1):
                trial = Page(words[i:j], [], 0.0, 0.0)
                if not fit_page(trial):
                    break
                up = (words[j].t0 if j < n else after) - words[i].t0
                if up < floor:
                    continue
                v = max(len(" ".join(w.text for w in words[i:j])) / up, best[j])
                if v < best[i]:
                    best[i], pick[i] = v, j
        if best[0] >= max(page_cps(q) for q in run) - 1e-9:
            out += run
            continue
        i = 0
        while i < n:
            j = pick[i]
            q = Page(words[i:j], [], words[i].t0, words[j].t0 if j < n else after)
            fit_page(q)
            out.append(q)
            i = j
    pages[:] = out


# A page is held this much past T2's floor, so the two-decimal times the manifest carries still read
# at least the floor once each end is rounded.
FLOOR_MARGIN = 0.011


def floor_pages(pages: list, end: float, cps: float, floor: float, tries, settle) -> None:
    """T2's other half: no page is up under `floor` seconds. A short page is merged whole into a
    neighbour, or swaps up to three words across a border (pace_pages' moves), where the two lines
    still fit, no page in the band gets shorter than the floor or faster than `cps`, and a page keeps
    its first word's start (T1). Fewest pages wins, then the slowest read. With no such move it holds
    into the gap: it stays the floor, and the next page comes up at most CAPTION_LEAD_FRAMES after its
    first word (T1's own slack), never before it. Until December 10th, 2026 the pacer only capped the
    reading speed, and that day's third velocity post showed "jobs." for 0.43 s, split by
    CAP_MAX_WORDS off "At least $5 billion and 100 full-time jobs."."""
    import video_gate
    need = floor + FLOOR_MARGIN
    slack = video_gate.CAPTION_LEAD_FRAMES / video_gate.CAPTION_FPS

    def short(p) -> bool:
        return p.t1 - p.t0 < need - 1e-9

    def fastest() -> float:
        return max((page_cps(q) for q in pages if q.t1 > q.t0), default=0.0)

    for _ in range(4 * len(pages)):
        settle()
        shorts = [i for i, p in enumerate(pages) if short(p) and p.t1 > p.t0]
        if not shorts:
            return
        cap = max(cps, fastest()) + 1e-9
        moved = False
        for i in shorts:
            best = None
            for left, right, lo in tries(i):
                trial = [Page(list(ws), [], 0.0, 0.0) for ws in (left, right) if ws]
                if not all(fit_page(t) for t in trial):
                    continue
                keep = pages[lo:lo + 2]
                pages[lo:lo + 2] = trial
                settle()
                span = pages[max(0, lo - 1):lo + len(trial) + 1]
                good = (not any(short(q) for q in span if q.t1 > q.t0) and fastest() <= cap
                        and all(q.t0 == q.words[0].t0 for q in trial))
                score = (len(trial), max(page_cps(q) for q in trial))
                if good and (best is None or score < best[0]):
                    best = (score, left, right, lo)
                pages[lo:lo + len(trial)] = keep
                settle()
            if best:
                _, left, right, lo = best
                pages[lo:lo + 2] = [Page(list(ws), [], 0.0, 0.0) for ws in (left, right) if ws]
                for q in pages[lo:lo + 2]:
                    fit_page(q)
                moved = True
                break
        if not moved:
            break
    settle()
    # Into the gap: a short page no move can mend holds to the floor where the next page may start
    # that much later and still be up within T1's slack of its first word.
    for a, b in zip(pages, pages[1:]):
        if short(a) and a.t1 > a.t0:
            to = min(a.t0 + need, b.words[0].t0 + slack, end)
            if to > a.t1:
                a.t1 = to
                b.t0 = max(b.t0, to)
    if pages and short(pages[-1]):
        pages[-1].t1 = max(pages[-1].t1, min(end, pages[-1].t0 + need))


def caption_pages(spoken: dict | None, starts: list, end: float, heard: list | None = None,
                  voice: np.ndarray | None = None) -> list:
    """Every spoken word, first to last, paged (T1, T2). With `heard`, the aligner's word timestamps for
    the placed voice track, each word is placed on the word heard; without, time_words() models it
    inside its measured take. With `voice`, the placed voice track itself, every word then starts
    where the voice really starts it (snap_to_voice), which is what T1 is judged on. The band shows
    the cover's words too, though the headline is set above it: until December 10th, 2026 it left
    them out, and the captions of that day's first velocity post started at 4.56 s while the voice
    started at 0.22 s. Pages hold through their last word and no page reads faster than T2 allows
    (pace_pages). None spoken, no pages."""
    if not spoken:
        return []
    rate = reel_voice.RATE
    per_line = []
    for i, (line, take, st) in enumerate(zip(spoken["lines"], spoken["takes"], starts)):
        if line and take is not None and len(take):
            per_line.append(time_words(line, np.asarray(take), rate, st + line_lead(i)))
    if heard:
        flat = [w for ws in per_line for w in ws]
        placed = align_words(flat, heard)
        if placed is not None:
            it = iter(placed)
            per_line = [[next(it) for _ in ws] for ws in per_line]
    snap_to_voice([w for ws in per_line for w in ws], voice, rate)
    pages = []
    for ws in per_line:
        if ws:
            pages += paginate(ws)
    import video_gate
    pace_pages(pages, end, video_gate.CAPTION_CPS_MAX, video_gate.CAPTION_MIN_S)
    return [p for p in pages if p.t1 > p.t0]


def render_band(page: Page, active: int, accent) -> tuple:
    """(rgb float array, alpha float array, x0, y0) of one page with word `active` lit."""
    f = cap_font(page.size)
    lh = int(page.size * CAP_LINE_H)
    rows = [" ".join(page.words[i].text for i in r) for r in page.lines]
    text_w = max(f.getlength(r) for r in rows)
    bw = int(min(SAFE_RIGHT - CAP_LEFT, text_w + 2 * CAP_PAD_X))
    bh = int(lh * len(rows) + 2 * CAP_PAD_Y)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=18, fill=(8, 6, 15, 214))
    d.rectangle((0, 12, 5, bh - 13), fill=tuple(accent) + (255,))
    for li, r in enumerate(page.lines):
        x = (bw - f.getlength(rows[li])) / 2
        y = CAP_PAD_Y + li * lh
        for j in r:
            word = page.words[j].text
            col = (tuple(accent) + (255,) if j == active else
                   (246, 248, 252, 255) if j < active else (214, 220, 236, 255))
            d.text((x, y), word, font=f, fill=col)
            x += f.getlength(word + " ")
    x0 = CAP_LEFT + (SAFE_RIGHT - CAP_LEFT - bw) // 2
    y0 = CAP_BOTTOM - bh
    arr = np.asarray(im).astype(np.float32)
    return arr[..., :3], arr[..., 3:] / 255.0, x0, y0


def caption_problems(pages: list) -> list:
    """Every way a page would break the band's rules. Empty means the band may render."""
    probs = []
    if CAP_SIZE < CAP_MIN_SIZE:
        probs.append(f"caption type {CAP_SIZE}px is under the {CAP_MIN_SIZE}px floor")
    width = SAFE_RIGHT - CAP_LEFT - 2 * CAP_PAD_X
    for p in pages:
        words = " ".join(w.text for w in p.words)[:40]
        if p.size < CAP_MIN_SIZE:
            probs.append(f"the page {words!r} only fits under {CAP_MIN_SIZE}px")
            continue
        if len(p.lines) > CAP_MAX_LINES:
            probs.append(f"the page {words!r} runs {len(p.lines)} lines")
        f = cap_font(p.size)
        if any(f.getlength(" ".join(p.words[i].text for i in r)) > width for r in p.lines):
            probs.append(f"the page {words!r} is wider than the band")
        rgb, _, x0, y0 = render_band(p, -1, (224, 149, 106))
        h, w = rgb.shape[:2]
        if x0 < CAP_LEFT or x0 + w > SAFE_RIGHT or y0 + h > SAFE_BOTTOM or y0 < ART_TOP:
            probs.append(f"the band for {words!r} leaves the feed safe area at {x0},{y0} {w}x{h}")
    return probs


class ClipReader:
    """A scene's moving plate (scripts/carousel/motion_plates.py), decoded once, in order, at the size
    the Reel sets it. Frames are asked for in time order, so this streams; past its end it holds the
    last frame (a scene shorter than its hold is a work order the sound and motion check will name)."""

    def __init__(self, clip: Path, w: int, h: int):
        self.w, self.h = w, h
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(clip), "-an", "-vf",
                                      f"fps={FPS},scale={w}:{h},format=rgb24", "-f", "rawvideo", "-"],
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.index, self.last = -1, None

    def at(self, t: float) -> Image.Image | None:
        want = int(round(t * FPS))
        while self.index < want and self.proc is not None:
            raw = self.proc.stdout.read(self.w * self.h * 3)
            if len(raw) < self.w * self.h * 3:
                self.close()
                break
            self.index += 1
            self.last = raw
        return None if self.last is None else Image.frombytes("RGB", (self.w, self.h), self.last)

    def close(self) -> None:
        if self.proc is not None:
            self.proc.stdout.close()
            self.proc.wait()
            self.proc = None


def scene_clip(slide: Path, plates_dir: Path | None, typeset: bool) -> Path | None:
    """The moving plate for a slide, when its scene was rendered moving: `<stem>-plate.mp4` beside the
    plates for a typeset Reel, `<stem>.mp4` beside the slide for a whole-slide one (the roundup)."""
    clip = (plates_dir / f"{slide.stem}-plate.mp4") if (typeset and plates_dir) else slide.with_suffix(".mp4")
    return clip if clip.is_file() else None


class Scene:
    """One slide: its backdrop, its art, its words, and how they move."""

    def __init__(self, art: Image.Image, plate: bool, words, hold: float, clip: Path | None = None,
                 final: bool = False, bleed: bool = False):
        self.plate, self.hold, self.words = plate, hold, words
        self.final = final      # the last slide keeps its words on to the cut (L1): nothing fades out
        # A full-bleed scene (the velocity style): a 9:16 plate fills the frame, with no band, no blurred
        # backdrop and no headline over it, so its own labels are the only words in the picture.
        self.bleed = bool(bleed and plate and art.height / art.width >= 1.7)
        self.bg = (Image.new("RGB", (W, H), (0, 0, 0)) if self.bleed else
                   Image.fromarray(np.clip(backdrop(art), 0, 255).astype(np.uint8)))
        art = art.convert("RGB")
        k = 1.0 if self.bleed else 1.08 if plate else 1.0
        self.base = art.resize((int(W * k), int(W * k * art.height / art.width)), Image.LANCZOS)
        # The scene acting inside its own picture (December 9th, 2026): frames of the scene's motion
        # replace the still plate, under the same camera move and the same words.
        self.clip = ClipReader(clip, self.base.width, self.base.height) if clip else None
        if plate:   # the top of the art melts into the dark band the words sit on
            ramp = np.clip(np.arange(self.base.height) / ART_FADE, 0, 1) ** 1.4
            self.ramp = Image.fromarray((ramp[:, None] * 255 * np.ones((1, self.base.width))).astype(np.uint8))

    def frame(self, t: float, first: bool) -> np.ndarray:
        img = self.bg.copy()
        p = ease(t / (self.hold + FADE))
        pull = (1.0 - ease(t / OPEN_SECONDS)) if first else 0.0
        base = (self.clip.at(t) if self.clip else None) or self.base
        if self.bleed:      # a slow push on the whole frame, centred, so the scene's labels stay where drawn
            k = 1.0 + 0.03 * p + OPEN_PULL * pull
            if self.final:  # the payoff hold keeps moving (video_gate no_frozen_stretch): a firmer push in its tail
                k += 0.05 * ease(max(0.0, t - (self.hold - VOICE_TAIL - 0.3)) / (VOICE_TAIL + 0.3))
            aw, ah = int(round(W * k)), int(round(W * k * base.height / base.width))
            img.paste(base.resize((aw, ah), Image.BILINEAR), ((W - aw) // 2, (H - ah) // 2))
        elif self.plate:
            aw = int(W * (1.0 + 0.07 * p + OPEN_PULL * pull))
            ah = int(aw * base.height / base.width)
            img.paste(base.resize((aw, ah), Image.BILINEAR), ((W - aw) // 2, ART_TOP - int(26 * p)),
                      self.ramp.resize((aw, ah), Image.BILINEAR))
        else:
            aw = int(W * (0.96 + 0.04 * p + OPEN_PULL_WHOLE * pull))
            ah = int(aw * base.height / base.width)
            img.paste(base.resize((aw, ah), Image.BILINEAR), ((W - aw) // 2, (H - ah) // 2 - 40))
        if self.words:
            leave = self.hold - FADE - 0.05
            out_a = 1.0 - ease((t - leave) / 0.3) if t > leave and not self.final else 1.0
            for layer, x, y, delay in self.words:
                grow = 1.0 if first else ease((t - delay) / 0.42)
                a = grow * out_a
                if a <= 0.01:
                    continue
                lay = layer
                if a < 0.999:
                    lay = layer.copy()
                    lay.putalpha(Image.fromarray((np.asarray(layer.getchannel("A")) * a).astype(np.uint8)))
                img.paste(lay, (x, y + int(22 * (1 - grow))), lay)
        return np.asarray(img).astype(np.float32)


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-8:])
        raise SystemExit(f"deck_reel: ffmpeg failed\n{tail}")


def probe(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,width,height", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def load_copy(path: Path | None, n: int) -> tuple[list[dict], str | None]:
    if not path:
        return [{"kicker": "", "headline": ""} for _ in range(n)], None
    slides = json.loads(path.read_text())["slides"]
    rows = sorted(slides.values() if isinstance(slides, dict) else slides, key=lambda s: s["n"])
    acc = path.parent / "accent.json"
    accent = json.loads(acc.read_text()).get("hex") if acc.is_file() else None
    return rows, accent


class styled:
    """`with styled("velocity"):` sets VELOCITY_STYLE's module values for the block and restores them."""

    def __init__(self, style: str):
        self.style, self.saved = style, {}

    def __enter__(self):
        if self.style == "velocity":
            g = globals()
            self.saved = {k: g[k] for k in VELOCITY_STYLE}
            g.update(VELOCITY_STYLE)
        return self

    def __exit__(self, *exc):
        globals().update(self.saved)
        return False


def build(*args, style: str = "deck", **kw) -> dict:
    """Render a Reel. `style="velocity"` renders it the film way (see VELOCITY_STYLE above)."""
    with styled(style):
        return _build(*args, style=style, **kw)


def frame_aligned(holds: list[float]) -> list[float]:
    """The last hold stretched to a whole frame (December 11th, 2026): a film 16.02 s long rendered 481
    frames, muxed to 15.9 s of video under 16.02 s of audio, and its last frame could not be read."""
    holds = list(holds)
    if holds:
        seconds = total_seconds(holds)
        pad = math.ceil(seconds * FPS - 1e-6) / FPS - seconds
        if pad > 1e-9:
            holds[-1] += pad
    return holds


def voiced_lines(rows: list[dict]) -> list[str]:
    """The exact lines a Reel of these rows reads, before anything is paid for (the same plan narrate()
    makes on its first try). Call inside `styled(...)` for the velocity style's budget."""
    n = len(rows)
    budget = VOICE_TARGET_SECONDS + FADE * (n - 1) - sum(voice_rooms(n))
    return reel_voice.plan_lines(rows, max(0.0, budget))


def film_timeline(rows: list[dict], synth=None, transcribe=None) -> dict:
    """Voice the rows once (kept takes are read, never paid twice) and return where everything lands in
    the velocity film: each scene's start and hold, every spoken word inside it in scene seconds, the
    designed effects, the length and the read's pace. These are the times `_build` computes from the
    same takes, so a scene rigged to them (assets/js/txcue.js) acts on its words, and its effects land
    with its motion (P2, C4, C5, A7)."""
    with styled("velocity"):
        holds = plan([r.get("headline", "") for r in rows])
        spoken, holds, reason = narrate(rows, holds, synth, transcribe)
        if not spoken:
            raise SystemExit(f"deck_reel: no voice for the timeline ({reason})")
        holds = frame_aligned(holds)
        starts, t0 = [], 0.0
        for h in holds:
            starts.append(t0)
            t0 += h - FADE
        seconds = total_seconds(holds)
        vt = voice_track(spoken, starts, seconds)
        with tempfile.TemporaryDirectory(prefix="deck_reel_tl_") as tmpd:
            heard, unheard = hear_words(vt, reel_voice.RATE, Path(tmpd))
        pages = caption_pages(spoken, starts, seconds, heard, vt)
        cues = place_sfx(rows, pages, starts, seconds)
        words = [w for p in pages for w in p.words]
        scenes = []
        for i, st in enumerate(starts):
            end = starts[i + 1] if i + 1 < len(starts) else seconds
            lo = 0.0 if i == 0 else st + line_lead(i) - 0.05
            hi = (starts[i + 1] + line_lead(i + 1) - 0.05) if i + 1 < len(starts) else seconds
            scenes.append({"n": i + 1, "start": round(st, 3), "hold": round(holds[i], 3),
                           "cut_at": round(end, 3), "line": spoken["lines"][i],
                           "words": [{"w": w.text, "t": round(w.t0 - st, 3), "end": round(w.t1 - st, 3)}
                                     for w in words if lo <= w.t0 < hi],
                           "sfx": [{**c, "t": round(c["at"] - st, 3)} for c in cues if c["scene"] == i + 1]})
        return {"seconds": round(seconds, 2), "wpm": read_pace(spoken, starts), "scenes": scenes,
                "sfx": cues, "aligned": bool(heard), "aligner": "whisper.cpp" if heard else unheard,
                "accuracy": spoken.get("accuracy"), "lines": spoken["lines"]}


def place_sfx(rows: list[dict], pages: list, starts: list[float], seconds: float) -> list[dict]:
    """Each scene's designed effects (copy.json `sfx`) at their times: on the first word of `on` as the
    caption band places it inside that scene's line, which is the word time the scene's motion keys to,
    or on the scene's cut when `on` is "@cut". A cue on a word the line does not say is refused."""
    import sfx as sfxlib
    words = [w for p in pages for w in p.words]
    cues = []
    for i, r in enumerate(rows):
        lo = starts[i] + line_lead(i) - 0.1 if i else 0.0
        hi = starts[i + 1] + line_lead(i + 1) - 0.05 if i + 1 < len(starts) else seconds
        for c in r.get("sfx") or []:
            on = str(c.get("on", "")).strip()
            if on.lower() == "@cut":
                at = starts[i] if i else 0.05
            else:
                first = norm_word(on.split()[0]) if on else ""
                at = next((w.t0 for w in words if lo <= w.t0 < hi and norm_word(w.text) == first), None)
                if at is None:
                    raise SystemExit(f"deck_reel: scene {i + 1} cues a {c.get('kind')} on {on!r}, which its line "
                                     f"does not say; cue it on a word of the line, written as the line writes it")
            cues.append({"kind": str(c.get("kind")), "at": round(float(at), 3), "on": on,
                         "reason": str(c.get("reason") or ""), "scene": i + 1})
    bad = sfxlib.cue_problems(cues, seconds) if cues else []
    if bad:
        raise SystemExit("deck_reel: the designed effects break playbook A6 or A7: " + "; ".join(bad))
    return cues


def sfx_track(cues: list[dict], seconds: float) -> np.ndarray:
    import sfx as sfxlib
    rate = reel_voice.RATE
    track = np.zeros(int(round(seconds * rate)))
    for c in cues:
        x, onset = sfxlib.sound(c["kind"])
        a = int(round((c["at"] - onset) * rate))
        if a < 0:
            x, a = x[-a:], 0
        b = min(len(track), a + len(x))
        if b > a:
            track[a:b] += x[:b - a]
    return track


def _build(slides: list[Path], out: Path, copy: Path | None = None, plates_dir: Path | None = None,
           day: Date | None = None, music: Path | None = None,
           pinterest_out: Path | None = None, lane: str = "deck", facebook_out: Path | None = None,
           voice: bool = True, voice_synth=None, voice_transcribe=None,
           lyria: bool | None = None, lyria_platform: str = "facebook", beat_generator=None,
           mix: dict | None = None, room_plan: Path | None = None, style: str = "deck") -> dict:
    """`mix` carries a sound work order's settings from scripts/video_fix.py: `duck_db` (music under
    the voice), `between_db` (music between lines) and `fade_in` (seconds; 0 starts the bed on frame 0)."""
    mix = dict(mix or {})
    duck_db = float(mix.get("duck_db", DUCK_UNDER_VOICE_DB))
    between_db = float(mix.get("between_db", MUSIC_BETWEEN_DB))
    fade_in = float(mix.get("fade_in", 0.15))   # A2, a fade of at most six frames
    if not slides:
        raise SystemExit("deck_reel: no slides given")
    for s in slides:
        if not s.is_file():
            raise SystemExit(f"deck_reel: {s} is missing")
    # NO MAP IN A REEL IS WRONG ABOUT WHERE A PLACE IS (owner, December 9th, 2026). A scene whose
    # HTML sits beside its picture is held to scripts/shared/map_check.py's static rules, and a map
    # scene must carry the verdict motion_plates.py filed for that exact HTML, or there is no Reel.
    bad_maps = map_check.reel_problems(slides, plates_dir)
    if bad_maps:
        raise SystemExit("deck_reel: a map in this Reel is not geographically correct:\n  " + "\n  ".join(bad_maps))
    rows, accent_hex = load_copy(copy, len(slides))
    if len(rows) != len(slides):
        raise SystemExit(f"deck_reel: copy has {len(rows)} slides, {len(slides)} images given")
    plates = []
    if plates_dir and copy:
        for s in slides:
            p = plates_dir / f"{s.stem}-plate.png"
            plates.append(p if p.is_file() else None)
    typeset = bool(plates) and all(plates)
    accent = readable_accent(accent_hex)
    holds = plan([r["headline"] for r in rows]) if copy else [5.0] * len(slides)
    spoken, voice_reason = None, "turned off for this render"
    if voice and copy:
        spoken, holds, voice_reason = narrate(rows, holds, voice_synth, voice_transcribe)
    elif voice:
        voice_reason = "no copy.json, so there are no checked words to read"
    holds = frame_aligned(holds)
    seconds = total_seconds(holds)
    n = len(slides)
    scenes = []
    for i, (s, r) in enumerate(zip(slides, rows)):
        art = Image.open(plates[i] if typeset else s)
        velocity = style == "velocity"
        words = text_layers(r.get("kicker", ""), r["headline"], accent) if typeset and not velocity else None
        scenes.append(Scene(art, typeset, words, holds[i], scene_clip(s, plates_dir, typeset),
                            final=(i == len(slides) - 1), bleed=velocity))
    track = None if music else pick_track(day or Date.today(), lane)
    headlines = " ".join(r["headline"] for r in rows)
    if lyria is None:
        lyria = music is None and music_rotation.lyria_turn(lane, day or Date.today())
    beat_dir = tempfile.TemporaryDirectory(prefix="deck_reel_beat_")
    beat, lyria_reason = None, None
    # A remake reads the beat this Reel already paid for (fix.json carries it), never a new one.
    kept = Path(mix["beat_file"]) if mix.get("beat_file") else None
    if kept and kept.is_file() and sha256_file(kept) == mix.get("beat_sha256") and music is None:
        beat = dict(mix.get("beat") or {}, file=str(kept), beat_sha256=mix["beat_sha256"])
        beat.setdefault("lane", "kept")
        beat.setdefault("model", "kept")
        beat.setdefault("prompt", "")
    elif lyria and music is None:
        try:   # one fresh beat for this Reel alone, never played again
            beat = facebook_music.make_beat(headlines, f"{lane}:{day or Date.today()}:{out.name}", seconds,
                                            Path(beat_dir.name) / "beat.mp3", under_voice=bool(spoken),
                                            platform=lyria_platform, generator=beat_generator,
                                            measured=True)
        except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
            lyria_reason = f"no beat could be made, so the rotation track plays ({str(exc)[:160]})"
    if beat:
        track = None   # a Lyria beat needs no credit
        keep_beat = out.with_name(out.stem + ".beat" + Path(beat["file"]).suffix)
        if Path(beat["file"]).resolve() != keep_beat.resolve():
            shutil.copyfile(beat["file"], keep_beat)
        beat["kept_file"] = str(keep_beat)
    facebook_out = facebook_out or out.with_name(out.stem + "_facebook.mp4")
    starts, t0 = [], 0.0
    for h in holds:
        starts.append(t0)
        t0 += h - FADE
    # L1: the last slide runs to the last frame. Nothing after it, no end card and no fade.
    end = seconds
    vt = voice_track(spoken, starts, seconds) if spoken else None
    band_cache: dict = {}
    band_frames = 0
    frames = int(round(seconds * FPS))
    with tempfile.TemporaryDirectory(prefix="deck_reel_") as tmpd:
        tmp = Path(tmpd)
        # T1: the band follows the voice as the aligner hears it, word by word, first word to last.
        heard, unheard = hear_words(vt, reel_voice.RATE, tmp) if spoken else (None, "")
        pages = caption_pages(spoken, starts, end, heard, vt)
        # The credit's tail runs after the last page is read: the last scene holds a few frames longer
        # when it must (the cut stays on the payoff picture, L1), and the voice track is padded to match.
        if style == "velocity" and track and not beat and pages:
            extra = credit_room(pages, seconds)
            if extra > 0:
                seconds = round(seconds + extra, 6)
                end = seconds
                scenes[-1].hold += extra
                holds[-1] += extra
                frames = int(round(seconds * FPS))
                vt = voice_track(spoken, starts, seconds) if spoken else None
                pages[-1].t1 = max(pages[-1].t1, end)
        bad = caption_problems(pages)
        if bad:
            raise SystemExit("deck_reel: the caption band breaks its rules, so nothing was rendered. " +
                             "; ".join(bad[:6]))
        aligned = bool(heard) and align_words([w for p in pages for w in p.words], heard) is not None
        audio = tmp / "music.m4a"
        bed_src = Path(beat["file"]) if beat else REPO / track["file"] if track else music
        bed_facts = render_audio(bed_src, seconds, audio, tmp, fade_in,
                                 bpm_from_prompt(beat.get("prompt")) if beat else None,
                                 on_beat=(style == "velocity"),
                                 drop_window=payoff_window(spoken, starts) if (style == "velocity" and spoken) else None)
        music_lead = bed_facts["lead_s"]
        audio_p = None
        mix_facts = {}
        voice_spans = []
        cues = place_sfx(rows, pages, starts, seconds) if (style == "velocity" and pages) else []
        if spoken:
            audio = tmp / "mix.m4a"
            audio_p = tmp / "voice.m4a"   # Pinterest takes it alone, Facebook under its own bed
            mix_facts = mix_voice(tmp / "music_raw.wav", vt, audio, tmp, audio_p, duck_db, between_db,
                                  adaptive=(style == "velocity"),
                                  sfx_track=sfx_track(cues, seconds) if cues else None)
            voice_spans = [(round(a, 2), round(b, 2)) for a, b in speech_runs(vt, reel_voice.RATE, gap=0.35)]

        def encoder(dest: Path) -> subprocess.Popen:
            return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                                     "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(dest)],
                                    stdin=subprocess.PIPE)
        video = tmp / "video.mp4"
        video_p = tmp / "video_pinterest.mp4"
        enc = encoder(video)
        enc_p = encoder(video_p)
        last = None
        # The Pinterest copy is silent, so its frames carry no music credit; every other copy is this one.
        credit_card = credit_overlay(track) if (style == "velocity" and track and not beat) else None
        credit_t0 = credit_from(pages, seconds) if credit_card is not None else seconds
        credit_frames = 0
        for k in range(frames):
            t = k / FPS
            frame = None
            for i, sc in enumerate(scenes):
                lt = t - starts[i]
                if lt < 0 or lt > sc.hold:
                    continue
                f = sc.frame(lt, first=(i == 0))
                if frame is None:
                    frame = f
                else:   # the incoming slide fades up over the outgoing one
                    a = ease(lt / FADE)
                    frame = frame * (1 - a) + f * a
            page_i = (next((j for j, p in enumerate(pages) if p.t0 - 0.05 <= t < p.t1), None)
                      if pages and frame is not None else None)
            if page_i is not None:
                pg = pages[page_i]
                active = max([j for j, wd in enumerate(pg.words) if wd.t0 <= t] or [0])
                if t > pg.words[-1].t1:
                    active = len(pg.words)    # all spoken, none lit
                key = (page_i, active)
                if key not in band_cache:
                    band_cache[key] = render_band(pg, active, accent)
                rgb, alpha, bx, by = band_cache[key]
                region = frame[by:by + rgb.shape[0], bx:bx + rgb.shape[1]]
                frame[by:by + rgb.shape[0], bx:bx + rgb.shape[1]] = region * (1 - alpha) + rgb * alpha
                band_frames += 1
            if frame is None:      # past the last slide's hold by a rounding frame: hold it
                frame = last
            last = frame
            frame_p = frame
            if credit_card is not None and t >= credit_t0:
                rgb, alpha, cx, cy = credit_card
                alpha = alpha * min(1.0, (t - credit_t0) / 0.2)
                frame = frame.copy()
                region = frame[cy:cy + rgb.shape[0], cx:cx + rgb.shape[1]]
                frame[cy:cy + rgb.shape[0], cx:cx + rgb.shape[1]] = region * (1 - alpha) + rgb * alpha
                credit_frames += 1
            enc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
            if enc_p:
                enc_p.stdin.write(np.clip(frame_p, 0, 255).astype(np.uint8).tobytes())
        for sc in scenes:
            if sc.clip:
                sc.clip.close()
        for e in (enc, enc_p):
            if e:
                e.stdin.close()
                if e.wait() != 0:
                    raise SystemExit("deck_reel: the video encoder failed")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-map", "0:v",
             "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-t", f"{seconds:.3f}", "-movflags", "+faststart",
             str(out)])
        # The music-free copy: the voice alone when the Reel is narrated, silence when it is not.
        # Pinterest takes it as is.
        stems = {}
        lag = encoder_lag(out, [tmp / f"stem_{k}.wav" for k in ("voice", "music", "sfx")], tmp) if spoken else 0
        for name in ("voice", "music", "bed", "sfx"):
            if (tmp / f"stem_{name}.wav").is_file():
                dest = out.with_name(f"{out.stem}.{name}.wav")
                if lag and name != "bed":
                    x, r = read_wav(tmp / f"stem_{name}.wav")
                    write_wav(dest, np.concatenate([np.zeros((lag, x.shape[1])), x[:len(x) - lag]]), r)
                else:
                    shutil.copyfile(tmp / f"stem_{name}.wav", dest)
                stems[name] = str(dest)
        no_music = pinterest_out or tmp / "no_music.mp4"
        if audio_p:
            run(["ffmpeg", "-y", "-v", "error", "-i", str(video_p), "-i", str(audio_p), "-map", "0:v",
                 "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-t", f"{seconds:.3f}", "-movflags", "+faststart",
                 str(no_music)])
        else:
            run(["ffmpeg", "-y", "-v", "error", "-i", str(video_p), "-map", "0:v", "-c:v", "copy",
                 "-an", "-movflags", "+faststart", str(no_music)])
    meta = probe(out)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    dur = float(meta["format"]["duration"])
    facts = {"path": str(out), "seconds": round(dur, 2), "width": v["width"], "height": v["height"],
             "slides": n, "mode": "typeset" if typeset else "whole-slides",
             "holds": [round(h, 2) for h in holds],
             # Where each scene sits in the Reel, so scripts/video_fix.py can turn the sound and
             # motion check's dead shots into work orders for the scenes that hold them.
             # `fade` is the cross-fade between two slides. The end has none (L1): `end_start` is the
             # cut itself, the last slide set whole on the last frame, so the replay loops to frame 0.
             "timeline": {"starts": [round(x, 3) for x in starts], "end_start": round(end, 3),
                          "fade": FADE, "end_fade": 0.0, "scenes": [s.stem for s in slides],
                          "moving": [bool(sc.clip) for sc in scenes]},
             "mix": {"duck_db": duck_db, "between_db": between_db, "fade_in": fade_in,
                     "music_lead_trimmed_s": music_lead},
             "style": style,
             "credit_on_screen_s": round(credit_frames / FPS, 2),
             "sfx": cues,
             # A9: where the bed joins the music's own outro and where its final hit lands.
             "music_ending": {k: v for k, v in bed_facts.items() if k != "lead_s"},
             "audio": any(s["codec_type"] == "audio" for s in meta["streams"]),
             "music": ({"source": "lyria", "id": "lyria", "lane": lane, "style": beat["lane"],
                        "model": beat["model"], "prompt": beat["prompt"], "beat_sha256": beat["beat_sha256"],
                        "beat_file": beat["kept_file"],
                        "fallback_track": pick_track(day or Date.today(), lane)["id"], "credit": []}
                       if beat else
                       {"source": "library", "id": track["id"], "lane": lane, "credit": credit_lines(track),
                        "file": str(bed_src), "file_sha256": sha256_file(bed_src),
                        **({"lyria_reason": lyria_reason} if lyria_reason else {})}
                       if track else str(music)),
             "voice": ({"used": True, "voice": spoken["voice"], "lines": spoken["lines"],
                        "seconds": spoken["seconds"], "accuracy": spoken.get("accuracy"),
                        "wpm": read_pace(spoken, starts),
                        **({"soundcheck": spoken["soundcheck"]} if spoken.get("soundcheck") else {}),
                        **mix_facts}
                       if spoken else {"used": False, "reason": voice_reason}),
             "captions": ({"used": True, "pages": len(pages), "frames_with_band": band_frames,
                           "size": CAP_SIZE, "smallest": min(p.size for p in pages),
                           "band": {"left": CAP_LEFT, "right": SAFE_RIGHT, "bottom": CAP_BOTTOM},
                           "first_cue_start": round(float(min(p.t0 for p in pages)), 2),
                           "last_cue_end": round(float(max(p.t1 for p in pages)), 2), "ends": round(end, 2),
                           "timing": ("aligned to the voice by whisper.cpp" if aligned else
                                      "modelled within measured takes "
                                      f"({unheard or 'the aligner heard another script'})")}
                          if pages else {"used": False,
                                         "reason": "no voice track, so nothing is spoken to caption"})}
    if (v["width"], v["height"]) != (W, H):
        raise SystemExit(f"deck_reel: rendered {v['width']}x{v['height']}, not {W}x{H}")
    if dur > MAX_SECONDS + 0.3:
        raise SystemExit(f"deck_reel: rendered {dur:.1f}s, over the {MAX_SECONDS:.0f}s cap")
    if not facts["audio"]:
        raise SystemExit("deck_reel: the music did not make it into the file")
    loud = integrated_lufs(out)
    facts["lufs"] = round(loud, 1)
    if loud < LUFS - 4:
        raise SystemExit(f"deck_reel: the music is too quiet to hear ({loud:.1f} LUFS)")
    if pinterest_out:
        pm = probe(pinterest_out)
        has_audio = any(s["codec_type"] == "audio" for s in pm["streams"])
        if has_audio != bool(spoken):
            raise SystemExit("deck_reel: the Pinterest copy should carry the voice and nothing else"
                             if spoken else "deck_reel: the Pinterest copy has an audio track")
        if abs(float(pm["format"]["duration"]) - dur) > 0.5:
            raise SystemExit("deck_reel: the Pinterest copy runs a different length")
        side = write_music_sidecar(pinterest_out, voice=bool(spoken))
        facts["pinterest"] = {"path": str(pinterest_out), "sha256": sha256_file(pinterest_out),
                              "sidecar": str(side), "music": {"source": "none"}, "voice": bool(spoken)}
    beat_dir.cleanup()
    # Facebook takes the Reel itself, music and end card included, with a sidecar naming the music.
    fb_music = ({"source": "lyria", "lane": beat["lane"], "model": beat["model"]} if beat else
                {"source": "library", "track": track["id"]} if track else
                {"source": "none", "reason": "a one-off music file was given"})
    fb = facebook_music.facebook_copy(out, facebook_out, fb_music)
    if abs(fb["music"]["seconds"] - dur) > 0.5:
        raise SystemExit("deck_reel: the Facebook copy runs a different length")
    facts["facebook"] = {k: fb[k] for k in ("path", "sha256", "sidecar")}
    facts["facebook"]["music"] = {k: fb["music"].get(k) for k in ("source", "track", "lane", "reason")}
    facts["facebook"]["voice"] = bool(spoken)
    manifest = render_manifest(lane, spoken, voice_spans, stems, pages,
                               rows if typeset and style != "velocity" else None, facts, room_plan, starts)
    manifest["sfx_cues"] = [c["at"] for c in cues]
    manifest["mix_style"] = style     # scripts/video_gate.py reads it to hold a velocity file to the velocity mix
    # What plays and whether its credit is drawn, so scripts/video_gate.py can refuse generated music or a
    # velocity Reel whose credit is not on screen (T, December 17th and 18th, 2026).
    manifest["music_source"] = (facts.get("music") or {}).get("source")
    manifest["credit_on_screen_s"] = facts.get("credit_on_screen_s")
    manifest["sfx"] = cues
    for dest, kind in ((out, "main"), (facebook_out, "main"), (pinterest_out, "pinterest")):
        if dest and Path(dest).is_file():
            m = dict(manifest)
            if kind == "pinterest":
                m["music"] = "none"
                m["stems"] = {k: v for k, v in stems.items() if k in ("voice", "sfx")}
            Path(str(dest) + ".render.json").write_text(json.dumps(m, indent=1))
    facts["render_manifest"] = str(out) + ".render.json"
    return facts


def encoder_lag(video: Path, stem_paths: list[Path], tmp: Path, search_s: float = 0.03) -> int:
    """Samples (48 kHz) the encoded mix runs behind its stems (December 11th, 2026). The AAC encoder's
    delay put the mix 5 ms behind the stems, the speech stem stopped rebuilding it, and scripts/video_gate.py
    read the whole mix as stray sound, a hard refusal at upload. The stems are shifted by this lag."""
    parts = [read_wav(p)[0].mean(axis=1) for p in stem_paths if p.is_file()]
    if not parts:
        return 0
    n = min(len(p) for p in parts)
    ref = np.sum([p[:n] for p in parts], axis=0)
    mix, _ = read_wav_from(video, tmp)
    k = int(search_s * reel_voice.RATE)
    seg = min(len(ref), len(mix), 12 * reel_voice.RATE) - 2 * k
    if seg <= reel_voice.RATE:
        return 0
    a = ref[k:k + seg]
    best = max(range(-k, k + 1), key=lambda L: float(np.dot(a, mix[k + L:k + L + seg])))
    return max(0, best)


def render_manifest(lane: str, spoken: dict | None, voice_spans: list, stems: dict, pages: list,
                    rows: list | None, facts: dict, plan: Path | None, starts: list) -> dict:
    """What scripts/video_gate.py reads beside each posted file (playbook, December 9th, 2026): the
    script and where it is spoken, the stems the master was mixed from, every caption and headline box
    as drawn, the slide changes the picture moves on, and the director's room plan when one was
    approved for this Reel. The gate refuses a Reel without an approved plan and a judge's review."""
    caps = []
    for pg in pages:
        rgb, _, x0, y0 = render_band(pg, -1, (224, 149, 106))
        caps.append({"text": "\n".join(" ".join(pg.words[i].text for i in r) for r in pg.lines),
                     "start": round(pg.t0, 2), "end": round(pg.t1, 2), "px": pg.size, "lines": len(pg.lines),
                     "x": int(x0), "y": int(y0), "w": int(rgb.shape[1]), "h": int(rgb.shape[0])})
    text = []
    for r in rows or []:
        f, lines, lh = fit_headline(r["headline"])
        for i, line in enumerate(lines):
            text.append({"text": line, "x": MARGIN_X, "y": HEAD_Y + i * lh, "w": int(f.getlength(line)),
                         "h": lh, "px": f.size})
    script = " ".join(l for l in (spoken or {}).get("lines", []) if l)
    take = {}
    if spoken and spoken.get("transcript") and stems.get("voice"):
        take = {"transcript": spoken["transcript"], "voice_sha256": sha256_file(Path(stems["voice"]))}
    music = facts.get("music")
    m = {"lane": lane, "script": script or None, "voice_spans": voice_spans, "stems": stems,
         "take": take, "captions": caps, "text": text, "end_card_start": None, "lufs_target": LUFS,
         "music": music.get("id", music.get("source")) if isinstance(music, dict) else str(music),
         "beats": [{"id": f"slide{i + 1}", "at_s": round(st, 2)} for i, st in enumerate(starts) if i],
         "text_boxes": "measured" if rows else "whole released slides, boxes not measured"}
    if plan and Path(plan).is_file():
        import director_room
        m["plan"] = str(plan)
        m["plan_sha256"] = director_room.plan_sha(json.loads(Path(plan).read_text()))
    return m


def read_wav_from(video: Path, tmp: Path) -> tuple[np.ndarray, int]:
    wav = tmp / (video.stem + "_probe.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "48000", str(wav)])
    x, rate = read_wav(wav)
    return x[:, 0], rate


def rms_db(x: np.ndarray) -> float:
    return float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12))


def selftest() -> int:
    global CAP_BOTTOM
    if not shutil.which("ffmpeg"):
        print("deck_reel selftest: ffmpeg missing")
        return 1
    good = True

    def check(name, cond):
        nonlocal good
        good &= bool(cond)
        print(f"  {'ok' if cond else 'FAIL'}   {name}")

    tracks = json.loads(MUSIC.read_text())["tracks"]
    check("a ten-word headline holds at least 4.5 s",
          hold_for("TSMC asks to limit a school tax, an estimated large sum", False) >= 4.5)
    check("a long figure counts as more than one word", effective_words("$354,128,128") > 2)
    check("a twenty-slide deck of long headlines stays under the cap",
          total_seconds(plan(["word " * 30] * 20)) <= MAX_SECONDS + 0.01)
    check("every licensed track is on disk and CC BY 4.0",
          all((REPO / t["file"]).is_file() and t["licence"] == "cc-by-4.0" for t in tracks))
    check("the rotation's own self-test passes", music_rotation.self_test() == 0)
    check("every track the rotation names is in the registry",
          set(music_rotation.ORDER) <= {t["id"] for t in tracks})
    check("the deck Reel and the roundup Reel never share a track on a roundup day",
          all(pick_track(d)["id"] != pick_track(d, "roundup")["id"]
              for d in (Date(2026, 12, 11), Date(2026, 12, 12), Date(2026, 12, 13))))
    check("two deck Reels in a row never share a track",
          all(pick_track(Date.fromordinal(n))["id"] != pick_track(Date.fromordinal(n + 1))["id"]
              for n in range(Date(2026, 12, 6).toordinal(), Date(2027, 12, 6).toordinal())))
    check("the MacLeod credit reads exactly as it always has",
          credit_lines({"title": "Deep Haze", "artist": "Kevin MacLeod", "licence": "cc-by-4.0"})
          == ["Music \u201cDeep Haze\u201d by Kevin MacLeod, incompetech.com",
              "Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0"])
    check("credits carry no colon or semicolon outside the link",
          all(";" not in l and ":" not in l for t in tracks for l in credit_lines(t)))
    # A9 (December 10th, 2026): the bed ends on the music's own ending, joined into its outro on a bar
    # line, never a gain fade on a sustained groove.
    with tempfile.TemporaryDirectory(prefix="deck_reel_a9_") as ad:
        at = Path(ad)
        fx = groove_fixture(at / "groove.wav")
        src = decode_audio(at / "groove.wav")
        bed, bf = bed_with_ending(at / "groove.wav", 17.3, at)
        again, _ = bed_with_ending(at / "groove.wav", 17.3, at)
        g = bf["grid"] or {}
        check(f"the beat grid hears the groove's tempo and bar ({g.get('bpm')} BPM, {g.get('bar_s')} s bars)",
              g and abs(g["bpm"] - 120.0) < 1.0 and abs(g["bar_s"] - fx["bar_s"]) < 0.02)
        off = (bf["outro_from_s"] - fx["lead_s"]) % fx["bar_s"]
        check(f"the bed joins the outro on a downbeat of the file ({bf['outro_from_s']} s)",
              min(off, fx["bar_s"] - off) < 0.03 and bf["outro_from_s"] < fx["hit_s"])
        check(f"the ending is the file's own: the final hit lands in the last 2 s ({bf['hit_at_s']} s of 17.3) "
              f"with the file's decay after it", abs(bf["source_hit_s"] - fx["hit_s"]) < 0.03
              and 17.3 - 2.0 <= bf["hit_at_s"] <= 17.3 - HIT_RING_S[0] + 0.02 and bf["ending"] == "real"
              and len(bed) == int(round(17.3 * 48000)))
        last = bed[-2 * 48000:-int(0.05 * 48000)].mean(axis=1).astype(np.float64)
        base = int(round((fx["hit_s"] + (17.3 - 2.0 - bf["hit_at_s"])) * 48000))
        best = max(float(np.dot(last, s0) / (np.linalg.norm(last) * np.linalg.norm(s0) + 1e-12))
                   for s0 in (src[base + k:base + k + len(last)].mean(axis=1).astype(np.float64)
                              for k in range(-60, 61, 2)))
        check(f"the bed's last 2 s are the file's ending at the file's own level (match {best:.3f})", best > 0.98)
        check("the same file and length give the same bed, sample for sample", np.array_equal(bed, again))
        quiet = np.concatenate([np.full(50, -46.0), np.full(1000, -25.0)])
        check("a near silent half second before the groove is cut, though its whole second averages loud",
              0.2 <= loud_lead(quiet, 0.0, -25.0, None, 60.0) <= 0.5)
        slow = np.concatenate([np.full(1000, -46.0), np.linspace(-34.0, -26.0, 5000)])
        check("a track that builds for a minute starts on the loudest opening in reach, never its silent intro",
              loud_lead(slow, 0.0, -15.0, None, 60.0) > 20.0)
        import video_gate
        x = np.full(int(76 * 16000), 0.1, dtype=np.float32)
        for pause in (12.0, 24.5, 38.0, 51.0, 63.0):
            x[int((pause - 0.2) * 16000):int((pause + 0.2) * 16000)] = 0.0
        parts = video_gate.listen_pieces(x)
        cuts = [b for _, b in parts[:-1]]
        check("the transcriber listens to every second once, in short pieces cut inside pauses",
              parts[0][0] == 0.0 and parts[-1][1] == 76.0 and all(p[1] == q[0] for p, q in zip(parts, parts[1:]))
              and all(b - a <= video_gate.PIECE_MAX_S for a, b in parts)
              and all(min(abs(c - p) for p in (12.0, 24.5, 38.0, 51.0, 63.0)) < 0.2 for c in cuts))
        (at / "one.wav").write_bytes(b"one"), (at / "same.wav").write_bytes(b"one"), (at / "two.wav").write_bytes(b"two")
        kept = [video_gate.heard_file(at / f"{n}.wav", "ggml-small.en.bin") for n in ("one", "same", "two")]
        check("a kept transcript answers only for the exact same sound", kept[0] == kept[1] != kept[2])
        tone = 0.1 * np.sin(2 * np.pi * 440 * np.arange(48000 * 6) / 48000)
        song = np.stack([tone, tone], axis=1)
        song[48000 * 4:] *= 10 ** (-8 / 20)
        lift, lift_db = quiet_outro_lift(song, 48000 * 4, lufs_of(song, 48000, at), 48000, at)
        level = 20 * np.log10(np.sqrt(np.mean(np.square(song[-48000:] * lift[-48000:, None])) / np.mean(np.square(song))))
        check(f"a song's quiet ending is raised to the song's own level after the last line ({lift_db} dB)",
              6.0 < lift_db < 8.5 and abs(level) < 0.2 and np.all(lift[: 48000 * 4] == 1.0) and lift[-1] == lift[-48000])
        rate = reel_voice.RATE
        read = np.zeros(rate * 12)
        hum = 0.3 * np.sin(2 * np.pi * 200 * np.arange(rate * 12) / rate)
        for t0, t1 in ((0.5, 3.0), (3.4, 5.5), (6.0, 8.5), (8.9, 9.6)):
            read[int(t0 * rate):int(t1 * rate)] = hum[int(t0 * rate):int(t1 * rate)]
        parts = align_pieces(read, rate)
        check("the aligner hears the read in short pieces cut in pauses, with no silence after the last word",
              len(parts) == 4 and parts[-1][1] < 9.75 and all(3.0 > a - b >= 0 for (_, b), (a, _) in zip(parts, parts[1:]))
              and all(b - a <= ALIGN_PIECE_S + 0.1 for a, b in parts))
        spoke_at = np.zeros(rate * 6)
        spoke_at[: rate * 2], spoke_at[rate * 3:] = hum[: rate * 2], hum[: rate * 3]
        thin = np.stack([hum[: rate * 6]] * 2, axis=1) * 0.1
        thin[rate * 2: rate * 3] *= 0.01
        held = lift_quiet_bars(thin, spoke_at, np.ones(rate * 6), 0.02, rate)
        check("a song's near silent bar in a pause between lines is lifted, inside the pause only",
              held[int(2.5 * rate)] > 3.5 and np.all(held[: rate * 2] == 1.0) and np.all(held[int(2.92 * rate):] == 1.0))
        brief = np.zeros(rate * 6)
        brief[: rate * 2], brief[int(2.4 * rate):] = hum[: rate * 2], hum[: rate * 6 - int(2.4 * rate)]
        floor = 0.2 * 10 ** (DECK_PAUSE_FLOOR_DB / 20)
        lifted = lift_quiet_bars(thin, brief, np.ones(rate * 6), floor, rate, DECK_PAUSE_MIN_S)
        kept = lift_quiet_bars(thin * 100, brief, np.ones(rate * 6), floor, rate, DECK_PAUSE_MIN_S)
        check("a deck Reel's short pause is held to an audible floor, and a pause with music in it is untouched",
              lifted[int(2.2 * rate)] > 2.0 and np.all(lifted[: rate * 2] == 1.0) and np.all(kept == 1.0)
              and np.all(lift_quiet_bars(thin, brief, np.ones(rate * 6), floor, rate) == 1.0))
        shut = open_outro(np.ones(48000 * 3), 48000, 48000)
        check("the duck opens promptly after the last word", shut[47999] == 1.0 and shut[48000 + 12100] == 0.0)
        check("an ending as loud as the song is left alone",
              quiet_outro_lift(song[: 48000 * 4], 48000 * 2, lufs_of(song[: 48000 * 4], 48000, at), 48000, at)[1] < 0.2)
        check(f"the bed still starts on the music's first sound ({music_onset(bed, 48000):.2f} s, cut "
              f"{bf['lead_s']} s)", music_onset(bed, 48000) <= 6 / FPS and abs(bf["lead_s"] - fx["lead_s"]) < 0.02)
        short = groove_fixture(at / "short.wav", body=8.0)
        sbed, sf = bed_with_ending(at / "short.wav", 20.0, at)
        check(f"a track shorter than the Reel loops its body on bar lines and still ends on its ending "
              f"({sf['loops']} loops, hit at {sf['hit_at_s']} s of 20)",
              sf["loops"] >= 1 and 18.0 <= sf["hit_at_s"] <= 20.0 and abs(sf["source_hit_s"] - short["hit_s"]) < 0.03)
        check("a Lyria beat's own BPM guides its grid", bpm_from_prompt("An instrumental, 118 BPM, bright") == 118.0
              and bpm_from_prompt("no tempo given") is None)
        # The velocity edit (December 18th, 2026): open on a beat with no fade up, and the drop on the payoff.
        dfx = groove_fixture(at / "drop.wav", body=34.0, drop=20.0)
        window = (14.1, 14.5, 14.85)
        dbed, df = bed_with_ending(at / "drop.wav", 20.0, at, fade_in=0.15, on_beat=True, drop_window=window)
        dd = df.get("drop") or {}
        check(f"the velocity bed finds the track's drop ({dd.get('source_s')} s, file {dfx['drop_s']} s)",
              dd.get("source_s") is not None and abs(dd["source_s"] - dfx["drop_s"]) < 0.05)
        check(f"and lands it in the payoff pause ({dd.get('lands_at_s')} s, window {window[0]} to {window[2]})",
              dd.get("lands_at_s") is not None and window[0] <= dd["lands_at_s"] <= window[2])
        heard = dbed.mean(axis=1).astype(np.float64)
        at_land = int(round(dd["lands_at_s"] * 48000)) if dd.get("lands_at_s") else 0
        pre = float(np.sqrt(np.mean(heard[at_land - 96000:at_land] ** 2))) if at_land > 96000 else 0.0
        post = float(np.sqrt(np.mean(heard[at_land:at_land + 96000] ** 2))) if at_land else 0.0
        check(f"the bed itself comes in harder at that second ({20 * math.log10((post + 1e-12) / (pre + 1e-12)):.1f} dB)",
              post > pre * 1.4)
        off = (df["lead_s"] - dfx["lead_s"]) % dfx["beat_s"]
        check(f"the velocity bed opens on a beat of the track ({df['lead_s']} s) with a {df['fade_in_s']} s declick, "
              f"not a fade up", df["opens_on_beat"] and min(off, dfx["beat_s"] - off) < 0.03
              and df["fade_in_s"] <= OPEN_DECLICK_S and music_onset(dbed, 48000) <= 2 / FPS)
        check(f"the drop bed still ends on the track's own ending ({df['hit_at_s']} s of 20, {df['ending']})",
              df["ending"] == "real" and len(dbed) == 20 * 48000)
        flat, ff = bed_with_ending(at / "groove.wav", 17.3, at, fade_in=0.15, on_beat=True,
                                   drop_window=(10.0, 10.4, 10.7))
        check(f"a track with no drop keeps its plan, opened on its beat ({(ff.get('drop') or {}).get('why')})",
              (ff.get("drop") or {}).get("lands_at_s") is None and ff["opens_on_beat"] and ff["ending"] == "real")
        check("the deck's bed is untouched by the velocity edit", bf.get("drop") is None and not bf["opens_on_beat"])
    with tempfile.TemporaryDirectory(prefix="deck_reel_test_") as tmpd:
        t = Path(tmpd)
        slides, rows = [], {}
        plates = t / "plates"
        plates.mkdir()
        for i, colour in enumerate(["#3050c8", "#2a7a40", "#8a3a20"]):
            p = t / f"slide-0{i + 1}.png"
            Image.new("RGB", (2160, 2700), colour).save(p)
            Image.new("RGB", (2160, 2700), colour).save(plates / f"slide-0{i + 1}-plate.png")
            slides.append(p)
            rows[f"S{i + 1}"] = {"n": i + 1, "kicker": "Test kicker",
                                 "headline": f"Headline number {i + 1} costs $1,234,567"}
        (t / "copy.json").write_text(json.dumps({"slides": rows}))
        a = build(slides, t / "reel.mp4", t / "copy.json", plates, Date(2026, 12, 3), voice=False)
        check(f"three typeset slides render {W}x{H} with music at {a['lufs']} LUFS, {a['seconds']} s",
              a["mode"] == "typeset" and a["audio"] and (a["width"], a["height"]) == (W, H))
        check("a Reel with no voice track carries no caption band",
              a["captions"]["used"] is False and "no voice" in a["captions"]["reason"])
        p = build(slides, t / "reel3.mp4", t / "copy.json", plates, Date(2026, 12, 3),
                  pinterest_out=t / "reel3_pinterest.mp4", voice=False)
        side = json.loads(Path(p["pinterest"]["sidecar"]).read_text())
        silent = not any(s["codec_type"] == "audio" for s in probe(t / "reel3_pinterest.mp4")["streams"])
        check("the Pinterest copy has no audio and a sidecar that matches it",
              silent and side["source"] == "none" and side["video_sha256"] == sha256_file(t / "reel3_pinterest.mp4"))
        # The velocity film credits its track on screen over its last seconds, on every copy but
        # Pinterest, which posts silent (T, December 18th, 2026).
        v = build(slides, t / "vel.mp4", t / "copy.json", plates, Date(2026, 12, 19), style="velocity",
                  pinterest_out=t / "vel_pinterest.mp4", voice=False)
        tail = lambda f: np.asarray(Image.open(io.BytesIO(subprocess.run(
            ["ffmpeg", "-v", "error", "-sseof", "-0.3", "-i", str(f), "-frames:v", "1", "-f", "image2pipe",
             "-vcodec", "png", "-"], capture_output=True, check=True).stdout)).convert("L"), dtype=np.float64)
        main, pin = tail(t / "vel.mp4"), tail(t / "vel_pinterest.mp4")
        band = slice(CREDIT_BOTTOM - 340, CREDIT_BOTTOM)
        check(f"a velocity Reel shows its music credit on screen for its last {v.get('credit_on_screen_s')} s, "
              f"and the Pinterest copy does not", (v.get("credit_on_screen_s") or 0) >= CREDIT_TAIL_S - 0.05
              and np.abs(main[band] - pin[band]).mean() > 3.0)
        check("the Facebook copy is the Reel itself, its library track included, and clears the check",
              Path(p["facebook"]["path"]) == t / "reel3_facebook.mp4"
              and facebook_music.cleared(t / "reel3_facebook.mp4") == []
              and sha256_file(t / "reel3_facebook.mp4") == sha256_file(t / "reel3.mp4")
              and p["facebook"]["music"] == {"source": "library", "track": p["music"]["id"], "lane": None,
                                             "reason": None})
        check("the main Reel still carries the licensed track and its credit",
              bool(p["music"]["credit"]) and sha256_file(t / "reel3.mp4") != sha256_file(t / "reel3_pinterest.mp4"))
        b = build(slides, t / "reel2.mp4", t / "copy.json", t / "none", Date(2026, 12, 3), voice=False)
        check("without plates it falls back to whole slides, still with music",
              b["mode"] == "whole-slides" and b["audio"])
        # The opening (December 8th, 2026): the picture moves from the first frame, the words are
        # set on it, and no slide shows a counter.
        tex = Image.fromarray((np.indices((1350, 1080)).sum(0) % 97 * 2.6).astype(np.uint8)).convert("RGB")
        lay = text_layers("Test kicker", "Headline number 1 costs $1,234,567", (242, 181, 68))
        kick_alpha = np.asarray(lay[0][0].getchannel("A"))
        check("no slide counter is drawn at the right of the kicker row",
              kick_alpha[:, 760:].max() == 0 and kick_alpha[:, :400].max() > 0)
        for plate, name in ((True, "typeset"), (False, "whole-slides")):
            cover = Scene(tex, plate, lay if plate else None, 5.0)
            inner = Scene(tex, plate, lay if plate else None, 5.0)
            art = slice(ART_TOP + 100, H - 200) if plate else slice(500, 1400)
            f0, f1 = cover.frame(0.0, True), cover.frame(1.0 / 3, True)
            moved = np.abs(f0[art] - f1[art]).mean()
            still = np.abs(inner.frame(0.0, False)[art] - inner.frame(1.0 / 3, False)[art]).mean()
            check(f"{name}: the cover's art moves in its first third of a second "
                  f"({moved:.1f} vs {still:.1f} on a later slide)", moved > 3 * still and moved > 4)
            settled = np.abs(cover.frame(OPEN_SECONDS + 0.4, True)[art]
                             - inner.frame(OPEN_SECONDS + 0.4, False)[art]).mean()
            check(f"{name}: the cover settles into the later slides' framing ({settled:.2f})", settled < 1.0)
        f0 = Scene(tex, True, lay, 5.0).frame(0.0, True)
        bare = Scene(tex, True, None, 5.0).frame(0.0, True)
        check("the cover's headline is fully set on the first frame, so it works as the thumbnail",
              np.abs(f0[HEAD_Y:HEAD_Y + 90] - bare[HEAD_Y:HEAD_Y + 90]).mean() > 8)
        # T1 (December 10th, 2026): caption words follow the voice as the aligner hears it.
        check("figures are timed as they are said, not by their letters",
              said("$47,804") == "forty seven thousand eight hundred four dollars"
              and said("8.1%") == "eight point one percent" and said("2025,") == "twenty twenty five"
              and spoken_weight("$91,336") > 3 * spoken_weight("coin.") and spoken_weight("NSA") >= 3)
        doc = {"transcription": [{"offsets": {"from": 260, "to": 500}, "text": " Where"},
                                 {"offsets": {"from": 500, "to": 520}, "text": " [BLANK_AUDIO]"},
                                 {"offsets": {"from": 520, "to": 800}, "text": " did"}]}
        check("whisper.cpp's one-word segments are read as words in seconds",
              parse_whisper(doc) == [("Where", 0.26, 0.5), ("did", 0.52, 0.8)])
        script = "Now one coin is $47,804. That is about 52 percent of the first buy. OpenAI saw ten.".split()
        heard_t = [("Now", 19.7, 20.13), ("one", 20.13, 20.62), ("coin", 20.62, 21.15), ("is", 21.15, 21.49),
                   ("47,804", 21.49, 23.89), ("dollars.", 23.89, 24.6), ("That", 25.38, 25.75), ("is", 25.75, 25.93),
                   ("about", 25.93, 26.39), ("52%", 26.39, 27.16), ("of", 27.16, 27.22), ("the", 27.22, 27.5),
                   ("first", 27.5, 27.96), ("buy.", 27.96, 28.4), ("Open", 29.0, 29.3), ("AI", 29.3, 29.6),
                   ("saw", 29.6, 29.9), ("10.", 29.9, 30.4)]
        guess = [Word(w, 19.0 + 0.3 * k, 19.3 + 0.3 * k) for k, w in enumerate(script)]
        placed = align_words(guess, heard_t)
        at = {w.text: w for w in placed or []}
        check("a caption word lands on the frame the voice says it, figures and all",
              placed is not None and abs(at["That"].t0 - 25.38) < 1 / FPS and abs(at["$47,804."].t0 - 21.49) < 1 / FPS
              and at["$47,804."].t1 >= 24.6 - 1e-9 and abs(at["first"].t0 - 27.5) < 1 / FPS)
        check("a word the aligner wrote another way sits across the words it heard for it",
              placed is not None and 26.39 <= at["percent"].t0 <= 27.16
              and abs(at["OpenAI"].t0 - 29.0) < 1 / FPS and abs(at["ten."].t0 - 29.9) < 1 / FPS)
        check("a transcript of other words leaves the modelled times alone",
              align_words(guess, [("Completely", 1.0, 1.5), ("different", 1.5, 2.0)]) is None)
        # The aligner is called the way whisper.cpp takes it: a stand-in whisper-cli on PATH writes
        # the one-word segments to the -of base, as the real one does.
        fake = t / "fakebin"
        fake.mkdir()
        (fake / "whisper-cli").write_text(
            "#!" + sys.executable + "\nimport json, sys\na = sys.argv\n"
            "assert '-ml' in a and a[a.index('-ml') + 1] == '1' and '-sow' in a and '-oj' in a\n"
            "open(a[a.index('-of') + 1] + '.json', 'w').write(json.dumps({'transcription': ["
            "{'offsets': {'from': 150, 'to': 410}, 'text': ' Hello'}, "
            "{'offsets': {'from': 410, 'to': 900}, 'text': ' there.'}]}))\n")
        (fake / "whisper-cli").chmod(0o755)
        (fake / "model.bin").write_bytes(b"stand-in")
        saved_env = {k: os.environ.get(k) for k in ("PATH", "VIDEO_GATE_WHISPER_MODEL")}
        os.environ["PATH"] = f"{fake}{os.pathsep}{os.environ.get('PATH', '')}"
        os.environ["VIDEO_GATE_WHISPER_MODEL"] = str(fake / "model.bin")
        try:
            got, why = hear_words(np.zeros(reel_voice.RATE), reel_voice.RATE, fake)
        finally:
            for k, v in saved_env.items():
                os.environ.pop(k, None)
                if v is not None:
                    os.environ[k] = v
        check("the aligner runs whisper.cpp at one word a segment and reads its words back",
              got == [("Hello", 0.15, 0.41), ("there.", 0.41, 0.9)] and not why)
        # The narrated Reel, with a speech-shaped stand-in so the test never calls the API.
        for k in rows:
            rows[k]["body"] = "The agency says the system went live in October. It flags every case."
        (t / "copy.json").write_text(json.dumps({"slides": rows}))
        nv = build(slides, t / "reel4.mp4", t / "copy.json", plates, Date(2026, 12, 3),
                   pinterest_out=t / "reel4_pinterest.mp4", voice_synth=reel_voice.stub_synth)
        vo = nv["voice"]
        check(f"the narrated Reel carries a voice on every slide ({nv['seconds']} s, {nv['lufs']} LUFS)",
              vo["used"] and len(vo["lines"]) == 3 and all(vo["seconds"]))
        cap = nv["captions"]
        spoken_words = sum(len(l.split()) for l in vo["lines"])
        check(f"the caption band shows the voice ({cap.get('pages')} pages on {cap.get('frames_with_band')} frames)",
              cap["used"] and cap["pages"] >= 3 and cap["frames_with_band"] > 0 and cap["smallest"] >= CAP_MIN_SIZE)
        check("the band stays up to the cut, where the Reel loops (L1)",
              abs(cap["last_cue_end"] - cap["ends"]) < 0.02 and abs(cap["ends"] - nv["seconds"]) < 0.1
              and abs(nv["timeline"]["end_start"] - cap["ends"]) < 0.01 and nv["timeline"]["end_fade"] == 0.0)
        check("with no aligner on this machine the facts say the timing is modelled",
              "aligned" in cap["timing"] or "modelled" in cap["timing"])
        check("the band sits in the feed safe area x 70 to 918, bottom 1396 at 1080x1920",
              (CAP_LEFT, SAFE_RIGHT, CAP_BOTTOM, SAFE_BOTTOM) == (120, 900, 1240, 1248) and 72 >= CAP_SIZE >= CAP_MIN_SIZE == 60)
        # Every spoken word is on a page, in order.
        starts_t = [sum(h - FADE for h in nv["holds"][:i]) for i in range(len(nv["holds"]))]
        vo_full = {"lines": vo["lines"],
                   "takes": [reel_voice.trim(reel_voice.resample(*reel_voice.stub_synth(l)), reel_voice.RATE)
                             for l in vo["lines"]]}
        pg = caption_pages(vo_full, starts_t, 999.0)
        check("every spoken word is on screen, in order, at most two lines a page",
              [w.text for p in pg for w in p.words] == " ".join(vo["lines"]).split()
              and len([w for p in pg for w in p.words]) == spoken_words and all(len(p.lines) <= 2 for p in pg))
        first_said = starts_t[0] + VOICE_LEAD + speech_runs(vo_full["takes"][0], reel_voice.RATE)[0][0]
        check("the band opens on the cover's first spoken word, within two frames of it (T1)",
              pg[0].words[0].text == vo["lines"][0].split()[0] and abs(pg[0].t0 - first_said) <= 2 / FPS
              and nv["captions"]["pages"] == len(caption_pages(vo_full, starts_t, cap["ends"])) and abs(cap["first_cue_start"] - first_said) <= 2 / FPS)
        heard_all = [(w.text, w.t0 + 0.07, w.t1 + 0.07) for p in pg for w in p.words]
        pg_heard = caption_pages(vo_full, starts_t, 999.0, heard_all)
        check("with the aligner's words, every page starts on the frame its first word is heard",
              [w.text for p in pg_heard for w in p.words] == " ".join(vo["lines"]).split()
              and all(abs(a.t0 - b.t0 - 0.07) < 1e-6 for a, b in zip(pg_heard, pg)))
        # T1 on the sound (December 10th, 2026): whisper.cpp's starts run early, so a page comes up where
        # the voice track rises, never on the aligner's clock, and never before its word.
        import video_gate
        rt = reel_voice.RATE
        tt = np.arange(int(4.0 * rt)) / rt
        burst = lambda a, b: ((tt >= a) & (tt < b)) * 0.3 * np.sin(2 * np.pi * 180 * tt)
        vox = burst(0.5, 1.4) + burst(2.0, 2.6) + burst(2.62, 3.4)
        early = [Word("One", 0.35, 0.8), Word("line.", 0.8, 1.4), Word("Two", 1.85, 2.3), Word("more", 2.4, 2.6),
                 Word("words.", 2.62, 3.4)]
        snap_to_voice(early, vox, rt)
        check("a word the aligner put early starts where the voice starts it, within a frame (T1)",
              abs(early[0].t0 - 0.5) <= 1 / FPS and abs(early[2].t0 - 2.0) <= 1 / FPS)
        late = [Word("One", 0.5, 0.6), Word("Late", 0.62, 1.0)]   # the film's first word may: see snap_to_voice
        snap_to_voice(late, vox, rt)
        check("a word is never put more than a frame before the aligner heard it",
              late[1].t0 >= 0.62 - 1 / FPS - 1e-9)
        tail = [Word("tail.", 1.25, 1.5)]
        snap_to_voice(tail, vox, rt)
        check("a sentence's first word heard on the last one's tail moves past the pause",
              abs(tail[0].t0 - 2.0) <= 1 / FPS)
        page = [Word("date.", 1.0, 1.38), Word("They", 1.99, 2.03), Word("expect", 2.1, 2.5)]
        gap_v = burst(0.5, 1.9) + burst(2.0, 2.6) + burst(2.9, 3.4)
        snap_to_voice(page, gap_v, rt)
        check("a sentence's first word already on the start of speech is not sent past the next pause",
              abs(page[1].t0 - 2.0) <= 1 / FPS)
        hop = video_gate.ONSET_HOP_S
        lv = np.full(int(2.0 / hop), -60.0)
        lv[int(1.0 / hop):int(1.07 / hop)] = -41.0      # a breath just under the gate's level
        lv[int(1.03 / hop)] = -39.0                     # and one step of it just over
        lv[int(1.14 / hop):] = -15.0
        check("a breath before a sentence is not taken for its first word",
              abs(past_breath(lv, -40.0, 1.03) - 1.14) <= 0.011 and abs(past_breath(lv, -40.0, 1.2) - 1.2) < 1e-9)
        cue = lambda a, b, txt: {"start": a, "end": b, "text": txt}
        bad_t1, offs = video_gate.caption_timing([cue(0.35, 1.9, "One line."), cue(1.9, 4.0, "Two more words.")],
                                                 vox, rt)
        check(f"the gate measures T1 on the voice stem and refuses a caption 4 frames early ({bad_t1[:1]})",
              len(bad_t1) == 2 and "frames before its word" in bad_t1[0] and abs(offs[0][2] - 0.15) < 0.02)
        ok_t1, _ = video_gate.caption_timing([cue(0.5, 1.9, "One line."), cue(2.0, 4.0, "Two more words.")], vox, rt)
        check("and passes captions that come up on their words", ok_t1 == [])
        gone, _ = video_gate.caption_timing([cue(0.5, 1.5, "One line."), cue(2.5, 4.0, "Two more words.")], vox, rt)
        check("and refuses a voice that starts with no caption up", any("no caption up" in b for b in gone))
        # T2: a page too fast to read takes words from a neighbour with time to spare.
        fw = [Word(w, 10.0 + 0.26 * k, 10.26 + 0.26 * k) for k, w in enumerate(
            "What should the district get in writing".split())] + [Word("first?", 11.82, 12.3)]
        fp = [Page(fw[:7], [], 0.0, 0.0), Page(fw[7:], [], 0.0, 0.0)]
        for q in fp:
            fit_page(q)
        hold_pages(fp, 13.5)
        was = page_cps(fp[0])
        pace_pages(fp, 13.5, video_gate.CAPTION_CPS_MAX)
        check(f"no page reads over {video_gate.CAPTION_CPS_MAX:.0f} characters a second (T2, {was:.1f} before, "
              f"{max(page_cps(q) for q in fp):.1f} after)",
              was > video_gate.CAPTION_CPS_MAX >= max(page_cps(q) for q in fp)
              and [w.text for q in fp for w in q.words] == [w.text for w in fw]
              and all(q.t0 == q.words[0].t0 for q in fp) and all(len(q.lines) <= CAP_MAX_LINES for q in fp))
        # T2 at the cut (December 10th, 2026, velocity post 1): the fast page's last words are said
        # close together, so moving them right only speeds it up, and the room is on the held last
        # page. "first?" goes back on to it, eight words on two lines, and the gate counts the same.
        lw = [Word(w, a, b) for w, a, b in (("What", 39.57, 39.8), ("should", 39.8, 40.05), ("the", 40.05, 40.15),
                                            ("district", 40.15, 40.45), ("get", 40.45, 40.62), ("in", 40.62, 40.75),
                                            ("writing", 40.75, 41.3), ("first?", 41.44, 42.1))]
        lp = [Page(lw[:7], [], 0.0, 0.0), Page(lw[7:], [], 0.0, 0.0)]
        for q in lp:
            fit_page(q)
        hold_pages(lp, 42.29)
        was = page_cps(lp[0])
        cue_was = video_gate.caption_cps({"text": "\n".join(" ".join(lp[0].words[i].text for i in r)
                                                             for r in lp[0].lines),
                                          "start": round(lp[0].t0, 2), "end": round(lp[0].t1, 2)})
        pace_pages(lp, 42.29, video_gate.CAPTION_CPS_MAX)
        check(f"a fast page takes the held last page's words when its own can't move (T2, {was:.1f} before, "
              f"{max(page_cps(q) for q in lp):.1f} after, the gate read {cue_was:.1f})",
              abs(was - cue_was) < 0.05 and was > video_gate.CAPTION_CPS_MAX >= max(page_cps(q) for q in lp)
              and [w.text for q in lp for w in q.words] == [w.text for w in lw]
              and all(q.t0 == q.words[0].t0 for q in lp) and all(len(q.lines) <= CAP_MAX_LINES for q in lp)
              and lp[-1].t1 == 42.29)
        # T2's 0.5 s floor (December 10th, 2026, velocity post 3): CAP_MAX_WORDS split "jobs." off
        # "At least $5 billion and 100 full-time", and it was up 23.19 to 23.62 s, 0.43 s. It goes back
        # on to its page, two lines, and the gate refuses the cue as it was cut.
        jw = [Word(w, a, b) for w, a, b in (
            ("At", 19.54, 19.6), ("least", 19.6, 20.0), ("$5", 20.0, 20.53), ("billion", 20.53, 21.5),
            ("and", 21.5, 21.99), ("100", 21.99, 22.35), ("full-time", 22.35, 23.19), ("jobs.", 23.19, 23.5),
            ("Starbase's", 23.62, 24.41), ("side", 24.41, 24.69), ("of", 24.69, 24.85), ("the", 24.85, 25.13),
            ("deal.", 25.13, 25.5))]
        # A title is not a sentence end (December 24th, 2026: "Dr." was paged alone for 0.22 s).
        dw = [Word(w, 54.7 + 0.25 * k, 54.95 + 0.25 * k) for k, w in enumerate(
            "Dr. Candice Chu of the Department says so.".split())]
        dp = paginate(dw)
        check("a title such as \"Dr.\" never ends a caption page",
              not ends_sentence("Dr.") and ends_sentence("so.") and ends_sentence('"done."')
              and dp[0].words[0].text == "Dr." and len(dp[0].words) > 1)
        # A sentence's last word never stands alone on a page when it fits on the page before it
        # (December 24th, 2026: "form." came up a quarter second late on its own page).
        fw = [Word(w, 58.82 + 0.3 * k, 59.1 + 0.3 * k) for k, w in enumerate(
            "show the system can diagnose every form.".split())]
        fp = paginate(fw)
        tp = [Page(fw[:6], [], 0.0, 0.0), Page(fw[6:], [], 0.0, 0.0)]
        pace_pages(tp, 61.8, video_gate.CAPTION_CPS_MAX, video_gate.CAPTION_MIN_S)
        check("a sentence's last word is folded back on to the page before it",
              all(len(q.words) > 1 for q in fp) and fp[-1].words[-1].text == "form."
              and len(tp) == 1 and tp[0].t0 == fw[0].t0)
        # The cut as December 10th's CAP_MAX_WORDS split made it, "jobs." alone (paginate now folds it).
        jp = [Page(ws, cap_lines([w.text for w in ws], cap_font()), ws[0].t0, ws[-1].t1)
              for ws in (jw[:7], jw[7:8])] + paginate(jw[8:])
        for q in jp:
            fit_page(q)
        hold_pages(jp, 25.68)
        cut = [(" ".join(w.text for w in q.words), q.t1 - q.t0) for q in jp]
        cue = lambda q: {"text": "\n".join(" ".join(q.words[i].text for i in r) for r in q.lines),
                         "start": round(q.t0, 2), "end": round(q.t1, 2), "px": q.size, "lines": len(q.lines)}
        cut_faults = video_gate.caption_faults([cue(q) for q in jp])
        pace_pages(jp, 25.68, video_gate.CAPTION_CPS_MAX, video_gate.CAPTION_MIN_S)
        check(f"a page under T2's {video_gate.CAPTION_MIN_S} s floor goes back on to its neighbour "
              f"({cut[1][0]!r} {cut[1][1]:.2f} s before, {[' '.join(w.text for w in q.words) for q in jp]} after)",
              cut[1] == ("jobs.", cut[1][1]) and cut[1][1] < video_gate.CAPTION_MIN_S
              and any("0.5 s floor" in b for b in cut_faults)
              and [" ".join(w.text for w in q.words) for q in jp][0] == "At least $5 billion and 100 full-time jobs."
              and video_gate.caption_faults([cue(q) for q in jp]) == []
              and min(q.t1 - q.t0 for q in jp) >= video_gate.CAPTION_MIN_S
              and max(page_cps(q) for q in jp) <= video_gate.CAPTION_CPS_MAX
              and [w.text for q in jp for w in q.words] == [w.text for w in jw]
              and all(q.t0 == q.words[0].t0 for q in jp) and all(len(q.lines) <= CAP_MAX_LINES for q in jp))
        # A lone short sentence no move may mend holds into the gap before the next word, never past
        # T1's slack, and never comes up before its own word.
        yw = [Word("It", 30.0, 30.3), Word("passed.", 30.3, 30.9), Word("Yes.", 31.0, 31.3),
              Word("Then", 31.47, 31.8), Word("what?", 31.8, 32.4)]
        yp = [Page(yw[:2], [], 0.0, 0.0), Page(yw[2:3], [], 0.0, 0.0), Page(yw[3:], [], 0.0, 0.0)]
        for q in yp:
            fit_page(q)
        pace_pages(yp, 33.5, video_gate.CAPTION_CPS_MAX, video_gate.CAPTION_MIN_S)
        check(f"a short page with no move holds into the gap within T1's slack ({yp[1].t1 - yp[1].t0:.2f} s up, "
              f"the next page {yp[2].t0 - yw[3].t0:.3f} s after its word)",
              [len(q.words) for q in yp] == [2, 1, 2] and yp[1].t0 == 31.0
              and video_gate.caption_faults([cue(q) for q in yp]) == []
              and 0 <= yp[2].t0 - yw[3].t0 <= video_gate.CAPTION_LEAD_FRAMES / video_gate.CAPTION_FPS + 1e-9)
        # December 30th's deck Reel: a short sentence said fast, with no move across a sentence's end.
        sw = [Word("It", 47.1, 47.3), Word("scored", 47.3, 47.7), Word("75", 47.7, 48.3), Word("percent.", 48.3, 49.2),
              Word("They", 49.38, 49.5), Word("didn't", 49.5, 49.8), Word("keep", 49.8, 50.0), Word("it.", 50.0, 50.2),
              Word("A", 50.31, 50.4), Word("second", 50.4, 50.8), Word("model", 50.8, 51.2), Word("predicted", 51.2, 51.7)]
        sp = [Page(sw[:4], [], 0.0, 0.0), Page(sw[4:8], [], 0.0, 0.0), Page(sw[8:], [], 0.0, 0.0)]
        for q in sp:
            fit_page(q)
        pace_pages(sp, 52.6, video_gate.CAPTION_CPS_MAX, video_gate.CAPTION_MIN_S)
        fw = [("to", 12.86), ("resign", 12.98), ("on", 13.5), ("January", 13.7), ("5th.", 14.405), ("So", 14.87),
              ("the", 14.95), ("council", 15.15), ("will", 15.45), ("weigh", 15.66), ("special", 16.015),
              ("elections", 16.3), ("for", 16.84), ("those", 16.967), ("seats", 17.32), ("May", 17.6), ("1st.", 17.9)]
        fw = [Word(t, a, b) for (t, a), (_, b) in zip(fw, fw[1:] + [("", 18.31)])]
        fp = paginate(fw)
        pace_pages(fp, 18.31, video_gate.CAPTION_CPS_MAX, video_gate.CAPTION_MIN_S)
        check(f"a sentence too fast by itself is split with the one before it ({max(page_cps(q) for q in fp):.1f})",
              max(page_cps(q) for q in fp) <= video_gate.CAPTION_CPS_MAX
              and [w.text for q in fp for w in q.words] == [w.text for w in fw])
        check(f"a short sentence said too fast shares a page ({max(page_cps(q) for q in sp):.1f} characters a second)",
              max(page_cps(q) for q in sp) <= video_gate.CAPTION_CPS_MAX
              and [w.text for q in sp for w in q.words] == [w.text for w in sw]
              and all(q.t0 == q.words[0].t0 and len(q.lines) <= CAP_MAX_LINES for q in sp))
        # Read a frame while the first captioned words are spoken: the band's box is drawn there.
        mid = t / "mid.png"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{pg[0].t0 + 0.2:.2f}", "-i", str(t / "reel4.mp4"),
             "-frames:v", "1", str(mid)])
        px = np.asarray(Image.open(mid).convert("RGB")).astype(float)
        band_area = px[CAP_BOTTOM - 60:CAP_BOTTOM - 10, 300:780].mean()
        above = px[ART_TOP + 200:ART_TOP + 250, 300:780].mean()
        check(f"the band is drawn on the frame (band {band_area:.0f} vs art {above:.0f})", band_area < above - 25)
        import video_gate
        # December 24th, 2026: velocity-2026-12-24-2's last page was cut at its last word to clear the
        # credit (22 characters a second) and the credit still got 1.43 s. The film runs on instead.
        ws = [Word("Who", 30.0, 30.2), Word("warns", 30.2, 30.5), Word("the", 30.5, 30.6), Word("next", 30.6, 30.8),
              Word("town", 30.8, 31.0), Word("they're", 31.0, 31.2), Word("coming?", 31.2, 31.43)]
        cp = Page(ws, [list(range(7))], 30.0, 32.7)
        secs = 32.7
        more = credit_room([cp], secs)
        c0 = credit_from([cp], secs + more)
        check(f"the credit gets its whole {CREDIT_TAIL_S} s after the last page is read, the film running "
              f"{more:.2f} s longer, and the last page stays readable ({page_cps(cp):.1f} characters a second)",
              more > 0 and (secs + more) - c0 >= CREDIT_TAIL_S and cp.t1 <= c0
              and page_cps(cp) <= video_gate.CAPTION_CPS_MAX)
        check("a film with room for the credit runs no longer",
              credit_room([Page([Word("Done.", 20.0, 20.4)], [[0]], 20.0, 25.0)], 25.0) == 0.0)
        wide = Page([Word("W" * 40, 0.0, 1.0)], [[0]], 0.0, 1.0, CAP_MIN_SIZE)
        check("a page wider than the band is refused", any("wider" in p for p in caption_problems([wide])))
        keep = CAP_BOTTOM
        CAP_BOTTOM = SAFE_BOTTOM + 40
        try:
            check("a band below the feed reserve is refused",
                  any("safe area" in p for p in caption_problems(pg[:1])))
        finally:
            CAP_BOTTOM = keep
        rooms = voice_rooms(len(vo["seconds"]))
        check("every slide holds for its line and its gap, the long pause before the payoff (A11)",
              all(abs(h - s - r) < 0.02 for h, s, r in zip(nv["holds"], vo["seconds"], rooms))
              and rooms[-2] - FADE == PAYOFF_PAUSE > VOICE_GAP == rooms[0] - FADE
              and abs(rooms[-1] - VOICE_LEAD - VOICE_TAIL) < 1e-9)
        check(f"the read's pace is reported for A11 ({vo.get('wpm')} words a minute)",
              isinstance(vo.get("wpm"), float) and vo["wpm"] > 0)
        # L1: the last frame is the last slide set whole, its words and band still on it.
        end_f, before = t / "end.png", t / "before.png"
        run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.04", "-i", str(t / "reel4.mp4"), "-frames:v", "1",
             "-update", "1", str(end_f)])
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{nv['seconds'] - 0.6:.2f}", "-i", str(t / "reel4.mp4"),
             "-frames:v", "1", str(before)])
        ef = np.asarray(Image.open(end_f).convert("RGB")).astype(float)
        bf = np.asarray(Image.open(before).convert("RGB")).astype(float)
        heads = slice(HEAD_Y, HEAD_Y + 90)
        bandr = slice(CAP_BOTTOM - 60, CAP_BOTTOM - 10)
        lettered, plain = ef[bandr, 300:780].std(), ef[ART_TOP + 200:ART_TOP + 250, 300:780].std()
        check(f"the last frame keeps the last slide's words and band, no fade at the end "
              f"(headline moved {np.abs(ef[heads] - bf[heads]).mean():.1f}, band {lettered:.0f} vs art {plain:.0f})",
              np.abs(ef[heads] - bf[heads]).mean() < 4 and lettered > plain + 20 and ef.mean() > 20)
        check("the narrated Reel stays loud enough and under the cap",
              nv["lufs"] >= LUFS - 2 and nv["seconds"] <= MAX_SECONDS + 0.3)
        pv = probe(t / "reel4_pinterest.mp4")
        side = json.loads((t / "reel4_pinterest.mp4.music.json").read_text())
        check("the Pinterest copy keeps the voice, with no music, and its sidecar says so",
              any(s["codec_type"] == "audio" for s in pv["streams"]) and side["source"] == "none"
              and side["voice"] is True)
        fv = probe(t / "reel4_facebook.mp4")
        check("the Facebook copy keeps the voice and the music",
              any(s["codec_type"] == "audio" for s in fv["streams"]) and nv["facebook"]["voice"] is True
              and facebook_music.cleared(t / "reel4_facebook.mp4") == []
              and sha256_file(t / "reel4_facebook.mp4") == sha256_file(t / "reel4.mp4"))
        # The voice sits well above the music while it speaks, measured on the stems as mixed. (This
        # read the end card's music until there was no end card, December 10th, 2026.)
        sm, rate = read_wav(t / "reel4.music.wav")
        sv, _ = read_wav(t / "reel4.voice.wav")
        talk = voice_activity(sv.mean(axis=1), rate) > 0.9
        spoke, under = rms_db(sv.mean(axis=1)[talk]), rms_db(sm.mean(axis=1)[talk])
        check(f"the voice sits well above the music while it speaks ({spoke:.1f} vs {under:.1f} dBFS)",
              spoke - under >= 9)
        check(f"the music is in from frame 0 ({music_onset(sm, rate):.2f} s)", music_onset(sm, rate) <= 6 / FPS)

        def stand_in(prompt, dest):    # a beat that opens on 0.9 s of silence, as Lyria's have
            wav = Path(dest).with_suffix(".wav")
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                 "sine=frequency=330:sample_rate=44100:duration=8", "-af", "adelay=900:all=1", "-ac", "2", str(wav)])
            return wav
        ly = build(slides, t / "reel6.mp4", t / "copy.json", plates, Date(2026, 12, 7),
                   pinterest_out=t / "reel6_pinterest.mp4", voice_synth=reel_voice.stub_synth,
                   beat_generator=stand_in)
        side = json.loads((t / "reel6_facebook.mp4.music.json").read_text())
        check("a Lyria turn plays a fresh beat with no credit, and Facebook gets the same Reel",
              music_rotation.lyria_turn("deck", Date(2026, 12, 7)) and ly["music"]["source"] == "lyria"
              and ly["music"]["credit"] == [] and ly["music"]["style"] in facebook_music.LANES
              and side["source"] == "lyria" and facebook_music.cleared(t / "reel6_facebook.mp4") == []
              and sha256_file(t / "reel6_facebook.mp4") == sha256_file(t / "reel6.mp4"))
        check("a Lyria turn's Pinterest copy is still the voice alone",
              json.loads((t / "reel6_pinterest.mp4.music.json").read_text())["source"] == "none")
        lm, lr = read_wav(t / "reel6.music.wav")
        check(f"a beat that opens on silence is cut to its first sound, so the music is in at frame 0 "
              f"(cut {ly['mix']['music_lead_trimmed_s']} s, music from {music_onset(lm, lr):.2f} s)",
              0.8 <= ly["mix"]["music_lead_trimmed_s"] <= 1.0 and music_onset(lm, lr) <= 6 / FPS)
        dead = build(slides, t / "reel7.mp4", t / "copy.json", plates, Date(2026, 12, 7), voice=False,
                     beat_generator=lambda prompt, dest: (_ for _ in ()).throw(RuntimeError("test outage")))
        check("a beat that cannot be made falls back to the rotation track and its credit",
              dead["music"]["source"] == "library" and dead["music"]["credit"]
              and "test outage" in dead["music"]["lyria_reason"])
        check("the day after a deck Lyria turn is a library day",
              not music_rotation.lyria_turn("deck", Date(2026, 12, 8)))
        empty = build(slides, t / "reel5.mp4", t / "copy.json", plates, Date(2026, 12, 3),
                      voice_synth=lambda line: (_ for _ in ()).throw(reel_voice.VoiceUnavailable("test outage")))
        check("a voice outage still ships the Reel with music and names why",
              empty["audio"] and not empty["voice"]["used"] and "test outage" in empty["voice"]["reason"])
    print("deck_reel selftest: " + ("clean" if good else "FAILED"))
    return 0 if good else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slides", nargs="*", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--copy", type=Path, help="the edition's copy.json (kicker and headline per slide)")
    ap.add_argument("--plates-dir", type=Path, help="clean art from scripts/carousel/reel_plates.py, and the "
                    "moving plates from scripts/carousel/motion_plates.py")
    ap.add_argument("--fix", type=Path, help="fix.json from scripts/video_fix.py: its sound work orders' mix")
    ap.add_argument("--date", help="edition date, which picks the music track (YYYY-MM-DD)")
    ap.add_argument("--lane", choices=["deck", "roundup"], default="deck",
                    help="which rotation lane picks the track (scripts/music_rotation.py)")
    ap.add_argument("--music", type=Path, help="override the licensed rotation with one file")
    ap.add_argument("--pinterest-out", type=Path,
                    help="also write the Pinterest copy, same frames, no music, no credit")
    ap.add_argument("--no-voice", action="store_true",
                    help="render without narration (tests only; production Reels are narrated)")
    ap.add_argument("--facebook-out", type=Path,
                    help="where the Facebook copy goes (default <out stem>_facebook.mp4): the Reel itself, "
                         "with a sidecar naming its music")
    ap.add_argument("--lyria", choices=["auto", "yes", "no"], default="auto",
                    help="play a fresh Lyria beat: auto follows music_rotation.lyria_turn")
    ap.add_argument("--lyria-platform", default="facebook",
                    help="linkedin when the Reel also goes to LinkedIn (narrower lanes)")
    ap.add_argument("--plan", type=Path,
                    help="the director's room plan approved for this Reel (scripts/director_room.py); "
                         "without one the publish gate holds the Reel and the carousel posts")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.out:
        ap.error("--out is required")
    day = Date.fromisoformat(a.date) if a.date else None
    print(json.dumps(build(a.slides, a.out, a.copy, a.plates_dir, day, a.music, a.pinterest_out, a.lane,
                           a.facebook_out, voice=not a.no_voice,
                           lyria={"auto": None, "yes": True, "no": False}[a.lyria],
                           lyria_platform=a.lyria_platform,
                           mix=json.loads(a.fix.read_text()).get("mix") if a.fix else None,
                           room_plan=a.plan)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
