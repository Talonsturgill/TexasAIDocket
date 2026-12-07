#!/usr/bin/env python3
"""og.py — the card a shared link becomes.

WHY THIS EXISTS

The site declared four Open Graph tags and none of them was an image. Every link to this record
pasted into Slack, iMessage, LinkedIn or X rendered as a bare blue string. The sibling ships
eleven tags including a card with its dimensions and alt text, and the difference is whether a
shared link looks like a publication or like somebody's stray URL.

WHAT IT DRAWS, AND WHAT IT DELIBERATELY DOES NOT

The flag's hoist on the record's own ground: the dusk field this site is set on, a band of flag
blue, and the Lone Star. Geometry only.

**THE HEADLINE IS ON THE CARD**, set in the record's own display face. It was first drawn by
`truetype.py`, a dependency-free glyph reader, and that reader could not do two things the face
needs: fill overlapping contours by the nonzero rule, and apply the variable axes. Every card
therefore shipped with holes at the letter joints, set at weight 900 with Wonky on. Since
2026-12-07 the text is drawn by FreeType through the site's pinned Pillow, the same route the
cover already took, at the brand's display instance. See `HEAD_AXES`.

Every decision and article keeps its own headline card. The bill tracker, each bill, the record
and services have page cards (`page_card`), so a shared bill no longer looks like the front page.
The publication itself has a separately composed cover: a sculpted Texas county map on stacked
record sheets, with a masthead large enough to read on a phone. `og_cover.py` renders the real
county geometry without a browser or network access.

THE BACKGROUND IS COMPUTED ONCE. A card is 756,000 pixels and 58 of them in a Python loop would
add minutes to a build that already takes forty seconds, twice over because `site_fresh_check`
rebuilds. The ground, the band and the star are identical on every card, so they are rendered
once into a template and each card copies it and paints only where a glyph actually falls.

THE SIZE IS THE SPEC. 1200 by 630 is what every consumer crops to, and declaring
`og:image:width` and `og:image:height` is what stops a client guessing and reserving the wrong
box while it loads.

    og.py --self-test
    og.py --write out/<date>/tmp/og.png
"""
from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import favicon                                                         # noqa: E402
import grain                                                           # noqa: E402
import mark                                                            # noqa: E402
import og_cover                                                        # noqa: E402
import theme                                                           # noqa: E402

W, H = 1200, 630

# The record's own ground and the statutory flag colours, the same values the page is set in.
GROUND = (0x14, 0x10, 0x20)          # Big Bend at dusk, the site's base
BLUE = favicon.BLUE                  # PMS 281 as derived in brand.yaml
WHITE = favicon.WHITE

# The hoist panel: a vertical band on the left, the flag's own proportion. The star sits in it
# at the size the statute gives it, so the card is the same geometry as the tab icon and the
# wordmark rather than a third drawing of the same idea.
BAND_W = int(W * 0.34)
STAR_R = (BAND_W * 0.75) / 2 * 0.62


def _grain_plane() -> bytes:
    """The site's own film grain, tiled, so the card's field is the page's field.

    Two thirds of this card is the dusk ground and a perfectly flat field is the loudest tell
    of an image nobody designed, which is the same argument `grain.py` makes for the site
    itself. Reusing that generator rather than writing a second noise source means the card and
    the page are textured identically, and it costs one tile.
    """
    return grain._noise(grain.SIZE, grain.STRENGTH, grain.SEED)


def pixels() -> bytes:
    """The card as raw RGB, drawn as flat regions with one antialiased star."""
    star = favicon.coverage(
        size=H, poly=mark.star_points(BAND_W / 2 * (H / H), H / 2, STAR_R), box=H)
    full = favicon.SS * favicon.SS
    g, gs = _grain_plane(), grain.SIZE
    out = bytearray(W * H * 3)
    for y in range(H):
        row = y * W * 3
        for x in range(W):
            i = row + x * 3
            base = BLUE if x < BAND_W else GROUND
            if x >= BAND_W:
                # The grain, at a fraction of its page strength. It reads as surface at arm's
                # length and disappears in a timeline thumbnail, which is the right amount.
                d = (g[(y % gs) * gs + (x % gs)] - 128) // 7
                base = tuple(min(255, max(0, c + d)) for c in base)
            if x < H:                       # the star's coverage plane is H wide
                c = star[y * H + x]
                if c:
                    for ch in range(3):
                        out[i + ch] = base[ch] + (WHITE[ch] - base[ch]) * c // full
                    continue
            out[i], out[i + 1], out[i + 2] = base
    return bytes(out)


