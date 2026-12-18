#!/usr/bin/env python3
"""The 2:3 Pinterest pin, and the Telegram alert card, set over a story's own art.

Owner, December 6th, 2026: "why don't you make our Pinterest actually nice?" The standard set that
day: tall 2:3 custom art per story with a title a reader can read in the grid, never a reused
square or a deck slide. Pinterest had 0 impressions in 30 days on 19 pins that were silent 9:16
deck videos and 4:5 slides.

So every Texas pin is built here, from the story's OWN word-free art (the daily edition's clean
cover plate from scripts/carousel/reel_plates.py, a velocity post's scene plate), cropped to
1000x1500, with the hook set large in the top of the frame where a thumb decides:

  * Fraunces display for the hook, 104 px down to 64 px in up to four lines. At Pinterest's grid
    width of about 236 px a 64 px title renders near 15 px, the smallest that reads, so a title
    that only fits smaller is refused rather than shrunk (write it shorter).
  * The night wash under the hook is measured, not assumed. Contrast is read between the ink and
    the brightest tenth of the background under the title box, before the words go on, and the
    wash is deepened step by step until it reaches 4.5 to 1 (WCAG AA for body text). Art that
    cannot reach it with the deepest wash is refused.
  * The wash is LOOK V2's, never black (December 18th, 2026). It takes the tone's deep hue from
    assets/js/txlook.js (TXLOOK.TONES low, lifted toward the tone's fill until it clears L* 20) so the
    band leans violet or navy, and the near black share of the title band (L* under value_register's
    DARK) is measured and refused over value_register's V2_FRAME_DARK. Until then the wash was NIGHT
    (8, 6, 15) at 0.88 to 0.97, an L* 2 band reviewers flagged on two velocity pins of December 17th.
  * The words obey the owner's rules for anything published (no em or en dash, colon, semicolon,
    the word pattern, "it's not X, it's Y" or a follow line).

Next to the image it writes <image>.pin.json with the image's SHA-256, its size, the measured
contrast and title size. scripts/upload_post_rest.py refuses a Pinterest image without that record,
or whose record does not match the bytes, so a slide, a square or a hand-made image never reaches
Pinterest. The deck kit this was ported from is the December 7th build kit's stills.py.

  python3 scripts/pinterest_pin.py pin --art <plate.png> --title "<hook>" --subtitle "<dek>" \
      [--accent "#E0956A"] [--tone explainer] --out <pin.png>
  python3 scripts/pinterest_pin.py card --kicker "BILL FILED" --headline "<line>" --out <card.png>
  python3 scripts/pinterest_pin.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts" / "carousel"))
import value_register  # noqa: E402
FONTS = REPO / "assets" / "fonts"
BUILDER = "scripts/pinterest_pin.py"
PIN_W, PIN_H = 1000, 1500
CARD_W, CARD_H = 1200, 675
MIN_CONTRAST = 4.5
MIN_TITLE_PX = 64
MAX_TITLE_PX = 104

NIGHT = (8, 6, 15)   # the Telegram alert card's ground only; a pin's wash is the tone's (wash_colour)
TXLOOK = REPO / "assets" / "js" / "txlook.js"
TONES = ("wonder", "explainer", "win", "watch", "people")
DEFAULT_TONE = "explainer"
WASH_MIN_L = 20.0    # the wash's own L*, clear of value_register.DARK so the band is never near black
INK = (246, 248, 252)
CALICHE = (228, 216, 195)
SOFT = (214, 226, 250)
DUSK_GOLD = "#E0956A"
NUMBERISH = re.compile(r"\d")

BANNED = [(re.compile(r"[—–]"), "an em or en dash"), (re.compile(r";"), "a semicolon"),
          (re.compile(r"(?<!\d):(?!\d)"), "a colon"), (re.compile(r"\bpatterns?\b", re.I), "the word pattern"),
          (re.compile(r"\bit'?s not\b[^.]{0,80}\bit'?s\b", re.I), "the it's not X, it's Y construction"),
          (re.compile(r"\bfollow (us|for)\b", re.I), "a follow line")]


class Refused(ValueError):
    pass


def text_problems(label: str, text: str) -> list[str]:
    return [f"{label} carries {name}" for rx, name in BANNED if rx.search(text or "")]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def rgb(value) -> tuple:
    if isinstance(value, (tuple, list)):
        return tuple(int(v) for v in value[:3])
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", str(value).strip())
    if not m:
        raise Refused("accent must be a #RRGGBB colour, not " + repr(value))
    h = m.group(1)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


class Type:
    def __init__(self, fonts: Path = FONTS):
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
    """(font, lines, size) at the largest size that fits, or None when even `lo` does not."""
    for size in range(hi, lo - 1, -2):
        f = make(size)
        lines = wrap(text, f, width)
        if len(lines) <= max_lines and all(f.getlength(l) <= width for l in lines) and \
                (max_h is None or len(lines) * size * 1.1 <= max_h):
            return f, lines, size
    return None


def tone_palette(tone: str, source: Path = TXLOOK) -> dict:
    """The tone's `low` and `fill` hex from TXLOOK.TONES, read from the engine so the two never drift."""
    if tone not in TONES:
        raise Refused(f"no LOOK V2 tone {tone!r}; one of {', '.join(TONES)}")
    text = source.read_text(encoding="utf-8")
    block = re.search(r"\b" + tone + r":\s*\{(.*?)\n\s*\}", text, re.S)
    found = {k: re.search(k + r':\s*"(#[0-9a-fA-F]{6})"', block.group(1)) if block else None for k in ("low", "fill")}
    if not all(found.values()):
        raise Refused(f"assets/js/txlook.js has no low and fill for tone {tone}")
    return {k: rgb(m.group(1)) for k, m in found.items()}


