#!/usr/bin/env python3
"""Burned-in caption band for a narrated Texas Reel, timed to the voice.

Why. deck_reel.py sets each slide's headline large, but the body sentence the voice reads is never
on screen, so a muted viewer misses half the story (findings/04-remotion.md). This adds a caption
band that shows every spoken word, page by page, with the word being spoken in the accent colour.

Timing. Each slide's line is its own Gemini take with a measured length (reel_voice.voice_lines).
Inside one take the band finds the speech runs (RMS over -40 dB, gaps of 0.12 s or more are pauses)
and spreads the words over the speech time only, weighted by letters, so pauses between sentences
land between pages instead of in the middle of one. Word times inside a run are modelled, not
aligned; the page breaks sit on measured silences.

Geometry. The band sits inside the feed safe area measured in TexasAIDispatch
video-engine/src/lib/safearea.ts: nothing below 74 percent of the height (bottom reserve 26 percent)
and nothing right of 85 percent of the width (right rail reserve 15 percent). Type is 50 px, never
under 44 px, at most two lines.
"""
from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SAFE_BOTTOM = int(H * (1 - 0.26))      # 1420, the feed's caption block starts below this
SAFE_RIGHT = int(W * (1 - 0.15))       # 918, the button rail starts right of this
BAND_LEFT = 70
BAND_RIGHT = SAFE_RIGHT
BAND_BOTTOM = SAFE_BOTTOM - 24         # breathing room above the reserve
PAD_X, PAD_Y = 26, 20
SIZE = 50
MIN_SIZE = 44
LINE_H = 1.24
MAX_LINES = 2
MAX_WORDS = 9


@dataclass
class Word:
    text: str
    t0: float
    t1: float


@dataclass
class Page:
    words: list[Word]
    lines: list[list[int]]   # word indices per line
    t0: float
    t1: float


def band_font(fonts: Path, size: int = SIZE) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(fonts / "Manrope-Var.ttf"), size)
    f.set_variation_by_axes([760])
    return f


def speech_runs(take: np.ndarray, rate: int, floor_db: float = -40.0, gap: float = 0.12) -> list[tuple[float, float]]:
    """(start, end) seconds of speech inside one take, pauses of `gap` or more split runs."""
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


def time_words(line: str, take: np.ndarray, rate: int, offset: float) -> list[Word]:
    words = line.split()
    if not words:
        return []
    runs = speech_runs(take, rate) or [(0.0, len(take) / rate)]
    total = sum(b - a for a, b in runs)
    weights = np.array([len(re.sub(r"\W", "", w)) + 1.5 + (1.2 if re.search(r"[.!?,]$", w) else 0) for w in words])
    edges = np.concatenate([[0], np.cumsum(weights)]) / weights.sum() * total

    def at(s: float) -> float:   # speech-time to take-time, skipping the pauses
        for a, b in runs:
            if s <= b - a + 1e-9:
                return a + s
            s -= b - a
        return runs[-1][1]

    return [Word(w, offset + at(edges[i]), offset + at(edges[i + 1])) for i, w in enumerate(words)]


def paginate(words: list[Word], f: ImageFont.FreeTypeFont) -> list[Page]:
    width = BAND_RIGHT - BAND_LEFT - 2 * PAD_X
    pages, cur = [], []

    def lines_of(idx: list[int]) -> list[list[int]]:
        out, row = [], []
        for i in idx:
            trial = " ".join(words[j].text for j in row + [i])
            if row and f.getlength(trial) > width:
                out.append(row)
                row = [i]
            else:
                row.append(i)
        if row:
            out.append(row)
        return out

    def flush():
        if cur:
            pages.append(Page([words[i] for i in cur], [[cur.index(i) for i in r] for r in lines_of(cur)],
                              words[cur[0]].t0, words[cur[-1]].t1))
            cur.clear()

    for i, w in enumerate(words):
        if cur and (len(lines_of(cur + [i])) > MAX_LINES or len(cur) >= MAX_WORDS):
            flush()
        cur.append(i)
        if re.search(r"[.!?]$", w.text) or (re.search(r",$", w.text) and len(cur) >= 4):
            flush()
    flush()
    return pages


def build_pages(lines: list[str], takes: list[np.ndarray], starts: list[float], lead: float,
                rate: int, fonts: Path) -> list[Page]:
    f = band_font(fonts)
    pages = []
    for line, take, st in zip(lines, takes, starts):
        if not line or take is None or not len(take):
            continue
        pages += paginate(time_words(line, take, rate, st + lead), f)
    # Hold each page until the next one starts (no flicker in short pauses), capped at 0.6 s after
    # its last word, so the band clears in the long gap between slides.
    for a, b in zip(pages, pages[1:]):
        a.t1 = min(b.t0, a.t1 + 0.6)
    if pages:
        pages[-1].t1 += 0.6
    return pages