_BG = None

TEXT_LEFT = BAND_W + 70
TEXT_TOP = 150
TEXT_W = W - TEXT_LEFT - 70
TITLE_SIZE = 58
LINE = 76


def _background() -> bytearray:
    global _BG
    if _BG is None:
        _BG = bytearray(pixels())
    return bytearray(_BG)


# THE HEADLINE FACE, AT THE INSTANCE THE BRAND NAMES. Until 2026-12-07 every story card was
# drawn by `truetype.py`'s own scanline filler, and it had two faults that showed on all ~480
# cards at once. It filled glyphs EVEN-ODD, and Fraunces is a variable font whose letters are
# built from OVERLAPPING contours, so every joint (the bar of an H, the crossing of an x, the
# bowl of a d or b) cancelled itself into a hole. And it read only the `glyf` table, which holds
# the DEFAULT instance, so every headline was set at weight 900 with the Wonky axis on: the
# loudest cut of the face, which the art direction never asks for.
#
# FreeType through the site's pinned Pillow fixes both: it fills with the nonzero winding rule
# TrueType specifies and it applies `gvar` at the axes asked for. The axes are the art
# direction's for a display hook (weight 620, Softness 0, Wonky 0) with the optical size set to
# the size drawn, capped at the face's 144, which is what `deck_reel.head_font` does. At opsz
# 144 a 58 pixel headline would get the poster cut, whose hairlines vanish at that size. The
# cover (`og_cover.py`) already renders through Pillow.
# THE LAYOUT ENGINE IS PINNED TO BASIC for the cover's reason: optional RAQM changes glyph
# placement on otherwise identical installs, and every byte in docs/ must rebuild exactly.
HEAD_AXES = {b"Weight": 620, b"Softness": 0, b"Wonky": 0}
OPSZ_MAX = 144
SANS_AXES = {b"Weight": 500}
FONT_DIR = Path(__file__).resolve().parents[2] / "assets" / "fonts"


@lru_cache(maxsize=None)
def _font(filename: str, size: int, axes: tuple = ()):
    from PIL import ImageFont
    face = ImageFont.truetype(str(FONT_DIR / filename), size,
                              layout_engine=ImageFont.Layout.BASIC)
    if axes:
        want = dict(axes)
        face.set_variation_by_axes([want.get(a["name"], a["default"])
                                    for a in face.get_variation_axes()])
    return face


def head_font(size: int):
    """Fraunces at the brand's display instance, never the font's default one."""
    axes = {**HEAD_AXES, b"Optical Size": min(OPSZ_MAX, size)}
    return _font("Fraunces-Var.ttf", size, tuple(sorted(axes.items())))


def sans_font(size: int):
    return _font("Manrope-Var.ttf", size, tuple(sorted(SANS_AXES.items())))


def mono_font(size: int):
    return _font("JetBrainsMono-Medium.ttf", size)


def wrap(face, text: str, max_w: float, max_lines: int = 4) -> list:
    """Break a line of copy to a width, on spaces, with an ellipsis if it will not fit.

    Measured with the face that draws it, so what is measured is what appears. The old wrap
    measured the default (weight 900) advances, which are wider than the instance drawn."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if face.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and len(" ".join(lines).split()) < len(words):
        while lines[-1] and face.getlength(lines[-1] + "...") > max_w:
            lines[-1] = lines[-1].rsplit(" ", 1)[0] if " " in lines[-1] else lines[-1][:-1]
        lines[-1] += "..."
    return lines


def _image(buf):
    from PIL import Image
    return Image.frombytes("RGB", (W, H), bytes(buf))


def card(headline: str) -> bytes:
    """One card, with a headline set in the record's display face."""
    from PIL import ImageDraw
    img = _image(_background())
    draw = ImageDraw.Draw(img)
    face = head_font(TITLE_SIZE)
    for i, line in enumerate(wrap(face, headline, TEXT_W, max_lines=4)):
        draw.text((TEXT_LEFT, TEXT_TOP + i * LINE), line, font=face, fill=WHITE, anchor="ls")
    return _encode(img.tobytes())


