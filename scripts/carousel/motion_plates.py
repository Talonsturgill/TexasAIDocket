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
  python3 scripts/carousel/motion_plates.py --slides-dir runs/carousel/<date>/slides --out-dir <dir> [--strict]
  python3 scripts/carousel/motion_plates.py --self-test
  python3 scripts/carousel/motion_plates.py --probe <scene.html> --out-dir <dir>
Prints one JSON line. Exit 0 when every scene rendered moving, 1 otherwise.

WHAT A PLATE COSTS (measured December 26th, 2026, on two CPU cores with no GPU). A deck slide took 7 to
9 seconds a frame, so its 285 frames took about 38 minutes ALONE. The slide artists were each told to
render one in every round, nine at a time, and the December 17th to 25th runs lost hours to it while each
artist kept paying to re-read its context as it waited. So now:
  --probe      three frames, about a minute: is the slide rigged, does it draw, do its parts change.
               This is the artist's check. The strict render runs once, in Phase 19b.
  the lock     one deck plate renders at a time on this machine, whoever asks. A second waits.
  plate ratio  the GL frame is drawn at the plate's own size, which halves a frame's time. The first
               frame is drawn both ways and compared, and a slide that differs keeps full size.
"""
from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "shared"))
import map_check  # noqa: E402  every map is geographically correct (owner, December 9th, 2026)
RENDER = REPO / ".claude/skills/carousel-engine/render.py"
HIDE = ".hook, .dek, .kick, .count, .src, .tx-site { visibility: hidden !important; }"
W, H, FPS = 1080, 1350, 30
FILM_H = 1920   # a velocity film scene is full-bleed 9:16 (scripts/deck_reel.py, the velocity style)
DEFAULT_SECONDS, MAX_SECONDS = 14.0, 20.0


RATIO_MAX_DIFF = 2.5   # mean 0 to 255 difference; the slides measured 0.9 to 1.1, a broken blit is tens
PROBE_TIMES = (0.0, 0.37, 1.13)


@contextlib.contextmanager
def deck_lock(on: bool, path: Path | None = None):
    """One deck plate at a time on this machine. The kernel drops it when its holder dies."""
    if not on:
        yield
        return
    import fcntl
    path = path or REPO / "out" / ".motion_plates.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print("motion_plates: another deck plate is rendering, waiting for it", file=sys.stderr, flush=True)
            fcntl.flock(f, fcntl.LOCK_EX)
        yield


def _pixels(shot: bytes):
    import numpy as np
    from PIL import Image
    return np.asarray(Image.open(io.BytesIO(shot)).convert("RGB")).astype("int16")


def plate_ratio(page, clip: dict) -> int:
    """Draw GL at the plate's size when that looks the same, else leave it at the still's 2x."""
    def shot(ratio):
        page.evaluate("async (r) => { window.TX_PLATE_RATIO = r; await window.txMotion.frame(0, {words: false}); }", ratio)
        return _pixels(page.screenshot(type="png", clip=clip))
    full = shot(2)
    if abs(shot(1) - full).mean() <= RATIO_MAX_DIFF:
        return 1
    shot(2)
    return 2


def load_render():
    spec = importlib.util.spec_from_file_location("carousel_render", RENDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def plate_stem(src: Path) -> str:
    return src.stem[:-len("-plate")] if src.stem.endswith("-plate") else src.stem


def render_one(browser, src: Path, out_dir: Path, timeout_ms: int = 45000, seconds: float | None = None,
               origin: Path | None = None, height: int | None = None, strict: bool = False, probe: bool = False) -> dict:
    """One scene to its moving plate. Never raises: a failure is a record the run reads.

    `origin` is the scene as written, before its asset token was resolved: its map verdict is filed
    against that file's hash, which is what scripts/deck_reel.py checks before it uses the plate."""
    stem = plate_stem(src)
    clip, still = out_dir / f"{stem}-plate.mp4", out_dir / f"{stem}-plate.png"
    rec = {"scene": src.name, "clip": clip.name, "ok": False, "errors": []}
    H = height or globals()["H"]      # noqa: N806  1350 for a deck slide, 1920 for a velocity film scene
    page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
    page.add_init_script(map_check.HOOK_JS)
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
        box = {"x": 0, "y": 0, "width": W, "height": H}
        if probe:
            shots = []
            for t in PROBE_TIMES:
                page.evaluate("(t) => window.txMotion.frame(t, {words: false})", t)
                shots.append(_pixels(page.screenshot(type="png", clip=box)))
            moved = max(float((abs(s - shots[0]).max(axis=2) > 12).mean()) for s in shots[1:])
            rec.update(probe=True, changed_share=round(moved, 4), clip=None)
            if moved < 0.0005:
                rec["errors"].append("the slide is rigged but its picture does not change between "
                                     f"t = {PROBE_TIMES[0]}, {PROBE_TIMES[1]} and {PROBE_TIMES[2]}: a rigged part is "
                                     "hidden, off frame or too small")
            rec["ok"] = not rec["errors"]
            return rec
        if page.evaluate("() => Array.isArray(window.txMotion.actors)"):
            rec["ratio"] = plate_ratio(page, box)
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
        if rec["ok"] and strict:
            # EACH PLATE IS MEASURED AS IT IS MADE (December 17th, 2026), with the sound and motion check's
            # own picture test, so a rig too small or too rigid to read as acting is a work order for that
            # one slide now, not a refused Reel after the voice and the beat are paid for.
            sys.path.insert(0, str(REPO / "scripts"))
            import sound_motion_check
            mv = sound_motion_check.motion(clip)
            rec["acting_share"] = mv["measures"].get("acting_share")
            rec["acting_shot_share"] = mv["measures"].get("acting_shot_share")
            if mv["problems"]:
                rec["ok"], rec["weak"] = False, True
                rec["errors"].append(f"the plate is rigged but reads as a slideshow ({rec['acting_share']:.0%} of its "
                                     "frames act, 50% needed): rig more of the story's parts, and parts that turn, "
                                     "flex, flicker or change state rather than slide whole (TXT.act spin, swing, "
                                     "pulse, blink or fn), then render again")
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
               height: int | None = None, strict: bool = False, probe: bool = False) -> dict:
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
                # Velocity scenes are SVG at 1920 and cheap, so only deck plates queue.
                with deck_lock(not probe and (height or H) == H):
                    recs.append(render_one(browser, resolved, out_dir, timeout_ms, seconds, origin=s,
                                           height=height, strict=strict, probe=probe))
        finally:
            browser.close()
    return {"ok": bool(recs) and all(r["ok"] for r in recs), "scenes": recs,
            "unrigged": [r["scene"] for r in recs if r.get("unrigged")],
            "weak": [r["scene"] for r in recs if r.get("weak")]}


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


