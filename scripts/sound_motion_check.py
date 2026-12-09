#!/usr/bin/env python3
"""THE SOUND AND MOTION CHECK. Watches and listens to a finished Texas video before it posts.

WHY (owner, December 9th, 2026, voice): "we should probably have the Texas one also do sound and
motion check... the Texas one needs that also." And on the film the night before, which shipped as
a slideshow: "that's not coding at all... You're literally making a fucking slideshow... Our moat
is the coding ability." The Alaska publication carries the same check. A video that fails it is
remade (the editing loop in `scripts/lean.py`), never posted.

Everything is measured from the rendered file itself, with the ffmpeg and numpy the pipeline
already has, so it holds for every lane that posts video: the daily film, the velocity posts, a
one-off, any cut a later lane makes. Nothing is read from a board or a manifest that could claim
motion the picture does not have.

SOUND. The film's audio is decoded mono at 16 kHz and cut into 20 ms frames.
  1. Speech. Where the voice is speaking comes from the take's word timings (`words.json`, when
     the video has one beside it or one is passed) and otherwise from the audio: frames whose
     speech band (300 to 3400 Hz) rises 6 dB over its own two second floor.
  2. Music from the first frame. The first 0.25 s must already carry sound above SILENCE_DB, and
     every pause in the voice longer than 0.15 s must too (the bed never drops out under a read).
  3. Music under the voice, not on it. The voice to music ratio is measured in the speech band:
     the power while a word is spoken against the power of the bed in the nearest pauses, which is
     the music alone. Under MIN_VMR_DB the bed fights the words (a clash). The bed in those pauses
     is also compared with the bed before the voice starts, which is how far it ducks.
  4. A clear voice. Speech must cover a real share of the film, sit at a sane level, and not clip.

MOTION. The film is decoded grey at 10 fps, 270 x 480. The caption and label bands are masked,
because they change on every word by themselves and a slideshow with captions is still a slideshow.
For each pair of frames:
  1. Block motion. The frame is cut into overlapping 32 px blocks and each block's shift is found
     by phase correlation (sub-pixel).
  2. Camera. A similarity transform (shift, zoom, roll) is fitted to the block shifts with outliers
     dropped. That is everything a whole-image pan, slide, push or zoom can do.
  3. Rigid layers. Each pixel of a block counts as explained when some rigid shift found in or next
     to the block (its own, a neighbour's, the camera's, none) carries the earlier frame onto it.
     Flat pictures pushed, panned, zoomed or slid, alone or as parallax layers over each other, are
     explained everywhere but a sliver at their edges.
  4. Acting. A block acts when more than ACT_SHARE of its pixels are left unexplained by PIXEL_LEVEL
     grey levels: a mouth opening, a blink, an arm swinging on its shoulder, a prop changing state.
Each frame pair is then CUT, TRANSITION (most of the picture changing at once), ACTING (at least
MIN_ACT_BLOCKS blocks act), SLIDE (only rigid layers or the camera move) or STILL. A shot acts when
SHOT_ACTING of its frames act. The film passes when MIN_ACTING of its frames act and MIN_ACTING_SHOTS
of its shot time sits in acting shots. A failure names every dead shot as a work order.

Usage:
  python3 scripts/sound_motion_check.py runs/2026-12-08/dispatch.mp4 [--words words.json] [--json]
  python3 scripts/sound_motion_check.py --selftest
Exit 0 passes, 1 fails (the work orders are printed), 2 the file could not be read.

`scripts/upload_post_rest.py` runs this on every Texas video before anything is claimed or sent,
and caches the verdict beside the file by its SHA256. `scripts/lean.py check` runs it on the cut.
The file is self-contained (numpy and ffmpeg only) so the Docket's helper can carry it byte for byte.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

VERSION = 1

# ---- sound ----
SR = 16000
HOP_S = 0.02
SILENCE_DB = -55.0          # dBFS RMS: below this a frame carries no music at all
OPEN_S = 0.25               # the first frame's window: music must already be playing
MAX_FIRST_SOUND_S = 0.2     # a fade in from silence may take this long, no longer
MIN_GAP_S = 0.15            # a pause in the read long enough to hear the bed alone
GAP_TRIM_S = 0.03           # trimmed off each side of a pause (word tails, breaths)
MIN_VMR_DB = 10.0           # median voice to music ratio in the speech band
LOW_VMR_DB = 6.0            # a stretch of speech under this is a clash
MAX_CLASH_SHARE = 0.15      # share of spoken time allowed under LOW_VMR_DB
MIN_SPEECH_SHARE = 0.25     # a narrated video speaks for at least this much of its length
VOICE_DB = (-32.0, -6.0)    # median full-band level while speaking, dBFS RMS
CLIP_LEVEL = 0.999
MAX_CLIPPED = 0.0005        # share of samples at full scale

# ---- motion ----
W, H, FPS = 270, 480, 10
BLOCK, STRIDE = 32, 16
# The word captions and the label chip change on every word by themselves (see motion_check.py,
# whose bands this repeats): fractions of the frame height left out of every measure.
MASKED_ROWS = ((0.58, 0.76), (0.13, 0.21))
CUT_LEVEL = 28.0            # mean grey change at a hard cut
PIXEL_LEVEL = 14.0          # grey levels a pixel must miss every nearby rigid shift by
ACT_SHARE = 0.03            # share of a block's pixels left unexplained for the block to act
MIN_ACT_BLOCKS = 2          # blocks that must act together for a frame to be acting
TRANSITION_SHARE = 0.6      # more than this share of the picture changing at once is a dissolve or flash
CAMERA_PX = 0.15            # below this a layer is not moving
MIN_ACTING = 0.5            # share of picture time whose frames act
SHOT_ACTING = 0.5           # a shot acts when this share of its frames act
MIN_ACTING_SHOTS = 0.7      # share of picture time that must sit in acting shots
MIN_SHOT_S = 1.0            # shots shorter than this are judged with the film, not alone


# ----------------------------------------------------------------------------------------------
# sound

def decode_audio(path: Path) -> np.ndarray:
    proc = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR),
                           "-f", "f32le", "-"], capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError("audio decode failed: " + proc.stderr.decode(errors="replace")[-300:])
    return np.frombuffer(proc.stdout, dtype=np.float32).copy()


def frame_powers(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mean-square power per HOP_S frame: full band and speech band (300 to 3400 Hz)."""
    hop = int(SR * HOP_S)
    n = len(x) // hop
    if n == 0:
        return np.zeros(0), np.zeros(0)
    frames = x[: n * hop].reshape(n, hop)
    full = np.mean(frames ** 2, axis=1)
    spec = np.abs(np.fft.rfft(frames * np.hanning(hop), axis=1)) ** 2
    freqs = np.fft.rfftfreq(hop, 1 / SR)
    band = (freqs >= 300) & (freqs <= 3400)
    # Scale the band power so a full-band signal of the same spectrum reads the same.
    win = np.sum(np.hanning(hop) ** 2)
    speech = np.sum(spec[:, band], axis=1) * 2 / (win * hop)
    return full, speech


