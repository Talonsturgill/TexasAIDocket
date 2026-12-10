#!/usr/bin/env python3
"""Render each scene's own animation as a moving plate for the Texas Reels.

WHY (owner, December 9th, 2026, voice): "the Texas one needs that also" (the sound and motion check),
and "If something fails, it just needs to get improved until it passes." On December 8th, about the
film that shipped as a slideshow: "that's not coding at all... You're literally making a fucking
slideshow... Our moat is the coding ability." The deck Reel, the velocity posts and the weekly roundup
all used to push a still picture of each scene across the frame, and scripts/sound_motion_check.py
measures that as a slideshow (Docket outputs of December 8th, 2026: 15 to 51 percent of the frames
acting where 50 is the floor, and 0 to 65 percent of the shot time where 70 is). This renders the
scene ITSELF moving, frame by frame, from the code that draws it, so the parts inside the picture act.

THE CONTRACT A SCENE KEEPS. A scene is code (HTML with SVG, canvas or the txthree.js bench), so it
can draw itself at any moment. Once `window.renderReady` has resolved, the page defines

    window.txMotion = {
      seconds: 10,                     // how long the motion runs (default 14, at most 20)
      frame: async (t) => { ... },     // draw the scene at t seconds; t = 0 is the still plate
    };

`frame(t)` moves the parts the story is about, never the whole picture: an arm that swings, a mouth
on the voice, a blink, a dial that turns to the measured value, a pump that strokes, a tape that
runs, a stamp that lands, a counter that ticks to its sourced figure, a light that switches. A whole
picture pushed, panned or slid is what the check calls a slideshow, and the Reel already adds the
camera's own slow move over the plate. Motion is deterministic (no Math.random, no clock) so a
re-render is the same film. For the txthree.js bench, change the objects and call the renderer's
own render (`R.renderer.render(R.scene, R.camera)`) inside frame(t); for SVG set attributes; for a
canvas, redraw.

The slide's words are hidden exactly as scripts/carousel/reel_plates.py hides them (the Reel sets the
headline itself), and frame(t) is also called with `{words: false}` as its second argument.

OUTPUT. For each scene `<stem>.html` this writes `<out-dir>/<stem>-plate.mp4` (1080 by 1350, 30 fps,
no audio) and, if missing, `<stem>-plate.png` from t = 0. scripts/deck_reel.py plays the clip in place
of the still plate wherever one sits beside it. A scene with no txMotion is reported as `unrigged`,
which is a work order, never a pass.

Usage:
  python3 scripts/carousel/motion_plates.py --out-dir <dir> <scene.html> [<scene.html> ...]
  python3 scripts/carousel/motion_plates.py --slides-dir runs/carousel/<date>/slides --out-dir <dir>
  python3 scripts/carousel/motion_plates.py --self-test
Prints one JSON line. Exit 0 when every scene rendered moving, 1 otherwise.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "shared"))
import map_check  # noqa: E402  every map is geographically correct (owner, December 9th, 2026)
sys.path.insert(0, str(REPO / "scripts" / "carousel"))
import reel_legibility  # noqa: E402  every word in a velocity scene is legible where the Reel puts it (T4, T5)
RENDER = REPO / ".claude/skills/carousel-engine/render.py"
HIDE = ".hook, .dek, .kick, .count, .src, .tx-site { visibility: hidden !important; }"
W, H, FPS = 1080, 1350, 30
DEFAULT_SECONDS, MAX_SECONDS = 14.0, 20.0


def load_render():
    spec = importlib.util.spec_from_file_location("carousel_render", RENDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def plate_stem(src: Path) -> str:
    return src.stem[:-len("-plate")] if src.stem.endswith("-plate") else src.stem


def render_one(browser, src: Path, out_dir: Path, timeout_ms: int = 45000, seconds: float | None = None,
               origin: Path | None = None, legibility: bool = False) -> dict:
    """One scene to its moving plate. Never raises: a failure is a record the run reads.

    `origin` is the scene as written, before its asset token was resolved: its map verdict is filed
    against that file's hash, which is what scripts/deck_reel.py checks before it uses the plate."""
    stem = plate_stem(src)
    clip, still = out_dir / f"{stem}-plate.mp4", out_dir / f"{stem}-plate.png"
    rec = {"scene": src.name, "clip": clip.name, "ok": False, "errors": []}
    page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
    page.add_init_script(map_check.HOOK_JS)
    if legibility:
        page.add_init_script(reel_legibility.HOOK_JS)
    page.on("pageerror", lambda e: rec["errors"].append(str(e)[:300]))
    t0 = time.time()
    enc = None
    try:
        page.goto(src.as_uri(), wait_until="load", timeout=timeout_ms)
        page.evaluate("() => document.fonts.ready.then(() => true)")
        if page.evaluate("() => typeof window.renderReady !== 'undefined'"):
            page.evaluate("() => Promise.race([window.renderReady, new Promise((_, rej) => "
                          "setTimeout(() => rej('renderReady timeout'), 30000))])")
        # THE MAP CHECK, before anything moves (owner, December 9th, 2026: "it needs to be
        # geographically correct"). A scene that names a Texas town, lake or river away from where
        # it projects, types a coordinate, builds its own projection or paints its map is refused
        # here, and its verdict is filed beside the plate for deck_reel.py to read.
        verdict = map_check.audit_page(page, (origin or src).read_text(encoding="utf-8", errors="ignore"))
        if verdict["map"] or verdict["problems"]:
            map_check.write_sidecar(out_dir, origin or src, verdict)
            rec["map"] = {k: verdict[k] for k in ("ok", "labels_checked", "marks")}
        if verdict["problems"]:
            rec["errors"] += [f"map: {p}" for p in verdict["problems"]]
            return rec
        page.add_style_tag(content=HIDE)
        rigged = page.evaluate("() => !!(window.txMotion && typeof window.txMotion.frame === 'function')")
        if not rigged:
            rec["unrigged"] = True
            rec["errors"].append("the scene defines no window.txMotion.frame(t), so nothing in it can move: "
                                 "rig the parts the story is about and render again")
            return rec
        if legibility:
            # T4 and T5 on the scene's own words, at t = 0 with the slide's furniture hidden, before a
            # frame is encoded: a label too small, too faint or too low is a redraw, never a render.
            page.evaluate("(t) => window.txMotion.frame(t, {words: false})", 0)
            texts = reel_legibility.audit_page(page)
            probe = out_dir / f"{stem}-legibility.png"
            page.screenshot(path=str(probe), clip={"x": 0, "y": 0, "width": W, "height": H})
            m = re.search(r"(\d+)$", stem)
            found = reel_legibility.problems(texts, probe, first=bool(m) and int(m.group(1)) == 1)
            probe.unlink(missing_ok=True)
            reel_legibility.write_verdict(out_dir, origin or src, texts, found)
            rec["legibility"] = {"texts": len(texts), "ok": not found}
            if found:
                rec["errors"] += [f"legibility: {p}" for p in found]
                return rec
        want = seconds or page.evaluate("() => Number(window.txMotion.seconds) || 0") or DEFAULT_SECONDS
        dur = max(2.0, min(MAX_SECONDS, float(want)))
        n = int(round(dur * FPS))
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                "-c:v", "mjpeg", "-i", "-", "-vf", f"scale={W}:{H}", "-c:v", "libx264",
                                "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(clip)],
                               stdin=subprocess.PIPE)
        for k in range(n):
            page.evaluate("(t) => window.txMotion.frame(t, {words: false})", k / FPS)
            shot = page.screenshot(type="jpeg", quality=93, clip={"x": 0, "y": 0, "width": W, "height": H})
            if k == 0 and not still.is_file():
                page.screenshot(path=str(still), clip={"x": 0, "y": 0, "width": W, "height": H})
            enc.stdin.write(shot)
        enc.stdin.close()
        if enc.wait() != 0:
            raise RuntimeError("the clip encoder failed")
        enc = None
        rec.update(ok=clip.is_file() and clip.stat().st_size > 10_000 and not rec["errors"],
                   seconds=round(n / FPS, 2), frames=n)
    except Exception as e:  # a failed scene is a work order for its lane, never a crash of the run
        rec["errors"].append(f"motion render failed: {str(e)[:300]}")
    finally:
        if enc is not None:
            try:
                enc.stdin.close()
            except OSError:
                pass
            enc.wait()
        page.close()
    rec["ms"] = int((time.time() - t0) * 1000)
    return rec