# THE PAGE CARDS. The bill tracker, each bill, the record and services all shared `og.png`,
# a flag block with two thirds of the field empty, so a shared bill looked like a shared front
# page (07-design S14). Same ground, same hoist and star, and the page's own words on it: a
# small mono kicker, a large title, a plain line under it and, where the page has one, a chip
# for state (a bill's stage). Every figure on a card is passed in by the build, which computed
# it from the ledgers; nothing here types a number.
KICK_SIZE, SUB_SIZE, SUB_LINE, CHIP_SIZE = 21, 31, 42, 20
KICK_Y = 118
CHIP_BOTTOM = H - 64


def _colour(name: str):
    return og_cover.colours()[name]


def page_card(title: str, kicker: str = "", sub: str = "", chip: str = "") -> bytes:
    """A share card for a page that is not one story: kicker, title, a plain line, a chip."""
    from PIL import ImageDraw
    img = _image(_background())
    draw = ImageDraw.Draw(img)
    y = KICK_Y
    if kicker:
        draw.text((TEXT_LEFT, y), kicker.upper(), font=mono_font(KICK_SIZE),
                  fill=_colour("dust"), anchor="ls")
    # The title takes the largest size at which it fits in two lines. A bill number is short
    # and set big, a page name is longer and steps down.
    for size in (112, 96, 84, 72, 64, 58):
        face = head_font(size)
        lines = wrap(face, title, TEXT_W, max_lines=2)
        if not lines[-1].endswith("...") and all(face.getlength(l) <= TEXT_W for l in lines):
            break
    lead = int(size * 1.08)
    y += int(size * 1.12)
    for line in lines:
        draw.text((TEXT_LEFT, y), line, font=face, fill=WHITE, anchor="ls")
        y += lead
    y += SUB_LINE - lead + 18
    floor = CHIP_BOTTOM - (CHIP_SIZE + 44 if chip else 0)
    if sub:
        sface = sans_font(SUB_SIZE)
        room = max(1, (floor - y) // SUB_LINE + 1)
        for line in wrap(sface, sub, TEXT_W, max_lines=min(4, room)):
            draw.text((TEXT_LEFT, y), line, font=sface, fill=_colour("caliche"), anchor="ls")
            y += SUB_LINE
    if chip:
        cface = mono_font(CHIP_SIZE)
        text = chip.upper()
        tw = cface.getlength(text)
        x0, y1 = TEXT_LEFT, CHIP_BOTTOM
        y0 = y1 - CHIP_SIZE - 24
        draw.rounded_rectangle((x0, y0, x0 + tw + 36, y1), radius=(y1 - y0) // 2,
                               outline=_colour("dusk_gold"), width=2)
        draw.text((x0 + 18, y1 - 15), text, font=cface, fill=_colour("dusk_gold"), anchor="ls")
    return _encode(img.tobytes())


def _encode(rgb: bytes) -> bytes:
    stride = W * 3
    raw = b"".join(b"\x00" + rgb[y * stride:(y + 1) * stride] for y in range(H))
    import struct
    return (b"\x89PNG\r\n\x1a\n"
            + favicon._chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + favicon._chunk(b"IDAT", zlib.compress(raw, 9))
            + favicon._chunk(b"IEND", b""))


COVER_TEXT = (
    ("JetBrainsMono-Medium.ttf", "THE PUBLIC RECORD", 19, 172, 91, "dust"),
    ("Fraunces-Var.ttf", "Texas", 108, 104, 236, "limestone"),
    ("Fraunces-Var.ttf", "AI Docket", 92, 104, 332, "limestone"),
    ("Manrope-Var.ttf", "AI decisions in Texas.", 28, 107, 400, "caliche"),
    ("Manrope-Var.ttf", "The sources behind them.", 28, 107, 440, "caliche"),
    ("JetBrainsMono-Medium.ttf", "POLICY / POWER / WATER", 17, 827, 591, "dust"),
)


def cover_lines() -> tuple:
    site = theme.tokens()["constellation"]["site"]
    return COVER_TEXT + (("JetBrainsMono-Medium.ttf", site, 22, 104, 592, "caliche"),)


@lru_cache(maxsize=1)
def cover_pixels() -> bytes:
    """The complete cover, cached because every index page declares it."""
    return og_cover.lettering(og_cover.pixels(), cover_lines())


@lru_cache(maxsize=1)
def png() -> bytes:
    """The publication cover; story cards keep their existing composition."""
    return _encode(cover_pixels())


def cover_path() -> str:
    """A content-addressed URL makes a new cover a new image to preview caches.

    Keep og.png as the legacy card for other pages and links already shared.
    Existing LinkedIn Featured entries can still need to be re-added by the owner.
    """
    return f"og/site-{hashlib.sha256(png()).hexdigest()[:16]}.png"


def files(items: list | None = None, runs: list | None = None,
          pages: dict | None = None) -> dict:
    """The site card, plus one per decision, one per article and one per page card.

    THE ARTICLES USED TO SHARE THE SITE CARD. Every decision got its own headline on a card
    and the three pages carrying actual writing got the generic one, so a link to an article
    posted anywhere looked like a link to the front page. Same drawing, same rasteriser, the
    article's own headline on it. `pages` maps a card's path to `page_card` arguments, for the
    pages whose share was the generic card until 2026-12-07.
    """
    names = ["og.png"]
    headlines = ["The Texas AI Docket"]
    for it in items or []:
        names.append(f"og/{it['id']}.png")
        headlines.append(it["title"])
    for r in runs or []:
        names.append(f"og/article-{r['date']}.png")
        headlines.append(r["title"])
    cards = _cards(headlines)
    out = {names[0]: cards[0], cover_path(): png()}
    out.update(zip(names[1:], cards[1:]))
    for name, spec in (pages or {}).items():
        out[name] = page_card(**spec)
    return out


def _cards(headlines: list[str]) -> list[bytes]:
    """Every card, drawn across the machine's cores, in the order asked for.

    A card is a pure function of its headline, so drawing them in parallel changes nothing
    but the wall clock. About 480 cards at maximum PNG compression were a third of a warm build
    on one core. Small batches and machines with one core keep the plain loop.
    """
    import os
    workers = min(len(headlines), os.cpu_count() or 1)
    if workers < 2 or len(headlines) < 16:
        return [card(h) for h in headlines]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(card, headlines, chunksize=8))


