#!/usr/bin/env python3
"""Every word drawn inside a velocity scene is legible where the Reel puts it (playbook T4 and T5).

WHY (the judge's film review of the December 10th, 2026 velocity Reels): the first drafts hard
failed T5 and T4 on words drawn inside the scene art, not on the Reel's own type. Prop labels were
set at 20 to 40 px, a red label sat on cream at 3.7 to 1, and labels low in the picture landed under
y 1248, in the caption band. The Reel's headline and caption band are deck_reel.py's and already
hold T4 and T5; the scene's own words were never measured.

WHAT IT MEASURES. scripts/carousel/motion_plates.py calls `audit_page()` on each scene at t = 0 in
the browser that renders it, with the slide's furniture (headline, kicker, dek) already hidden, and
`problems()` on the still it captured. For every run of visible text, HTML, SVG or canvas, it takes
the font size in scene pixels, the glyph colour and the box, then:
  * T5 size: at least MIN_PX on the frame, and MIN_NUMBER_PX for a run that is mostly a figure;
  * T5 contrast: the glyph colour against the ground measured in the still under the box, at
    least MIN_CONTRAST (WCAG relative luminance);
  * T4 place: the box mapped into the 1080 by 1920 Reel frame by deck_reel.py's own plate
    placement, at every scale the camera move reaches, inside x 120 to 900 and y 240 to 1248,
    and below the fade at the top of the art where words dissolve into the dark band.
The verdict is filed beside the plate as `<stem>-plate.legibility.json` with the scene's SHA-256,
and scripts/velocity/velocity.py refuses a Reel whose scenes lack a clean, current verdict.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

MIN_PX = 48.0
MIN_NUMBER_PX = 90.0
MIN_CONTRAST = 4.5
# deck_reel.py's frame and plate placement (W, H, ART_TOP, ART_FADE, the 1.08 base, the camera
# move 1.0 to 1.07 and the first scene's opening pull of OPEN_PULL). Kept in step by the self-test.
FRAME_W, ART_TOP, ART_FADE = 1080, 700, 240
SAFE = (120, 240, 900, 1248)
SCALES = (1.0, 1.07)
FIRST_SCALES = (1.0, 1.07, 1.22)
SUFFIX = "-plate.legibility.json"

# Canvas text is measured from the calls that draw it, so a label painted on a canvas is held to the
# same floors as one set in SVG. Wraps fillText and strokeText, recording font, fill and transform.
HOOK_JS = """
(() => {
  try {
    window.__txLegible = [];
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto) return;
    for (const fn of ['fillText', 'strokeText']) {
      const orig = proto[fn];
      if (typeof orig !== 'function') continue;
      proto[fn] = function (text, x, y) {
        try {
          const s = (text == null ? '' : String(text)).trim();
          if (s && window.__txLegible.length < 3000) {
            const m = this.getTransform ? this.getTransform() : null;
            const size = parseFloat((String(this.font || '').match(/([\\d.]+)px/) || [0, 10])[1]);
            let w = 0;
            try { w = this.measureText(s).width; } catch (e) {}
            window.__txLegible.push({ text: s, x: +x, y: +y, w: w, size: size, align: this.textAlign || 'start',
              baseline: this.textBaseline || 'alphabetic', canvas: this.canvas,
              colour: fn === 'fillText' ? String(this.fillStyle) : String(this.strokeStyle),
              m: m ? [m.a, m.b, m.c, m.d, m.e, m.f] : [1, 0, 0, 1, 0, 0] });
          }
        } catch (e) {}
        return orig.apply(this, arguments);
      };
    }
  } catch (e) {}
})();
"""

COLLECT_JS = """
() => {
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true });
  const parse = s => {
    if (!s || s === 'none' || String(s).startsWith('url(')) return null;
    cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = s; cx.fillRect(0, 0, 1, 1);
    const d = cx.getImageData(0, 0, 1, 1).data;
    return [d[0], d[1], d[2], d[3] / 255];
  };
  const out = [];
  const walk = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_ELEMENT);
  let el;
  while ((el = walk.nextNode())) {
    const own = Array.from(el.childNodes).filter(n => n.nodeType === 3).map(n => n.textContent).join(' ').trim();
    if (!own) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
    let hidden = false;
    for (let a = el; a; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.visibility === 'hidden' || s.display === 'none' || parseFloat(s.opacity) === 0) { hidden = true; break; }
    }
    if (hidden) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    const svg = el.namespaceURI && el.namespaceURI.indexOf('svg') >= 0;
    let px = parseFloat(cs.fontSize) || 0, colour = cs.color;
    if (svg) {
      const m = el.getScreenCTM ? el.getScreenCTM() : null;
      px *= m ? Math.hypot(m.a, m.b) : 1;
      colour = cs.fill && cs.fill !== 'none' ? cs.fill : cs.stroke;
    } else if (el.offsetWidth > 0) {
      px *= r.width / el.offsetWidth;
    }
    out.push({ text: own.replace(/\\s+/g, ' ').slice(0, 60), via: svg ? 'svg' : 'html', px: px,
               colour: parse(colour), box: [r.left, r.top, r.right, r.bottom] });
  }
  for (const e of (window.__txLegible || [])) {
    const c = e.canvas, m = e.m;
    if (!c || !c.isConnected) continue;
    const r = c.getBoundingClientRect();
    if (!(r.width > 0 && c.width > 0)) continue;
    const sx = r.width / c.width, sy = r.height / c.height;
    let x0 = e.x;
    if (e.align === 'center') x0 = e.x - e.w / 2;
    else if (e.align === 'right' || e.align === 'end') x0 = e.x - e.w;
    let top = e.y - e.size * 0.8;
    if (e.baseline === 'top' || e.baseline === 'hanging') top = e.y;
    else if (e.baseline === 'middle') top = e.y - e.size * 0.5;
    const pts = [[x0, top], [x0 + e.w, top], [x0, top + e.size], [x0 + e.w, top + e.size]]
      .map(([x, y]) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]);
    const xs = pts.map(p => r.left + p[0] * sx), ys = pts.map(p => r.top + p[1] * sy);
    out.push({ text: e.text.slice(0, 60), via: 'canvas', px: e.size * Math.hypot(m[0], m[1]) * sy,
               colour: parse(e.colour), box: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)] });
  }
  return out;
}
"""


def audit_page(page) -> list[dict]:
    """Every visible run of text on the scene as drawn now (page must carry HOOK_JS from load)."""
    return page.evaluate(COLLECT_JS)


def rel_lum(rgb) -> float:
    def f(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b) -> float:
    x, y = rel_lum(a), rel_lum(b)
    hi, lo = max(x, y), min(x, y)
    return (hi + 0.05) / (lo + 0.05)


def is_number(text: str) -> bool:
    """A run that is mostly a figure ("72%", "$2.1B", "9,000") is a key number (T5, 90 px)."""
    chars = [c for c in text if not c.isspace()]
    return bool(chars) and sum(c.isdigit() for c in chars) * 2 >= len(chars)


def frame_boxes(box, first: bool) -> list[tuple[float, float, float, float]]:
    """Where a scene box lands in the Reel frame at each scale the plate is shown at."""
    l, t, r, b = box
    out = []
    for s in (FIRST_SCALES if first else SCALES):
        aw = FRAME_W * s
        dx = (FRAME_W - aw) / 2
        top = ART_TOP - 26 * (s - 1.0) / 0.07 if s <= 1.07 else ART_TOP
        out.append((dx + l * s, top + t * s, dx + r * s, top + b * s))
    return out


def ground(img, box, colour) -> tuple | None:
    """The ground under a run of text: the still's pixels in its box that are not glyph-coloured."""
    import numpy as np
    a = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, w = a.shape[:2]
    l, t, r, b = (int(max(0, box[0])), int(max(0, box[1])), int(min(w, box[2] + 1)), int(min(h, box[3] + 1)))
    if r - l < 2 or b - t < 2:
        return None
    px = a[t:b, l:r].reshape(-1, 3)
    far = px[np.linalg.norm(px - np.array(colour[:3], dtype=np.float32), axis=1) > 80]
    if len(far) < max(8, 0.15 * len(px)):    # the glyphs fill the box: read a ring just outside it
        pad = max(4, int(0.25 * (b - t)))
        L, T, R, B = max(0, l - pad), max(0, t - pad), min(w, r + pad), min(h, b + pad)
        ring = a[T:B, L:R].copy()
        ring[t - T:b - T, l - L:r - L] = np.nan
        px = ring.reshape(-1, 3)
        px = px[~np.isnan(px).any(axis=1)]
        far = px[np.linalg.norm(px - np.array(colour[:3], dtype=np.float32), axis=1) > 80]
    if not len(far):
        return None
    return tuple(float(v) for v in np.median(far, axis=0))


