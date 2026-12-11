#!/usr/bin/env python3
"""Every word a velocity scene draws, measured before any reviewer sees it (playbook T4, T5, T7).

Why it exists (December 11th, 2026). On the first Texas Velocity run every film failed T4 or T5 in
review at least once: source pills set at 29 to 47 px against a 48 px floor, key numbers at 50 to 88 px
against 90, labels below y 1248 or left of x 120, a calendar at x 30. Each was found by a judge
measuring frames by hand after a paid round of review, sent back, rebuilt, and measured again. The
numbers were knowable from the scene's own HTML before the first render.

This loads each scene HTML in the same Chromium motion_plates.py renders with, steps its rigged
`window.txMotion.frame(t)` through the hold, and reads every visible text element's box and rendered
font size from the browser. A full-bleed 9:16 scene (1080 by 1920, the velocity style of
scripts/deck_reel.py) lands in the Reel pixel for pixel, pushed in by at most PUSH (and the opening
scene by OPEN more), so a box is judged at rest and at its widest push:

  T5  any text at least 48 px; a key number (a figure, mostly digits: 17, 800-558-8321, $12M,
      11,237 MW) at least 90 px
  T4  every box inside x 120 to 900 and y 240 to 1248
  band no box reaches into the caption band (y 1030 and down), where the captions would cover it

    python3 scripts/velocity/textcheck.py out/velocity/<day>/<n>/scene-*.html
    python3 scripts/velocity/textcheck.py --self-test

Exit 0 clean, 1 with every problem listed by scene, second and text.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

W, H = 1080, 1920
SAFE = (120, 240, 900, 1248)    # playbook T4
BAND_TOP = 1030                 # the caption band's top for two lines of 66 px captions ending at y 1240
MIN_PX, KEY_PX = 48, 90         # playbook T5
PUSH, OPEN = 0.03, 0.06         # scripts/deck_reel.py Scene.frame in the velocity style
FINAL = 0.05                    # and the last scene's payoff hold pushes this much more

JS = r"""
() => {
  const out = [];
  const all = document.querySelectorAll('body *');
  for (const el of all) {
    const own = Array.from(el.childNodes).filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!own) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    let op = 1, e = el;
    while (e && e.nodeType === 1) { op *= parseFloat(getComputedStyle(e).opacity || '1');
      const fo = e.getAttribute && e.getAttribute('fill-opacity'); if (fo !== null && fo !== undefined && fo !== '') op *= parseFloat(fo);
      e = e.parentNode; }
    if (op < 0.05) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    let size = parseFloat(cs.fontSize) || 0;
    if (el instanceof SVGElement && el.getScreenCTM) {
      const m = el.getScreenCTM();
      if (m) size *= Math.hypot(m.a, m.b);
    } else if (el.offsetWidth > 0) {
      size *= r.width / el.offsetWidth;
    }
    out.push({text: own.slice(0, 60), x0: r.left, y0: r.top, x1: r.right, y1: r.bottom, px: size});
  }
  return out;
}
"""


def key_number(text: str) -> bool:
    chars = [c for c in text if not c.isspace()]
    digits = sum(c.isdigit() for c in chars)
    return digits > 0 and digits >= 0.5 * len(chars)


def pushed(box: dict, s: float) -> tuple[float, float, float, float]:
    cx, cy = W / 2, H / 2
    return (cx + (box["x0"] - cx) * s, cy + (box["y0"] - cy) * s, cx + (box["x1"] - cx) * s, cy + (box["y1"] - cy) * s)


def judge(boxes: list[dict], first: bool, last: bool = False) -> list[str]:
    out = []
    widest = 1.0 + PUSH + (OPEN if first else 0.0) + (FINAL if last else 0.0)
    for b in boxes:
        t = b["text"]
        need = KEY_PX if key_number(t) else MIN_PX
        if b["px"] + 0.5 < need:
            out.append(f"{t!r} is set at {b['px']:.0f} px; T5 asks {need} px for "
                       + ("a key number" if need == KEY_PX else "any text"))
        for s in (1.0, widest):
            x0, y0, x1, y1 = pushed(b, s)
            if x0 < SAFE[0] - 0.5 or y0 < SAFE[1] - 0.5 or x1 > SAFE[2] + 0.5 or y1 > SAFE[3] + 0.5:
                out.append(f"{t!r} sits at x {x0:.0f} to {x1:.0f}, y {y0:.0f} to {y1:.0f}"
                           + (" at the push" if s > 1 else "") + "; T4 keeps every word inside x 120 to 900, y 240 to 1248")
                break
        if b["y1"] > BAND_TOP and b["x1"] > SAFE[0] and b["x0"] < SAFE[2]:
            out.append(f"{t!r} reaches y {b['y1']:.0f}, into the caption band (y {BAND_TOP} and down), "
                       "where the captions cover it")
    return sorted(set(out))


def check(scenes: list[Path], step: float = 0.5) -> dict:
    from playwright.sync_api import sync_playwright
    report = {}
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:  # noqa: BLE001  a project that pins another Playwright finds this browser here
            browser = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        assets = (Path(__file__).resolve().parents[2] / "assets").as_uri()
        tmpd = tempfile.TemporaryDirectory(prefix="textcheck_")
        for i, scene in enumerate(scenes):
            html = Path(scene).read_text(encoding="utf-8", errors="ignore").replace("@@ASSETS@@", assets)
            resolved = Path(tmpd.name) / Path(scene).name   # the asset token resolved, as motion_plates.py does
            resolved.write_text(html, encoding="utf-8")
            page.goto(resolved.as_uri())
            page.wait_for_timeout(150)
            seconds = page.evaluate("() => (window.txMotion && window.txMotion.seconds) || 0") or 0
            times = [0.0] + [round(k * step, 2) for k in range(1, int(seconds / step) + 1)] if seconds else [0.0]
            found: dict[str, list[str]] = {}
            for t in times:
                if seconds:
                    page.evaluate("async (t) => { await window.txMotion.frame(t); }", t)
                for problem in judge(page.evaluate(JS), first=(i == 0), last=(i == len(scenes) - 1)):
                    found.setdefault(problem, []).append(t)
            report[str(scene)] = [f"{prob} (at {ts[0]:.1f} s" + (f" and {len(ts) - 1} more samples)" if len(ts) > 1 else ")")
                                  for prob, ts in sorted(found.items())]
        browser.close()
        tmpd.cleanup()
    return report


def self_test() -> int:
    bad = 0

    def ok(name, cond):
        nonlocal bad
        bad += 0 if cond else 1
        print(f"  {'ok  ' if cond else 'FAIL'}  {name}")

    ok("a phone number and a dollar figure are key numbers", key_number("800-558-8321") and key_number("$12M"))
    ok("a label with a date is not a key number", not key_number("DOWN DEC 10 · PER CBS"))
    page = """<!doctype html><html><body style="margin:0;width:1080px;height:1920px;background:#123">