def lstar(colour) -> float:
    return float(value_register.lab_lc(np.array([colour], float))[0][0])


def wash_colour(tone: str = DEFAULT_TONE) -> tuple:
    """The tone's deep hue, lifted from `low` toward `fill` until it clears WASH_MIN_L."""
    pal = tone_palette(tone)
    low, fill = np.array(pal["low"], float), np.array(pal["fill"], float)
    for t in np.linspace(0, 1, 41):
        c = tuple(int(round(v)) for v in low + (fill - low) * t)
        if lstar(c) >= WASH_MIN_L:
            return c
    return tuple(int(v) for v in fill)


def near_black(im: Image.Image, box=None) -> float:
    """Share of the region at L* under value_register.DARK, the LOOK V2 near black line."""
    region = np.asarray(im.convert("RGB").crop(box) if box else im.convert("RGB"), float)
    return float((value_register.lab_lc(region)[0] < value_register.DARK).mean())


def shade(im: Image.Image, top: float, bottom: float, start: float = 0.0, end: float = 1.0,
          colour=NIGHT) -> Image.Image:
    """A vertical gradient of `colour` from opacity `top` at `start` to `bottom` at `end` (fractions of height)."""
    w, h = im.size
    ys = np.linspace(0, 1, h)[:, None]
    a = np.clip((ys - start) / max(1e-6, end - start), 0, 1)
    alpha = (top + (bottom - top) * a) * 255
    over = Image.new("RGB", (w, h), tuple(colour))
    mask = Image.fromarray(np.repeat(alpha, w, axis=1).astype(np.uint8))
    return Image.composite(over, im.convert("RGB"), mask)


def draw_words(d, xy, lines, f, size, accent, ink=INK, lh=1.06, shadow=True):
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


def _words_ok(title: str, subtitle: str) -> None:
    problems = text_problems("the pin title", title) + text_problems("the pin subtitle", subtitle)
    if not title.strip():
        problems.append("the pin needs a title")
    if "#" in title + subtitle:
        problems.append("the pin carries a hashtag")
    if problems:
        raise Refused("; ".join(problems))


# ---------------------------------------------------------------- the pin (1000x1500)

