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
LUFS_TARGET: dict[str, float] = {}   # [A1] every lane -14 LUFS integrated
LUFS_DEFAULT = -14.0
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
SAFE_X = (120, 900)                  # [T4] text inside x 120-900 (left edge to right edge)
SAFE_Y = (240, 1248)                 # [T4] and y 240-1248
CAPTION_PX = (60, 72)                # [T5] captions 60-72 px, any other text at least 48 px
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
    model = os.environ.get("VIDEO_GATE_WHISPER_MODEL") or os.environ.get("DISPATCH_WHISPER_MODEL")
    if not model:
        cand = Path.home() / "aligner" / "ggml-small.en.bin"
        model = str(cand) if cand.is_file() else None
    exe = shutil.which("whisper-cli") or next((str(p) for p in [Path.home() / "aligner" / "bin" / "whisper-cli",
                                               Path.home() / "aligner" / "whisper" / "build" / "bin" / "whisper-cli"]
                                              if p.is_file()), None)
    return exe, model


def transcribe(path: Path) -> str | None:
    exe, model = whisper()
    if not exe or not model or not Path(model).is_file():
        return None
    with tempfile.TemporaryDirectory(prefix="video_gate_") as d:
        wav = Path(d) / "mix.wav"
        if run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", str(wav)]).returncode:
            return None
        out = run([exe, "-m", model, "-f", str(wav), "-nt", "-np", "-t", str(min(8, os.cpu_count() or 4))])
        if out.returncode:
            return None
        return out.stdout.strip()


# ---------------------------------------------------------------- the checks

def manifest_for(video: Path) -> dict | None:
    p = video.with_name(video.name + ".render.json")
    return json.loads(p.read_text()) if p.is_file() else None


def review_for(video: Path) -> dict | None:
    p = video.with_name(video.name + ".review.json")
    return json.loads(p.read_text()) if p.is_file() else None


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
        target = LUFS_TARGET.get(lane, LUFS_DEFAULT)
        facts.update(lufs=round(lufs, 1), true_peak=round(peak, 1), lufs_target=target)
        if abs(lufs - target) > LUFS_TOL:
            problems.append(("sound_loudness", f"{lufs:.1f} LUFS, target {target:.0f} +-{LUFS_TOL}"))
        if peak > PEAK_MAX:
            problems.append(("sound_loudness", f"true peak {peak:.1f} dBTP, over {PEAK_MAX}"))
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
                    n2 = min(len(audio), len(v), len(mu))
                    if n2 > SR:
                        X = np.stack([v[:n2], mu[:n2]], axis=1).astype(np.float64)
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
        bad = []
        for c in caps or []:
            secs = max(0.01, float(c["end"]) - float(c["start"]))
            cps = len(str(c.get("text", "")).replace("\n", "")) / secs
            nlines = int(c.get("lines", str(c.get("text", "")).count("\n") + 1))
            if cps > CAPTION_CPS_MAX:
                bad.append(f"{c.get('text', '')[:24]!r} at {cps:.0f} characters a second")
            if nlines > CAPTION_LINES_MAX:
                bad.append(f"{c.get('text', '')[:24]!r} runs {nlines} lines")
            if not CAPTION_PX[0] <= float(c.get("px", 0)) <= CAPTION_PX[1]:
                bad.append(f"{c.get('text', '')[:24]!r} is set at {c.get('px')} px")
        for t in (caps or []) + (m.get("text") or []):
            x, y, w, h = (float(t.get(k, -1)) for k in ("x", "y", "w", "h"))
            if x < SAFE_X[0] or x + w > SAFE_X[1] or y < SAFE_Y[0] or y + h > SAFE_Y[1]:
                bad.append(f"{str(t.get('text', 'text'))[:24]!r} sits outside the safe area")
            if float(t.get("px", 0)) < TEXT_PX_MIN:
                bad.append(f"{str(t.get('text', 'text'))[:24]!r} is under {TEXT_PX_MIN} px")
        if bad:
            problems.append(("captions_readable", "; ".join(bad[:5])))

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
        if r.get("verdict") != "ship":
            problems.append(("cut_review_ship", f"the judge said {r.get('verdict')!r}"))
        if not isinstance(r.get("score"), (int, float)) or r["score"] < SCORE_BAR:
            problems.append(("cut_review_ship", f"the judge scored the cut {r.get('score')}, under {SCORE_BAR}"))
        if r.get("hard_fails"):
            problems.append(("cut_review_ship", "the judge found hard fails: " + ", ".join(map(str, r["hard_fails"][:6]))))
        items = r.get("items", {})
        missing = [k for k in REVIEW_RULES if not (isinstance(items.get(k), dict) and items[k].get("yes") is True
                                                   and len(str(items[k].get("evidence", ""))) >= 20)]
        if missing:
            problems.append(("cut_review_ship", "the judge did not say yes, with evidence, to " + ", ".join(missing)))
        if m and r.get("plan_sha256") != m.get("plan_sha256"):
            problems.append(("cut_review_ship", "the review was against another plan"))
        if len(r.get("frames_seen", [])) < WATCH_FRAMES // 2:
            problems.append(("cut_review_ship", "the reviewer looked at too few frames"))
    return {"ok": not problems, "problems": problems, "facts": facts, "sha256": digest}


def watch_frames(video: Path, out_dir: Path, manifest: dict | None = None, n: int = WATCH_FRAMES) -> list[str]:
    """Frames for the reviewer: every planned beat's moment plus evenly spaced ones, and a sheet."""
    from PIL import Image
    out_dir.mkdir(parents=True, exist_ok=True)
    dur = float(probe(video)["format"]["duration"])
    times = sorted({round(float(b["at_s"]) + 0.4, 2) for b in (manifest or {}).get("beats", [])} |
                   {round(dur * (i + 0.5) / n, 2) for i in range(n)})
    paths = []
    for t in times:
        p = out_dir / f"t{t:06.2f}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", "scale=360:640", str(p)])
        if p.is_file():
            paths.append(str(p))
    cols = 6
    rows = math.ceil(len(paths) / cols)
    sheet = Image.new("RGB", (cols * 360, rows * 640), "black")
    for i, p in enumerate(paths):
        sheet.paste(Image.open(p), ((i % cols) * 360, (i // cols) * 640))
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