def db(p) -> np.ndarray:
    return 10 * np.log10(np.maximum(np.asarray(p, dtype=float), 1e-12))


def load_words(path: Path | None) -> list[tuple[float, float]] | None:
    if path is None or not path.is_file():
        return None
    data = json.loads(path.read_text())
    words = data.get("words", data) if isinstance(data, dict) else data
    spans = []
    for w in words:
        try:
            s, e = float(w["start"]), float(w["end"])
        except (KeyError, TypeError, ValueError):
            continue
        if e > s:
            spans.append((s, e))
    return sorted(spans) or None


def speech_mask_from_words(spans: list[tuple[float, float]], n: int) -> np.ndarray:
    mask = np.zeros(n, dtype=bool)
    for s, e in spans:
        mask[int(s / HOP_S): int(np.ceil(e / HOP_S))] = True
    return mask


def speech_mask_from_audio(speech: np.ndarray) -> np.ndarray:
    """Frames whose speech band rises 6 dB over its own floor (the 15th percentile of two seconds)."""
    level = db(speech)
    half = int(1.0 / HOP_S)
    floor = np.array([np.percentile(level[max(0, i - half): i + half + 1], 15) for i in range(len(level))])
    active = (level > floor + 6.0) & (level > SILENCE_DB + 10)
    # Close holes shorter than 0.12 s (between syllables) and drop blips shorter than 0.1 s.
    out = active.copy()
    hole = int(0.12 / HOP_S)
    idx = np.flatnonzero(active)
    for a, b in zip(idx[:-1], idx[1:]):
        if 1 < b - a <= hole:
            out[a:b] = True
    return _drop_short(out, int(0.1 / HOP_S))


def _runs(mask: np.ndarray) -> list[tuple[int, int]]:
    runs, start = [], None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        elif not v and start is not None:
            runs.append((start, i))
            start = None
    if start is not None:
        runs.append((start, len(mask)))
    return runs


def _drop_short(mask: np.ndarray, shortest: int) -> np.ndarray:
    out = mask.copy()
    for a, b in _runs(mask):
        if b - a < shortest:
            out[a:b] = False
    return out


