#!/usr/bin/env python3
"""Render each released slide again with its words hidden, as clean art for the deck Reel.

Owner, December 2nd, 2026: the deck Reel flashed each slide by in about three seconds with its
small type unreadable on a phone. The Reel now sets the kicker and headline itself in large type
over the slide's own art, so it needs the art without the words painted on it.

This loads each slide-NN.html exactly as render.py does, hides the slide's own text furniture
(kicker, counter, headline, dek, source line and site line) with visibility:hidden, which keeps
the layout and therefore every position the deck's script measured, and screenshots the frame at
the release scale. Labels that belong to the drawing (an axis note, a span chip) are kept.

Usage:
  python3 scripts/carousel/reel_plates.py --slides-dir runs/carousel/<date>/slides --out-dir <dir>
Writes <out-dir>/slide-NN-plate.png and prints one JSON line. Exit 1 if any slide fails.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import tempfile
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RENDER = REPO / ".claude/skills/carousel-engine/render.py"
HIDE = ".hook, .dek, .kick, .count, .src, .tx-site { visibility: hidden !important; }"


def load_render():
    spec = importlib.util.spec_from_file_location("carousel_render", RENDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def plate(browser, src: Path, out: Path, scale: float, timeout_ms: int) -> dict:
    page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=scale)
    rec = {"file": src.name, "png": out.name, "ok": False, "errors": []}
    page.on("pageerror", lambda e: rec["errors"].append(str(e)))
    t0 = time.time()
    try:
        page.goto(src.as_uri(), wait_until="load", timeout=timeout_ms)
        page.evaluate("() => document.fonts.ready.then(() => true)")
        if page.evaluate("() => typeof window.renderReady !== 'undefined'"):
            page.evaluate("() => Promise.race([window.renderReady, new Promise((_, rej) => "
                          "setTimeout(() => rej('renderReady timeout'), 30000))])")
        else:
            page.wait_for_timeout(400)
        page.add_style_tag(content=HIDE)
        page.wait_for_timeout(120)
        page.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        rec["ok"] = out.exists() and out.stat().st_size > 10_000
    except Exception as e:  # a failed plate sends the Reel to its fallback, never to a crash
        rec["errors"].append(f"plate exception: {e}")
    finally:
        page.close()
    rec["ms"] = int((time.time() - t0) * 1000)
    return rec


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--slides-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--scale", type=float, default=2.0)
    ap.add_argument("--timeout-ms", type=int, default=45000)
    a = ap.parse_args()
    render = load_render()
    if render.sync_playwright is None:
        print(json.dumps({"ok": False, "error": "playwright is not installed"}))
        return 1
    slides = sorted(a.slides_dir.glob("slide-*.html"))
    if not slides:
        print(json.dumps({"ok": False, "error": f"no slide-*.html in {a.slides_dir}"}))
        return 1
    a.out_dir.mkdir(parents=True, exist_ok=True)
    recs = []
    with tempfile.TemporaryDirectory(prefix="reel_plates_") as tmp, render.sync_playwright() as p:
        browser = render.launch_chromium(p)
        try:
            for s in slides:
                resolved = render.resolve_html(s, Path(tmp))
                recs.append(plate(browser, resolved, a.out_dir / f"{s.stem}-plate.png", a.scale, a.timeout_ms))
        finally:
            browser.close()
    ok = all(r["ok"] for r in recs)
    print(json.dumps({"ok": ok, "plates": recs}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
