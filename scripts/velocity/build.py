#!/usr/bin/env python3
"""The velocity post's mechanical tooling, so no post agent writes it again (December 17th, 2026).

WHY. On the December 17th run the three `velocity-post` agents cost $86.85 over 746 calls at a mean
context of 167K tokens (measured). Every one of them rebuilt the same tooling before it drew a
scene and then debugged it: post 1 wrote a scene assembler, a Playwright still renderer, a contact
sheet, a scene plan writer and its re-sync, and a rebuild script; post 3 wrote a 47K generator, a
plan writer and a snapshot tool; post 2 wrote its own assembler, stills and preview. About thirty
more calls a post went to grep and sed on velocity.py, director_room.py, deck_reel.py and
video_gate.py to learn flags and JSON shapes. This file is that tooling, written once and tested.
It changes no gate: every check the agent file names still runs, in the same order, on the same
files. Wired into scripts/velocity/velocity.py as three subcommands:

  build <folder> [--final] [--edition ID]
      the whole free rebuild in one call, from the scenes to the dailies:
        1 assemble   src/s<N>.js (and src/hero.js) into scene-NN.html (hero.html), when the folder
                     keeps its scenes as scripts; scenes written straight as scene-NN.html are used
                     as they are
        2 textcheck  scripts/velocity/textcheck.py on every scene
        3 plates     old scene-NN-plate.* cleared, then scripts/carousel/motion_plates.py --height 1920
        4 stills     each scene's still at its time in stills.json, plus hero.png, plus tmp/sheet.png
        5 track      velocity.py track, only when track.json is missing
        6 reel       velocity.py reel on the stills by name, with --fix fix.json when it exists and
                     --plan scene_plan.json once the room has sealed the plan (or with --final)
        7 video_fix  scripts/video_fix.py check, writing fix.json (every round is kept)
        8 dailies    scripts/video_gate.py frames into dailies/, with its contact sheet
      Logs go to <folder>/tmp/build.log, which ends with `BUILD DONE <exit>`. stdout gets one short
      summary. Exit 0 only when every step passed, `upload_gate.blocking_now` is empty and video_fix
      passed; 1 with the list of what to fix. A failed textcheck, plate render or still stops the
      build there, because the reel would be built from scenes already known to be wrong.
      It may run for many minutes, so start it with run_in_background and read the log's tail.

  stills <folder> [--at 03=2.5 ...] [--only 01,03] [--preview] [--sheet]
      Each scene drawn at a time, in the same Chromium the plates use. Without --preview it writes the
      Reel's stills scene-NN.png (and hero.png when hero.html exists) and saves any --at time into
      stills.json, so the next build uses it. With --preview it writes tmp/stills/<scene>_<t>.png and
      touches nothing else; `--at 03=1.0,2.5,4.0` takes several times of one scene. --sheet adds
      one labelled contact sheet, tmp/sheet.png, so one image is read instead of many.

  scene-plan <folder> [--edition ID]
      Writes scene_plan.json in PLAYBOOK section 5's shape from timeline.json, copy.json and
      track.json, with words.json and vo_script.txt beside it. Run again after any change to the
      script (and its new timeline): it keeps every creative field the director wrote and the room
      record, and re-times the mechanical ones (line text, line and shot times, accent and peak
      times, pose swap times, designed sound times, length, last line, track). Creative choices it
      cannot know are left as strings starting `TODO`, which scripts/director_room.py refuses, so a
      skeleton can never pass the room. It never invents a creative field. A sealed plan is never
      rewritten; it says what changed instead. Exit 0 only with no TODO left, `check --plan-only`
      clean and `timing` clean.

FOLDER CONVENTION FOR SCENES KEPT AS SCRIPTS (the smallest of what the three posts did):

  src/s1.js ... src/s8.js   one scene each (s01.js also works). Each defines window.txMotion and
                            its own `const cue = TXCue.scene(TIMELINE, SCENE)`.
  src/hero.js               optional, the 1080 by 1350 hero drawing, assembled to hero.html
  src/*.js (any other)      the post's shared kit (people, props, helpers), inlined before the
                            scene in name order (name them 0-kit.js, 1-people.js to set the order)
  src/head.html             optional, extra <head> markup (a <style> block)
  src/s<N>.html             optional, HTML placed in that scene's body after the svg

  Each page loads fonts.css and txcue.js (and d3, topojson, txgazetteer and txgeo when the kit or
  the scene names TXGeo), holds <svg id="s"> at full size, and defines TIMELINE (timeline.json),
  SCENE (the scene number, 0 for the hero) and a default window.renderReady that waits for every
  declared font to load. A kit may set its own renderReady.

    python3 scripts/velocity/build.py --self-test
"""
from __future__ import annotations

import argparse
import copy as copylib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "shared"))
sys.path.insert(0, str(REPO / "scripts" / "carousel"))

PY = sys.executable or "python3"
VELOCITY = HERE / "velocity.py"
TEXTCHECK = HERE / "textcheck.py"
MOTION_PLATES = REPO / "scripts" / "carousel" / "motion_plates.py"
VIDEO_FIX = REPO / "scripts" / "video_fix.py"
VIDEO_GATE = REPO / "scripts" / "video_gate.py"
W, H, HERO_H = 1080, 1920, 1350
TODO = "TODO"
SUMMARY_CHARS = 1500
SCENE_JS = re.compile(r"^s0*(\d+)\.js$")
SCENE_HTML = re.compile(r"^scene-(\d+)\.html$")
LINE_ID = re.compile(r"^s0*(\d+)-l(\d+)$")
GEO_LIBS = ("d3.v7.min.js", "topojson-client.min.js", "txgazetteer.js", "txgeo.js")
# Every step's own cap. A render that hangs past these is a failed step, never a stuck build.
STEP_TIMEOUT = {"textcheck": 900, "plates": 2400, "track": 600, "reel": 3000, "video_fix": 1200, "dailies": 600}


# ---------------------------------------------------------------- small helpers

def read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return default

VOICED_GAP_S = 0.15     # sound_motion_check.MIN_GAP_S: a pause that short or longer is read as the bed alone
VOICED_GAP_DB = -20.0   # a "pause" whose voice stem sits within 20 dB of the read's level is still speech


def close_voiced_gaps(folder: Path) -> list:
    """Close every pause in words.json where the placed voice is still speaking (December 24th, 2026).
    The timeline's word ends come from the TTS take, not the placed track, and on post 2 four 0.15 to
    0.32 s "pauses" held the voice at full level; the upload's sound check measured the bed there and
    read the voice against itself (4.7 dB, refused on every platform). Measured on reel.voice.wav,
    the stem the render wrote; a real pause (the stem quiet) is kept."""
    words_p, voice_p = folder / "words.json", folder / "reel.voice.wav"
    data = read_json(words_p)
    if not data or not voice_p.is_file():
        return []
    import wave
    import numpy as np
    with wave.open(str(voice_p)) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    ref = float(np.sqrt((a ** 2).mean())) if a.size else 0.0
    if ref <= 0:
        return []
    ws, closed = data.get("words") or [], []
    for x, y in zip(ws, ws[1:]):
        if y["start"] - x["end"] < VOICED_GAP_S:
            continue
        seg = a[int(x["end"] * sr):int(y["start"] * sr)]
        if seg.size and 20 * np.log10(float(np.sqrt((seg ** 2).mean())) / ref + 1e-12) > VOICED_GAP_DB:
            closed.append([x["word"], x["end"], y["start"]])
            x["end"] = y["start"]
    if closed:
        words_p.write_text(json.dumps(data, indent=0) + "\n")
    return closed



def two(n) -> str:
    return f"{int(n):02d}"