def render_all(scenes: list[Path], out_dir: Path, timeout_ms: int = 45000, seconds: float | None = None,
               legibility: bool = False) -> dict:
    render = load_render()
    if render.sync_playwright is None:
        return {"ok": False, "error": "playwright is not installed", "scenes": []}
    out_dir.mkdir(parents=True, exist_ok=True)
    recs = []
    with tempfile.TemporaryDirectory(prefix="motion_plates_") as tmp, render.sync_playwright() as p:
        browser = render.launch_chromium(p)
        try:
            for s in scenes:
                try:
                    resolved = render.resolve_html(s, Path(tmp))
                except ValueError as e:
                    recs.append({"scene": s.name, "ok": False, "errors": [str(e)[:300]]})
                    continue
                recs.append(render_one(browser, resolved, out_dir, timeout_ms, seconds, origin=s,
                                       legibility=legibility))
        finally:
            browser.close()
    return {"ok": bool(recs) and all(r["ok"] for r in recs), "scenes": recs,
            "unrigged": [r["scene"] for r in recs if r.get("unrigged")]}


# A rigged scene for the self-test and as the smallest example of the contract: a worker at a press,
# the arm swinging on its shoulder, the press stamping, a counter ticking, the eyes blinking.
EXAMPLE = """<!doctype html><html><head><style>html,body{margin:0;background:#16324a}
.hook{position:absolute;top:40px;left:60px;font:700 64px sans-serif;color:#fff}</style></head><body>
<div class="hook">THE PRESS</div>
<svg id="s" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
 <rect x="0" y="900" width="1080" height="450" fill="#2c5d6f"/>
 <rect x="560" y="420" width="360" height="480" fill="#d9a441"/>
 <rect id="ram" x="640" y="470" width="200" height="120" fill="#7a3b2e"/>
 <rect x="600" y="820" width="280" height="40" fill="#3a2a22"/>
 <g id="man" transform="translate(300,560)">
  <rect x="-60" y="0" width="120" height="260" rx="30" fill="#e8d5b5"/>
  <circle cx="0" cy="-60" r="70" fill="#c98b5f"/>
  <rect id="eyeL" x="-35" y="-80" width="16" height="16" fill="#1b1b1b"/>
  <rect id="eyeR" x="19" y="-80" width="16" height="16" fill="#1b1b1b"/>
  <rect id="mouth" x="-25" y="-30" width="50" height="8" fill="#5a1f1f"/>
  <g id="arm"><rect x="0" y="-14" width="190" height="28" rx="14" fill="#e8d5b5"/></g>
  <rect x="-50" y="260" width="40" height="160" fill="#2b3e55"/><rect x="10" y="260" width="40" height="160" fill="#2b3e55"/>
 </g>
 <text id="count" x="740" y="1060" font-size="96" font-family="sans-serif" fill="#fff" text-anchor="middle">0</text>
</svg>
<script>
window.renderReady = Promise.resolve(true);
const $ = (id) => document.getElementById(id);
window.txMotion = { seconds: 9, frame: (t) => {
  const stroke = (Math.sin(t * 2.6) + 1) / 2;
  $('ram').setAttribute('y', 470 + 230 * stroke);
  $('arm').setAttribute('transform', 'translate(40,60) rotate(' + (-35 + 55 * stroke) + ')');
  const blink = (t % 2.3) < 0.15;
  for (const e of ['eyeL', 'eyeR']) $(e).setAttribute('height', blink ? 3 : 16);
  $('mouth').setAttribute('height', 6 + 22 * Math.abs(Math.sin(t * 7.3)));
  $('count').textContent = String(Math.floor(t * 41));
}};
</script></body></html>"""