def sound(path: Path, words: Path | None = None, music: bool = True) -> dict:
    """The soundtrack's measures. `music` False is a copy the owner chose to carry no music (the
    Pinterest copy, a Facebook copy whose sidecar says `none`): its music checks are skipped."""
    x = decode_audio(path)
    duration = len(x) / SR
    full, speech = frame_powers(x)
    n = len(full)
    m = {"duration_s": round(duration, 2), "music_expected": music}
    problems, orders = [], []
    if n < int(2 / HOP_S):
        return {"measures": m, "problems": ["the video has no audio track or under two seconds of sound"],
                "work_orders": ["re-mux the film with its mixed voice and music"]}
    spans = load_words(words)
    mask = speech_mask_from_words(spans, n) if spans else speech_mask_from_audio(speech)
    m["speech_from"] = "words.json" if spans else "audio"
    full_db = db(full)

    # Music from the first frame.
    open_db = float(db(np.mean(full[: int(OPEN_S / HOP_S)])))
    first_sound = next((i * HOP_S for i in range(n) if full_db[i] > SILENCE_DB), duration)
    m["opening_db"] = round(open_db, 1)
    m["first_sound_s"] = round(first_sound, 2)
    if music and (open_db <= SILENCE_DB or first_sound > MAX_FIRST_SOUND_S):
        problems.append(f"the music is not in from the first frame: the first {OPEN_S} s sit at {open_db:.1f} dBFS "
                        f"and sound starts at {first_sound:.2f} s")
        orders.append("start the music bed at frame 0 (no fade from silence longer than a few frames) and re-mix")

    # Pauses inside the read: the bed alone.
    talk = _runs(mask)
    spoken_s = float(mask.sum() * HOP_S)
    m["speech_s"] = round(spoken_s, 2)
    m["speech_share"] = round(spoken_s / duration, 3)
    if not talk:
        problems.append("no voice was found in the film")
        orders.append("re-mux the film with its voice track")
        return {"measures": m, "problems": problems, "work_orders": orders}
    first_word, last_word = talk[0][0], talk[-1][1]
    trim = int(GAP_TRIM_S / HOP_S)
    gaps = []
    for (a0, a1), (b0, _) in zip(talk[:-1], talk[1:]):
        if (b0 - a1) * HOP_S >= MIN_GAP_S:
            gaps.append((a1 + trim, b0 - trim))
    pre = (0, max(0, first_word - trim))
    dead = []
    for a, b in gaps:
        lvl = float(db(np.mean(full[a:b])))
        if lvl <= SILENCE_DB:
            dead.append((round(a * HOP_S, 2), round(b * HOP_S, 2), round(lvl, 1)))
    m["pauses"] = len(gaps)
    if dead and music:
        problems.append(f"the music drops out under the voice in {len(dead)} pause(s), first at {dead[0][0]} s "
                        f"({dead[0][2]} dBFS)")
        orders.append("keep the music bed running under the whole read (duck it, never cut it) and re-mix")

    # Voice to music ratio in the speech band, each spoken run against its nearest pauses.
    gap_mid = np.array([(a + b) / 2 for a, b in gaps]) if gaps else np.zeros(0)
    # The bed in a pause is its lower half (the 30th percentile of its frames), so a whoosh or a hit
    # landing in the pause is not mistaken for the music level.
    gap_pow = np.array([np.percentile(speech[a:b], 30) for a, b in gaps]) if gaps else np.zeros(0)
    ratios, weights = [], []
    for a, b in talk:
        if gaps:
            near = np.argsort(np.abs(gap_mid - (a + b) / 2))[:2]
            bed = float(np.mean(gap_pow[near]))
        elif pre[1] - pre[0] >= int(MIN_GAP_S / HOP_S):
            bed = float(np.mean(speech[pre[0]:pre[1]]))
        else:
            bed = float(np.percentile(speech[first_word:last_word], 5))
        voiced = float(np.mean(speech[a:b]))
        ratios.append(float(db(max(voiced - bed, 1e-12)) - db(max(bed, 1e-12))))
        weights.append(b - a)
    ratios, weights = np.array(ratios), np.array(weights, dtype=float)
    order = np.argsort(ratios)
    cum = np.cumsum(weights[order]) / weights.sum()
    vmr = float(ratios[order][np.searchsorted(cum, 0.5)])
    clash = float(weights[ratios < LOW_VMR_DB].sum() / weights.sum())
    m["voice_to_music_db"] = round(vmr, 1)
    m["clash_share"] = round(clash, 3)
    if music and vmr < MIN_VMR_DB:
        problems.append(f"the music fights the voice: the voice sits only {vmr:.1f} dB over the bed in the speech "
                        f"band (needs {MIN_VMR_DB:.0f})")
        orders.append(f"duck the music bed under the voice by at least {MIN_VMR_DB - vmr + 2:.0f} dB more, or carve "
                      f"300 to 3400 Hz out of the bed while the voice speaks, and re-mix")
    if music and clash > MAX_CLASH_SHARE:
        worst = [(round(talk[i][0] * HOP_S, 1), round(float(ratios[i]), 1)) for i in np.argsort(ratios)[:3]]
        problems.append(f"{clash:.0%} of the read sits under {LOW_VMR_DB:.0f} dB over the music (worst at "
                        + ", ".join(f"{t} s {r} dB" for t, r in worst) + ")")
        orders.append("re-mix those lines with the bed ducked further, or move the music's loud passages off them")

    # How far the bed ducks: before the voice against the pauses inside it.
    if pre[1] - pre[0] >= int(0.2 / HOP_S) and gaps:
        open_bed = float(db(np.mean(full[pre[0]:pre[1]])))
        under = float(np.median([db(np.mean(full[a:b])) for a, b in gaps]))
        m["bed_before_voice_db"] = round(open_bed, 1)
        m["bed_under_voice_db"] = round(under, 1)
        m["duck_db"] = round(open_bed - under, 1)

    # A clear voice.
    voice_db = float(np.median(full_db[mask]))
    m["voice_db"] = round(voice_db, 1)
    if m["speech_share"] < MIN_SPEECH_SHARE:
        problems.append(f"the voice speaks for only {m['speech_share']:.0%} of the video")
        orders.append("the read is missing or buried: re-mux the voice track at full level")
    if not VOICE_DB[0] <= voice_db <= VOICE_DB[1]:
        problems.append(f"the voice sits at {voice_db:.1f} dBFS while speaking (sane is {VOICE_DB[0]:.0f} to "
                        f"{VOICE_DB[1]:.0f})")
        orders.append("re-master the mix so the voice lands near -16 LUFS integrated")
    clipped = float(np.mean(np.abs(x) >= CLIP_LEVEL))
    m["clipped_share"] = round(clipped, 5)
    if clipped > MAX_CLIPPED:
        problems.append(f"{clipped:.2%} of samples clip at full scale")
        orders.append("re-master with the true-peak limiter at -2 dBTP")
    return {"measures": m, "problems": problems, "work_orders": orders}