def render_page(page: Page, active: int, fonts: Path, accent) -> tuple[Image.Image, int, int]:
    f = band_font(fonts)
    lh = int(SIZE * LINE_H)
    rows = [" ".join(page.words[i].text for i in r) for r in page.lines]
    text_w = max(f.getlength(r) for r in rows)
    bw = int(min(BAND_RIGHT - BAND_LEFT, text_w + 2 * PAD_X))
    bh = int(lh * len(rows) + 2 * PAD_Y)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=18, fill=(8, 6, 15, 214))
    d.rectangle((0, 12, 5, bh - 13), fill=tuple(accent) + (255,))
    for li, r in enumerate(page.lines):
        x = (bw - f.getlength(rows[li])) / 2
        y = PAD_Y + li * lh
        for j in r:
            word = page.words[j].text
            col = tuple(accent) + (255,) if j == active else (246, 248, 252, 255) if j < active else (214, 220, 236, 255)
            d.text((x, y), word, font=f, fill=col)
            x += f.getlength(word + " ")
    x0 = BAND_LEFT + (BAND_RIGHT - BAND_LEFT - bw) // 2
    y0 = BAND_BOTTOM - bh
    return im, x0, y0


def geometry_problems(pages: list[Page], fonts: Path) -> list[str]:
    probs = []
    if SIZE < MIN_SIZE:
        probs.append(f"caption type {SIZE}px is under {MIN_SIZE}px")
    for p in pages:
        if len(p.lines) > MAX_LINES:
            probs.append(f"a page runs {len(p.lines)} lines")
        im, x0, y0 = render_page(p, -1, fonts, (224, 149, 106))
        if x0 < BAND_LEFT - 1 or x0 + im.width > SAFE_RIGHT or y0 + im.height > SAFE_BOTTOM or y0 < 700:
            probs.append(f"band outside the safe area at {x0},{y0} {im.width}x{im.height}")
    return probs


def placeholder_tag(fonts: Path) -> tuple[Image.Image, int, int]:
    f = ImageFont.truetype(str(fonts / "JetBrainsMono-Bold.ttf"), 34)
    txt = "PLACEHOLDER VOICE  NOT FOR POSTING"
    w = int(f.getlength(txt)) + 40
    im = Image.new("RGBA", (w, 64), (191, 10, 48, 235))
    ImageDraw.Draw(im).text((20, 12), txt, font=f, fill=(255, 255, 255, 255))
    return im, (W - w) // 2, 990


def burn(src: Path, dst: Path, pages: list[Page], fonts: Path, accent, placeholder: bool = False) -> dict:
    """Decode src, draw the band on every frame it covers, encode dst, copy the audio as is."""
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=r_frame_rate,width,height", "-of", "csv=p=0", str(src)],
                           capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h = int(probe[0]), int(probe[1])
    num, den = probe[2].split("/")
    fps = float(num) / float(den)
    if (w, h) != (W, H):
        raise SystemExit(f"captions: {src} is {w}x{h}, not {W}x{H}")
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", f"{fps:.6f}", "-i", "-", "-i", str(src), "-map", "0:v", "-map", "1:a?",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(dst)],
                           stdin=subprocess.PIPE)
    cache: dict[tuple[int, int], tuple[Image.Image, int, int]] = {}
    tag = placeholder_tag(fonts) if placeholder else None
    k, drawn = 0, 0
    size = W * H * 3
    while True:
        buf = dec.stdout.read(size)
        if len(buf) < size:
            break
        t = k / fps
        page_i = next((i for i, p in enumerate(pages) if p.t0 - 0.05 <= t < p.t1), None)
        if page_i is not None or tag:
            frame = Image.frombuffer("RGB", (W, H), buf, "raw", "RGB", 0, 1).copy()
            if page_i is not None:
                p = pages[page_i]
                active = max([j for j, wd in enumerate(p.words) if wd.t0 <= t] or [0])
                if t > p.words[-1].t1:
                    active = len(p.words)    # all spoken, none highlighted
                key = (page_i, active)
                if key not in cache:
                    cache[key] = render_page(p, active, fonts, accent)
                im, x0, y0 = cache[key]
                frame.paste(im, (x0, y0), im)
                drawn += 1
            if tag:
                frame.paste(tag[0], (tag[1], tag[2]), tag[0])
            buf = frame.tobytes()
        enc.stdin.write(buf)
        k += 1
    enc.stdin.close()
    if dec.wait() != 0 or enc.wait() != 0:
        raise SystemExit(f"captions: ffmpeg failed while burning {src.name}")
    return {"frames": k, "frames_with_band": drawn, "pages": len(pages)}