# THE MISPLACED TOWN, REPLAYED IN A REAL PAGE (owner, December 9th, 2026: "it needs to be geographically
# correct"). A rigged map scene drawn through TXGeo: Midland's dot, and its label. MAP_GOOD sets the
# label beside Midland in SVG; MAP_BAD paints "MIDLAND" on a canvas at Abilene, about 150 miles east,
# which is the shape of the sister brand's defect. The map check must pass the first and refuse the second.
MAP_SCENE = """<!doctype html><html><head><style>html,body{margin:0;background:#1d2733}</style></head><body>
<svg id="s" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0"></svg>
<canvas id="c" width="2160" height="2700" style="position:absolute;inset:0;width:1080px;height:1350px"></canvas>
<script src="@@ASSETS@@/js/d3.v7.min.js"></script>
<script src="@@ASSETS@@/js/topojson-client.min.js"></script>
<script src="@@ASSETS@@/js/txgazetteer.js"></script>
<script src="@@ASSETS@@/js/txgeo.js"></script>
<script>
window.renderReady = (async () => {
  // Fitted to four corner towns from the gazetteer, so the test reads no file: a file:// fetch is
  // refused in headless Chromium, which a real scene avoids by inlining or loading its geodata.
  const corners = ["El Paso", "Texarkana", "Brownsville", "Dalhart"];
  const state = { type: "Feature", geometry: { type: "MultiPoint", coordinates: corners.map(TXGeo.place) } };
  const svg = d3.select("#s"), proj = TXGeo.texasProjection(state, [[80, 250], [1000, 1160]]);
  for (const c of corners) { const [x, y] = TXGeo.mark(proj, c);
    svg.append("circle").attr("cx", x).attr("cy", y).attr("r", 5).attr("fill", "#2f4a5e"); }
  const [mx, my] = TXGeo.mark(proj, "Midland");
  const dot = svg.append("circle").attr("cx", mx).attr("cy", my).attr("r", 9).attr("fill", "#e0956a");
  __LABEL__
  window.txMotion = { seconds: 3, frame: (t) => { dot.attr("r", 9 + 4 * Math.sin(t * 4)); } };
})();
</script></body></html>"""
MAP_GOOD = MAP_SCENE.replace("__LABEL__", 'svg.append("text").attr("x", mx + 16).attr("y", my + 9)'
                             '.attr("font-size", 30).attr("fill", "#fff").text("MIDLAND");')
