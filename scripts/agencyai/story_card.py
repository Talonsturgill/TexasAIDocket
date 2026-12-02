#!/usr/bin/env python3
"""story_card.py — the slides for an agency AI story, drawn from the checked story file.

A find in the agency AI register is news the morning it is read, so its story ships the same
morning as a short typographic deck in the house palette (config/brand.yaml, Big Bend at dusk)
rather than through the daily deck's art studio. Every word on a slide is copied from the story
file that `stories.py check` passed, and the last slide names the source. Nothing is invented
here, and no figure is drawn that the story did not already carry.

    story_card.py --story story.json --out DIR      slide-01.png ... and carousel.pdf
    story_card.py --self-test
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "assets" / "fonts"
W, H = 1080, 1350
M = 96
DEEP, PANEL, LINE = "#0F0C1C", "#191530", "#2B2447"
CALICHE, DUST, GOLD, EMBER = "#E4D8C3", "#C9B393", "#E0956A", "#B4664F"
SOURCE_SLIDE = {"kicker": "Where this comes from",
                "headline": "Read from the state's own records",
                "body": ("Vendors on DIR cooperative contracts report every sale to a state agency. "
                         "Each figure here is what they reported to DIR. Every purchase has its "
                         "own page at texasaidocket.com")}


def font(name: str, size: int, weight: int | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if weight is not None:
        try:
            axes = f.get_variation_axes()
            f.set_variation_by_axes([weight if a.get("name") in (b"Weight", "Weight") else
                                     a.get("default", a["minimum"]) for a in axes])
        except (OSError, AttributeError, KeyError):
            pass
    return f


def wrap(draw: ImageDraw.ImageDraw, text: str, f, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, name, weight, width, start, floor, max_lines):
    size = start
    while size > floor:
        f = font(name, size, weight)
        lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines:
            return f, lines
        size -= 4
    f = font(name, floor, weight)
    return f, wrap(draw, text, f, width)


def slide(s: dict, n: int, total: int) -> Image.Image:
    im = Image.new("RGB", (W, H), DEEP)
    d = ImageDraw.Draw(im)
    # A low horizon band, the one ornament, in the palette's dusk family.
    for i in range(260):
        t = i / 260
        c = tuple(int(a + (b - a) * t) for a, b in zip((15, 12, 28), (52, 30, 44)))
        d.line([(0, H - 260 + i), (W, H - 260 + i)], fill=c)
    d.rectangle([M, M, M + 64, M + 6], fill=GOLD)
    d.text((M, M + 28), "TEXAS AI DOCKET", font=font("JetBrainsMono-Bold.ttf", 28), fill=CALICHE)
    d.text((W - M, M + 28), f"{n}/{total}", font=font("JetBrainsMono-Medium.ttf", 28),
           fill=DUST, anchor="ra")
    y = 300
    kf = font("JetBrainsMono-Medium.ttf", 30)
    d.text((M, y), (s.get("kicker") or "").upper(), font=kf, fill=GOLD)
    y += 70
    hf, hl = fit(d, s.get("headline") or "", "Fraunces-Var.ttf", 640, W - 2 * M, 104, 56, 4)
    for line in hl:
        d.text((M, y), line, font=hf, fill=CALICHE)
        y += int(hf.size * 1.12)
    y += 40
    d.line([(M, y), (W - M, y)], fill=LINE, width=2)
    y += 44
    bf, bl = fit(d, s.get("body") or "", "Manrope-Var.ttf", 500, W - 2 * M, 44, 30, 7)
    for line in bl:
        d.text((M, y), line, font=bf, fill=DUST)
        y += int(bf.size * 1.42)
    d.text((M, H - M - 10), "Source  DIR vendor sales reports, Texas Open Data Portal",
           font=font("JetBrainsMono-Regular.ttf", 24), fill=CALICHE, anchor="ls")
    return im


def render(story: dict, out: Path) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    slides = list(story["slides"]) + [SOURCE_SLIDE]
    paths = []
    for i, s in enumerate(slides, 1):
        p = out / f"slide-{i:02d}.png"
        slide(s, i, len(slides)).save(p, optimize=True)
        paths.append(p)
    ims = [Image.open(p).convert("RGB") for p in paths]
    ims[0].save(out / "carousel.pdf", save_all=True, append_images=ims[1:], resolution=150)
    return paths


def self_test() -> int:
    story = {"slides": [{"kicker": "New in the register", "headline": "An agency buys an AI tool "
                         "through a state contract with a long name", "body": "Body " * 40},
                        {"kicker": "The figure", "headline": "$1,200,000", "body": "Reported."},
                        {"kicker": "When", "headline": "May 19th, 2026", "body": "First order."}]}
    with tempfile.TemporaryDirectory() as tmp:
        paths = render(story, Path(tmp))
        ok = len(paths) == 4 and all(Image.open(p).size == (W, H) for p in paths) and \
            (Path(tmp) / "carousel.pdf").stat().st_size > 0
    print("story_card self-test:", "ok" if ok else "FAIL")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story")
    ap.add_argument("--out")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not (a.story and a.out):
        ap.error("--story and --out are required")
    paths = render(json.loads(Path(a.story).read_text(encoding="utf-8")), Path(a.out))
    for p in paths:
        print(p)
    print(Path(a.out) / "carousel.pdf")
    return 0


if __name__ == "__main__":
    sys.exit(main())
