#!/usr/bin/env python3
"""Watch and listen to a Texas video before it posts, and refuse it if it is not good.

Owner, December 8th, 2026, on a voice call, after a Reel where the music came in late and the
voice clashed with it: "I need you to make it so that our automations actually go through sound
check... so that this can't happen" and "all I want is for you to watch and listen to the video
before it goes out and make sure it's good." Minutes later, after a "video" that was one still
image with a voice and music on it: "every single thing that you put up... the quality has to be
absolute top tier." And: "make our automations so good that I don't have to manually do this
every day."

So every Texas video passes this gate before any Upload-Post call. The gate measures the file
itself with ffmpeg (and the pinned whisper.cpp for the transcript), reads the render manifest the
renderer wrote beside it, requires the director's room approval that the plan was rendered from
(scripts/director_room.py) and an agent review of the finished cut bound to the file's SHA-256.
A failed rule fails the post. Nothing here is advice.

Rules (ids are the names in scripts/quality_rules.py, each with a replay test):
  video_spec                       1080x1920, video and audio streams, 3 to 180 s
  sound_loudness                   integrated loudness on target (film -16, Reels -15, +-1.5 LU),
                                   true peak at or under -0.5 dBTP
  music_from_frame_zero            music audible from the first half second (not on Pinterest)
  no_silent_gaps                   no dead air anywhere (Pinterest voice-only: no pause over 1.5 s)
  voice_clear_over_ducked_music    from the stems the mixer wrote: the voice sits 10 dB or more over
                                   the music while it speaks, and the music comes back up 6 dB or
                                   more between lines (sidechain ducking that works)
  no_stray_sounds                  no click or hit outside the voice that jumps 15 dB over its
                                   surroundings, unless the plan cued it
  every_video_voiced               speech covers a real share of the cut
  voice_reads_script               the FINAL MIX transcribed matches the script (90% of its words)
  pinterest_no_music               the Pinterest copy carries the voice and no music
  no_still_as_video                the picture changes through the cut, not one still with sound
  no_frozen_stretch                no frozen stretch over 1.5 s before the end card
  opening_moves                    the first half second moves
  frames_look_right                sampled frames are not black, blank or letterboxed
  director_room_before_render      the manifest names an approved plan and its exact hash
  characters_act_the_words         something moves at every planned beat's spoken word
  captions_on_the_voice            [T1] each caption comes up within 2 frames of its word as the
                                   voice stem sounds it, never by the aligner's clock
  cut_review_ship                  an agent watched the sampled frames and passed every
                                   watched rule (no slideshow feel, characters tied to the words,
                                   look, anatomy, readable pace) for THIS file
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

W, H = 1080, 1920
SR = 16000
# Numbers are the video playbook's (knowledge/shared/video/PLAYBOOK.md), rule ids in brackets.
LUFS_TARGET: dict[str, float] = {}   # [A1] a lane's own target; the manifest's lufs_target wins over it
LUFS_DEFAULT = -14.0                 # [A1] films and older files; deck_reel Reels declare -16 (December 18th, 2026)
LUFS_TOL = 1.0
PEAK_MAX = -1.0                      # [A1] true peak at or under -1 dBTP
START_WINDOW = 0.5
FADE_IN_MAX = 6 / 30                 # [A2] music in at frame 0, faded in over six frames at most
FIRST_WORD_MAX = 0.3                 # [H2] first spoken word by 0.3 s
START_FLOOR_DB = -36.0
SILENCE_DB = -50.0
SILENCE_MIN = 0.5
PIN_PAUSE_MAX = 1.5
PIN_LEAD_MAX = 1.0
VOICE_OVER_MUSIC_DB = 12.0           # [A3] voice 12 to 15 LU over the music
DUCK_DEPTH_DB = 6.0
STRAY_JUMP_DB = 15.0
STRAY_FLOOR_DB = -24.0
SPEECH_SHARE_MIN = 0.35
SCRIPT_ACCURACY_MIN = 0.90
VOICE_FLOOR_DB = 9.0                 # [A3] no 3 s window under 9
VOICE_WINDOW_S = 3.0
RESIDUAL_MAX_DB = -12.0
FREEZE_MAX = 1.0                     # [detector 4] frozen over 1 s fails
CAPTION_CPS_MAX = 20.0               # [T2]
CAPTION_LINES_MAX = 2                # [T2]
CAPTION_MIN_S = 0.5                  # [T2] at least 0.5 s per caption chunk
SAFE_X = (120, 900)                  # [T4] text inside x 120-900 (left edge to right edge)
SAFE_Y = (240, 1248)                 # [T4] and y 240-1248
CAPTION_PX = (60, 72)                # [T5] captions 60-72 px, any other text at least 48 px
CAPTION_FPS = 30
CAPTION_LEAD_FRAMES = 2              # [T1] a caption appears within 2 frames of its first word
# Where a word starts, from the voice stem itself (December 10th, 2026). whisper.cpp's word starts run
# early, so the day's first velocity post had 8 of 19 captions up 4 to 5 frames before their word and
# the check passed it, having nothing but the aligner to measure with. A word starts where the voice's
# level, in 10 ms windows every 5 ms, rises to within ONSET_BELOW_DB of its loud level (the 95th
# percentile window) and holds there ONSET_HOLD_S.
ONSET_HOP_S = 0.005
ONSET_BELOW_DB = 28.0
ONSET_FLOOR_DB = -45.0
ONSET_HOLD_S = 0.03
TEXT_PX_MIN = 48
MOTION_DIFF = 0.6          # mean absolute grey difference (0-255) that counts as motion
STILL_SHARE_MAX = 0.20     # share of half-second steps with no motion, end card excluded
OPEN_DIFF = 1.0
BEAT_WINDOW = (-0.25, 1.0)
BEAT_DIFF = 0.8
REVIEW_RULES = ("characters_act_the_words", "no_slideshow_feel", "frames_look_right",
                "look_not_flat", "humans_not_deformed", "reels_readable_pace", "illustrated_not_template")
SCORE_BAR = 85                       # [section 8] the judge's score, with zero hard fails
WATCH_FRAMES = 16


class Refused(SystemExit):
    pass


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def probe(path: Path) -> dict:
    out = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(path)])
    if out.returncode:
        raise Refused(f"video_gate: ffprobe could not read {path}")
    return json.loads(out.stdout)


def pcm(path: Path, rate: int = SR) -> np.ndarray:
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(rate),
                          "-f", "f32le", "-"], capture_output=True)
    if out.returncode:
        return np.zeros(0, dtype=np.float32)
    return np.frombuffer(out.stdout, dtype=np.float32)


def db(x: np.ndarray) -> float:
    return float(20 * math.log10(float(np.sqrt(np.mean(np.square(x)))) + 1e-9)) if x.size else -120.0


def frame_db(x: np.ndarray, rate: int = SR, win: float = 0.1) -> np.ndarray:
    n = max(1, int(rate * win))
    k = len(x) // n
    if k == 0:
        return np.array([-120.0])
    r = np.sqrt(np.mean(np.square(x[:k * n].reshape(k, n)), axis=1))
    return 20 * np.log10(r + 1e-9)


def loudness(path: Path) -> tuple[float, float]:
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true",
               "-f", "null", "-"]).stderr
    tail = err[err.rfind("Summary"):]
    i = re.search(r"I:\s*(-?[\d.]+|-inf)\s*LUFS", tail)
    p = re.search(r"Peak:\s*(-?[\d.]+|-inf)\s*dBFS", tail)
    lufs = float(i.group(1)) if i and i.group(1) != "-inf" else -120.0
    peak = float(p.group(1)) if p and p.group(1) != "-inf" else -120.0
    return lufs, peak


def grey_frames(path: Path, fps: float = 2.0, w: int = 108, h: int = 192) -> np.ndarray:
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={w}:{h},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(out.stdout, dtype=np.uint8)
    n = a.size // (w * h)
    return a[:n * w * h].reshape(n, h, w).astype(np.float32)


def fine_frames(path: Path, t0: float, t1: float, fps: int = 10, w: int = 108, h: int = 192) -> np.ndarray:
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t0):.3f}", "-t", f"{max(0.1, t1 - t0):.3f}",
                          "-i", str(path), "-vf", f"fps={fps},scale={w}:{h},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(out.stdout, dtype=np.uint8)
    n = a.size // (w * h)
    return a[:n * w * h].reshape(n, h, w).astype(np.float32)


def diffs(frames: np.ndarray) -> np.ndarray:
    if len(frames) < 2:
        return np.zeros(0)
    return np.mean(np.abs(np.diff(frames, axis=0)), axis=(1, 2))


def freezes(path: Path) -> list[tuple[float, float]]:
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:v",
               "-vf", "freezedetect=n=0.0015:d=0.8", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", err)]
    durs = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", err)]
    out = list(zip(starts, durs))
    if len(starts) > len(durs):   # a freeze running to the end of the file has no duration line
        out.append((starts[-1], -1.0))
    return out


# ---------------------------------------------------------------- transcript

def words(text: str) -> list[str]:
    """Letters only. Figures are dropped on both sides: a transcriber writes "40 million" for a
    voice that said "forty million", and the script check is about missing or wrong WORDS."""
    t = text.lower().replace("’", "'")
    t = re.sub(r"[\d,.$%]+", " ", t)
    return [w for w in re.findall(r"[a-z]+(?:'[a-z]+)?", t) if w not in NUMBER_WORDS]


NUMBER_WORDS = set("""zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen
fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred
thousand million billion trillion point percent dollars dollar and first second third fourth fifth sixth
seventh eighth ninth tenth""".split())


def accuracy(script: str, heard: str) -> float:
    """Share of the script's words found in the transcript, in order (longest common subsequence)."""
    a, b = words(script), words(heard)
    if not a:
        return 1.0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b):
            cur.append(prev[j] + 1 if x == y else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1] / len(a)