<div style="position:absolute;left:200px;top:400px;font:700 50px sans-serif;color:#fff">PHONE LINE</div>
<div style="position:absolute;left:200px;top:520px;font:700 96px sans-serif;color:#fff">17</div>
<div style="position:absolute;left:200px;top:700px;font:700 40px sans-serif;color:#fff">TOO SMALL</div>
<div style="position:absolute;left:30px;top:800px;font:700 60px sans-serif;color:#fff">LEFT</div>
<div style="position:absolute;left:200px;top:900px;font:700 60px sans-serif;color:#fff">64</div>
<div style="position:absolute;left:300px;top:1100px;font:700 60px sans-serif;color:#fff">BAND</div>
<svg width="1080" height="1920" style="position:absolute;inset:0"><text x="300" y="470" font-size="56" fill="#fff">SVG OK</text></svg>
<script>window.txMotion={seconds:1,frame:async(t)=>{}};</script></body></html>"""
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "scene-01.html"
        f.write_text(page)
        try:
            probs = check([f])[str(f)]
        except Exception as exc:  # noqa: BLE001
            print(f"  FAIL  the browser could not run ({exc})")
            return 1
    joined = " ".join(probs)
    ok("a 40 px label fails T5", "'TOO SMALL' is set at 40 px" in joined)
    ok("a 60 px key number fails T5's 90 px", "'64' is set at 60 px" in joined)
    ok("a label at x 30 fails T4", "'LEFT' sits at x" in joined)
    ok("a label in the caption band is flagged", "'BAND' reaches y" in joined)
    ok("clean text passes, HTML and SVG", not any(k in joined for k in ("'PHONE LINE'", "'17'", "'SVG OK'")))
    print("textcheck self-test:", "clean" if not bad else f"{bad} failed")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("scenes", nargs="*", type=Path)
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.scenes:
        ap.error("name the scene HTML files")
    report = check(a.scenes)
    print(json.dumps(report, indent=1))
    return 1 if any(report.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