MAP_BAD = MAP_SCENE.replace("__LABEL__", 'const [ax, ay] = TXGeo.mark(proj, "Abilene"); '
                            'const g = document.getElementById("c").getContext("2d"); g.setTransform(2, 0, 0, 2, 0, 0); '
                            'g.font = "30px sans-serif"; g.fillStyle = "#fff"; g.fillText("MIDLAND", ax + 16, ay + 9);')


LEGIBLE = """<!doctype html><html><head><style>html,body{margin:0;background:#f5ebd7}
.hook{position:absolute;top:40px;left:60px;font:700 30px sans-serif;color:#c33}</style></head><body>
<div class="hook">HIDDEN FURNITURE</div>
<svg id="s" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
 <rect id="desk" x="200" y="600" width="600" height="300" fill="#8a6a4a"/>
 __LABEL__
</svg>
<script>
window.renderReady = Promise.resolve(true);
window.txMotion = { seconds: 2, frame: (t) => {
  document.getElementById('desk').setAttribute('y', 600 + 40 * Math.sin(t * 3)); } };
</script></body></html>"""
LABEL_GOOD = '<text x="220" y="360" font-size="60" font-family="sans-serif" fill="#1e1e28">PERMIT DESK</text>'
LABEL_BAD = '<text x="220" y="1000" font-size="30" font-family="sans-serif" fill="#c8463a">PERMIT DESK</text>'