ALT = ("The Texas AI Docket. The Lone Star on the flag's blue hoist, beside the record's own "
       "dusk ground.")
COVER_ALT = ("Texas AI Docket. AI decisions in Texas and the sources behind them. "
             "A sculpted Texas county map rises from stacked record sheets on a dark ground.")


def head_html(prefix: str, site_url: str, site_name: str, title: str, desc: str,
              image: str = "og.png", alt: str | None = None) -> str:
    """The social tags, beyond the four the page already had.

    `og:image` IS AN ABSOLUTE URL, always. A relative one is the single most common way a card
    silently fails: every scraper resolves it against its own base and most simply give up.
    """
    img = f"{site_url.rstrip('/')}/{image}"
    # LARGE PREVIEWS IN SEARCH AND DISCOVER. Without `max-image-preview:large` Google may show
    # only a small thumbnail beside a result and in Discover, where large images are the
    # documented entry condition. Every card is 1200 px wide, which is Google's minimum.
    return ('<meta name="robots" content="max-image-preview:large">\n'
            f'<meta property="og:image" content="{img}">\n'
            f'<meta property="og:image:width" content="{W}">\n'
            f'<meta property="og:image:height" content="{H}">\n'
            f'<meta property="og:image:alt" content="{alt or ALT}">\n'
            f'<meta property="og:site_name" content="{site_name}">\n'
            f'<meta property="og:locale" content="en_US">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:image" content="{img}">')


