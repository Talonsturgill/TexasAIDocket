"""The still deliverables of one story: carousel slides and PDF, the Pinterest pin, the share cards.

Every word set here comes from story.json and is checked against the owner's outgoing rules first
(no em or en dashes, colons or semicolons, never "pattern", never "it's not X, it's Y"). Art is
the story's own word-free plates; this file only sets type over them in the deck's typefaces
(Fraunces display, Manrope text, JetBrains Mono kickers) and the brand's dusk palette
(config/brand.yaml: night #08060F, caliche #E4D8C3, dusk gold #E0956A).
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NIGHT = (8, 6, 15)
INK = (246, 248, 252)
CALICHE = (228, 216, 195)
SOFT = (214, 226, 250)
NUMBERISH = re.compile(r"\d")

BANNED = [(re.compile(r"[—–]"), "an em or en dash"), (re.compile(r";"), "a semicolon"),
          (re.compile(r"(?<!\d):(?!\d)"), "a colon"), (re.compile(r"\bpatterns?\b", re.I), "the word pattern"),
          (re.compile(r"\bit'?s not\b[^.]{0,80}\bit'?s\b", re.I), "the it's not X, it's Y construction"),
          (re.compile(r"\bfollow (us|for)\b", re.I), "a follow line")]


def text_problems(label: str, text: str) -> list[str]:
    return [f"{label} carries {name}" for rx, name in BANNED if rx.search(text or "")]


class Type:
    def __init__(self, fonts: Path):
        self.fonts = fonts

    def _var(self, name, size, values):
        f = ImageFont.truetype(str(self.fonts / name), size)
        f.set_variation_by_axes(values)
        return f

    def display(self, size, weight=680):
        return self._var("Fraunces-Var.ttf", size, [min(144, size), weight, 0, 0])

    def text(self, size, weight=500):
        return self._var("Manrope-Var.ttf", size, [weight])

    def mono(self, size):
        return ImageFont.truetype(str(self.fonts / "JetBrainsMono-Medium.ttf"), size)


def cover_fit(im: Image.Image, w: int, h: int, focus_y: float = 0.5) -> Image.Image:
    s = max(w / im.width, h / im.height)
    r = im.convert("RGB").resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x = (r.width - w) // 2
    y = int((r.height - h) * focus_y)
    return r.crop((x, y, x + w, y + h))


def wrap(text: str, f, width: int) -> list[str]:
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


def fit(text: str, make, width: int, max_lines: int, hi: int, lo: int, max_h: int | None = None):
    for size in range(hi, lo - 1, -2):
        f = make(size)
        lines = wrap(text, f, width)
        if len(lines) <= max_lines and all(f.getlength(l) <= width for l in lines) and \
                (max_h is None or len(lines) * size * 1.1 <= max_h):
            return f, lines, size
    f = make(lo)
    return f, wrap(text, f, width), lo


def shade(im: Image.Image, top: float, bottom: float, start: float = 0.0, end: float = 1.0) -> Image.Image:
    """A vertical night gradient from opacity `top` at `start` to `bottom` at `end` (fractions of height)."""
    w, h = im.size
    ys = np.linspace(0, 1, h)[:, None]
    a = np.clip((ys - start) / max(1e-6, end - start), 0, 1)
    alpha = (top + (bottom - top) * a) * 255
    over = Image.new("RGB", (w, h), NIGHT)
    mask = Image.fromarray(np.repeat(alpha, w, axis=1).astype(np.uint8))
    return Image.composite(over, im.convert("RGB"), mask)


def draw_words(d, xy, lines, f, size, accent, ink=INK, lh=1.1, shadow=True):
    x0, y = xy
    for line in lines:
        x = x0
        for word in line.split(" "):
            col = accent if NUMBERISH.search(word) else ink
            if shadow:
                d.text((x + 2, y + 3), word, font=f, fill=(0, 0, 0))
            d.text((x, y), word, font=f, fill=col)
            x += f.getlength(word + " ")
        y += int(size * lh)
    return y


def tracked(d, xy, text, f, fill, spacing=2.2):
    x, y = xy
    for ch in text.upper():
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch) + spacing
    return x


def contrast(a, b) -> float:
    def lum(c):
        c = [v / 255 for v in c]
        c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def region_contrast(im: Image.Image, box, ink=INK) -> float:
    """Contrast of the ink against the brightest 10 percent of the background under the text box."""
    crop = np.asarray(im.convert("RGB").crop(box)).reshape(-1, 3).astype(float)
    lum = crop @ np.array([0.2126, 0.7152, 0.0722])
    bright = crop[lum >= np.percentile(lum, 90)].mean(axis=0)
    return contrast(ink, tuple(bright))


# ---------------------------------------------------------------- carousel (LinkedIn PDF, 1080x1350)

def carousel_slide(T: Type, plate: Path, kicker: str, headline: str, body: str, n: int, total: int,
                   accent) -> Image.Image:
    W, H = 1080, 1350
    im = shade(cover_fit(Image.open(plate), W, H), 0.05, 0.92, 0.30, 0.78)
    d = ImageDraw.Draw(im)
    mono = T.mono(26)
    tracked(d, (72, 76), kicker, mono, SOFT)
    cnt = f"{n:02d} / {total:02d}"
    d.text((W - 72 - mono.getlength(cnt), 76), cnt, font=mono, fill=SOFT)
    hf, hl, hs = fit(headline, T.display, W - 144, 4, 86, 54)
    bf = T.text(36, 500)
    bl = wrap(body, bf, W - 144) if body else []
    body_h = len(bl) * 50
    y = H - 130 - body_h - len(hl) * int(hs * 1.08) - (34 if bl else 0)
    box = (72, y, W - 72, H - 120)
    im.info["title_contrast"], im.info["title_px"] = round(region_contrast(im, box), 2), hs
    y = draw_words(d, (72, y), hl, hf, hs, accent, lh=1.08)
    if bl:
        y += 34
        for line in bl:
            d.text((72, y), line, font=bf, fill=CALICHE)
            y += 50
    d.rectangle((72, H - 78, 72 + 56, H - 74), fill=accent)
    d.text((72 + 72, H - 92), "TEXAS AI DOCKET", font=T.mono(22), fill=SOFT)
    return im


def end_slide(T: Type, plate: Path, headline: str, body: str, n: int, total: int, accent) -> Image.Image:
    W, H = 1080, 1350
    im = shade(cover_fit(Image.open(plate), W, H).filter(ImageFilter.GaussianBlur(18)), 0.72, 0.9)
    d = ImageDraw.Draw(im)
    hf, hl, hs = fit(headline, T.display, W - 144, 4, 80, 54)
    y = draw_words(d, (72, 420), hl, hf, hs, accent, lh=1.08)
    bf = T.text(36, 500)
    for line in wrap(body, bf, W - 144):
        y += 0
        d.text((72, y + 30), line, font=bf, fill=CALICHE)
        y += 50
    d.text((72, H - 220), "texasaidocket.com", font=T.mono(38), fill=accent)
    d.text((72, H - 160), "The public record of AI decisions in Texas", font=T.text(30, 500), fill=SOFT)
    mono = T.mono(26)
    cnt = f"{n:02d} / {total:02d}"
    d.text((W - 72 - mono.getlength(cnt), 76), cnt, font=mono, fill=SOFT)
    return im


def save_pdf(slides: list[Image.Image], out: Path) -> None:
    rgb = [s.convert("RGB") for s in slides]
    rgb[0].save(out, "PDF", save_all=True, append_images=rgb[1:], resolution=72.0)


# ---------------------------------------------------------------- Pinterest pin (1000x1500)

def pin(T: Type, art: Path, title: str, subtitle: str, accent) -> Image.Image:
    W, H = 1000, 1500
    im = shade(cover_fit(Image.open(art), W, H, 0.6), 0.88, 0.05, 0.0, 0.55)
    im = shade(im, 0.0, 0.75, 0.80, 1.0)
    d = ImageDraw.Draw(im)
    tracked(d, (64, 70), "TEXAS AI DOCKET", T.mono(26), SOFT)
    hf, hl, hs = fit(title, T.display, W - 128, 4, 104, 64, 520)
    box = (64, 130, 64 + int(max(hf.getlength(l) for l in hl)), 130 + int(len(hl) * hs * 1.06))
    im.info["title_contrast"] = round(region_contrast(im, box), 2)   # measured before the words go on
    im.info["title_px"] = hs
    y = draw_words(d, (64, 130), hl, hf, hs, accent, lh=1.06)
    sf = T.text(38, 600)
    for line in wrap(subtitle, sf, W - 128)[:3]:
        d.text((64, y + 22), line, font=sf, fill=CALICHE)
        y += 52
    d.rectangle((64, H - 96, 64 + 56, H - 92), fill=accent)
    d.text((64 + 72, H - 112), "texasaidocket.com", font=T.mono(30), fill=INK)
    return im


# ---------------------------------------------------------------- share cards (X, Bluesky, Telegram)

def card(T: Type, art: Path, kicker: str, headline: str, accent, size=(1600, 900)) -> Image.Image:
    W, H = size
    wide = W > H
    if wide:
        im = cover_fit(Image.open(art), W, H)
        im = Image.fromarray(np.asarray(im)).copy()
        im = shade_left(im, 0.94, 0.0, 0.0, 0.66)
        d = ImageDraw.Draw(im)
        tracked(d, (72, 72), kicker, T.mono(26), SOFT)
        hf, hl, hs = fit(headline, T.display, int(W * 0.52), 5, 84, 52, H - 260)
        box = (72, 140, 72 + int(max(hf.getlength(l) for l in hl)), 140 + int(len(hl) * hs * 1.08))
        im.info["title_contrast"], im.info["title_px"] = round(region_contrast(im, box), 2), hs
        draw_words(d, (72, 140), hl, hf, hs, accent, lh=1.08)
        d.rectangle((72, H - 82, 128, H - 78), fill=accent)
        d.text((144, H - 98), "TEXAS AI DOCKET", font=T.mono(24), fill=SOFT)
    else:
        im = shade(cover_fit(Image.open(art), W, H), 0.0, 0.94, 0.38, 0.80)
        d = ImageDraw.Draw(im)
        tracked(d, (72, 76), kicker, T.mono(26), SOFT)
        hf, hl, hs = fit(headline, T.display, W - 144, 5, 92, 56)
        y0 = H - 150 - len(hl) * int(hs * 1.08)
        box = (72, y0, 72 + int(max(hf.getlength(l) for l in hl)), y0 + int(len(hl) * hs * 1.08))
        im.info["title_contrast"], im.info["title_px"] = round(region_contrast(im, box), 2), hs
        draw_words(d, (72, y0), hl, hf, hs, accent, lh=1.08)
        d.rectangle((72, H - 82, 128, H - 78), fill=accent)
        d.text((144, H - 98), "TEXAS AI DOCKET", font=T.mono(24), fill=SOFT)
    return im


def shade_left(im: Image.Image, left: float, right: float, start: float, end: float) -> Image.Image:
    w, h = im.size
    xs = np.linspace(0, 1, w)[None, :]
    a = np.clip((xs - start) / max(1e-6, end - start), 0, 1)
    alpha = (left + (right - left) * a) * 255
    over = Image.new("RGB", (w, h), NIGHT)
    mask = Image.fromarray(np.repeat(alpha, h, axis=0).astype(np.uint8))
    return Image.composite(over, im.convert("RGB"), mask)