# ----------------------------------------------------------------------------------------------
# motion

def decode_video(path: Path) -> np.ndarray:
    proc = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-an", "-vf",
                           f"fps={FPS},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError("video decode failed: " + proc.stderr.decode(errors="replace")[-300:])
    raw = np.frombuffer(proc.stdout, dtype=np.uint8)
    n = len(raw) // (W * H)
    return raw[: n * W * H].reshape(n, H, W).astype(np.float32)


def row_mask() -> np.ndarray:
    keep = np.ones(H, dtype=bool)
    for a, b in MASKED_ROWS:
        keep[int(a * H): int(b * H)] = False
    return keep


class Grid:
    """The overlapping blocks that sit wholly in the picture's unmasked rows, and their neighbours."""

    def __init__(self):
        keep = row_mask()
        self.cells = [(y, x) for y in range(0, H - BLOCK + 1, STRIDE) if keep[y: y + BLOCK].all()
                      for x in range(0, W - BLOCK + 1, STRIDE)]
        self.y = np.array([c[0] for c in self.cells])
        self.x = np.array([c[1] for c in self.cells])
        self.centres = np.stack([self.x + BLOCK / 2 - W / 2, self.y + BLOCK / 2 - H / 2], 1).astype(np.float32)
        pos = {c: i for i, c in enumerate(self.cells)}
        self.near = [[pos[(y + dy, x + dx)] for dy in (-STRIDE, 0, STRIDE) for dx in (-STRIDE, 0, STRIDE)
                      if (y + dy, x + dx) in pos] for y, x in self.cells]
        r = np.arange(BLOCK)
        self.ys = (self.y[:, None, None] + r[None, :, None]).astype(np.float32)   # (n, B, 1)
        self.xs = (self.x[:, None, None] + r[None, None, :]).astype(np.float32)   # (n, 1, B)

    def patches(self, img: np.ndarray) -> np.ndarray:
        return np.stack([img[y:y + BLOCK, x:x + BLOCK] for y, x in self.cells])


_WIN = np.outer(np.hanning(BLOCK), np.hanning(BLOCK)).astype(np.float32)