def render_pin(art: Path, title: str, subtitle: str, accent=DUSK_GOLD, T: Type | None = None,
               tone: str = DEFAULT_TONE, wash=None):
    """(image, facts). Refuses words that break the rules, a title that only fits under 64 px, art
    whose title band can't reach 4.5 to 1 with the deepest wash, and a title band over LOOK V2's
    near black frame cap. `wash` overrides the tone's colour (the self-test's old NIGHT band)."""
    T = T or Type()
    wash = tuple(wash) if wash is not None else wash_colour(tone)
    _words_ok(title, subtitle)
    accent = rgb(accent)
    base = cover_fit(Image.open(art), PIN_W, PIN_H, 0.6)
    found = fit(title, T.display, PIN_W - 128, 4, MAX_TITLE_PX, MIN_TITLE_PX, 520)
    if found is None:
        raise Refused(f"the pin title does not fit four lines at {MIN_TITLE_PX} px, the smallest that reads "
                      "in the Pinterest grid; write it shorter")
    hf, hl, hs = found
    box = (64, 130, 64 + int(max(hf.getlength(l) for l in hl)), 130 + int(len(hl) * hs * 1.06))
    measured = 0.0
    for top in (0.88, 0.92, 0.95, 0.97):
        # The wash holds at full strength over the whole title block and the dek, then fades out
        # over a fifth of the frame, so the art below the words stays as it was made.
        hold = min(0.7, (box[3] + 190) / PIN_H)
        im = shade(base, top, 0.05, hold, hold + 0.2, colour=wash)
        im = shade(im, 0.0, 0.75, 0.80, 1.0, colour=wash)
        measured = round(region_contrast(im, box), 2)   # measured before the words go on
        if measured >= MIN_CONTRAST:
            break
    else:
        raise Refused(f"the art under the pin title reaches only {measured} to 1 with the deepest wash "
                      f"(needs {MIN_CONTRAST}); use darker or quieter art at the top")
    band = (0, 0, PIN_W, int(hold * PIN_H))
    dark = round(near_black(im, band), 3)               # the band this builder lays, before the words
    if dark > value_register.V2_FRAME_DARK:
        raise Refused(f"{dark} of the pin's title band is near black (L* under {value_register.DARK:g}), over "
                      f"LOOK V2's frame cap of {value_register.V2_FRAME_DARK}; the wash must lean violet or navy")
    d = ImageDraw.Draw(im)
    tracked(d, (64, 70), "TEXAS AI DOCKET", T.mono(26), SOFT)
    y = draw_words(d, (64, 130), hl, hf, hs, accent)
    sf = T.text(38, 600)
    for line in wrap(subtitle, sf, PIN_W - 128)[:3] if subtitle.strip() else []:
        d.text((64, y + 22), line, font=sf, fill=CALICHE)
        y += 52
    d.rectangle((64, PIN_H - 96, 64 + 56, PIN_H - 92), fill=accent)
    d.text((64 + 72, PIN_H - 112), "texasaidocket.com", font=T.mono(30), fill=INK)
    return im, {"title": title, "subtitle": subtitle, "title_contrast": measured, "title_px": hs,
                "title_lines": len(hl), "tone": tone, "wash": "#%02x%02x%02x" % wash,
                "title_band_near_black": dark}


def write_record(out: Path, facts: dict, kind: str, art: Path | None = None) -> Path:
    im = Image.open(out)
    record = {"builder": BUILDER, "kind": kind, "image_sha256": sha256(out), "width": im.width,
              "height": im.height, **facts}
    if art is not None:
        record["art_sha256"] = sha256(art)
    side = out.with_name(out.name + ".pin.json")
    side.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")
    return side