def whisper() -> tuple[str | None, str | None]:
    # December 11th, 2026: the routine's environment installs whisper.cpp and its model under
    # /opt/texas-dispatch-runtime, and this looked only under ~/aligner, so every velocity caption that
    # night was timed by a model of the voice rather than the aligner, and two judges failed T1 on it.
    runtime = Path(os.environ.get("DISPATCH_RUNTIME", "/opt/texas-dispatch-runtime"))
    model = os.environ.get("VIDEO_GATE_WHISPER_MODEL") or os.environ.get("DISPATCH_WHISPER_MODEL")
    if not model:
        cand = next((c for c in (Path.home() / "aligner" / "ggml-small.en.bin", runtime / "ggml-small.en.bin")
                     if c.is_file()), None)
        model = str(cand) if cand else None
    exe = shutil.which("whisper-cli") or next((str(p) for p in [Path.home() / "aligner" / "bin" / "whisper-cli",
                                               Path.home() / "aligner" / "whisper" / "build" / "bin" / "whisper-cli",
                                               runtime / "bin" / "whisper-cli"]
                                              if p.is_file()), None)
    return exe, model


PIECE_MIN_S, PIECE_MAX_S = 9.0, 16.0


def listen_pieces(x: np.ndarray, rate: int = SR) -> list[tuple[float, float]]:
    """The whole sound as back to back pieces, each cut at the quietest moment 9 to 16 s in. Nothing is
    left out and nothing is heard twice."""
    total, hop = len(x) / rate, int(rate * 0.25)
    out, at = [], 0.0
    while total - at > PIECE_MAX_S:
        a, b = int((at + PIECE_MIN_S) * rate), int((at + PIECE_MAX_S) * rate)
        cuts = range(a, b - hop, hop // 5)
        best = min(cuts, key=lambda i: float(np.mean(np.square(x[i:i + hop], dtype=np.float64))))
        cut = (best + hop / 2) / rate
        out.append((at, cut))
        at = cut
    return out + [(at, total)]


def heard_file(wav: Path, model: str) -> Path:
    """Where this exact mix's transcript is kept: named by the sound's own bytes, the model and the cut."""
    key = hashlib.sha256(f"{sha256(wav)} {Path(model).name} {PIECE_MIN_S} {PIECE_MAX_S}".encode()).hexdigest()
    return Path(__file__).resolve().parents[1] / "out" / "heard" / f"{key}.txt"


def transcribe(path: Path) -> str | None:
    exe, model = whisper()
    if not exe or not model or not Path(model).is_file():
        return None
    with tempfile.TemporaryDirectory(prefix="video_gate_") as d:
        wav = Path(d) / "mix.wav"
        if run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", str(wav)]).returncode:
            return None
        # The upload helper checks one file up to three times a platform. The December 26th edition's nineteen
        # listens to the same bytes ran past a two hour limit and stranded a claimed Bluesky post.
        kept = heard_file(wav, model)
        if kept.is_file():
            return kept.read_text(encoding="utf-8")
        # In pieces cut at pauses (December 27th, 2026): over a whole Reel whisper.cpp skipped 25 s of a clear
        # read thick with figures, twice, and read every skipped word when it was given that stretch alone.
        heard = []
        for k, (a, b) in enumerate(listen_pieces(pcm(wav))):
            part = Path(d) / f"part{k}.wav"
            if run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(wav), str(part)]).returncode:
                return None
            out = run([exe, "-m", model, "-f", str(part), "-nt", "-np", "-t", str(min(8, os.cpu_count() or 4))])
            if out.returncode:
                return None
            heard.append(out.stdout.strip())
        text = " ".join(heard)
        kept.parent.mkdir(parents=True, exist_ok=True)
        part = kept.with_name(f"{kept.name}.{os.getpid()}")
        part.write_text(text, encoding="utf-8")
        part.replace(kept)
        return text