def block_shifts(pa: np.ndarray, pb: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Per block (dx, dy) carrying patch a onto patch b, by phase correlation with a sub-pixel peak."""
    n = len(pa)
    fa = np.fft.fft2((pa - pa.mean(axis=(1, 2), keepdims=True)) * _WIN)
    fb = np.fft.fft2((pb - pb.mean(axis=(1, 2), keepdims=True)) * _WIN)
    cross = fb * np.conj(fa)
    cross /= np.maximum(np.abs(cross), 1e-6)
    r = np.real(np.fft.ifft2(cross))
    flat = r.reshape(n, -1)
    top = flat.argmax(axis=1)
    peak = flat.max(axis=1)
    py, px = np.unravel_index(top, (BLOCK, BLOCK))
    i = np.arange(n)

    def sub(c0, c1, c2):
        d = c0 - 2 * c1 + c2
        return np.where(np.abs(d) < 1e-9, 0.0, 0.5 * (c0 - c2) / np.where(np.abs(d) < 1e-9, 1, d))

    ry = sub(r[i, (py - 1) % BLOCK, px], r[i, py, px], r[i, (py + 1) % BLOCK, px])
    rx = sub(r[i, py, (px - 1) % BLOCK], r[i, py, px], r[i, py, (px + 1) % BLOCK])
    dy = np.where(py < BLOCK // 2, py, py - BLOCK) + ry
    dx = np.where(px < BLOCK // 2, px, px - BLOCK) + rx
    return np.stack([dx, dy], 1).astype(np.float32), peak


def fit_similarity(centres: np.ndarray, shifts: np.ndarray, ok: np.ndarray) -> np.ndarray:
    """Least-squares (tx, ty, s, r): dx = tx + s*x - r*y, dy = ty + s*y + r*x, outliers dropped."""
    use = ok.copy()
    params = np.zeros(4)
    for _ in range(3):
        if use.sum() < 4:
            break
        x, y = centres[use, 0], centres[use, 1]
        one, zero = np.ones_like(x), np.zeros_like(x)
        A = np.concatenate([np.stack([one, zero, x, -y], 1), np.stack([zero, one, y, x], 1)])
        rhs = np.concatenate([shifts[use, 0], shifts[use, 1]])
        params, *_ = np.linalg.lstsq(A, rhs, rcond=None)
        err = np.hypot(*(model_shift(centres, params) - shifts).T)
        use = ok & (err < max(0.75, float(np.percentile(err[ok], 60)) * 2))
    return params


def model_shift(centres: np.ndarray, p: np.ndarray) -> np.ndarray:
    x, y = centres[:, 0], centres[:, 1]
    return np.stack([p[0] + p[2] * x - p[3] * y, p[1] + p[2] * y + p[3] * x], 1)


def bilinear(img: np.ndarray, sx: np.ndarray, sy: np.ndarray) -> np.ndarray:
    sx = np.clip(sx, 0, img.shape[1] - 1.001)
    sy = np.clip(sy, 0, img.shape[0] - 1.001)
    x0, y0 = np.floor(sx).astype(np.int32), np.floor(sy).astype(np.int32)
    fx, fy = sx - x0, sy - y0
    return (img[y0, x0] * (1 - fx) * (1 - fy) + img[y0, x0 + 1] * fx * (1 - fy)
            + img[y0 + 1, x0] * (1 - fx) * fy + img[y0 + 1, x0 + 1] * fx * fy)


def classify_pair(a: np.ndarray, b: np.ndarray, grid: Grid) -> dict:
    """One frame pair: cut, transition, acting, slide (layers moving rigidly) or still."""
    keep = row_mask()
    change = float(np.mean(np.abs(b - a)[keep]))
    if change >= CUT_LEVEL:
        return {"kind": "cut", "change": change}
    pa, pb = grid.patches(a), grid.patches(b)
    shifts, peak = block_shifts(pa, pb)
    textured = pa.std(axis=(1, 2)) > 4.0
    ok = textured & (peak > 0.08) & (np.abs(shifts).max(axis=1) < BLOCK / 4)
    p = fit_similarity(grid.centres, shifts, ok) if ok.sum() >= 4 else np.zeros(4)
    cam = model_shift(grid.centres, p)
    camera = float(np.abs(model_shift(np.array([[-W / 2, -H / 2], [W / 2, -H / 2], [0, H / 2]]), p)).max())
    # Layered rigid motion. Each pixel of a block is explained when some rigid shift found in or next
    # to the block (its own, a neighbour's, the camera's, none) carries the earlier frame onto it.
    # Flat pictures pushed, panned, zoomed or slid as parallax layers are explained everywhere but a
    # sliver at their edges. A mouth, a blink, an arm swinging, a prop changing state are not.
    # Blocks the zero shift already explains (most of a held or slowly moving picture) need no search.
    unexplained = np.mean((np.abs(pb - pa) > PIXEL_LEVEL)[:, 2:-2, 2:-2], axis=(1, 2))
    todo = np.flatnonzero(unexplained > ACT_SHARE)
    if len(todo):
        k = 10
        cand = np.zeros((len(todo), k, 2), dtype=np.float32)
        cand[:, 0] = cam[todo]
        for r, i in enumerate(todo):
            good = [j for j in grid.near[i] if ok[j]][: k - 1]
            if good:
                cand[r, 1:1 + len(good)] = shifts[good]
                cand[r, 1 + len(good):] = shifts[good[0]]
            else:
                cand[r, 1:] = cam[i]
        sx = grid.xs[todo][:, None] - cand[:, :, 0, None, None]             # (t, k, 1, B)
        sy = grid.ys[todo][:, None] - cand[:, :, 1, None, None]             # (t, k, B, 1)
        moved = bilinear(a, np.broadcast_to(sx, (len(todo), k, BLOCK, BLOCK)),
                         np.broadcast_to(sy, (len(todo), k, BLOCK, BLOCK)))
        best = np.min(np.abs(pb[todo][:, None] - moved), axis=1)
        best = np.minimum(best, np.abs(pb[todo] - pa[todo]))[:, 2:-2, 2:-2]
        unexplained[todo] = np.mean(best > PIXEL_LEVEL, axis=(1, 2))
    moving = ok & (np.hypot(shifts[:, 0], shifts[:, 1]) > CAMERA_PX)
    acting = unexplained > ACT_SHARE
    n_act = int(acting.sum())
    if n_act >= 6 and n_act > TRANSITION_SHARE * max(1, int(textured.sum())):
        kind = "transition"
    elif n_act >= MIN_ACT_BLOCKS:
        kind = "acting"
    elif camera > CAMERA_PX or moving.sum() >= 2:
        kind = "slide"
    else:
        kind = "still"
    return {"kind": kind, "change": change, "camera_px": camera, "acting_blocks": n_act,
            "moving_blocks": int(moving.sum())}


def shots_of(kinds: list[str]) -> list[tuple[int, int]]:
    """Index ranges of the shots: runs between cuts and transitions."""
    out, start = [], None
    for i, k in enumerate(kinds + ["cut"]):
        if k in ("cut", "transition"):
            if start is not None:
                out.append((start, i))
            start = None
        elif start is None:
            start = i
    return out


def motion(path: Path, skip_tail_s: float = 0.0) -> dict:
    frames = decode_video(path)
    grid = Grid()
    end = len(frames) - int(skip_tail_s * FPS)
    pairs = [classify_pair(frames[i - 1], frames[i], grid) for i in range(1, max(1, end))]
    kinds = [p["kind"] for p in pairs]
    counted = [k for k in kinds if k not in ("cut", "transition")]
    total = len(counted)
    m = {"seconds_checked": round(len(pairs) / FPS, 1), "cuts": kinds.count("cut"),
         "transition_s": round(kinds.count("transition") / FPS, 1)}
    problems, orders = [], []
    if total == 0:
        return {"measures": m, "problems": ["the video has no picture to measure"],
                "work_orders": ["re-render the film"], "timeline": ""}
    share = {k: round(counted.count(k) / total, 3) for k in ("acting", "slide", "still")}
    m.update(acting_share=share["acting"], slide_share=share["slide"], still_share=share["still"])
    # Shots. A shot acts when at least SHOT_ACTING of its frames act; a dead shot is a picture that is
    # only pushed, panned, slid or held.
    dead, acting_time, judged = [], 0, 0
    for a, b in shots_of(kinds):
        n = b - a
        if n < MIN_SHOT_S * FPS:
            continue
        judged += n
        part = kinds[a:b]
        act = part.count("acting") / n
        if act >= SHOT_ACTING:
            acting_time += n
        else:
            what = "held still" if part.count("still") > part.count("slide") else "a moving picture with nothing acting in it"
            dead.append((round((a + 1) / FPS, 1), round((b + 1) / FPS, 1), round(act, 2), what))
    m["acting_shot_share"] = round(acting_time / judged, 3) if judged else 0.0
    m["dead_shots"] = [list(d) for d in dead]
    if share["acting"] < MIN_ACTING or (judged and m["acting_shot_share"] < MIN_ACTING_SHOTS):
        problems.append(f"this is a slideshow: {share['acting']:.0%} of the frames and {m['acting_shot_share']:.0%} of "
                        f"the shot time have motion inside the picture (needs {MIN_ACTING:.0%} and "
                        f"{MIN_ACTING_SHOTS:.0%}); {share['slide']:.0%} is pictures pushed, panned, zoomed or slid "
                        f"and {share['still']:.0%} is held still")
        orders.append("rebuild the film with rigged, acting characters and props (mouths on the voice, blinks, "
                      "head turns, gestures, props that change state) and the camera moving through layers, "
                      "never a painted picture pushed or slid across the frame")
        for a, b, act, what in dead[:10]:
            problems.append(f"{a} to {b} s is {what} ({act:.0%} of its frames act)")
            orders.append(f"rebuild {a} to {b} s so something in the frame acts on the words (a part that moves, "
                          f"a face that talks, a prop that changes state)")
    letters = {"acting": "A", "slide": "s", "still": ".", "cut": "|", "transition": "~"}
    return {"measures": m, "problems": problems, "work_orders": orders,
            "timeline": "".join(letters[k] for k in kinds)}


# ----------------------------------------------------------------------------------------------

def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def find_words(video: Path) -> Path | None:
    near = video.parent / "words.json"
    return near if near.is_file() else None


def music_expected(video: Path, sha: str | None = None) -> bool:
    """False only for a copy whose `<file>.music.json` sidecar, written for these exact bytes, says it
    carries no music (`source` `none`), which is the owner's choice for that platform's copy."""
    side = video.with_name(video.name + ".music.json")
    try:
        record = json.loads(side.read_text())
    except (OSError, ValueError):
        return True
    return not (isinstance(record, dict) and record.get("source") == "none"
                and record.get("video_sha256") == (sha or file_sha(video)))


def check(video: Path, words: Path | None = None, skip_tail_s: float = 0.0, music: bool | None = None) -> dict:
    words = words or find_words(video)
    sha = file_sha(video)
    music = music_expected(video, sha) if music is None else music
    s = sound(video, words, music)
    mo = motion(video, skip_tail_s)
    problems = [f"sound: {p}" for p in s["problems"]] + [f"motion: {p}" for p in mo["problems"]]
    orders = [f"sound: {o}" for o in s["work_orders"]] + [f"motion: {o}" for o in mo["work_orders"]]
    return {"version": VERSION, "file": str(video), "sha256": sha, "passed": not problems,
            "sound": s["measures"], "motion": mo["measures"], "timeline": mo["timeline"],
            "problems": problems, "work_orders": orders}


def cached(video: Path, words: Path | None = None) -> dict:
    """The verdict for these exact bytes, measured once and kept beside the file."""
    sidecar = video.with_name(video.name + ".soundmotion.json")
    sha = file_sha(video)
    music = music_expected(video, sha)
    if sidecar.is_file():
        try:
            old = json.loads(sidecar.read_text())
            if old.get("sha256") == sha and old.get("version") == VERSION \
                    and old.get("sound", {}).get("music_expected") == music:
                return old
        except (OSError, ValueError):
            pass
    result = check(video, words)
    try:
        sidecar.write_text(json.dumps(result, indent=2) + "\n")
    except OSError:
        pass
    return result


def summary(result: dict) -> str:
    s, mo = result["sound"], result["motion"]
    head = "PASS" if result["passed"] else "FAIL"
    lines = [f"sound and motion check: {head} {result['file']}",
             "  sound: " + ", ".join(f"{k} {v}" for k, v in s.items() if k != "pauses"),
             "  motion: " + ", ".join(f"{k} {v}" for k, v in mo.items() if k != "dead_runs")]
    for p in result["problems"]:
        lines.append("  problem: " + p)
    for o in result["work_orders"]:
        lines.append("  work order: " + o)
    return "\n".join(lines)


# ----------------------------------------------------------------------------------------------
# selftest: synthetic films with known answers

def _render(dest: Path, frames, audio: np.ndarray) -> None:
    wav = dest.with_suffix(".f32")
    wav.write_bytes(audio.astype(np.float32).tobytes())
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", str(wav),
                             "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                             "-shortest", str(dest)], stdin=subprocess.PIPE)
    for f in frames:
        proc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    proc.wait()
    wav.unlink()


def _texture(seed: int, h: int, w: int) -> np.ndarray:
    """A smooth painted-looking picture: soft blobs and gentle stripes, no pixel noise."""
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    img = np.full((h, w), 110.0, dtype=np.float32)
    for _ in range(40):
        cy, cx, r, v = rng.random() * h, rng.random() * w, 8 + rng.random() * 30, rng.random() * 120 - 60
        img += v * np.exp(-((ys - cy) ** 2 + (xs - cx) ** 2) / (2 * r * r))
    return img + 20 * np.sin(xs / 9.0) * np.cos(ys / 13.0)


def _audio(seconds: float, music_db: float, voice_db: float, music_from: float = 0.0,
           music_until: float | None = None) -> tuple[np.ndarray, list]:
    """A chord bed and a syllable-like voice (pitched, with formants and breath), mixed."""
    rng = np.random.default_rng(3)
    t = np.arange(int(seconds * SR)) / SR
    music = sum(np.sin(2 * np.pi * f * t) for f in (220, 330, 440, 660, 1200, 2400)) / 6
    music *= 10 ** (music_db / 20) * np.sqrt(2)
    music[(t < music_from) | (t >= (music_until if music_until is not None else seconds + 1))] = 0
    voice = np.zeros_like(t)
    words = []
    s = 0.8
    while s < seconds - 1.0:
        e = s + 0.35
        sel = (t >= s) & (t < e)
        env = np.sin(np.pi * (t[sel] - s) / 0.35)
        voice[sel] = env * (np.sin(2 * np.pi * 180 * t[sel]) + 0.6 * np.sin(2 * np.pi * 900 * t[sel])
                            + 0.4 * np.sin(2 * np.pi * 2100 * t[sel]) + 0.2 * rng.standard_normal(sel.sum()))
        words.append({"word": "w", "start": round(s, 2), "end": round(e, 2)})
        s = e + (0.4 if len(words) % 4 == 0 else 0.08)
    voice *= 10 ** (voice_db / 20) / max(1e-9, np.sqrt(np.mean(voice[voice != 0] ** 2)))
    return music + voice, words


def _films(tmp: Path) -> dict[str, Path]:
    secs, n = 8.0, int(8.0 * FPS)
    big = _texture(1, H * 2, W * 2)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    out = {}
    # A slideshow: one picture pushed in slowly and panned (the Ken Burns move).
    out["kenburns"] = [bilinear(big, (xs - W / 2) / (1 + 0.2 * i / n) + W + 30 * i / n,
                                (ys - H / 2) / (1 + 0.2 * i / n) + H) for i in range(n)]
    # A still.
    out["still"] = [big[H // 2: H // 2 + H, W // 2: W // 2 + W]] * n
    # Two flat layers sliding at different speeds over each other: parallax of cut-out pictures.
    bg = big[H // 2: H // 2 + H, W // 2: W // 2 + W]
    sprite = _texture(7, 140, 100) * 0.7 + 30
    frames = []
    for i in range(n):
        f = bilinear(big, xs + W / 2 + 10 * i / n, ys + H / 2)
        x0 = 20 + 120 * i / n
        sy, sx = np.mgrid[0:140, 0:100]
        f[260:400, int(x0):int(x0) + 100] = bilinear(sprite, sx - (x0 - int(x0)), sy.astype(np.float32))
        frames.append(f)
    out["cutout"] = frames
    # Acting: an arm swinging on its shoulder, a mouth opening and closing, eyes blinking, under a push.
    frames = []
    for i in range(n):
        z = 1 + 0.05 * i / n
        f = bilinear(bg, (xs - W / 2) / z + W / 2, (ys - H / 2) / z + H / 2)
        ang = 0.7 * np.sin(i / 2.5)
        arm = (np.abs((xs - 140) * np.cos(ang) - (ys - 320) * np.sin(ang)) < 7) & \
              (np.hypot(xs - 140, ys - 320) < 70) & ((xs - 140) * np.sin(ang) + (ys - 320) * np.cos(ang) > 0)
        f[arm] = 235
        mouth = int(3 + 9 * abs(np.sin(i * 1.3)))
        f[150:150 + mouth, 115:155] = 25
        if i % 7 < 2:
            f[115:125, 105:165] = 60
        else:
            f[112:128, 110:125] = 245
            f[112:128, 145:160] = 245
        frames.append(f)
    out["acting"] = frames
    paths = {}
    good, words = _audio(secs, -30, -16)
    for name, frames in out.items():
        p = tmp / f"{name}.mp4"
        _render(p, frames, good)
        paths[name] = p
    (tmp / "words.json").write_text(json.dumps({"words": words}))
    loud, _ = _audio(secs, -18, -16)
    _render(tmp / "clash.mp4", out["acting"], loud)
    gappy, _ = _audio(secs, -30, -16, music_until=3.0)
    _render(tmp / "dropout.mp4", out["acting"], gappy)
    paths["dropout"] = tmp / "dropout.mp4"
    late, _ = _audio(secs, -30, -16, music_from=2.0)
    _render(tmp / "late.mp4", out["acting"], late)
    paths["clash"], paths["late"] = tmp / "clash.mp4", tmp / "late.mp4"
    return paths


def selftest() -> int:
    bad = 0

    def ok(name, cond, detail=""):
        nonlocal bad
        print(("ok   " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))
        bad += not cond

    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        films = _films(tmp)
        words = tmp / "words.json"
        r = {k: check(p, words) for k, p in films.items()}
        ok("a Ken Burns slideshow fails motion", not r["kenburns"]["passed"] and r["kenburns"]["motion"]["acting_share"] < MIN_ACTING,
           str(r["kenburns"]["motion"]))
        ok("a still fails motion", r["still"]["motion"]["still_share"] > 0.9, str(r["still"]["motion"]))
        ok("cut-out layers sliding over each other are a slideshow", r["cutout"]["motion"]["acting_share"] < MIN_ACTING,
           str(r["cutout"]["motion"]))
        ok("parts acting in the frame pass motion", r["acting"]["motion"]["acting_share"] >= MIN_ACTING
           and not any(p.startswith("motion") for p in r["acting"]["problems"]), str(r["acting"]["motion"]))
        ok("a bed under the voice passes sound", not any(p.startswith("sound") for p in r["acting"]["problems"]),
           str(r["acting"]["sound"]) + str(r["acting"]["problems"]))
        ok("music as loud as the voice is a clash", any("fights the voice" in p for p in r["clash"]["problems"]),
           str(r["clash"]["sound"]))
        ok("music that starts late fails the first frame", any("first frame" in p for p in r["late"]["problems"]),
           str(r["late"]["sound"]))
        ok("music that stops under the read fails", any("drops out" in p for p in r["dropout"]["problems"]),
           str(r["dropout"]["sound"]))
        blind = sound(films["acting"], None)
        ok("the voice is found from the audio alone when no words.json is given",
           blind["measures"]["speech_from"] == "audio" and not blind["problems"]
           and abs(blind["measures"]["speech_share"] - r["acting"]["sound"]["speech_share"]) < 0.2, str(blind))
        quiet = films["dropout"]
        (quiet.parent / (quiet.name + ".music.json")).write_text(json.dumps({"video_sha256": file_sha(quiet), "source": "none"}))
        ok("a copy the owner chose to carry no music skips the music checks",
           not any(p.startswith("sound") for p in check(quiet, words)["problems"]))
        ok("every failure carries a work order", all(len(x["work_orders"]) >= len(x["problems"]) for x in r.values()))
    print("selftest:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video", nargs="?")
    ap.add_argument("--words", help="the take's words.json (default: one beside the video)")
    ap.add_argument("--skip-tail", type=float, default=0.0, help="seconds of end card to leave out of motion")
    ap.add_argument("--no-music", action="store_true", help="a copy that carries no music by the owner's choice")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.video:
        ap.error("a video path is required")
    try:
        result = check(Path(a.video), Path(a.words) if a.words else None, a.skip_tail, False if a.no_music else None)
    except (RuntimeError, OSError, ValueError) as error:
        print(f"sound and motion check could not read {a.video}: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2) if a.json else summary(result))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