def problems(texts: list[dict], still: Path, first: bool = False) -> list[str]:
    """T4 and T5 for each run of text the scene draws, as one line each."""
    from PIL import Image
    found = []
    img = Image.open(still)
    for x in texts:
        what = f"{x.get('via')} text {x.get('text')!r}"
        px = float(x.get("px") or 0)
        need = MIN_NUMBER_PX if is_number(x.get("text", "")) else MIN_PX
        if px * min(FIRST_SCALES if first else SCALES) + 0.5 < need:
            found.append(f"T5 {what} is {px:.0f} px; words in a Reel scene are at least {MIN_PX:.0f} px "
                         f"and a key number at least {MIN_NUMBER_PX:.0f}")
        box = x.get("box")
        if not box:
            continue
        if box[1] < ART_FADE / 1.08:
            found.append(f"T4 {what} sits at scene y {box[1]:.0f}, in the top {ART_FADE / 1.08:.0f} px that fade "
                         "into the dark band above the art")
        for fl, ft, fr, fb in frame_boxes(box, first):
            if fl < SAFE[0] or fr > SAFE[2] or ft < SAFE[1] or fb > SAFE[3]:
                found.append(f"T4 {what} lands at frame x {fl:.0f} to {fr:.0f}, y {ft:.0f} to {fb:.0f}; every "
                             "word stays inside x 120 to 900 and y 240 to 1248 (scene y about 220 to 530, "
                             "x about 150 to 870)")
                break
        colour = x.get("colour")
        if not colour or len(colour) < 3 or (len(colour) > 3 and colour[3] < 0.5):
            found.append(f"T5 {what} has no solid colour to measure")
            continue
        g = ground(img, box, colour)
        if g is None:
            continue
        c = contrast(colour, g)
        if c + 0.005 < MIN_CONTRAST:
            found.append(f"T5 {what} is {c:.1f} to 1 on its ground "
                         f"rgb({g[0]:.0f},{g[1]:.0f},{g[2]:.0f}); at least {MIN_CONTRAST} to 1")
    return found


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_verdict(out_dir: Path, scene: Path, texts: list[dict], found: list[str]) -> Path:
    stem = scene.stem[:-len("-plate")] if scene.stem.endswith("-plate") else scene.stem
    side = Path(out_dir) / f"{stem}{SUFFIX}"
    side.write_text(json.dumps({"scene": scene.name, "scene_sha256": sha256(scene), "ok": not found,
                                "texts": [{k: v for k, v in t.items() if k != "colour"} for t in texts],
                                "problems": found}, indent=1))
    return side