def save(im: Image.Image, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() in {".jpg", ".jpeg"}:
        im.convert("RGB").save(out, "JPEG", quality=92, optimize=True)
    elif out.suffix.lower() == ".png":
        im.convert("RGB").save(out, "PNG", optimize=True)
    else:
        raise Refused("write the pin as .png or .jpg")


def build_pin(art: Path, title: str, subtitle: str, out: Path, accent=DUSK_GOLD, tone: str = DEFAULT_TONE) -> dict:
    art, out = Path(art), Path(out)
    if not art.is_file():
        raise Refused(f"art not found: {art}")
    im, facts = render_pin(art, title, subtitle, accent, tone=tone)
    save(im, out)
    side = write_record(out, facts, "pin", art)
    return {"path": str(out), "sha256": sha256(out), "record": str(side), **facts}


# ---------------------------------------------------------------- the Telegram alert card (1200x675)

def render_card(kicker: str, headline: str, line: str = "", accent=DUSK_GOLD, T: Type | None = None):
    """A typographic card on the brand's dusk ground, for an alert with no art of its own (a bill)."""
    T = T or Type()
    _words_ok(headline, (kicker or "") + " " + (line or ""))
    accent = rgb(accent)
    ys = np.linspace(0, 1, CARD_H)[:, None, None]
    top, low = np.array([15, 12, 28], float), np.array([74, 42, 38], float)
    ground = (top + (low - top) * ys ** 2.2) * np.ones((1, CARD_W, 1))
    xs = np.linspace(0, 1, CARD_W)[None, :, None]
    glow = np.exp(-((xs - 0.78) / 0.35) ** 2) * np.exp(-((ys - 1.0) / 0.22) ** 2)
    ground = ground + glow * np.array(accent, float) * 0.45
    im = Image.fromarray(np.clip(ground, 0, 255).astype("uint8"))
    found = fit(headline, T.display, CARD_W - 144, 3, 84, 48, CARD_H - 300)
    if found is None:
        raise Refused("the card headline does not fit three lines at 48 px; write it shorter")
    hf, hl, hs = found
    box = (72, 150, 72 + int(max(hf.getlength(l) for l in hl)), 150 + int(len(hl) * hs * 1.08))
    measured = round(region_contrast(im, box), 2)
    if measured < MIN_CONTRAST:
        raise Refused(f"the card ground reaches only {measured} to 1 under the headline")
    d = ImageDraw.Draw(im)
    tracked(d, (72, 78), kicker or "TEXAS AI DOCKET", T.mono(26), SOFT)
    y = draw_words(d, (72, 150), hl, hf, hs, accent, lh=1.08)
    tf = T.text(32, 600)
    for text in wrap(line, tf, CARD_W - 144)[:2] if line else []:
        d.text((72, y + 18), text, font=tf, fill=CALICHE)
        y += 44
    d.rectangle((72, CARD_H - 82, 128, CARD_H - 78), fill=accent)
    d.text((144, CARD_H - 98), "TEXAS AI DOCKET  texasaidocket.com", font=T.mono(24), fill=SOFT)
    return im, {"title": headline, "title_contrast": measured, "title_px": hs}


def build_card(kicker: str, headline: str, line: str, out: Path, accent=DUSK_GOLD) -> dict:
    out = Path(out)
    im, facts = render_card(kicker, headline, line, accent)
    save(im, out)
    side = write_record(out, facts, "card")
    return {"path": str(out), "sha256": sha256(out), "record": str(side), **facts}


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    fails = []

    def ok(label, cond):
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            fails.append(label)

    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        # A plate like the deck's: 4:5 at 2x, a bright dusk sky over dark ground.
        sky = np.zeros((2700, 2160, 3), dtype=np.uint8)
        sky[:, :] = (40, 30, 60)
        sky[:1200, :] = (236, 200, 150)
        plate = t / "slide-01-plate.png"
        Image.fromarray(sky).save(plate)
        good = build_pin(plate, "Lubbock data center rules, setbacks and noise limits explained",
                         "Council moved the vote to January 26th", t / "pin.png")
        im = Image.open(t / "pin.png")
        side = json.loads((t / "pin.png.pin.json").read_text())
        ok("the pin is 1000x1500", im.size == (PIN_W, PIN_H))
        ok("the record names the bytes, the size and the builder",
           side["image_sha256"] == sha256(t / "pin.png") and side["builder"] == BUILDER
           and (side["width"], side["height"]) == (PIN_W, PIN_H))
        ok("the title contrast is measured and at least 4.5 to 1 over a bright sky",
           side["title_contrast"] >= MIN_CONTRAST)
        ok("the title is set at 64 px or more", side["title_px"] >= MIN_TITLE_PX and good["title_px"] == side["title_px"])
        for bad in ("Lubbock rules: what changed", "Lubbock rules — what changed", "A new pattern in Lubbock",
                    "Follow us for Lubbock"):
            try:
                build_pin(plate, bad, "", t / "bad.png")
                ok("refused " + bad, False)
            except Refused:
                ok("refused " + bad, True)
        try:
            build_pin(plate, " ".join(["Commissioners"] * 30), "", t / "long.png")
            ok("a title that only fits under 64 px is refused", False)
        except Refused:
            ok("a title that only fits under 64 px is refused", True)
        white = t / "white.png"
        Image.new("RGB", (2160, 2700), (255, 255, 255)).save(white)
        got = build_pin(white, "Austin data center noise rules explained", "", t / "white-pin.png")
        ok("pure white art still reaches 4.5 to 1 because the wash is deepened until it does",
           got["title_contrast"] >= MIN_CONTRAST)
        for tone in TONES:
            c = wash_colour(tone)
            ok(f"the {tone} wash is the tone's deep hue at L* {lstar(c):.1f}, clear of near black",
               lstar(c) >= WASH_MIN_L and lstar(c) < 40 and value_register.lab_lc(np.array([c], float))[1][0] >= 12)
        ok("the pin records its tone and a title band under the near black cap",
           side["tone"] == DEFAULT_TONE and side["title_band_near_black"] <= value_register.V2_FRAME_DARK)
        ok("white art keeps its band clear of near black too", got["title_band_near_black"] <= value_register.V2_FRAME_DARK)
        try:
            render_pin(white, "Austin data center noise rules explained", "", wash=NIGHT)
            ok("the old NIGHT wash is refused as a near black band", False)
        except Refused as e:
            ok("the old NIGHT wash is refused as a near black band", "near black" in str(e))
        warm = build_pin(plate, "Lubbock data center rules explained", "", t / "watch.png", tone="watch")
        ok("a tone can be named", warm["tone"] == "watch" and warm["title_contrast"] >= MIN_CONTRAST)
        card = build_card("BILL FILED", "SB 481 was filed in the Texas Senate on December 3rd, 2026",
                          "Relating to artificial intelligence in state agencies", t / "card.png")
        ok("the alert card is 1200x675 with a measured headline",
           Image.open(t / "card.png").size == (CARD_W, CARD_H) and card["title_contrast"] >= MIN_CONTRAST)
    print(f"{'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("pin", help="the 2:3 Pinterest pin over the story's own art")
    p.add_argument("--art", type=Path, required=True, help="word-free art: the cover plate or a scene plate")
    p.add_argument("--title", required=True, help="the hook set on the pin")
    p.add_argument("--subtitle", default="", help="one short dek under the hook")
    p.add_argument("--accent", default=DUSK_GOLD, help="the story's accent, #RRGGBB (figures take it)")
    p.add_argument("--tone", default=DEFAULT_TONE, choices=TONES, help="the deck's or post's LOOK V2 tone (the wash's hue)")
    p.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("card", help="a typographic Telegram alert card, for an alert with no art")
    c.add_argument("--kicker", default="TEXAS AI DOCKET")
    c.add_argument("--headline", required=True)
    c.add_argument("--line", default="")
    c.add_argument("--accent", default=DUSK_GOLD)
    c.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    try:
        if a.cmd == "pin":
            print(json.dumps(build_pin(a.art, a.title, a.subtitle, a.out, a.accent, a.tone)))
        elif a.cmd == "card":
            print(json.dumps(build_card(a.kicker, a.headline, a.line, a.out, a.accent)))
        else:
            ap.print_help()
            return 2
    except Refused as e:
        print("REFUSED: " + str(e), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