def self_test() -> int:
    bad = 0

    def ok(name, cond, detail=""):
        nonlocal bad
        print(("ok   " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))
        bad += not cond

    with tempfile.TemporaryDirectory(prefix="motion_plates_test_") as d:
        t = Path(d)
        (t / "scene-01.html").write_text(EXAMPLE)
        (t / "scene-02.html").write_text(EXAMPLE.replace("window.txMotion", "window.notMotion"))
        r = render_all([t / "scene-01.html", t / "scene-02.html"], t / "out", seconds=3)
        if r.get("error"):
            print("FAIL " + r["error"])
            return 1
        one, two = r["scenes"]
        ok("a rigged scene renders a moving plate", one["ok"] and (t / "out/scene-01-plate.mp4").is_file(), str(one))
        ok("the still plate is the scene at t = 0", (t / "out/scene-01-plate.png").is_file())
        ok("an unrigged scene is a work order, never a pass", not two["ok"] and two.get("unrigged") and not r["ok"],
           str(two))
        ok("the run names the unrigged scene", r["unrigged"] == ["scene-02.html"])
        if one["ok"]:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(t / "out/scene-01-plate.mp4"), "-vf",
                                  "scale=108:135,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
            import numpy as np
            fr = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 135, 108).astype(float)
            ok("the clip is 3 s at 30 fps", abs(len(fr) - 90) <= 1, str(len(fr)))
            ok("the parts move between frames", float(np.abs(fr[10] - fr[0]).mean()) > 0.5)
            ok("the headline was hidden", float(np.abs(fr[0][2:12, 4:60] - fr[0][2:12, 4:60].mean()).max()) < 30)
        (t / "scene-03.html").write_text(MAP_GOOD)
        (t / "scene-04.html").write_text(MAP_BAD)
        m = render_all([t / "scene-03.html", t / "scene-04.html"], t / "maps", seconds=2)
        good, wrong = m["scenes"]
        ok("a map scene with Midland labelled at Midland renders", good["ok"] and good.get("map", {}).get("ok")
           and good["map"].get("labels_checked") == 1, str(good)[:600])
        ok("REPLAY: MIDLAND painted at Abilene is refused before a frame is encoded",
           not wrong["ok"] and any("MISPLACED" in e and "Midland" in e for e in wrong["errors"])
           and not (t / "maps/scene-04-plate.mp4").is_file(), str(wrong)[:600])
        (t / "maps/scene-03.html").write_text(MAP_GOOD)
        (t / "maps/scene-04.html").write_text(MAP_BAD)
        (t / "maps/scene-04.png").write_bytes(b"")
        ok("deck_reel takes the measured map", not map_check.reel_problems([t / "maps/scene-03.png"], t / "maps"),
           map_check.reel_problems([t / "maps/scene-03.png"], t / "maps"))
        ok("deck_reel refuses the misplaced one",
           any("MISPLACED" in p for p in map_check.reel_problems([t / "maps/scene-04.png"], t / "maps")),
           map_check.reel_problems([t / "maps/scene-04.png"], t / "maps"))
        (t / "maps/scene-03.html").write_text(MAP_GOOD.replace("#e0956a", "#e0956b"))
        ok("...and a map edited after it was measured", any(
            "changed after" in p for p in map_check.reel_problems([t / "maps/scene-03.png"], t / "maps")))
        # T4 and T5 on a velocity scene's own words (December 10th, 2026): a 30 px red label low on a
        # cream ground is refused before a frame is encoded, and a 60 px ink label in the band passes.
        (t / "leg").mkdir()
        (t / "leg/scene-02.html").write_text(LEGIBLE.replace("__LABEL__", LABEL_GOOD))
        (t / "leg/scene-03.html").write_text(LEGIBLE.replace("__LABEL__", LABEL_BAD))
        g = render_all([t / "leg/scene-02.html", t / "leg/scene-03.html"], t / "leg", seconds=2, legibility=True)
        lg, lb = g["scenes"]
        ok("a legible label renders, and its verdict is filed clean", lg["ok"] and lg.get("legibility", {}).get("ok")
           and lg["legibility"]["texts"] >= 1 and not reel_legibility.reel_problems([t / "leg/scene-02.png"], t / "leg"),
           str(lg)[:600])
        ok("REPLAY: a 30 px red label low on cream is refused (T4 and T5) before a frame is encoded",
           not lb["ok"] and any("T5" in e and "px" in e for e in lb["errors"])
           and any("to 1" in e for e in lb["errors"]) and any("T4" in e for e in lb["errors"])
           and not (t / "leg/scene-03-plate.mp4").is_file(), str(lb)[:900])
        (t / "leg/scene-03.png").write_bytes(b"")
        ok("velocity refuses the scene whose verdict has problems",
           bool(reel_legibility.reel_problems([t / "leg/scene-03.png"], t / "leg")))
    print("motion_plates self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("scenes", nargs="*", type=Path)
    ap.add_argument("--slides-dir", type=Path, help="render every slide-*.html in this folder")
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--seconds", type=float, help="override the scenes' own length")
    ap.add_argument("--timeout-ms", type=int, default=45000)
    ap.add_argument("--reel-legibility", action="store_true",
                    help="measure every word the scene draws against T4 and T5 first (velocity scenes)")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    scenes = list(a.scenes) + (sorted(a.slides_dir.glob("slide-*.html")) if a.slides_dir else [])
    if not scenes or not a.out_dir:
        ap.error("give scenes (or --slides-dir) and --out-dir")
    r = render_all(scenes, a.out_dir, a.timeout_ms, a.seconds, a.reel_legibility)
    print(json.dumps(r))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