def self_test() -> int:
    failures = 0

    def ok(label, cond, extra=""):
        nonlocal failures
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + extra}")
        if not cond:
            failures += 1

    import struct
    p = png()
    ok("the card has the png signature", p.startswith(b"\x89PNG\r\n\x1a\n"))
    ok("...at the size every consumer crops to",
       struct.unpack(">II", p[16:24]) == (W, H), str(struct.unpack(">II", p[16:24])))
    ok("...and every chunk's CRC checks out", favicon._png_crcs_ok(p))

    px = pixels()

    def at(x, y):
        i = (y * W + x) * 3
        return tuple(px[i:i + 3])

    ok("the hoist band is flag blue", at(10, 10) == BLUE, str(at(10, 10)))
    ok("the field beside it is the record's own ground, within the grain's swing",
       all(abs(a - b) <= 6 for a, b in zip(at(W - 10, 10), GROUND)), str(at(W - 10, 10)))
    ok("the star is drawn in white", at(int(BAND_W / 2), H // 2) == WHITE,
       str(at(int(BAND_W / 2), H // 2)))
    ok("the star sits inside the band, not across the card",
       all(abs(a - b) <= 6 for a, b in zip(at(BAND_W + 40, H // 2), GROUND)),
       str(at(BAND_W + 40, H // 2)))
    # Measured inside the BAND only, where the ground is flat, so the grain on the right
    # cannot make this assertion pass by itself.
    mids = sum(1 for y in range(H) for x in range(BAND_W)
               if at(x, y) not in (BLUE, WHITE))
    ok("its edges are antialiased rather than stepped", mids > 200, str(mids))
    ok("...and the field carries the site's own grain",
       len({at(W - 5, y) for y in range(0, H, 7)}) > 3)

    # THE HEADLINE IS ACTUALLY ON THE CARD, checked by counting ink where the text sits rather
    # than by trusting that the call returned. A rasteriser that silently draws nothing is the
    # exact failure this replaced a dependency to avoid.
    blank = _background()
    lit = card("PUCT Docket 59315, Oncor application for a 765 kV transmission line")
    import zlib as _z
    ok("a headline card differs from the empty one", lit != _encode(bytes(blank)))

    from PIL import ImageDraw
    img = _image(_background())
    ImageDraw.Draw(img).text((TEXT_LEFT, TEXT_TOP), "Texas", font=head_font(TITLE_SIZE),
                             fill=WHITE, anchor="ls")
    buf = img.tobytes()
    face = head_font(TITLE_SIZE)

    def px(b, x, y):
        i = (y * W + x) * 3
        return tuple(b[i:i + 3])

    painted = sum(1 for y in range(TEXT_TOP - 60, TEXT_TOP + 10)
                  for x in range(TEXT_LEFT, TEXT_LEFT + 300)
                  if px(buf, x, y) != px(blank, x, y))
    ok("glyphs put ink on the card", painted > 500, str(painted))
    ok("...only inside the text area, never over the star",
       all(px(buf, x, y) == px(blank, x, y)
           for y in range(H // 2 - 20, H // 2 + 20) for x in range(0, BAND_W, 7)))
    ok("...and the ink is antialiased rather than a hard stencil",
       len({px(buf, x, TEXT_TOP - 30) for x in range(TEXT_LEFT, TEXT_LEFT + 300)}) > 8)

    # THE TWO FAULTS THIS FILE SHIPPED ON ~480 CARDS, each asserted on rendered pixels.
    # 1. Overlapping contours. An even-odd fill cancels where Fraunces' stems and bars overlap,
    #    which punched a hole at the joint of every H. The joint is ink or this fails.
    from PIL import Image as _I
    probe = _I.new("L", (260, 260), 0)
    ImageDraw.Draw(probe).text((20, 220), "H", font=head_font(200), fill=255, anchor="ls")
    box = probe.getbbox()
    cols = [x for x in range(box[0], box[2])
            if all(probe.getpixel((x, y)) > 200 for y in range(box[1] + 8, box[3] - 8))]
    stems = (min(cols), max(cols)) if cols else (0, 0)
    bar = [y for y in range(box[1], box[3])
           if all(probe.getpixel((x, y)) > 200 for x in range(stems[0], stems[1] + 1))]
    left = [x for x in cols if x < (box[0] + box[2]) / 2]
    right = [x for x in cols if x > (box[0] + box[2]) / 2]
    ok("the H's stems are solid through the joint and its crossbar spans both",
       len(left) >= 8 and len(right) >= 8 and len(bar) >= 1,
       f"{len(left)}/{len(right)} solid stem columns, {len(bar)} solid bar rows")
    # 2. The default instance. Weight 900 stems are measurably thicker than weight 620.
    def stem(font):
        im = _I.new("L", (200, 240), 0)
        ImageDraw.Draw(im).text((20, 210), "l", font=font, fill=255, anchor="ls")
        return sum(1 for x in range(200) if im.getpixel((x, 120)) > 128)
    default = _font("Fraunces-Var.ttf", 200)
    ok("headlines are set at the display instance, not the face's default weight 900",
       0 < stem(head_font(200)) < stem(default) * 0.85,
       f"{stem(head_font(200))} vs default {stem(default)}")
    ok("...with the Wonky and Softness axes off", HEAD_AXES[b"Wonky"] == 0
       and HEAD_AXES[b"Softness"] == 0 and 600 <= HEAD_AXES[b"Weight"] <= 700)

    ok("a long headline wraps instead of running off the card",
       len(wrap(face, "The Public Utility Commission of Texas has proposed a new "
                      "rule governing demand management for large loads", TEXT_W, 4)) > 1)
    ok("...and every wrapped line fits the text column",
       all(face.getlength(l) <= TEXT_W for l in
           wrap(face, "The Public Utility Commission of Texas has proposed a new rule "
                      "governing demand management for large loads in the ERCOT region "
                      "and the transmission planning that follows it", TEXT_W, 4)))

    # THE PAGE CARDS. A bill card carries its number, its plain line and its stage, and is not
    # the generic card. Ink is checked where each part sits.
    pc = page_card("HB 1139", kicker="Texas AI bills, 90th Legislature",
                   sub="Repeal the sales tax exemption for data centers and large data "
                       "center projects.", chip="Filed")
    ok("a page card is a full size png", pc.startswith(b"\x89PNG")
       and struct.unpack(">II", pc[16:24]) == (W, H))
    ok("...and is not the generic card", pc != png() and pc != card("The Texas AI Docket"))
    ok("...and two builds agree byte for byte", pc == page_card(
        "HB 1139", kicker="Texas AI bills, 90th Legislature",
        sub="Repeal the sales tax exemption for data centers and large data "
            "center projects.", chip="Filed"))
    ok("a different stage makes a different card",
       pc != page_card("HB 1139", kicker="Texas AI bills, 90th Legislature",
                       sub="Repeal the sales tax exemption for data centers and large data "
                           "center projects.", chip="In committee"))
    raw = zlib.decompress(pc[pc.index(b"IDAT") + 4:pc.index(b"IEND") - 8])
    rows = [raw[y * (W * 3 + 1) + 1:(y + 1) * (W * 3 + 1)] for y in range(H)]
    ink = lambda y0, y1: sum(1 for y in range(y0, y1)
                             for x in range(TEXT_LEFT, W - 40, 3) if rows[y][x * 3] > 150)
    ok("...with the kicker, the title, the plain line and the chip all inked",
       ink(95, 122) > 40 and ink(140, 240) > 400 and ink(260, 420) > 200
       and ink(CHIP_BOTTOM - 44, CHIP_BOTTOM) > 20,
       f"{ink(95, 122)} {ink(140, 240)} {ink(260, 420)} {ink(CHIP_BOTTOM - 44, CHIP_BOTTOM)}")
    long_pc = page_card("Texas AI decisions, every vote, permit and law on the record",
                        kicker="The record", sub=" ".join(["Every decision"] * 40), chip="X")
    lraw = zlib.decompress(long_pc[long_pc.index(b"IDAT") + 4:long_pc.index(b"IEND") - 8])
    ok("...and long copy never reaches the card's right margin or bottom edge",
       all(lraw[y * (W * 3 + 1) + 1 + x * 3] == blank[(y * W + x) * 3]
           for y in range(0, H, 3) for x in range(W - 60, W))
       and all(lraw[y * (W * 3 + 1) + 1 + x * 3] == blank[(y * W + x) * 3]
               for y in range(H - 40, H) for x in range(TEXT_LEFT, W, 5)))
    ok("every card colour clears normal-text contrast on the card's ground",
       all(theme.contrast(theme._hex(_colour(n)), theme._hex(GROUND)) >= 4.5
           for n in ("dust", "caliche", "dusk_gold")))
    files_out = files(pages={"og/x.png": {"title": "Texas AI bills", "chip": "62 filed"}})
    ok("page cards are exported under the path the page declares",
       files_out["og/x.png"] == page_card(title="Texas AI bills", chip="62 filed"))

    ok("every card is the same size whatever the headline",
       len(_encode(bytes(_background()))) > 0
       and __import__("struct").unpack(">II", card("A")[16:24]) == (W, H))

    h = head_html("", "https://example.com", "A Name", "T", "D")
    ok("the image url is absolute", 'content="https://example.com/og.png"' in h)
    ok("...and its box is declared, so a client does not guess",
       f'content="{W}"' in h and f'content="{H}"' in h)
    ok("the card is announced as a large summary", 'summary_large_image' in h)
    ok("...and carries alt text", 'og:image:alt' in h)
    ok("search and Discover may show the card large",
       '<meta name="robots" content="max-image-preview:large">' in h and W >= 1200)

    ok("two builds agree byte for byte", png() == png())
    ok("...and so does a decision's card", card("A title") == card("A title"))
    ok("a different headline makes a different card", card("A") != card("B"))

    cover = cover_pixels()
    ok("the publication has its own composition", png() != card("The Texas AI Docket"))
    ok("the cover's image address follows its actual bytes",
       cover_path() == f"og/site-{hashlib.sha256(png()).hexdigest()[:16]}.png")
    exported = files()
    ok("the homepage's content-addressed image is exported",
       exported[cover_path()] == png())
    ok("existing generic links retain their publication card",
       exported["og.png"] == card("The Texas AI Docket"))
    home_head = head_html("", "https://example.com", "A", "T", "D",
                          image=cover_path(), alt=COVER_ALT)
    ok("the new cover has an absolute image URL and a matching alternative",
       f'content="https://example.com/{cover_path()}"' in home_head and COVER_ALT in home_head)
    ok("story cards retain their own image addresses",
       'content="https://example.com/og/story.png"' in
       head_html("", "https://example.com", "A", "T", "D", image="og/story.png"))
    # Measure the complete glyph outlines, rather than trusting the pen's
    # advance. This catches a crop of a serif or descender at the card edge.
    bounds = []
    crop = (W - H * og_cover.FEATURED_ASPECT) / 2
    for filename, text, size, left, baseline, colour in cover_lines():
        x0, y0, x1, y1 = og_cover.font(filename, size).getbbox(text, anchor="ls")
        bounds.append(crop + 8 <= left + x0 / og_cover.SS
                      <= left + x1 / og_cover.SS <= W - crop - 8
                      and 48 <= baseline + y0 / og_cover.SS
                      <= baseline + y1 / og_cover.SS <= H - 30)
    ok("every cover line survives the narrower Featured crop", all(bounds))
    # Pillow's default selects RAQM when it is compiled in. A package version
    # alone therefore does not fix layout across Mac and Linux wheel builds.
    from unittest.mock import patch
    from PIL import features
    print(f"  cover font runtime: RAQM={features.check_feature('raqm')}, "
          f"FreeType={features.version_module('freetype2')}")
    lettering = []
    for available in (False, True):
        with patch.object(og_cover.ImageFont.core, "HAVE_RAQM", available):
            fixed = all(og_cover.font(row[0], row[2]).layout_engine == og_cover.ImageFont.Layout.BASIC
                        for row in cover_lines())
            ok(f"cover layout stays fixed with optional RAQM {available}", fixed)
            if fixed:
                lettering.append(og_cover.lettering(bytes(W * H * 3), cover_lines()))
    ok("optional layout capability cannot change cover lettering pixels",
       len(lettering) == 2 and lettering[0] == lettering[1])
    counties, _ = og_cover.geometry()
    projected = [og_cover.project(p, 57) for _, rings in counties for ring in rings for p in ring]
    ok("the complete Texas sculpture survives the narrower Featured crop",
       all(crop + 8 <= x <= W - crop - 8 for x, _ in projected))
    colours = og_cover.colours()
    # Sampling the real cover proves text was painted in each main title line.
    def lit_in_box(x0, y0, x1, y1):
        return sum(cover[(y * W + x) * 3] > 180
                   for y in range(y0, y1) for x in range(x0, x1))
    ok("the name is painted large in both title lines",
       lit_in_box(64, 140, 580, 250) > 2500 and lit_in_box(64, 250, 580, 345) > 2500)
    ok("the sculpture has a visible light surface",
       lit_in_box(620, 80, 1145, 510) > 20000)
    ok("all cover type clears normal-text contrast on its actual ground",
       all(theme.contrast(theme._hex(colours[row[-1]]), theme._hex(colours["night"])) >= 4.5
           for row in COVER_TEXT))
    cover_pixels.cache_clear()
    png.cache_clear()
    ok("a fresh cover render is byte identical", p == png())

    print("\nog self-test: " + ("all passed" if not failures else f"{failures} FAILED"))
    return 0 if not failures else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--write", metavar="PATH")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.write:
        Path(a.write).write_bytes(png())
        print(f"  {a.write}  {len(png())} bytes")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:                                            # noqa: BLE001
        print(f"og: broke: {exc}", file=sys.stderr)
        sys.exit(2)