def scene_htmls(folder: Path) -> list[Path]:
    """scene-NN.html in scene order (never hero.html)."""
    found = [(int(m.group(1)), p) for p in Path(folder).glob("scene-*.html") if (m := SCENE_HTML.match(p.name))]
    return [p for _, p in sorted(found)]


def edition_of(folder: Path, given: str | None = None) -> str | None:
    if given:
        return given
    for name, key in (("copy.json", "edition_id"), ("timeline.json", "edition"), ("track.json", "edition_id")):
        v = (read_json(Path(folder) / name, {}) or {}).get(key)
        if v:
            return str(v)
    return None


def sealed(plan: dict | None) -> bool:
    return ((plan or {}).get("room") or {}).get("approval", {}).get("ruling") == "approve"


# ---------------------------------------------------------------- 1 assemble

def _page(n: int, height: int, timeline_text: str, kit: str, scene_js: str, head_extra: str, body_extra: str,
          geo: bool) -> str:
    libs = "".join(f'<script src="@@ASSETS@@/js/{lib}"></script>\n' for lib in GEO_LIBS) if geo else ""
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>scene {n:02d}</title>
<link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css">
<style>html,body{{margin:0px;padding:0px;width:{W}px;height:{height}px;overflow:hidden;background:#ffffff}}
svg#s{{position:absolute;left:0px;top:0px}}</style>
{head_extra}
{libs}<script src="@@ASSETS@@/js/txcue.js"></script>
</head><body>
<svg id="s" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}"></svg>
{body_extra}
<script>
const TIMELINE = {timeline_text};
const SCENE = {n};
window.renderReady = Promise.all(Array.from(document.fonts).map((f) => f.load().catch(() => null))).then(() => true);
</script>
<script>
{kit}
</script>
<script>
{scene_js}
</script>
</body></html>
"""


def assemble(folder: Path) -> list[str]:
    """src/s<N>.js (+ kit, head, body, hero) into scene-NN.html. Returns the files written ([] when the
    folder keeps no scene scripts, so scenes written as HTML are left alone)."""
    folder = Path(folder)
    src = folder / "src"
    if not src.is_dir():
        return []
    scenes = sorted((int(m.group(1)), p) for p in src.glob("*.js") if (m := SCENE_JS.match(p.name)))
    if not scenes:
        return []
    tl_path = folder / "timeline.json"
    if not tl_path.is_file():
        raise SystemExit("build: src/ holds scene scripts but timeline.json is missing; run velocity.py timeline first")
    timeline_text = json.dumps(json.loads(tl_path.read_text()), separators=(",", ":"))
    kit_files = sorted(p for p in src.glob("*.js") if not SCENE_JS.match(p.name) and p.name != "hero.js")
    kit = "\n".join(f"// ---- {p.name}\n" + p.read_text() for p in kit_files)
    head = (src / "head.html").read_text() if (src / "head.html").is_file() else ""
    written = []
    for n, p in scenes:
        js = p.read_text()
        body = (src / f"s{n}.html").read_text() if (src / f"s{n}.html").is_file() else ""
        geo = "TXGeo" in js or "TXGeo" in kit
        out = folder / f"scene-{n:02d}.html"
        out.write_text(_page(n, H, timeline_text, kit, js, head, body, geo))
        written.append(out.name)
    if (src / "hero.js").is_file():
        js = (src / "hero.js").read_text()
        (folder / "hero.html").write_text(_page(0, HERO_H, timeline_text, kit, js, head, "",
                                                "TXGeo" in js or "TXGeo" in kit))
        written.append("hero.html")
    return written


# ---------------------------------------------------------------- 4 stills

def default_time(scene: dict) -> float:
    """A time inside the scene's hold where its line has been said: the end of its last word, kept
    0.4 s clear of the start and 0.2 s clear of the cut."""
    hold = float(scene.get("hold") or 3.0)
    words = scene.get("words") or []
    t = float(words[-1].get("end", words[-1].get("t", 0.0))) if words else 0.6 * hold
    return round(max(0.4, min(hold - 0.2, t)), 2)


def parse_at(items: list[str] | None) -> dict[str, list[float]]:
    """['03=2.5', '04=1,2.5', 'hero=0'] -> {'03': [2.5], '04': [1.0, 2.5], 'hero': [0.0]}"""
    out: dict[str, list[float]] = {}
    for item in items or []:
        key, _, val = str(item).partition("=")
        key = key.strip().lower()
        if not val:
            raise SystemExit(f"build: --at {item!r} must be SCENE=SECONDS, e.g. 03=2.5")
        key = key if key == "hero" else two(key)
        out[key] = [float(x) for x in val.split(",") if x.strip()]
    return out


def still_times(folder: Path, at: dict[str, list[float]] | None = None) -> dict[str, list[float]]:
    """Every scene's still times: --at first, then stills.json, then default_time from timeline.json."""
    folder = Path(folder)
    saved = {(k.lower() if k.lower() == "hero" else two(k)): v
             for k, v in (read_json(folder / "stills.json", {}) or {}).items()}
    tl = {two(s["n"]): s for s in (read_json(folder / "timeline.json", {}) or {}).get("scenes", [])}
    out = {}
    for p in scene_htmls(folder):
        key = SCENE_HTML.match(p.name).group(1).zfill(2)
        if at and key in at:
            out[key] = at[key]
        elif key in saved:
            out[key] = saved[key] if isinstance(saved[key], list) else [float(saved[key])]
        else:
            out[key] = [default_time(tl[key])] if key in tl else [3.0]
    if (folder / "hero.html").is_file():
        v = (at or {}).get("hero", saved.get("hero", 0.0))
        out["hero"] = v if isinstance(v, list) else [float(v)]
    return out


def render_stills(folder: Path, times: dict[str, list[float]], preview: bool = False,
                  only: set[str] | None = None) -> dict:
    """Draw each scene at its times in the plates' own Chromium. Returns {"files": [...], "errors": {...}}."""
    import motion_plates
    render = motion_plates.load_render()
    if render.sync_playwright is None:
        return {"files": [], "errors": {"*": ["playwright is not installed here"]}}
    folder = Path(folder)
    outdir = folder / "tmp" / "stills" if preview else folder
    outdir.mkdir(parents=True, exist_ok=True)
    files, errors = [], {}
    with tempfile.TemporaryDirectory(prefix="velocity_stills_") as tmp, render.sync_playwright() as p:
        browser = render.launch_chromium(p)
        try:
            for key, ts in times.items():
                if only and key not in only:
                    continue
                src = folder / ("hero.html" if key == "hero" else f"scene-{key}.html")
                height = HERO_H if key == "hero" else H
                errs: list[str] = []
                page = browser.new_page(viewport={"width": W, "height": height}, device_scale_factor=1)
                page.on("pageerror", lambda e, errs=errs: errs.append(str(e)[:240]))
                page.on("console", lambda m, errs=errs: errs.append("console: " + m.text[:200])
                        if m.type == "error" else None)
                try:
                    resolved = render.resolve_html(src, Path(tmp))
                    page.goto(resolved.as_uri(), wait_until="load", timeout=45000)
                    page.evaluate("() => document.fonts.ready.then(() => true)")
                    page.evaluate("() => Promise.race([Promise.resolve(window.renderReady), new Promise((_, rej) => "
                                  "setTimeout(() => rej('renderReady timeout'), 30000))])")
                    rigged = page.evaluate("() => !!(window.txMotion && typeof window.txMotion.frame === 'function')")
                    if not rigged and key != "hero":
                        errs.append("no window.txMotion.frame(t): the scene cannot be drawn at a time")
                    for t in ts:
                        if rigged:
                            page.evaluate("async (t) => { await window.txMotion.frame(t, {words: true}); }", t)
                        name = ("hero" if key == "hero" else f"scene-{key}")
                        out = outdir / (f"{name}_{t:05.2f}.png" if preview else f"{name}.png")
                        page.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": W, "height": height})
                        files.append(str(out))
                except Exception as e:  # noqa: BLE001  a scene that will not draw is a record, never a crash
                    errs.append(f"render failed: {str(e)[:300]}")
                finally:
                    page.close()
                if errs:
                    errors[key] = sorted(set(errs))[:6]
        finally:
            browser.close()
    return {"files": files, "errors": errors}


def contact_sheet(files: list[str], out: Path, cols: int = 4, width: int = 270) -> Path | None:
    """One labelled sheet of the given images, each scaled to `width` px wide."""
    from PIL import Image, ImageDraw
    files = [f for f in files if Path(f).is_file()]
    if not files:
        return None
    thumbs = []
    for f in files:
        with Image.open(f) as im:
            im = im.convert("RGB")
            thumbs.append((Path(f).stem, im.resize((width, max(1, round(im.height * width / im.width))))))
    cell_h = max(t.height for _, t in thumbs) + 26
    cols = max(1, min(cols, len(thumbs)))
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * width, rows * cell_h), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (label, t) in enumerate(thumbs):
        x, y = (i % cols) * width, (i // cols) * cell_h
        sheet.paste(t, (x, y + 26))
        draw.text((x + 6, y + 6), label, fill="black")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    return Path(out)


def stills(folder: Path, at: list[str] | None = None, only: str | None = None, preview: bool = False,
           sheet: bool = False) -> tuple[int, dict]:
    folder = Path(folder)
    if not scene_htmls(folder):
        assemble(folder)
    wanted = parse_at(at)
    times = still_times(folder, wanted)
    keep = {("hero" if k.strip().lower() == "hero" else two(k)) for k in only.split(",")} if only else None
    if not preview and wanted:
        saved = read_json(folder / "stills.json", {}) or {}
        for k, v in wanted.items():
            saved[k] = v[0] if len(v) == 1 else v
        (folder / "stills.json").write_text(json.dumps(saved, indent=1, sort_keys=True) + "\n")
    res = render_stills(folder, times, preview=preview, only=keep)
    res["times"] = {k: v for k, v in times.items() if not keep or k in keep}
    if sheet and res["files"]:
        res["sheet"] = str(contact_sheet(res["files"], folder / "tmp" / "sheet.png"))
    return (1 if res["errors"] else 0), res


# ---------------------------------------------------------------- scene plan

def _norm(s: str) -> str:
    import director_room
    return director_room.norm(s)


def abs_words(tl: dict) -> list[dict]:
    """Every spoken word at its film time, the shape director_room.py timing --words reads."""
    return [{"word": w["w"], "start": round(float(s["start"]) + float(w["t"]), 3),
             "end": round(float(s["start"]) + float(w.get("end", w["t"])), 3), "scene": s["n"]}
            for s in tl.get("scenes", []) for w in s.get("words", [])]


def _tokens(words: list[dict]) -> list[tuple[str, float]]:
    return [(piece, w["start"]) for w in words for piece in _norm(w["word"]).split()]


def _when(span: list[tuple[str, float]], phrase) -> float | None:
    if not isinstance(phrase, str) or not phrase.strip() or phrase.startswith(TODO):
        return None
    ph = _norm(phrase).split()
    for i in range(len(span) - len(ph) + 1):
        if ph and [w for w, _ in span[i:i + len(ph)]] == ph:
            return round(span[i][1], 2)
    return None


def todo_paths(plan: dict) -> list[str]:
    import director_room
    return director_room.placeholders(plan)


def _skeleton_shot(n: int, k: int = 0) -> dict:
    return {"shot_id": f"s{n}-{'abcdefgh'[k]}", "start_s": None, "duration_s": None,
            "framing": f"{TODO}: close, medium or wide, and on whom",
            "what_the_viewer_sees": f"{TODO}: what is on screen, as an action",
            "what_it_adds_beyond_the_words": f"{TODO}: what the picture tells that the line does not",
            "action": {"who": f"{TODO}: cast id or object", "verb": f"{TODO}: what it does on the accent word"},
            "characters": [], "props_and_labels": [],
            "camera": {"move": f"{TODO}: the move", "motivated_by": f"{TODO}: what motivates it"},
            "carry_into_next_cut": f"{TODO}: matched shape, continued motion, held anchor, eyeline or sound bridge",
            "transition": f"{TODO}: cut, match cut, cut on action", "sound": []}


def _skeleton_line(n: int) -> dict:
    return {"line_id": f"s{n}-l1", "text": "", "start_s": None, "end_s": None,
            "accent_word": f"{TODO}: one word of this line the picture peaks on", "accent_word_s": None,
            "claim_ids": [], "shots": [_skeleton_shot(n)]}


def _skeleton_plan(edition: str | None) -> dict:
    return {"film_id": edition or f"{TODO}: edition id", "lane": "velocity",
            "proposition": f"{TODO}: what the viewer should know or feel at the end, one sentence",
            "payoff_frame": f"{TODO}: the single image the film builds toward",
            "hook_question": f"{TODO}: the question the first line opens",
            "hook_answered_on": {"line_id": f"{TODO}: line id", "word": f"{TODO}: the word that answers it"},
            "hook_answered_at_s": None,
            "protagonist": {"cast_id": f"{TODO}: cast id", "named_in_line": f"{TODO}: line id",
                            "objective": f"{TODO}: what they want", "obstacle": f"{TODO}: what is in the way"},
            "cast": {}, "beats": [], "music": {}, "ending": {}, "length_s": None}


def _scene_of(line_id: str) -> int | None:
    m = LINE_ID.match(str(line_id or ""))
    return int(m.group(1)) if m else None


def sync_plan(old: dict | None, tl: dict, edition: str | None, track: dict | None) -> tuple[dict, list[str]]:
    """The plan re-timed to the timeline: creative fields kept, mechanical ones written. Returns
    (plan, notes) where notes are what the director must still decide or fix."""
    notes: list[str] = []
    plan = copylib.deepcopy(old) if old else _skeleton_plan(edition)
    plan.setdefault("lane", "velocity")
    if edition:
        plan["film_id"] = edition
    scenes = {int(s["n"]): s for s in tl.get("scenes", [])}
    words = abs_words(tl)
    order = sorted(scenes)

    # beats and lines: keep the director's grouping, drop lines of scenes that no longer exist,
    # add a skeleton beat for any new scene, and put everything in scene order
    beats = []
    for b in plan.get("beats") or []:
        kept = []
        for ln in b.get("lines") or []:
            n = _scene_of(ln.get("line_id"))
            if n in scenes:
                kept.append(ln)
            else:
                notes.append(f"dropped line {ln.get('line_id')}: no scene {n} in the timeline")
        if kept:
            b["lines"] = sorted(kept, key=lambda x: (_scene_of(x["line_id"]), x["line_id"]))
            beats.append(b)
    have = {_scene_of(ln["line_id"]) for b in beats for ln in b["lines"]}
    for n in order:
        if n not in have:
            beats.append({"beat_id": f"b{n}", "summary": f"{TODO}: one sentence of cause",
                          "link_to_next": f"{TODO}: BUT or THEREFORE", "lines": [_skeleton_line(n)]})
    beats.sort(key=lambda b: min(_scene_of(ln["line_id"]) for ln in b["lines"]))
    plan["beats"] = beats

    for n in order:
        sc = scenes[n]
        st, end = round(float(sc["start"]), 2), round(float(sc["start"]) + float(sc["hold"]), 2)
        lines = [ln for b in beats for ln in b["lines"] if _scene_of(ln["line_id"]) == n]
        toks = _tokens([w for w in words if w["scene"] == n])
        if len(lines) == 1:
            lines[0]["text"] = sc["line"]
            spans = [toks]
        else:
            joined = " ".join(_norm(ln.get("text", "")) for ln in lines).split()
            if joined != [t for t, _ in toks]:
                notes.append(f"scene {n} is split into {len(lines)} lines whose words no longer match its spoken "
                             f"line {sc['line']!r}: set their text to split it again")
            spans, pos = [], 0
            for ln in lines:
                k = len(_norm(ln.get("text", "")).split())
                spans.append(toks[pos:pos + k])
                pos += k
        starts = [st] + [sp[0][1] if sp else st for sp in spans[1:]]
        for i, ln in enumerate(lines):
            span = spans[i]
            ln["start_s"] = round(starts[i], 2)
            ln["end_s"] = round(starts[i + 1], 2) if i + 1 < len(lines) else end
            ln["accent_word_s"] = _when(span, ln.get("accent_word"))
            if ln["accent_word_s"] is None and not str(ln.get("accent_word", "")).startswith(TODO):
                notes.append(f"{ln['line_id']}: the accent word {ln.get('accent_word')!r} is not in {ln['text']!r}")
            shots = ln.get("shots") or [_skeleton_shot(n)]
            ln["shots"] = shots
            # the first shot starts with the line, a later shot keeps its own start inside it
            sstarts = [ln["start_s"]] + [min(max(float(s.get("start_s") or ln["start_s"]), ln["start_s"]), ln["end_s"])
                                         for s in shots[1:]]
            for j, sh in enumerate(shots):
                sh["start_s"] = round(sstarts[j], 2)
                sh["duration_s"] = round((sstarts[j + 1] if j + 1 < len(shots) else ln["end_s"]) - sstarts[j], 2)
                act = sh.setdefault("action", {})
                peak_word = act.get("peak_word") or ln.get("accent_word")
                act["peak_s"] = _when(span, peak_word)
                if act.get("peak_word") and act["peak_s"] is None and not str(act["peak_word"]).startswith(TODO):
                    notes.append(f"{sh.get('shot_id')}: peak word {act['peak_word']!r} is not in {ln['text']!r}")
                for c in sh.get("characters") or []:
                    for ps in c.get("pose_swaps") or []:
                        ps["at_s"] = _when(span, ps.get("at_word"))
                        if ps["at_s"] is None:
                            notes.append(f"{sh.get('shot_id')}: {c.get('cast_id')} swaps pose on "
                                         f"{ps.get('at_word')!r}, which {ln['line_id']} does not say")
                for so in sh.get("sound") or []:
                    if so.get("at_word") and not so.get("cue"):
                        so["at_s"] = _when(span, so["at_word"])
        # the designed effects of copy.json, at the times the Reel plays them, on the shot that holds them
        cues = [c for c in tl.get("sfx", []) if int(c.get("scene", 0)) == n]
        all_shots = [sh for ln in lines for sh in ln["shots"]]
        old_cues = {(s.get("cue"), s.get("on")): s for sh in all_shots for s in sh.get("sound") or [] if s.get("cue")}
        for sh in all_shots:
            sh["sound"] = [s for s in sh.get("sound") or [] if not s.get("cue")]
        for c in cues:
            at = round(float(c["at"]), 2)
            sh = next((s for s in reversed(all_shots) if s["start_s"] <= at + 0.01), all_shots[0])
            prev = old_cues.get((c["kind"], c.get("on")), {})
            sh["sound"].append({"type": "sfx", "cue": c["kind"], "on": c.get("on"),
                                "what": prev.get("what") or c["kind"], "at_s": at,
                                "why": prev.get("why") or c.get("reason") or f"{TODO}: why this sound lands here"})

    lines = [ln for b in beats for ln in b["lines"]]
    if beats and str(beats[-1].get("link_to_next", "")).startswith(TODO):
        beats[-1].pop("link_to_next", None)
    hook = plan.get("hook_answered_on")
    if isinstance(hook, dict) and not str(hook.get("line_id", "")).startswith(TODO):
        ln = next((x for x in lines if x["line_id"] == hook.get("line_id")), None)
        n = _scene_of(hook.get("line_id"))
        t = _when(_tokens([w for w in words if w["scene"] == n]), hook.get("word")) if ln else None
        plan["hook_answered_at_s"] = t
        if t is None:
            notes.append(f"hook_answered_on: {hook.get('line_id')} does not say {hook.get('word')!r}")
    elif isinstance(plan.get("hook_answered_at_s"), (int, float)) and not isinstance(hook, dict):
        notes.append("hook_answered_at_s is a number with no hook_answered_on {line_id, word}, so it is not re-timed")
    music = plan.setdefault("music", {})
    if track:
        tid = str(track.get("id") or "")
        music["track_id"] = (f"lyria beat for {edition} (fallback {tid})" if track.get("lyria") else tid) or \
            music.get("track_id", "")
    elif not music.get("track_id"):
        music["track_id"] = f"{TODO}: run velocity.py track (build does it) so the plan names the track"
    music["in_at_frame"] = 0
    music.setdefault("ending", "The track's own ending lands on the last frame (deck_reel joins its outro on a bar line).")
    end = plan.setdefault("ending", {})
    if lines:
        end["last_line_id"] = lines[-1]["line_id"]
    end.setdefault("loops_to_frame_0", f"{TODO}: how the last frame leads back into the first")
    plan["length_s"] = tl.get("seconds")
    return plan, notes


def scene_plan(folder: Path, edition: str | None = None, write: bool = True) -> tuple[int, dict]:
    import director_room
    folder = Path(folder)
    tl = read_json(folder / "timeline.json")
    if not tl or not tl.get("scenes"):
        raise SystemExit("scene-plan: timeline.json is missing or has no scenes; run velocity.py timeline first")
    edition = edition_of(folder, edition)
    path = folder / "scene_plan.json"
    old = read_json(path)
    plan, notes = sync_plan(old, tl, edition, read_json(folder / "track.json"))
    words = [{"word": w["word"], "start": w["start"], "end": w["end"]} for w in abs_words(tl)]
    script = "\n".join(s["line"] for s in tl["scenes"]) + "\n"
    res: dict = {"plan": str(path), "lines": sum(len(b["lines"]) for b in plan["beats"]), "seconds": tl.get("seconds")}
    if sealed(old):
        if director_room.plan_sha(plan) != director_room.plan_sha(old):
            res["sealed"] = "the room sealed this plan and the timeline has moved under it; it was NOT rewritten. " \
                            "A changed script goes back through the room before the final render"
            plan = old
        else:
            res["sealed"] = "sealed and in sync"
    elif write:
        path.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    if write:
        (folder / "words.json").write_text(json.dumps({"words": words}, indent=0) + "\n")
        (folder / "vo_script.txt").write_text(script)
    todos = todo_paths(plan)
    probs = director_room.plan_problems(plan, script) + director_room.map_problems({}, folder / "art.json")
    timing = director_room.timing(plan, words)
    res.update(todo=len(todos), todo_first=todos[:8], notes=notes[:10],
               check_problems=[f"[{k}] {w}" for k, w in probs if TODO not in w][:10],
               check_problem_count=len(probs), timing_ok=timing["ok"], timing_problems=timing["problems"][:6])
    ok = not todos and not probs and timing["ok"] and not notes
    return (0 if ok else 1), res


# ---------------------------------------------------------------- build

class Log:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.f = open(self.path, "w", buffering=1)

    def __call__(self, text: str) -> None:
        self.f.write(text.rstrip("\n") + "\n")
        self.f.flush()

    def close(self) -> None:
        self.f.close()


def run(log: Log, name: str, cmd: list[str], stdout_to: Path | None = None, cwd: Path = REPO) -> tuple[int, str, str]:
    log(f"== {name}: {' '.join(str(c) for c in cmd)}")
    t0 = time.time()
    try:
        p = subprocess.run([str(c) for c in cmd], cwd=str(cwd), capture_output=True, text=True,
                           timeout=STEP_TIMEOUT.get(name, 1800))
        code, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode(errors="ignore") if isinstance(e.stdout, bytes) else (e.stdout or "")
        code, err = 124, f"{name} ran past {STEP_TIMEOUT.get(name)} s and was stopped"
    if stdout_to:
        Path(stdout_to).write_text(out)
    log(out[-6000:] if not stdout_to else f"(stdout in {stdout_to})")
    if err.strip():
        log("stderr: " + err[-4000:])
    log(f"== {name} exit {code} in {time.time() - t0:.0f} s")
    return code, out, err


def last_json(text: str) -> dict:
    for line in reversed((text or "").strip().splitlines()):
        if line.strip().startswith("{"):
            try:
                return json.loads(line)
            except ValueError:
                continue
    try:
        return json.loads(text)
    except (ValueError, TypeError):
        return {}


def _tail(err: str, n: int = 300) -> str:
    lines = [x for x in (err or "").strip().splitlines() if x.strip()]
    return " | ".join(lines[-4:])[-n:]


def build(folder: Path, final: bool = False, edition: str | None = None, dry_run: bool = False) -> tuple[int, str]:
    """The free rebuild chain. Returns (exit code, summary). Writes tmp/build.log ending `BUILD DONE <code>`."""
    folder = Path(folder).resolve()
    tmpd = folder / "tmp"
    log = Log(tmpd / "build.log")
    steps: list[tuple[str, bool, str]] = []
    extra: list[str] = []
    code = 1
    try:
        log(f"BUILD START {datetime.now(timezone.utc).isoformat(timespec='seconds')} {folder}")
        edition = edition_of(folder, edition)

        def step(name: str, ok: bool, note: str = "") -> bool:
            steps.append((name, ok, note))
            log(f"STEP {name} {'ok' if ok else 'FAIL'} {note}")
            return ok

        # 1 assemble
        try:
            made = assemble(folder)
            step("assemble", True, f"{len([m for m in made if m.startswith('scene-')])} scenes from src/" if made
                 else "scene-NN.html as written")
        except SystemExit as e:
            step("assemble", False, str(e))
            raise _Stop()
        scenes = scene_htmls(folder)
        if not scenes:
            step("scenes", False, "no scene-NN.html and no src/s<N>.js in the folder")
            raise _Stop()
        if dry_run:
            extra.append("dry run: " + ", ".join(p.name for p in scenes))
            raise _Stop(0)

        # 2 textcheck
        c, out, err = run(log, "textcheck", [PY, TEXTCHECK, *scenes], tmpd / "textcheck.json")
        rep = read_json(tmpd / "textcheck.json", {}) or {}
        probs = [f"{Path(k).name}: {p}" for k, v in rep.items() for p in v]
        if not step("textcheck", c == 0, "clean" if c == 0 else f"{len(probs)} problem(s)" if probs else "did not run"):
            extra += probs[:6] or [_tail(err)]
            raise _Stop()

        # 3 plates (old ones cleared: motion_plates keeps an existing still plate otherwise)
        for old in folder.glob("scene-*-plate.*"):
            old.unlink()
        c, out, err = run(log, "plates", [PY, MOTION_PLATES, "--height", str(H), "--out-dir", folder, *scenes],
                          tmpd / "plates.json")
        rec = last_json(out)
        bad = [f"{r.get('scene')}: {'; '.join(r.get('errors') or ['failed'])[:200]}"
               for r in rec.get("scenes", []) if not r.get("ok")]
        if not step("plates", c == 0, f"{len(rec.get('scenes', []))} moving" if c == 0 else f"{len(bad)} failed"):
            extra += bad[:4] or [rec.get("error") or _tail(err)]
            raise _Stop()

        # 4 stills and the sheet
        times = still_times(folder)
        res = render_stills(folder, times)
        log("stills " + json.dumps(res))
        sheet = contact_sheet([f for f in res["files"] if "/scene-" in f], tmpd / "sheet.png")
        hero = folder / "hero.png"
        hero_note = f", hero.png {hero.stat().st_size / 1e6:.1f} MB" if "hero" in times and hero.is_file() else ""
        if not step("stills", not res["errors"],
                    f"{len(res['files'])} at " + " ".join(f"{k}={v[0]}" for k, v in times.items()) + hero_note):
            extra += [f"{k}: {'; '.join(v)[:200]}" for k, v in res["errors"].items()][:4]
            raise _Stop()
        if "hero" in times and hero.is_file() and hero.stat().st_size > 5_000_000:
            extra.append("hero.png is over 5 MB")

        # 5 track
        if not (folder / "track.json").is_file():
            if not edition:
                step("track", False, "no edition id in copy.json, timeline.json or --edition")
                raise _Stop()
            c, out, err = run(log, "track", [PY, VELOCITY, "track", "--edition", edition, "--out", folder / "track.json"])
            if not step("track", c == 0, "downloaded" if c == 0 else _tail(err)):
                raise _Stop()

        # 6 reel
        plan_path = folder / "scene_plan.json"
        use_plan = final or sealed(read_json(plan_path))
        stills_by_name = [folder / f"{p.stem}.png" for p in scenes]
        cmd = [PY, VELOCITY, "reel", *stills_by_name, "--plates-dir", folder, "--copy", folder / "copy.json",
               "--track-json", folder / "track.json", "--out", folder / "reel.mp4",
               "--pinterest-out", folder / "reel_pinterest.mp4"]
        if (folder / "fix.json").is_file():
            cmd += ["--fix", folder / "fix.json"]
        if use_plan:
            cmd += ["--plan", plan_path]
        if edition:
            cmd += ["--edition", edition]
        c, out, err = run(log, "reel", cmd, folder / "reel.json")
        facts = last_json(out)
        blocking = ((facts.get("upload_gate") or {}).get("blocking_now")) or []
        mode = ("final, with the sealed plan" if use_plan else "animatic") + (", fix.json mix" if "--fix" in map(str, cmd) else "")
        if not step("reel", c == 0, f"{facts.get('seconds', facts.get('duration', '?'))} s, {mode}" if c == 0 else _tail(err, 600)):
            raise _Stop()
        closed = close_voiced_gaps(folder)
        if closed:
            extra.append(f"words.json: closed {len(closed)} pause(s) the voice stem still speaks through")
        step("upload_gate", not blocking, "blocking_now empty" if not blocking else f"{len(blocking)} blocking")
        extra += [f"gate: {b}"[:240] for b in blocking[:6]]

        # 7 video_fix (writes the next build's mix; every round is kept in fix.json)
        c, out, err = run(log, "video_fix", [PY, VIDEO_FIX, "check", folder / "reel.mp4", "--facts",
                                             folder / "reel.json", "--out", folder / "fix.json"])
        fx = last_json(out)
        rounds = len((read_json(folder / "fix.json", {}) or {}).get("rounds") or [])
        step("video_fix", c == 0, f"passed (fix round {rounds})" if c == 0 else f"{len(fx.get('problems') or [])} problem(s), fix round {rounds}")
        if c != 0:
            extra += [f"fix: {p}"[:240] for p in (fx.get("problems") or [])[:4]]
            extra += [f"order: {o}"[:200] for o in (fx.get("sound_orders") or [])[:2]]
            extra += [f"scene order: {json.dumps(o)}"[:200] for o in (fx.get("scene_orders") or [])[:3]]

        # 8 dailies
        c2, out2, err2 = run(log, "dailies", [PY, VIDEO_GATE, "frames", folder / "reel.mp4", "--out", folder / "dailies"])
        step("dailies", c2 == 0, "dailies/sheet.jpg" if c2 == 0 else _tail(err2))
        code = 0 if all(ok for _, ok, _ in steps) else 1
    except _Stop as s:
        code = s.code
    except Exception:  # noqa: BLE001  a crash is logged and reported, never silent
        log(traceback.format_exc())
        extra.append("build crashed: " + traceback.format_exc().strip().splitlines()[-1][:300])
        code = 2
    summary = _summary(folder, steps, extra, code)
    log("SUMMARY\n" + summary)
    log(f"BUILD DONE {code}")
    log.close()
    return code, summary


class _Stop(Exception):
    def __init__(self, code: int = 1):
        super().__init__(code)
        self.code = code


def _summary(folder: Path, steps, extra, code: int) -> str:
    rel = lambda p: os.path.relpath(p, REPO) if str(p).startswith(str(REPO)) else str(p)  # noqa: E731
    head = f"BUILD {'OK' if code == 0 else 'FAIL'} {rel(folder)}"
    body = [f"{'ok  ' if ok else 'FAIL'} {name}: {note}"[:220] for name, ok, note in steps]
    sheets = [p for p in (folder / "tmp" / "sheet.png", folder / "dailies" / "sheet.jpg") if p.is_file()]
    tail = ["look: " + ", ".join(rel(p) for p in sheets)] if sheets else []
    tail.append(f"log: {rel(folder / 'tmp' / 'build.log')}")
    out = "\n".join([head] + body + [f"- {e}" for e in extra] + tail)
    if len(out) > SUMMARY_CHARS:
        keep = "\n".join([head] + body)
        room = SUMMARY_CHARS - len(keep) - len("\n".join(tail)) - 40
        listed = "\n".join(f"- {e}" for e in extra)[:max(0, room)]
        out = "\n".join([keep, listed + " ...(more in the log)", *tail])
    return out


# ---------------------------------------------------------------- self-test

def _fixture(d: Path) -> Path:
    """A three-scene post folder with a timeline as velocity.py timeline writes it (no voice was paid for)."""
    f = d / "post"
    (f / "src").mkdir(parents=True)
    lines = ["Austin approved 17 new data centers.", "But the grid needs 900 megawatts more.",
             "Who pays for the new lines?"]
    spans = [(0.0, 3.8, 0.3), (3.5, 3.9, -0.2), (7.1, 3.0, -0.2)]   # start, hold, first word (a J cut after 1)

    def scene(n, line, start, hold, w0):
        return {"n": n, "start": start, "hold": hold, "cut_at": round(start + hold - 0.3, 2), "line": line, "sfx": [],
                "words": [{"w": w, "t": round(w0 + 0.45 * i, 3), "end": round(w0 + 0.3 + 0.45 * i, 3)}
                          for i, w in enumerate(line.split())]}
    tl = {"seconds": 10.1, "edition": "velocity-2026-12-17-9", "aligned": True, "lines": lines,
          "scenes": [scene(i + 1, line, *spans[i]) for i, line in enumerate(lines)],
          "sfx": [{"kind": "thud", "at": 5.08, "on": "900", "reason": "the number lands on the meter", "scene": 2}]}
    (f / "timeline.json").write_text(json.dumps(tl))
    rows = [{"n": i + 1, "headline": "", "kicker": "", "body": line} for i, line in enumerate(lines)]
    rows[1]["sfx"] = [{"kind": "thud", "on": "900", "reason": "the number lands on the meter"}]
    (f / "copy.json").write_text(json.dumps({"edition_id": "velocity-2026-12-17-9", "slides": rows}))
    (f / "track.json").write_text(json.dumps({"id": "test_track", "lyria": False}))
    (f / "src" / "0-kit.js").write_text("const $ = (id) => document.getElementById(id);\n")
    for n in (1, 2, 3):
        (f / "src" / f"s{n}.js").write_text(
            "const cue = TXCue.scene(TIMELINE, SCENE);\nconst svg = $('s');\n"
            "window.txMotion = {seconds: cue.hold, frame: async (t) => { svg.setAttribute('data-t', t); }};\n")
    (f / "src" / "hero.js").write_text("window.txMotion = {seconds: 1, frame: async (t) => {}};\n")
    return f


def _fill(plan: dict) -> dict:
    """What a director writes into the skeleton (the self-test's stand-in for the creative pass)."""
    plan.update(proposition="Austin said yes to the buildings before the grid said yes to the power.",
                payoff_frame="A meter needle pinned past the red line over a row of new halls.",
                hook_question="Who supplies the power for seventeen new data centers?",
                hook_answered_on={"line_id": "s2-l1", "word": "900"},
                protagonist={"cast_id": "planner", "named_in_line": "s1-l1", "objective": "Approve the halls.",
                             "obstacle": "The grid is short of power."},
                cast={"planner": {"named_as": "Austin"}})
    plan["ending"]["loops_to_frame_0"] = "The pinned needle matches the stamp's arc in frame zero."
    for i, b in enumerate(plan["beats"]):
        b["summary"] = "A cause that moves the story on."
        if i < len(plan["beats"]) - 1:
            b["link_to_next"] = "BUT"
        for ln in b["lines"]:
            n = _scene_of(ln["line_id"])
            accent, acts, swap = {1: ("17", "approved", "approved"), 2: ("900", "the grid", "needs"),
                                  3: ("pays", "the new lines", "pays")}[n]
            ln["accent_word"] = accent
            for sh in ln["shots"]:
                sh.update(framing="medium on the planner at the desk",
                          what_the_viewer_sees="The planner stamps a permit and a counter rolls up on the wall.",
                          what_it_adds_beyond_the_words="How fast the stamps pile against one thin power line outside.",
                          carry_into_next_cut="Continued motion of the stamp into the meter needle.",
                          transition="cut on action", camera={"move": "slow push in", "motivated_by": "following the stamp down"})
                sh["action"] = {"who": "planner", "verb": "stamps the permit"}
                sh["characters"] = [{"cast_id": "planner", "acts_on_words": acts, "verb": "stamps the permit",
                                     "objective": "Approve it.", "obstacle": "Time.", "entrance": "E1",
                                     "pose_swaps": [{"at_word": swap}]}]
                for so in sh["sound"]:
                    so["why"] = "The meter hits its stop on the number."
    return plan


def self_test() -> int:
    import director_room
    fails = []

    def ok(label, cond, detail=""):
        print(("ok   " if cond else "FAIL ") + label + (f"  ({detail})" if detail and not cond else ""))
        if not cond:
            fails.append(label)

    with tempfile.TemporaryDirectory() as d:
        f = _fixture(Path(d))
        made = assemble(f)
        ok("src/s<N>.js and hero.js assemble to scene-NN.html and hero.html",
           made == ["scene-01.html", "scene-02.html", "scene-03.html", "hero.html"], made)
        html = (f / "scene-02.html").read_text()
        ok("a scene page holds the timeline, its scene number, the kit, txcue and the fonts",
           "const SCENE = 2;" in html and '"edition":"velocity-2026-12-17-9"' in html and "0-kit.js" in html
           and "@@ASSETS@@/js/txcue.js" in html and "@@ASSETS@@/fonts/fonts.css" in html and "renderReady" in html)
        ok("no map libraries unless the scene names TXGeo", "txgeo.js" not in html)
        (f / "src" / "s2.js").write_text((f / "src" / "s2.js").read_text() + "\n// TXGeo.map(svg)\n")
        assemble(f)
        ok("a map scene gets d3, topojson, the gazetteer and TXGeo", all(
            lib in (f / "scene-02.html").read_text() for lib in GEO_LIBS))
        ok("the hero page is 1350 tall", 'height="1350"' in (f / "hero.html").read_text())
        render = __import__("importlib").import_module("motion_plates").load_render()
        ok("an assembled page passes the renderer's own offline and unit rules",
           render.resolve_html(f / "scene-01.html", Path(d)).is_file())
        ok("scene pages are listed in scene order without the hero",
           [p.name for p in scene_htmls(f)] == ["scene-01.html", "scene-02.html", "scene-03.html"])

        # stills: times, overrides and stills.json
        t = still_times(f)
        ok("a default still lands inside the hold after the line is said",
           0.4 <= t["01"][0] <= 3.6 and t["01"][0] == round(0.6 + 0.45 * 5, 2), t)
        ok("the hero is drawn at 0 by default", t.get("hero") == [0.0], t)
        (f / "stills.json").write_text(json.dumps({"1": 2.0, "hero": 0.5}))
        t = still_times(f, parse_at(["02=1,2.5"]))
        ok("stills.json and --at set the times", t["01"] == [2.0] and t["02"] == [1.0, 2.5] and t["hero"] == [0.5], t)
        try:
            parse_at(["03"])
            ok("an --at without a time is refused", False)
        except SystemExit:
            ok("an --at without a time is refused", True)

        # the contact sheet is one labelled image
        from PIL import Image
        pics = []
        for k in range(3):
            p = Path(d) / f"scene-0{k + 1}.png"
            Image.new("RGB", (1080, 1920), (40 * k, 90, 160)).save(p)
            pics.append(str(p))
        sh = contact_sheet(pics, Path(d) / "sheet.png")
        with Image.open(sh) as im:
            ok("three stills make one sheet, three across", im.size == (810, 480 + 26), im.size)

        # the scene plan: skeleton, director's pass, re-sync after a re-voice, the seal
        code, res = scene_plan(f)
        plan = read_json(f / "scene_plan.json")
        ok("a skeleton is written with every line timed to the voice",
           [ln["line_id"] for b in plan["beats"] for ln in b["lines"]] == ["s1-l1", "s2-l1", "s3-l1"]
           and plan["beats"][1]["lines"][0]["start_s"] == 3.5 and plan["length_s"] == 10.1, plan["beats"])
        ok("the skeleton is not passable: TODOs are listed and exit is 1", code == 1 and res["todo"] > 10, res)
        ok("director_room refuses a plan that still holds TODO",
           any("TODO placeholder" in w for _, w in director_room.plan_problems(plan)))
        cue = plan["beats"][1]["lines"][0]["shots"][0]["sound"]
        ok("the designed effect sits on its shot at the Reel's time with copy's reason",
           cue and cue[0]["at_s"] == 5.08 and cue[0]["cue"] == "thud" and "meter" in cue[0]["why"], cue)
        ok("the music names the post's track and is in at frame 0",
           plan["music"]["track_id"] == "test_track" and plan["music"]["in_at_frame"] == 0)
        ok("words.json and vo_script.txt are written beside it",
           (f / "vo_script.txt").read_text().count("\n") == 3
           and read_json(f / "words.json")["words"][6]["start"] == round(3.5 - 0.2, 3))
        (f / "scene_plan.json").write_text(json.dumps(_fill(plan)))
        code, res = scene_plan(f)
        plan = read_json(f / "scene_plan.json")
        ln1 = plan["beats"][0]["lines"][0]
        ok("after the director's pass the plan passes check --plan-only and timing", code == 0, res)
        ok("accent, peak and pose times come from the voice",
           ln1["accent_word_s"] == 1.2 and ln1["shots"][0]["action"]["peak_s"] == 1.2
           and ln1["shots"][0]["characters"][0]["pose_swaps"][0]["at_s"] == 0.75, ln1)
        ok("the hook time follows its word", plan["hook_answered_at_s"] == round(3.5 - 0.2 + 0.45 * 4, 2))
        # the script changes and is voiced again: creative fields stay, times move
        tl = read_json(f / "timeline.json")
        tl["scenes"][1]["start"] = 3.9
        tl["scenes"][1]["line"] = "Therefore the grid needs 900 megawatts more."
        tl["scenes"][1]["words"][0]["w"] = "Therefore"
        tl["sfx"][0]["at"] = 5.48
        tl["seconds"] = 10.5
        (f / "timeline.json").write_text(json.dumps(tl))
        plan["room"] = {"rounds": [{"notes": [{"role": "critic_a", "note": "kept as written"}]}]}
        plan["beats"][1]["lines"][0]["shots"][0]["sound"][0]["why"] = "The director's own reason for the thud."
        (f / "scene_plan.json").write_text(json.dumps(plan))
        code, res = scene_plan(f)
        plan2 = read_json(f / "scene_plan.json")
        ln2 = plan2["beats"][1]["lines"][0]
        ok("a re-sync keeps the creative fields and the room record",
           plan2["proposition"] == plan["proposition"] and plan2["room"] == plan["room"]
           and ln2["shots"][0]["what_the_viewer_sees"] == plan["beats"][1]["lines"][0]["shots"][0]["what_the_viewer_sees"])
        ok("...and re-times the line, its accent, its effect and the length",
           ln2["text"].startswith("Therefore") and ln2["start_s"] == 3.9 and ln2["accent_word_s"] == round(3.9 - 0.2 + 0.45 * 4, 2)
           and ln2["shots"][0]["sound"][0]["at_s"] == 5.48 and plan2["length_s"] == 10.5, ln2)
        ok("...keeping the director's wording of the effect's reason",
           ln2["shots"][0]["sound"][0]["why"] == "The director's own reason for the thud.")
        # an accent word the new line no longer says is named, never guessed
        plan2["beats"][1]["lines"][0]["accent_word"] = "gigawatts"
        (f / "scene_plan.json").write_text(json.dumps(plan2))
        code, res = scene_plan(f)
        ok("an accent word the line does not say is reported", code == 1 and any("gigawatts" in n for n in res["notes"]), res)
        # a sealed plan is never rewritten
        plan2["beats"][1]["lines"][0]["accent_word"] = "900"
        plan2.setdefault("room", {})["approval"] = {"ruling": "approve", "plan_sha256": "x"}
        (f / "scene_plan.json").write_text(json.dumps(plan2))
        before = (f / "scene_plan.json").read_text()
        tl["scenes"][1]["start"] = 4.0
        (f / "timeline.json").write_text(json.dumps(tl))
        code, res = scene_plan(f)
        ok("a sealed plan the timeline moved under is left as sealed and reported",
           (f / "scene_plan.json").read_text() == before and "NOT rewritten" in res.get("sealed", ""), res)

        # the build: a dry run lists the scenes; a folder with nothing is refused; the log ends DONE
        code, summary = build(f, dry_run=True)
        logtext = (f / "tmp" / "build.log").read_text()
        ok("a dry build assembles and lists the scenes", code == 0 and "scene-01.html, scene-02.html, scene-03.html" in summary, summary)
        ok("the build log ends with BUILD DONE and its exit", logtext.rstrip().endswith("BUILD DONE 0"))
        empty = Path(d) / "empty"
        empty.mkdir()
        code, summary = build(empty)
        ok("a folder with no scenes fails with a short reason",
           code == 1 and "no scene-NN.html" in summary and len(summary) < SUMMARY_CHARS, summary)
        long = _summary(f, [("reel", False, "x" * 200)] * 5, ["y" * 230] * 30, 1)
        ok("the summary stays under its cap however much is wrong", len(long) <= SUMMARY_CHARS + 60, len(long))
        ok("the summary names the log", "tmp/build.log" in long)

        # the whole chain, in order, with every tool stood in by a stub that answers as the real one does
        stubs = Path(d) / "stubs"
        stubs.mkdir()
        calls = Path(d) / "calls.jsonl"
        common = ("import json, sys, pathlib\n"
                  f"open({str(calls)!r}, 'a').write(json.dumps([pathlib.Path(sys.argv[0]).stem] + sys.argv[1:]) + '\\n')\n"
                  "a = sys.argv[1:]\n")
        (stubs / "textcheck.py").write_text(common + "print(json.dumps({s: [] for s in a}))\n")
        (stubs / "motion_plates.py").write_text(common + (
            "out = pathlib.Path(a[a.index('--out-dir') + 1])\n"
            "sc = [x for x in a if x.endswith('.html')]\n"
            "[ (out / (pathlib.Path(x).stem + '-plate.mp4')).write_bytes(b'x' * 20000) for x in sc ]\n"
            "print(json.dumps({'ok': True, 'scenes': [{'scene': x, 'ok': True} for x in sc]}))\n"))
        (stubs / "velocity.py").write_text(common + (
            "if a[0] == 'track':\n"
            "    pathlib.Path(a[a.index('--out') + 1]).write_text(json.dumps({'id': 'stub'}))\n"
            "else:\n"
            "    blocked = [] if '--fix' in a else ['[A3] the bed fights the voice']\n"
            "    print(json.dumps({'seconds': 10.1, 'upload_gate': {'blocking_now': blocked}}))\n"))
        (stubs / "video_fix.py").write_text(common + (
            "out = pathlib.Path(a[a.index('--out') + 1])\n"
            "old = json.loads(out.read_text()) if out.is_file() else {}\n"
            "n = len(old.get('rounds', [])) + 1\n"
            "probs = [] if n > 1 else ['sound: the bed fights the voice']\n"
            "out.write_text(json.dumps({'mix': {'duck_db': -20}, 'rounds': old.get('rounds', []) + [{'n': n}]}))\n"
            "print(json.dumps({'passed': not probs, 'problems': probs, 'sound_orders': ['duck the music to -20 dB'],"
            " 'scene_orders': [], 'mix': {}}))\n"
            "sys.exit(1 if probs else 0)\n"))
        (stubs / "video_gate.py").write_text(common + (
            "o = pathlib.Path(a[a.index('--out') + 1]); o.mkdir(exist_ok=True); (o / 'sheet.jpg').write_bytes(b'x')\n"
            "print(json.dumps({'sheet': str(o / 'sheet.jpg')}))\n"))
        real = {k: globals()[k] for k in ("TEXTCHECK", "MOTION_PLATES", "VELOCITY", "VIDEO_FIX", "VIDEO_GATE",
                                          "render_stills")}

        def fake_stills(folder, times, preview=False, only=None):
            files = []
            for k in times:
                out = Path(folder) / ("hero.png" if k == "hero" else f"scene-{k}.png")
                Image.new("RGB", (108, 192 if k != "hero" else 135), "white").save(out)
                files.append(str(out))
            return {"files": files, "errors": {}}
        globals().update(TEXTCHECK=stubs / "textcheck.py", MOTION_PLATES=stubs / "motion_plates.py",
                         VELOCITY=stubs / "velocity.py", VIDEO_FIX=stubs / "video_fix.py",
                         VIDEO_GATE=stubs / "video_gate.py", render_stills=fake_stills)
        try:
            (f / "track.json").unlink()
            (f / "scene-02-plate.png").write_bytes(b"stale")
            code1, sum1 = build(f)
            seen = [json.loads(x) for x in calls.read_text().splitlines()]
            reel1 = next(c for c in seen if c[0] == "velocity" and c[1] == "reel")
            code2, sum2 = build(f)
            seen = [json.loads(x) for x in calls.read_text().splitlines()]
            reel2 = [c for c in seen if c[0] == "velocity" and c[1] == "reel"][-1]
        finally:
            globals().update(real)
        order = [c[0] if c[0] != "velocity" else c[1] for c in seen][:7]
        ok("the build runs textcheck, plates, track, reel, video_fix, dailies in that order",
           order == ["textcheck", "motion_plates", "track", "reel", "video_fix", "video_gate", "textcheck"], order)
        ok("old plates are cleared before the render", not (f / "scene-02-plate.png").exists())
        ok("the reel gets the stills by name, never a glob, and no --fix before the first check",
           [Path(x).name for x in reel1[2:5]] == ["scene-01.png", "scene-02.png", "scene-03.png"]
           and "--fix" not in reel1, reel1)
        ok("the sealed plan goes to the reel with --plan", "--plan" in reel1, reel1)
        ok("a blocking gate and a failed video_fix fail the build and both are named",
           code1 == 1 and "A3" in sum1 and "fix: sound" in sum1 and "fix round 1" in sum1, sum1)
        ok("the next build reads fix.json, and a clean one exits 0 and points at both sheets",
           "--fix" in reel2 and code2 == 0 and "dailies/sheet.jpg" in sum2 and "tmp/sheet.png" in sum2, sum2)
        ok("every summary is short", max(len(sum1), len(sum2)) < SUMMARY_CHARS, (len(sum1), len(sum2)))

        # the browser parts, where a browser exists (CI's gates job has none; a run's machine does)
        if render.sync_playwright is not None:
            code, res = stills(f, sheet=True)
            ok("stills draw every scene and the hero and make one sheet",
               code == 0 and (f / "scene-01.png").is_file() and (f / "hero.png").is_file()
               and Path(res.get("sheet", "")).is_file(), res)
        else:
            print("skip the browser stills (playwright is not installed here)")
    print(f"build self-test: {'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


# ---------------------------------------------------------------- CLI (velocity.py wires the same three)

def add_parsers(sub) -> None:
    b = sub.add_parser("build", help="the whole free rebuild: assemble, textcheck, plates, stills, track, reel, "
                                     "video_fix, dailies. Log in <folder>/tmp/build.log; run it in the background")
    b.add_argument("folder", type=Path)
    b.add_argument("--final", action="store_true", help="render with --plan scene_plan.json (automatic once sealed)")
    b.add_argument("--edition", help="velocity-YYYY-MM-DD-N (default: copy.json edition_id)")
    b.add_argument("--dry-run", action="store_true", help="assemble and list the scenes, render nothing")
    s = sub.add_parser("stills", help="draw scenes at times (stills.json, or --at) and a contact sheet")
    s.add_argument("folder", type=Path)
    s.add_argument("--at", action="append", help="SCENE=SECONDS[,SECONDS...], e.g. 03=2.5 or hero=0; repeatable")
    s.add_argument("--only", help="comma list of scenes, e.g. 01,03,hero")
    s.add_argument("--preview", action="store_true", help="write tmp/stills/ only; never the Reel's stills")
    s.add_argument("--sheet", action="store_true", help="also write tmp/sheet.png")
    p = sub.add_parser("scene-plan", help="write or re-sync scene_plan.json, words.json and vo_script.txt "
                                          "from timeline.json; TODO marks what the director decides")
    p.add_argument("folder", type=Path)
    p.add_argument("--edition")


def dispatch(a) -> int:
    if a.cmd == "build":
        code, summary = build(a.folder, a.final, a.edition, a.dry_run)
        print(summary)
        return code
    if a.cmd == "stills":
        code, res = stills(a.folder, a.at, a.only, a.preview, a.sheet)
        out = {"files": len(res["files"]), "times": res["times"], "errors": res["errors"]}
        if res.get("sheet"):
            out["sheet"] = res["sheet"]
        print(json.dumps(out, indent=1))
        return code
    if a.cmd == "scene-plan":
        code, res = scene_plan(a.folder, a.edition)
        print(json.dumps(res, indent=1, ensure_ascii=False))
        return code
    return 2


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    add_parsers(sub)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.cmd:
        ap.print_help()
        return 2
    return dispatch(a)


if __name__ == "__main__":
    sys.exit(main())