def reel_problems(slides: list[Path], plates_dir: Path | None) -> list[str]:
    """What velocity.py refuses: a scene with no current, clean legibility verdict beside its plate."""
    found = []
    for s in slides:
        s = Path(s)
        html = s.with_suffix(".html")
        side = Path(plates_dir or s.parent) / f"{s.stem}{SUFFIX}"
        if not html.is_file():
            found.append(f"{s.name}: no {html.name} beside it, so its words were never measured")
            continue
        if not side.is_file():
            found.append(f"{s.name}: no legibility verdict; render it with motion_plates.py --reel-legibility")
            continue
        v = json.loads(side.read_text())
        if v.get("scene_sha256") != sha256(html):
            found.append(f"{s.name}: {html.name} changed after its words were measured; render it again")
        elif not v.get("ok"):
            found += [f"{s.name}: {p}" for p in v.get("problems", [])[:6]]
    return found


def self_test() -> int:
    bad = 0

    def ok(name, cond, detail=""):
        nonlocal bad
        print(("ok   " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))
        bad += not cond

    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import deck_reel
    ok("the placement is deck_reel.py's", (deck_reel.W, deck_reel.ART_TOP, deck_reel.ART_FADE, deck_reel.MARGIN_X,
                                           deck_reel.SAFE_RIGHT, deck_reel.SAFE_BOTTOM, deck_reel.KICK_PX)
       == (FRAME_W, ART_TOP, ART_FADE, SAFE[0], SAFE[2], SAFE[3], MIN_PX))
    ok("red on cream measures under 4.5 to 1", contrast((200, 60, 50), (245, 235, 215)) < 4.5)
    ok("ink on cream clears it", contrast((30, 30, 40), (245, 235, 215)) >= 4.5)
    ok("72% is a key number, a label is not", is_number("72%") and not is_number("Austin permits"))
    from PIL import Image
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        still = Path(d) / "s.png"
        Image.new("RGB", (1080, 1350), (245, 235, 215)).save(still)
        good = {"text": "PERMIT DESK", "via": "svg", "px": 56, "colour": [30, 30, 40, 1], "box": [200, 300, 600, 360]}
        ok("a 56 px ink label in the band passes", problems([good], still) == [], problems([good], still))
        small = {**good, "px": 30}
        ok("a 30 px label is refused (T5)", any(p.startswith("T5") for p in problems([small], still)))
        red = {**good, "colour": [200, 60, 50, 1]}
        ok("a red label on cream is refused (T5)", any("to 1" in p for p in problems([red], still)))
        low = {**good, "box": [200, 900, 600, 960]}
        ok("a label low in the scene, under y 1248 in the Reel, is refused (T4)",
           any(p.startswith("T4") for p in problems([low], still)))
        num = {**good, "text": "9,000", "px": 64}
        ok("a 64 px key number is refused (T5, 90 px)", any("key number" in p for p in problems([num], still)))
        ok("the first scene's opening pull is held too",
           any(p.startswith("T4") for p in problems([{**good, "box": [200, 480, 600, 530]}], still, first=True))
           and not any(p.startswith("T4") for p in problems([{**good, "box": [200, 400, 600, 440]}], still, first=True)))
        scene = Path(d) / "scene-01.html"
        scene.write_text("<svg></svg>")
        png = Path(d) / "scene-01.png"
        png.write_bytes(b"x")
        ok("a scene with no verdict is refused", bool(reel_problems([png], Path(d))))
        write_verdict(Path(d), scene, [good], [])
        ok("a clean, current verdict passes", reel_problems([png], Path(d)) == [], reel_problems([png], Path(d)))
        scene.write_text("<svg><text>new</text></svg>")
        ok("a scene edited after it was measured is refused", any("changed" in p for p in reel_problems([png], Path(d))))
        write_verdict(Path(d), scene, [red], problems([red], still))
        ok("a verdict with problems is refused", any("to 1" in p for p in reel_problems([png], Path(d))))
    print("reel_legibility self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    import sys
    sys.exit(self_test() if "--self-test" in sys.argv else 2)