# ---------------------------------------------------------------- the checks

def voice_level(x: np.ndarray, rate: int) -> tuple[np.ndarray, float]:
    """The voice's level in dB, a 10 ms window every ONSET_HOP_S, and the level speech crosses [T1]."""
    x = np.asarray(x, dtype=np.float64)
    x = x.mean(axis=1) if x.ndim == 2 else x
    hop, win = max(1, int(rate * ONSET_HOP_S)), max(1, int(rate * 0.01))
    n = max(0, (len(x) - win) // hop + 1)
    if n == 0:
        return np.full(1, -120.0), 0.0
    sq = np.concatenate([[0.0], np.cumsum(x * x)])
    idx = np.arange(n) * hop
    level = 10 * np.log10((sq[idx + win] - sq[idx]) / win + 1e-12)
    loud = level[level > -70]
    top = float(np.percentile(loud, 95)) if len(loud) else 0.0
    return level, max(ONSET_FLOOR_DB, top - ONSET_BELOW_DB)


def _voiced(level: np.ndarray, thr: float) -> np.ndarray:
    """True where the voice is at speech level and stays there ONSET_HOLD_S (a click is not a word)."""
    k = max(1, int(round(ONSET_HOLD_S / ONSET_HOP_S)))
    on = level > thr
    if len(on) < k:
        return np.zeros(len(on), dtype=bool)
    run = np.convolve(on.astype(np.int32), np.ones(k, dtype=np.int32), mode="valid") == k
    return np.concatenate([run, np.zeros(k - 1, dtype=bool)])


def onset_after(level: np.ndarray, thr: float, t: float, until: float) -> float | None:
    """The first time at or after `t`, and before `until`, that the voice starts speaking [T1]."""
    v = _voiced(level, thr)
    i0, i1 = max(0, int(math.ceil(t / ONSET_HOP_S - 1e-9))), min(len(v), int(until / ONSET_HOP_S) + 1)
    hit = np.flatnonzero(v[i0:i1])
    return (i0 + int(hit[0])) * ONSET_HOP_S if len(hit) else None


def speaking_at(level: np.ndarray, thr: float, t: float) -> bool:
    i = int(round(t / ONSET_HOP_S))
    return 0 <= i < len(level) and bool(level[i] > thr)


def word_onset(level: np.ndarray, thr: float, heard: float, before: float = 1 / CAPTION_FPS,
               reach: float = 0.2, after: float = 0.35) -> float:
    """Where a word the aligner placed at `heard` really starts in the voice [T1]. whisper.cpp's starts
    run early, so search from one frame before it for the energy rise: if the voice is silent there,
    the first rise; if it is still finishing the word before (it spoke through the 150 ms before), the
    rise after the first pause that opens within `reach`; if the voice rose inside those 150 ms, the
    search start. Never earlier than one frame before `heard`, never later than `after` past it, and `heard`
    itself when the voice shows no rise there (a word run straight on from the last one)."""
    a, until = max(0.0, heard - before), heard + after
    if not speaking_at(level, thr, a):
        got = onset_after(level, thr, a, until)
        return got if got is not None else heard
    i = int(round(a / ONSET_HOP_S))
    back = level[max(0, i - int(0.15 / ONSET_HOP_S)):i]
    if len(back) and (back <= thr).any():
        return a                     # the voice rose inside the last 150 ms: this word is already on
    quiet = np.flatnonzero(level[i:min(len(level), i + int(reach / ONSET_HOP_S) + 1)] <= thr)
    for q in quiet:
        got = onset_after(level, thr, (i + int(q)) * ONSET_HOP_S, until)
        if got is not None:
            return got
    return heard


def caption_cps(cue: dict) -> float:
    """T2's reading speed of one caption as the renderer paces it (deck_reel.page_cps): every
    character of the page, spaces included, a line break counting as the space it replaced, over the
    seconds it is up. Until December 10th, 2026 the break counted for nothing, one character short of
    what the pager measured."""
    secs = max(0.01, float(cue["end"]) - float(cue["start"]))
    return len(" ".join(str(cue.get("text", "")).split("\n"))) / secs


def caption_faults(caps: list) -> list:
    """[T2 T5] for each caption cue: reading speed, the 0.5 s floor, two lines, type size. Until
    December 10th, 2026 the floor went unchecked, and that day's third velocity post showed "jobs."
    for 0.43 s."""
    bad = []
    for c in caps:
        cps = caption_cps(c)
        nlines = int(c.get("lines", str(c.get("text", "")).count("\n") + 1))
        if cps > CAPTION_CPS_MAX:
            bad.append(f"{c.get('text', '')[:24]!r} at {cps:.0f} characters a second")
        up = float(c["end"]) - float(c["start"])
        if up < CAPTION_MIN_S - 1e-6:
            bad.append(f"{c.get('text', '')[:24]!r} is up {up:.2f} s, under the {CAPTION_MIN_S} s floor")
        if nlines > CAPTION_LINES_MAX:
            bad.append(f"{c.get('text', '')[:24]!r} runs {nlines} lines")
        if not CAPTION_PX[0] <= float(c.get("px", 0)) <= CAPTION_PX[1]:
            bad.append(f"{c.get('text', '')[:24]!r} is set at {c.get('px')} px")
    return bad


def caption_timing(caps: list, voice: np.ndarray, rate: int, fps: int = CAPTION_FPS) -> tuple[list, list]:
    """[T1] measured on the voice stem, never on the aligner: every caption that comes up in silence
    must be within CAPTION_LEAD_FRAMES of the voice starting, and wherever the voice starts after a
    pause a caption must be up within CAPTION_LEAD_FRAMES. Returns (problems, offsets) where offsets
    are (start, onset, seconds early) for each caption that comes up in silence."""
    level, thr = voice_level(voice, rate)
    slack = CAPTION_LEAD_FRAMES / fps + ONSET_HOP_S
    bad, offsets = [], []
    spans = sorted((float(c["start"]), float(c["end"]), str(c.get("text", "")).replace("\n", " ")) for c in caps)
    for s, _, text in spans:
        if speaking_at(level, thr, s):
            continue
        on = onset_after(level, thr, s, s + 1.5)
        if on is None:
            bad.append(f"{text[:24]!r} comes up at {s:.2f}s with no word under it")
            continue
        offsets.append((round(s, 2), round(on, 3), round(on - s, 3)))
        if on - s > slack:
            bad.append(f"{text[:24]!r} comes up at {s:.2f}s, {(on - s) * fps:.1f} frames before its word at {on:.2f}s")
    v = _voiced(level, thr)
    gap = int(0.1 / ONSET_HOP_S)
    for i in np.flatnonzero(v[1:] & ~v[:-1]) + 1:
        if i < gap or (level[i - gap:i] > thr).any():
            continue                 # not a start after a pause
        t = i * ONSET_HOP_S
        if not any(a <= t + slack and b > t + slack for a, b, _ in spans):
            late = min((a for a, _, _ in spans if a > t), default=None)
            bad.append(f"the voice starts at {t:.2f}s with no caption up" +
                       (f" until {late:.2f}s, {(late - t) * fps:.1f} frames late" if late is not None else ""))
    return bad, offsets


def manifest_for(video: Path) -> dict | None:
    p = video.with_name(video.name + ".render.json")
    return json.loads(p.read_text()) if p.is_file() else None


def review_for(video: Path) -> dict | None:
    """The judge's review of this file. A copy that is byte for byte a reviewed sibling (the Facebook
    copy is the Reel itself, December 24th, 2026: post 1 was refused on Facebook only for want of a
    review file named after it) is the cut the judge watched, so a sibling review whose video_sha256
    is this file's hash counts. Any other file still has no review."""
    p = video.with_name(video.name + ".review.json")
    if p.is_file():
        return json.loads(p.read_text())
    sibs = sorted(video.parent.glob("*.review.json"))
    if not sibs or not video.is_file():
        return None
    digest = hashlib.sha256(video.read_bytes()).hexdigest()
    for s in sibs:
        try:
            r = json.loads(s.read_text())
        except (OSError, ValueError):
            continue
        if isinstance(r, dict) and r.get("video_sha256") == digest:
            return r
    return None


def spans_mask(spans: list, n: int, step: float) -> np.ndarray:
    m = np.zeros(n, dtype=bool)
    for a, b in spans or []:
        m[max(0, int(a / step)):min(n, int(math.ceil(b / step)))] = True
    return m


def voice_only_proof(audio: np.ndarray, stems: dict, voice_spans: list, step: float) -> dict:
    """For a copy with no music (Pinterest): how far the mix strays from its own stems, and the voice's
    lowest 3 s margin over everything else in the mix, measured as the main cut's stems are. Empty
    when the voice stem is missing or too short to measure, so the transcript fallback stays closed."""
    sv, sx = stems.get("voice"), stems.get("sfx")
    if not (sv and Path(sv).is_file()):
        return {}
    parts = [pcm(Path(sv))] + ([pcm(Path(sx))] if sx and Path(sx).is_file() else [])
    n = min([len(audio)] + [len(p) for p in parts])
    if n <= SR:
        return {}
    X = np.stack([p[:n] for p in parts], axis=1).astype(np.float64)
    coef, *_ = np.linalg.lstsq(X, audio[:n].astype(np.float64), rcond=None)
    out = {"mix_residual_db": round(db(audio[:n] - (X @ coef).astype(np.float32)) - db(audio[:n]), 1)}
    v = (parts[0][:n] * coef[0]).astype(np.float32)
    vdb, odb = frame_db(v), frame_db(audio[:n] - v)
    k = min(len(vdb), len(odb))
    speaking = (vdb[:k] > -40) & spans_mask(voice_spans, k, step)
    if speaking.sum() < 5:
        return out
    margin = vdb[:k] - odb[:k]
    win = int(VOICE_WINDOW_S / step)
    wins = [float(np.median(margin[i:i + win][speaking[i:i + win]]))
            for i in range(0, k, win // 2) if speaking[i:i + win].sum() >= win // 3]
    out["voice_floor_db"] = round(min(wins) if wins else float(np.median(margin[speaking])), 1)
    return out


def check(video: Path, kind: str = "main", manifest: dict | None = None, review: dict | None = None,
          plan_check=None, transcript: str | None = None, skip_transcript: bool = False) -> dict:
    """Return {"ok", "problems": [(rule, why)], "facts", "sha256"} for one video file."""
    video = Path(video)
    problems: list[tuple[str, str]] = []
    facts: dict = {}
    if not video.is_file():
        return {"ok": False, "problems": [("video_spec", f"{video} is missing")], "facts": {}, "sha256": None}
    digest = sha256(video)
    m = manifest if manifest is not None else manifest_for(video)
    lane = (m or {}).get("lane", "reel")
    try:
        meta = probe(video)
    except Refused as e:
        return {"ok": False, "problems": [("video_spec", str(e))], "facts": {}, "sha256": digest}
    vs = [s for s in meta["streams"] if s["codec_type"] == "video"]
    aus = [s for s in meta["streams"] if s["codec_type"] == "audio"]
    dur = float(meta["format"].get("duration", 0))
    facts.update(seconds=round(dur, 2), lane=lane, kind=kind)
    if not vs or (vs[0]["width"], vs[0]["height"]) != (W, H):
        problems.append(("video_spec", f"picture is {vs[0]['width']}x{vs[0]['height']}, not {W}x{H}" if vs
                         else "no video stream"))
    if not aus:
        problems.append(("video_spec", "no audio track"))
    if not 3 <= dur <= 180:
        problems.append(("video_spec", f"runs {dur:.1f} s"))

    # ---- sound
    audio = pcm(video) if aus else np.zeros(0, dtype=np.float32)
    end_card = dur
    if (m or {}).get("end_card_start") is not None and float(m["end_card_start"]) < dur - 0.1:
        problems.append(("no_outro_card", f"an outro card runs from {float(m['end_card_start']):.1f}s: "
                                          "the film ends on its payoff line"))
    voice_spans = (m or {}).get("voice_spans") or []
    if aus:
        lufs, peak = loudness(video)
        declared = (m or {}).get("lufs_target")
        target = float(declared) if declared is not None else LUFS_TARGET.get(lane, LUFS_DEFAULT)
        facts.update(lufs=round(lufs, 1), true_peak=round(peak, 1), lufs_target=target)
        if abs(lufs - target) > LUFS_TOL:
            problems.append(("sound_loudness", f"{lufs:.1f} LUFS, target {target:.0f} +-{LUFS_TOL}"))
        if peak > PEAK_MAX:
            problems.append(("sound_loudness", f"true peak {peak:.1f} dBTP, over {PEAK_MAX}"))
        # T, December 17th, 2026: "the music is so loud... it's like over the voice". A file that declares its
        # target was mixed by deck_reel, which keeps its stems; mix_check listens to the finished file against
        # them, so a mix where the music climbs over the voice is held before it posts, not after.
        # T, December 17th, 2026: real, publicly usable tracks with the attribution drawn into the video, never
        # generated music. Enforced from December 19th, 2026 on every file deck_reel.py made (velocity, deck,
        # roundup); a velocity Reel must also show its credit on screen over its last seconds.
        if declared is not None and kind != "pinterest" and m.get("music_source") is not None:
            if m.get("music_source") == "lyria":
                problems.append(("real_track_only", "the music is a generated beat, not a real publicly usable track"))
            if m.get("mix_style") == "velocity" and not (m.get("credit_on_screen_s") or 0) >= 1.5:
                problems.append(("music_credit_drawn", "the velocity Reel does not draw its music credit on screen "
                                                       f"(credit_on_screen_s {m.get('credit_on_screen_s')})"))
        if declared is not None and kind != "pinterest":
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            import mix_check
            heard = mix_check.measure(video, target, style=(m or {}).get("mix_style"))
            facts["finished_mix"] = heard["measures"]
            for why in heard["problems"]:
                if not why.startswith("loudness"):
                    problems.append(("voice_on_top_in_the_finished_file", why))
        fd = frame_db(audio)
        step = 0.1
        start_db = db(audio[int(FADE_IN_MAX * SR): int(START_WINDOW * SR)])
        facts["start_db"] = round(start_db, 1)
        if kind != "pinterest" and start_db < START_FLOOR_DB:
            problems.append(("music_from_frame_zero", f"{FADE_IN_MAX:.2f} to {START_WINDOW} s sits at "
                                                      f"{start_db:.0f} dBFS, so the music is not in from frame 0"))
        if voice_spans:
            first = min(a for a, _ in voice_spans)
            facts["first_word_s"] = round(first, 2)
            if first > FIRST_WORD_MAX:
                problems.append(("first_word_by_0_3s", f"the first word lands at {first:.2f}s, "
                                                       f"the hook needs it by {FIRST_WORD_MAX}s"))
        # dead air
        quiet = fd < SILENCE_DB
        runs, t = [], None
        for i, q in enumerate(list(quiet) + [False]):
            if q and t is None:
                t = i
            elif not q and t is not None:
                runs.append((t * step, i * step))
                t = None
        runs = [(a, b) for a, b in runs if b < dur - 0.7]   # a fade to nothing at the very end is fine
        if kind == "pinterest":
            lead = [r for r in runs if r[0] == 0.0]
            if lead and lead[0][1] > PIN_LEAD_MAX:
                problems.append(("no_silent_gaps", f"{lead[0][1]:.1f} s of silence before the voice"))
            long = [r for r in runs if r[0] > 0 and r[1] - r[0] > PIN_PAUSE_MAX and r[0] < end_card]
            if long:
                problems.append(("no_silent_gaps", "pauses over %.1f s at %s" % (
                    PIN_PAUSE_MAX, ", ".join(f"{a:.1f}s" for a, _ in long[:4]))))
        else:
            dead = [r for r in runs if r[1] - r[0] >= SILENCE_MIN]
            if dead:
                problems.append(("no_silent_gaps", "dead air at " + ", ".join(f"{a:.1f}-{b:.1f}s" for a, b in dead[:4])))
        # speech share
        if voice_spans:
            spoken = sum(b - a for a, b in voice_spans)
            facts["speech_share"] = round(spoken / max(dur, 0.1), 2)
            if spoken / max(dur, 0.1) < SPEECH_SHARE_MIN:
                problems.append(("every_video_voiced", f"the voice covers {spoken / dur:.0%} of the cut"))
        else:
            problems.append(("every_video_voiced", "the render manifest lists no voice, so the cut is unvoiced"))
        # stems: voice over ducked music
        stems = (m or {}).get("stems") or {}
        if kind == "pinterest":
            if (m or {}).get("music", "none") != "none" or stems.get("music"):
                problems.append(("pinterest_no_music", "the Pinterest copy carries music"))
            else:
                # A voice-only copy is proven from its parts the way the main cut is: its stems (the
                # voice, and the sound effects when the renderer kept them apart) rebuild the mix, and
                # the voice clears everything else in it. The transcript fallback below reads these.
                facts.update(voice_only_proof(audio, stems, voice_spans, step))
        else:
            sv, sm = stems.get("voice"), stems.get("music")
            if not (sv and sm and Path(sv).is_file() and Path(sm).is_file()):
                problems.append(("voice_clear_over_ducked_music",
                                 "the mixer left no voice and music stems, so the mix cannot be measured"))
            else:
                v, mu = pcm(Path(sv)), pcm(Path(sm))
                n = min(len(v), len(mu))
                vdb, mdb = frame_db(v[:n]), frame_db(mu[:n])
                k = min(len(vdb), len(mdb))
                vdb, mdb = vdb[:k], mdb[:k]
                speaking = (vdb > -40) & spans_mask(voice_spans, k, step)
                between = ~spans_mask([(a - 0.4, b + 0.4) for a, b in voice_spans], k, step)
                between &= np.arange(k) * step < end_card
                # The last 2 s hold the track's own ending, which A9 requires to decay (December 11th, 2026:
                # a velocity film with tight line gaps had no between-line music but that decay, and its
                # duck read as -2 dB). The duck is judged on the music between lines, not on the ending.
                between &= np.arange(k) * step < min(end_card, dur) - 2.0
                between &= np.arange(k) * step > 0.3
                if speaking.sum() >= 5:
                    margin = float(np.median(vdb[speaking] - mdb[speaking]))
                    facts["voice_over_music_db"] = round(margin, 1)
                    win = int(VOICE_WINDOW_S / step)
                    wins = [float(np.median((vdb - mdb)[i:i + win][speaking[i:i + win]]))
                            for i in range(0, k, win // 2) if speaking[i:i + win].sum() >= win // 3]
                    floor = min(wins) if wins else margin
                    facts["voice_floor_db"] = round(floor, 1)
                    if floor < VOICE_FLOOR_DB:
                        problems.append(("voice_clear_over_ducked_music",
                                         f"in one {VOICE_WINDOW_S:.0f} s stretch the voice sits only {floor:.1f} dB "
                                         "over the music"))
                    # The designed effects ride their own stem (scripts/sfx.py, December 11th, 2026), so the
                    # mix is rebuilt from voice, music and effects, and an effect is never a stray sound.
                    sx = stems.get("sfx")
                    fx = pcm(Path(sx)) if sx and Path(sx).is_file() else None
                    n2 = min([len(audio), len(v), len(mu)] + ([len(fx)] if fx is not None else []))
                    if n2 > SR:
                        cols = [v[:n2], mu[:n2]] + ([fx[:n2]] if fx is not None else [])
                        X = np.stack(cols, axis=1).astype(np.float64)
                        coef, *_ = np.linalg.lstsq(X, audio[:n2].astype(np.float64), rcond=None)
                        res = audio[:n2] - (X @ coef).astype(np.float32)
                        rdb = db(res) - db(audio[:n2])
                        facts["mix_residual_db"] = round(rdb, 1)
                        if rdb > RESIDUAL_MAX_DB:
                            problems.append(("no_stray_sounds", f"the mix holds sound that is in neither stem "
                                                                f"({rdb:.0f} dB under the mix)"))
                    if margin < VOICE_OVER_MUSIC_DB:
                        problems.append(("voice_clear_over_ducked_music",
                                         f"the voice sits only {margin:.1f} dB over the music while it speaks"))
                    if between.sum() >= 5:
                        depth = float(np.median(mdb[between]) - np.median(mdb[speaking]))
                        facts["duck_depth_db"] = round(depth, 1)
                        if depth < DUCK_DEPTH_DB:
                            problems.append(("voice_clear_over_ducked_music",
                                             f"the music only comes up {depth:.1f} dB between lines, so it is "
                                             "not ducked under the voice"))
                    if float(np.median(mdb[: int(START_WINDOW / step)])) < -45:
                        problems.append(("music_from_frame_zero", "the music stem is silent at the start"))
                else:
                    problems.append(("voice_clear_over_ducked_music", "the voice stem has no speech in the voice spans"))
        # stray sounds: short jumps over the surroundings outside speech and outside planned cues
        cues = [c for c in (m or {}).get("sfx_cues", [])]
        fine = frame_db(audio, win=0.025)
        k2 = len(fine)
        guard = spans_mask([(a - 0.15, b + 0.15) for a, b in voice_spans] +
                           [(c - 0.3, c + 0.8) for c in cues] + [(end_card - 0.5, dur)] + [(0, 0.3)], k2, 0.025)
        strays = []
        ctx = int(2.0 / 0.025)
        # The surroundings of a spot between lines are the bed it sits in, not the voice around it:
        # judged against speech, a click 15 dB over the music could never be heard by this check.
        bed = ~spans_mask([(a - 0.15, b + 0.15) for a, b in voice_spans], k2, 0.025)
        for i in np.where(~guard)[0]:
            lo, hi = max(0, i - ctx), min(k2, i + ctx)
            around = fine[lo:hi][bed[lo:hi]]
            med = float(np.median(around if around.size else fine[lo:hi]))
            if fine[i] > max(STRAY_FLOOR_DB, med + STRAY_JUMP_DB):
                strays.append(i * 0.025)
        if strays:
            problems.append(("no_stray_sounds", "unplanned hits at " + ", ".join(f"{t:.2f}s" for t in strays[:5])))
        # transcript of the final mix
        script = (m or {}).get("script")
        if script and not skip_transcript:
            heard = transcript if transcript is not None else transcribe(video)
            take = (m or {}).get("take") or {}
            sv = ((m or {}).get("stems") or {}).get("voice")
            if heard is None and take.get("transcript") and sv and Path(sv).is_file() \
                    and take.get("voice_sha256") == sha256(Path(sv)) and facts.get("voice_floor_db", -99) >= VOICE_FLOOR_DB \
                    and facts.get("mix_residual_db", 0) <= RESIDUAL_MAX_DB:
                # No transcriber on this machine. The mix is then proven from its parts: the voice in
                # it is byte for byte the take the aligner transcribed, the stems rebuild the mix to
                # within RESIDUAL_MAX_DB, and the voice clears the music by VOICE_FLOOR_DB in nine
                # speech windows out of ten. A voice-only copy (Pinterest) is held to the same three,
                # its floor measured over everything in the mix that is not the voice
                # (voice_only_proof). The report says which path was taken.
                acc = accuracy(script, take["transcript"])
                facts.update(script_accuracy=round(acc, 3), script_check="take transcript, mix proven from stems")
                if acc < SCRIPT_ACCURACY_MIN:
                    problems.append(("voice_reads_script", f"the take transcribes to {acc:.0%} of the script's words"))
            elif heard is None:
                problems.append(("voice_reads_script", "no transcriber here (whisper.cpp and its pinned model), "
                                                       "so nobody listened to the mix"))
            else:
                facts["script_check"] = "final mix transcribed"
                acc = accuracy(script, heard)
                facts["script_accuracy"] = round(acc, 3)
                facts["transcript"] = heard[:2000]
                if acc < SCRIPT_ACCURACY_MIN:
                    problems.append(("voice_reads_script", f"the mix transcribes to {acc:.0%} of the script's words"))
        elif not script:
            problems.append(("voice_reads_script", "the render manifest carries no script to check the mix against"))

    # ---- picture
    g = grey_frames(video)
    d = diffs(g)
    if len(d):
        body = d[: max(1, int(end_card * 2))]
        still_share = float(np.mean(body < MOTION_DIFF)) if len(body) else 1.0
        facts.update(still_share=round(still_share, 2), motion_mean=round(float(np.mean(body)), 2))
        if float(np.max(d)) < MOTION_DIFF * 2 or float(np.mean(body)) < MOTION_DIFF:
            problems.append(("no_still_as_video", "the picture barely changes: one still with sound on it"))
        elif still_share > STILL_SHARE_MAX:
            problems.append(("no_still_as_video", f"{still_share:.0%} of the cut holds still"))
    for t0, du in freezes(video):
        end = dur if du < 0 else t0 + du
        if t0 < end_card - 0.2 and min(end, end_card) - t0 > FREEZE_MAX:
            problems.append(("no_frozen_stretch", f"frozen {min(end, end_card) - t0:.1f} s from {t0:.1f}s"))
    op = fine_frames(video, 0, 0.6)
    if len(op) >= 2:
        moved = float(np.max(np.mean(np.abs(op - op[0]), axis=(1, 2))))
        facts["open_motion"] = round(moved, 2)
        if moved < OPEN_DIFF:
            problems.append(("opening_moves", "the first half second does not move"))
    if len(g):
        idx = np.linspace(0, len(g) - 1, min(len(g), 12)).astype(int)
        bad = []
        for i in idx:
            f = g[i]
            if f.mean() < 14 or f.std() < 8:
                bad.append(f"{i / 2:.1f}s blank or black")
            top, bot, mid = f[: int(0.05 * len(f))], f[-int(0.05 * len(f)):], f[len(f) // 3: 2 * len(f) // 3]
            if top.mean() < 6 and bot.mean() < 6 and top.std() < 2 and bot.std() < 2 and mid.mean() > 30:
                bad.append(f"{i / 2:.1f}s letterboxed")
        if bad:
            problems.append(("frames_look_right", "; ".join(bad[:4])))

    # ---- captions and on-screen text, from the boxes the renderer drew [T2 T4 T5]
    if m is not None:
        caps = m.get("captions")
        if not caps:
            problems.append(("captions_readable", "the render manifest lists no captions"))
        bad = caption_faults(caps or [])
        # A caption read too fast or held too briefly (T2 pace) never holds a cut released at the cut cap
        # (owner, December 24th, 2026: "It's really stupid to stop the whole run on a caption"): the voice
        # of December 23rd's deck Reel read one cue at 23 characters a second, no split brought it under
        # 20, and the Reel would have missed its night. It is reported in the facts; the safe area, the
        # type size and the two lines still hold every cut.
        pace = [b for b in bad if "characters a second" in b or "s floor" in b]
        if pace and released_at_cut_cap(review if review is not None else review_for(video)):
            facts["caption_pace_released_at_cut_cap"] = pace[:6]
            bad = [b for b in bad if b not in pace]
        for t in (caps or []) + (m.get("text") or []):
            x, y, w, h = (float(t.get(k, -1)) for k in ("x", "y", "w", "h"))
            if x < SAFE_X[0] or x + w > SAFE_X[1] or y < SAFE_Y[0] or y + h > SAFE_Y[1]:
                bad.append(f"{str(t.get('text', 'text'))[:24]!r} sits outside the safe area")
            if float(t.get("px", 0)) < TEXT_PX_MIN:
                bad.append(f"{str(t.get('text', 'text'))[:24]!r} is under {TEXT_PX_MIN} px")
        if bad:
            problems.append(("captions_readable", "; ".join(bad[:5])))
        sv = ((m or {}).get("stems") or {}).get("voice")
        if caps and sv and Path(sv).is_file():
            late, offsets = caption_timing(caps, pcm(Path(sv)), SR)
            facts.update(caption_lead_frames=max((o * CAPTION_FPS for *_, o in offsets), default=0.0))
            if late:
                problems.append(("captions_on_the_voice", "; ".join(late[:6])))
        elif caps:
            problems.append(("captions_on_the_voice", "the manifest names no voice stem, so no caption "
                                                      "can be timed against the voice"))

    # ---- the plan the cut came from, and the beats acted on the word
    if not m:
        problems.append(("director_room_before_render", "no render manifest beside the file, so no approved plan"))
    else:
        if plan_check is None:
            try:
                import director_room
                plan_check = director_room.approved
            except ImportError:
                plan_check = None
        plan_path = m.get("plan")
        if not plan_path or not Path(plan_path).is_file():
            problems.append(("director_room_before_render", "the manifest names no plan file"))
        elif plan_check is None:
            problems.append(("director_room_before_render", "director_room.py is not importable here"))
        else:
            ok, why, plan_sha = plan_check(Path(plan_path))
            if not ok:
                problems.append(("director_room_before_render", why))
            elif plan_sha != m.get("plan_sha256"):
                problems.append(("director_room_before_render", "the cut was rendered from another version of the plan"))
        flat = []
        for b in m.get("beats", []):
            at = float(b["at_s"])
            ff = fine_frames(video, at + BEAT_WINDOW[0], at + BEAT_WINDOW[1])
            mv = float(np.max(diffs(ff))) if len(ff) > 1 else 0.0
            if mv < BEAT_DIFF:
                flat.append(f"{b.get('id', '?')} at {at:.1f}s")
        if not m.get("beats"):
            problems.append(("characters_act_the_words", "the manifest lists no beats tied to spoken words"))
        elif flat:
            problems.append(("characters_act_the_words", "nothing moves on the planned word for " + ", ".join(flat[:5])))

    # ---- the agent who watched it
    r = review if review is not None else review_for(video)
    if r is None:
        problems.append(("cut_review_ship", "no reviewer has watched this cut"))
    else:
        if r.get("video_sha256") != digest:
            problems.append(("cut_review_ship", "the review is of another file"))
        bar, rules = SCORE_BAR, REVIEW_RULES
        capped = released_at_cap(m)
        cut_cap = released_at_cut_cap(r)
        if cut_cap:
            # THE LAST CUT ROUND SHIPS ITS BEST CUT (owner, December 9th and 10th, 2026: review is a backup,
            # hard-capped, and by the last round the best cut ships, with no hold, skip or exit path). On
            # December 17th, 2026 the deck Reel was built, voiced and scored, refused here, and never posted.
            # A review at the cut cap is the reviewer's final round on the best cut: no score bar and no
            # ship verdict, and it still blocks a wrong fact, a real likeness or brand mark, and a deformed,
            # torn or blurred face, which are fixed, never shipped.
            facts["released_at_cut_cap"] = True
            blocking = [h for h in r.get("hard_fails") or [] if cut_cap_blocks(h)]
            if blocking:
                problems.append(("cut_review_ship", "at the cut cap the judge still found "
                                 + ", ".join(map(str, blocking[:6])) + ": fix it, never ship it"))
            items = r.get("items", {})
            missing = [k for k in CUT_CAP_RULES if not (isinstance(items.get(k), dict) and items[k].get("yes") is True
                                                        and len(str(items[k].get("evidence", ""))) >= 20)]
            if missing:
                problems.append(("cut_review_ship", "the judge did not say yes, with evidence, to " + ", ".join(missing)))
        elif capped is not None:
            # THE ROOM'S RELEASE IS THE CUT'S BAR (December 11th, 2026). A velocity room ends at its cap and
            # releases its best round with every hard fail fixed; holding that film's cut to 85 here refused
            # at upload what the room had released, a failure exit with no next step. The cut is held to the
            # released round's own score, still with no hard fail, and anatomy and the look of the frames
            # are still required; the other watched rules are reported in the review.
            bar, rules = min(SCORE_BAR, capped), CAPPED_REVIEW_RULES
        if not cut_cap:
            if r.get("verdict") != "ship":
                problems.append(("cut_review_ship", f"the judge said {r.get('verdict')!r}"))
            if not isinstance(r.get("score"), (int, float)) or r["score"] < bar:
                problems.append(("cut_review_ship", f"the judge scored the cut {r.get('score')}, under {bar}"))
            if r.get("hard_fails"):
                problems.append(("cut_review_ship", "the judge found hard fails: " + ", ".join(map(str, r["hard_fails"][:6]))))
            items = r.get("items", {})
            missing = [k for k in rules if not (isinstance(items.get(k), dict) and items[k].get("yes") is True
                                                and len(str(items[k].get("evidence", ""))) >= 20)]
            if missing:
                problems.append(("cut_review_ship", "the judge did not say yes, with evidence, to " + ", ".join(missing)))
        if m and r.get("plan_sha256") != m.get("plan_sha256"):
            problems.append(("cut_review_ship", "the review was against another plan"))
        if len(r.get("frames_seen", [])) < WATCH_FRAMES // 2:
            problems.append(("cut_review_ship", "the reviewer looked at too few frames"))
    return {"ok": not problems, "problems": problems, "facts": facts, "sha256": digest}


CAPPED_REVIEW_RULES = ("humans_not_deformed", "frames_look_right")
CUT_CAP_ROUND = 2                      # the reviewer's last round on a cut (the deck Reel, a velocity Reel)
CUT_CAP_RULES = ("humans_not_deformed",)
CUT_CAP_BLOCKS = ("wrong_fact", "fact", "likeness", "brand_mark", "face", "deformed", "anatomy")


def cut_cap_blocks(hard_fail) -> bool:
    """A hard fail that holds a cut even at the cut cap: a wrong fact, a real likeness or brand mark, a face."""
    h = str(hard_fail).lower()
    return any(k in h for k in CUT_CAP_BLOCKS)


def released_at_cut_cap(review: dict | None) -> bool:
    """The review is the reviewer's last round, releasing the best cut: `"released": "cut_cap"` at round two
    or later, with every earlier round recorded (its file's SHA-256 and score) so the cap is the record's."""
    if not isinstance(review, dict) or review.get("released") != "cut_cap":
        return False
    k = review.get("round")
    earlier = review.get("earlier_rounds") or []
    return (isinstance(k, int) and k >= CUT_CAP_ROUND and len(earlier) >= k - 1
            and all(isinstance(e, dict) and e.get("video_sha256") and isinstance(e.get("score"), (int, float))
                    for e in earlier))


def released_at_cap(manifest: dict | None) -> float | None:
    """The released round's score when the cut's sealed plan was released at the room's cap, else None."""
    plan_path = (manifest or {}).get("plan")
    if not plan_path or not Path(plan_path).is_file():
        return None
    try:
        plan = json.loads(Path(plan_path).read_text())
    except ValueError:
        return None
    room = plan.get("room") or {}
    if (room.get("approval") or {}).get("release") != "round_cap":
        return None
    rounds = room.get("rounds") or []
    k = (rounds[-1].get("moderator") or {}).get("released_round") if rounds else None
    if not isinstance(k, int) or not 1 <= k <= len(rounds):
        return None
    score = (rounds[k - 1].get("judge") or {}).get("score")
    return float(score) if isinstance(score, (int, float)) else None


def watch_frames(video: Path, out_dir: Path, manifest: dict | None = None, n: int = WATCH_FRAMES) -> list[str]:
    """Frames for the reviewer: every planned beat's moment plus evenly spaced ones, and a sheet.

    Each frame is 720 by 1280 (December 17th, 2026): at 360 by 640 a drawn eye is two or three pixels and a
    blurred or torn face cannot be seen, which is how one reached LinkedIn. The sheet stays at 360 a cell."""
    from PIL import Image
    out_dir.mkdir(parents=True, exist_ok=True)
    dur = float(probe(video)["format"]["duration"])
    times = sorted({round(float(b["at_s"]) + 0.4, 2) for b in (manifest or {}).get("beats", [])} |
                   {round(dur * (i + 0.5) / n, 2) for i in range(n)})
    paths = []
    for t in times:
        p = out_dir / f"t{t:06.2f}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", "scale=720:1280", str(p)])
        if p.is_file():
            paths.append(str(p))
    cols = 6
    rows = math.ceil(len(paths) / cols)
    sheet = Image.new("RGB", (cols * 360, rows * 640), "black")
    for i, p in enumerate(paths):
        sheet.paste(Image.open(p).resize((360, 640)), ((i % cols) * 360, (i // cols) * 640))
    sheet.save(out_dir / "sheet.jpg", quality=80)
    return paths


def write_report(video: Path, res: dict) -> Path:
    p = video.with_name(video.name + ".gate.json")
    p.write_text(json.dumps({**res, "problems": [list(x) for x in res["problems"]]}, indent=1))
    return p


def require(video: Path, kind: str = "main") -> dict:
    """Refuse the post unless this exact file passes. Called by both Upload-Post helpers and by
    /mnt/project-files/tools/caption_guard.py for every video."""
    res = check(Path(video), kind)
    write_report(Path(video), res)
    if not res["ok"]:
        raise Refused("video_gate: refused " + Path(video).name + ": " +
                      "; ".join(f"[{k}] {w}" for k, w in res["problems"][:8]))
    return res


def kind_for(platform: str | None) -> str:
    return "pinterest" if (platform or "").lower() == "pinterest" else "main"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("video", type=Path)
    c.add_argument("--kind", choices=["main", "pinterest"], default="main")
    c.add_argument("--no-transcript", action="store_true")
    w = sub.add_parser("frames", help="write the reviewer's frames and contact sheet")
    w.add_argument("video", type=Path)
    w.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "frames":
        paths = watch_frames(a.video, a.out or a.video.with_name(a.video.name + ".frames"), manifest_for(a.video))
        print(json.dumps({"frames": paths, "sheet": str(Path(paths[0]).parent / "sheet.jpg") if paths else None}))
        return 0
    res = check(a.video, a.kind, skip_transcript=a.no_transcript)
    write_report(a.video, res)
    print(json.dumps({"ok": res["ok"], "problems": res["problems"], "facts": {k: v for k, v in res["facts"].items()
                                                                              if k != "transcript"}}, indent=1))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