# A DECK SLIDE ON THE three.js BENCH, RIGGED THE WAY THE SLIDE ARTIST RIGS ONE (December 17th, 2026). The
# deck Reel was held that day because every deck slide was a still three.js frame with no txMotion. This is
# the smallest bench slide that keeps the contract: its story parts rigged with TXT.act (a gate arm that
# swings, a fan that turns, a lamp that switches), its 2D work after the GL frame in develop(cx), and
# TXT.film defining window.txMotion. The self-test renders it here and holds the clip to the sound and
# motion check's own picture bars, so a break in the bench's motion fails CI, not a night's Reel.
BENCH = """<!doctype html><html><head><style>html,body{margin:0;background:#101820}
#gl{display:none} #art{position:absolute;inset:0;width:1080px;height:1350px}
.hook{position:absolute;top:40px;left:60px;font:700 64px sans-serif;color:#fff}</style></head><body>
<canvas id="gl" width="2160" height="2700"></canvas>
<canvas id="art" width="2160" height="2700"></canvas>
<div class="hook">THE GATE</div>
<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
window.renderReady = (async () => {
  const TXT = init(THREE);
  const gl = document.getElementById('gl');
  const R = TXT.setup(gl, { w: 1080, h: 1350, bg: 0x1d3347 });
  TXT.frame(R, { fov: 50, from: [0, 2.2, 12], look: [0, 2.2, 0] });
  R.scene.add(new THREE.AmbientLight(0xffffff, 0.6));
  const sun = new THREE.DirectionalLight(0xffffff, 2.2); sun.position.set(4, 8, 6); R.scene.add(sun);
  const M = (c, e) => new THREE.MeshStandardMaterial({ color: c, emissive: e || 0x000000, roughness: 0.6 });
  TXT.add(R, new THREE.Mesh(new THREE.BoxGeometry(30, 0.2, 30), M(0x2c5d6f))).position.y = -2.5;
  TXT.add(R, new THREE.Mesh(new THREE.BoxGeometry(0.5, 5, 0.5), M(0xd9a441))).position.set(-3, 0, 0);
  const arm = new THREE.Group(); arm.position.set(-3, 2.3, 0.4); TXT.add(R, arm);
  const bar = new THREE.Mesh(new THREE.BoxGeometry(5.5, 0.45, 0.3), M(0xe8e2d0)); bar.position.x = 2.75; arm.add(bar);
  const fan = new THREE.Group(); fan.position.set(2.2, 3.4, 0.5); TXT.add(R, fan);
  for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(3, 0.6, 0.15), M(i % 2 ? 0x7a3b2e : 0xe0956a));
    b.position.x = 1.5; const h = new THREE.Group(); h.rotation.z = i * Math.PI / 2; h.add(b); fan.add(h); }
  const lamp = TXT.add(R, new THREE.Mesh(new THREE.SphereGeometry(0.7, 24, 16), M(0xffd27a, 0xffb040)));
  lamp.position.set(-3, 3.2, 0.3); lamp.material.emissiveIntensity = 2.5;
  TXT.act(R, arm, 'swing', { axis: 'z', amp: 0.55, period: 1.8, name: 'gate arm' });
  TXT.act(R, fan, 'spin', { axis: 'z', speed: 4, name: 'fan' });
  TXT.act(R, lamp, 'blink', { period: 1.1, duty: 0.5, low: 0.05, name: 'lamp' });
  const develop = (cx) => { cx.scale(2, 2); cx.drawImage(gl, 0, 0, 1080, 1350);
    const g = cx.createLinearGradient(0, 1000, 0, 1350); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.5)');
    cx.fillStyle = g; cx.fillRect(0, 1000, 1080, 350); };
  R.renderer.render(R.scene, R.camera);
  develop(document.getElementById('art').getContext('2d'));
  TXT.film(R, { develop, seconds: 4 });
  return true;
})();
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
        (t / "slide-05.html").write_text(BENCH)
        b = render_all([t / "slide-05.html"], t / "bench", seconds=4, strict=True)
        bench_rec = b["scenes"][0]
        ok("a three.js deck slide rigged with TXT.act renders a moving plate",
           bench_rec["ok"] and (t / "bench/slide-05-plate.mp4").is_file(), str(bench_rec)[:600])
        ok("...with its GL drawn at the plate's own size", bench_rec.get("ratio") == 1, str(bench_rec.get("ratio")))
        # A slide whose develop() crops the GL canvas by its 2x pixels breaks at 1x, and must keep 2x.
        (t / "slide-06.html").write_text(BENCH.replace("cx.drawImage(gl, 0, 0, 1080, 1350);",
                                                       "cx.drawImage(gl, 0, 0, 2160, 2700, 0, 0, 1080, 1350);"))
        crop = render_all([t / "slide-06.html"], t / "crop", seconds=2)["scenes"][0]
        ok("a slide that reads the GL canvas by its 2x pixels keeps full size", crop["ok"] and crop.get("ratio") == 2, str(crop)[:300])
        pr = render_all([t / "slide-05.html", t / "scene-02.html"], t / "probe", probe=True)["scenes"]
        ok("the probe passes a rigged slide and writes no plate",
           pr[0]["ok"] and not list((t / "probe").glob("*.mp4")), str(pr[0])[:300])
        ok("the probe refuses an unrigged slide", not pr[1]["ok"] and pr[1].get("unrigged") is True)
        (t / "still.html").write_text(EXAMPLE.replace("frame: (t) => {", "frame: () => { const t = 0;"))
        st = render_all([t / "still.html"], t / "probe", probe=True)["scenes"][0]
        ok("the probe refuses a rig that changes nothing", not st["ok"] and "does not change" in str(st["errors"]), str(st)[:300])
        lock = t / "plates.lock"
        held = subprocess.Popen([sys.executable, "-c", "import fcntl,sys,time; f=open(sys.argv[1],'w'); "
                                 "fcntl.flock(f, fcntl.LOCK_EX); print('held', flush=True); time.sleep(2)", str(lock)],
                                stdout=subprocess.PIPE, text=True)
        held.stdout.readline()
        t1 = time.time()
        with deck_lock(True, lock):
            waited = time.time() - t1
        held.wait()
        ok("a second deck plate waits for the first", waited > 1, f"{waited:.1f} s")
        if bench_rec["ok"]:
            sys.path.insert(0, str(REPO / "scripts"))
            import sound_motion_check
            mv = sound_motion_check.motion(t / "bench/slide-05-plate.mp4")
            ok("...and the bench slide's plate passes the sound and motion check's picture bars",
               not mv["problems"], json.dumps(mv.get("measures"))[:400] + " " + "; ".join(mv["problems"])[:300])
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
    print("motion_plates self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("scenes", nargs="*", type=Path)
    ap.add_argument("--slides-dir", type=Path, help="render every slide-*.html in this folder")
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--seconds", type=float, help="override the scenes' own length")
    ap.add_argument("--timeout-ms", type=int, default=45000)
    ap.add_argument("--height", type=int, help=f"frame height: {H} for a deck slide (default), {FILM_H} for a "
                                               "velocity film scene (full-bleed 9:16)")
    ap.add_argument("--strict", action="store_true",
                    help="measure each plate with the sound and motion check's picture test and refuse a weak one "
                         "(the deck Reel's plates, PHASE 19b)")
    ap.add_argument("--probe", action="store_true",
                    help="three frames, no plate: is the slide rigged and does its picture change (the slide artist's check)")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    scenes = list(a.scenes) + (sorted(a.slides_dir.glob("slide-*.html")) if a.slides_dir else [])
    if not scenes or not a.out_dir:
        ap.error("give scenes (or --slides-dir) and --out-dir")
    r = render_all(scenes, a.out_dir, a.timeout_ms, a.seconds, a.height, strict=a.strict, probe=a.probe)
    print(json.dumps(r))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
