#!/usr/bin/env python3
"""map_check.py — no Texas map ships with a town, lake or river in the wrong place.

THE DEFECT (owner, December 9th, 2026): "for future reference when we're generating images, it needs
to be geographically correct." A commenter on the sister brand caught a town drawn in the wrong place
on a map. Nothing failed: the frame rendered, the critics scored it, it looked like a map. A map that
is wrong about where a town is reads exactly like one that is right to everyone except the reader who
lives there, and that reader is the one who comments.

WHAT THIS ENFORCES, on every frame the renderers draw (`.claude/skills/carousel-engine/render.py` for
the deck, `scripts/carousel/motion_plates.py` for the velocity scenes, the deck Reel and the roundup)
and on every Reel `scripts/deck_reel.py` assembles from those scenes:

  1. THE PLACE IS REAL. Every place a map names comes from assets/geo/tx-gazetteer.json (USGS GNIS
     points, Natural Earth river lines; scripts/shared/gazetteer.py) by name. A name the gazetteer
     does not hold, or holds twice without the county, throws in the page and fails the render.
  2. THE PLACE IS PROJECTED, NEVER PLACED. A map scene builds its projection with
     TXGeo.texasProjection and takes coordinates from TXGeo.place / lake / river / mark / route. A
     typed coordinate, a projection the slide built itself, or a place recorded at coordinates that
     differ from the gazetteer's is refused.
  3. THE LABEL IS WHERE THE PLACE IS. Every piece of text on the frame (SVG, HTML, or canvas text
     caught as it is drawn) that names a Texas town, lake or river is measured against where that
     place projects on the page's own TXGeo projection. A label more than REACH_PX from its place
     (a river: from its line) is refused, with both positions and the distance in miles. This is
     the misplaced town, caught.
  5. THE PIN IS WHERE THE PLACE IS (2026-12-29). A town drawn as a dot, a column or an object standing
     on a plan is recorded by TXGeo.pin (screen) or TXGeo.world(...).pin (three.js world space) at the
     position the slide actually gave it. Each is reprojected here from the gazetteer's own point
     through the page's own projection, and one more than PIN_PX (screen) or PIN_MILES (world) from
     it is refused. This is the check a world-space map was missing: its labels can only be held by
     provenance, its pins are measured.
  4. NO PAINTED MAP. An image model cannot put a town where it is, so AI image art that depicts a map
     is refused: a raster picture named as a map, a raster that fills a map scene from outside the
     committed assets, and any image-generation prompt in a plan or art file that asks for a map.
     The map is drawn as code, through TXGeo, or it is not drawn.

A world-space map (a TXGeo projection fitted outside the frame, as a txthree.js relief does) cannot
be measured in screen pixels. Its places still have to come from the gazetteer by name (rules 1, 2
and 4), and the report says the positions were held by provenance only.

    map_check.py scan PATH [PATH ...]   # static rules over scene HTML and plan/art JSON
    map_check.py --self-test            # replays the misplaced town, and every other refusal
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "shared"))

import gazetteer as _gaz                                              # noqa: E402

ASSETS_DIR = (REPO_ROOT / "assets").resolve()

# How far a label's box may sit from the point it names, in CSS pixels of the 1080 wide frame. A
# label sits beside its dot, never on it, so this is the gap a designer leaves plus a little: Midland
# and Odessa are about 22 px apart on a full-state frame, so a label set beside the wrong one of the
# two can pass, and a label set at the wrong town anywhere else cannot.
REACH_PX = 56.0
# A lake is an area and its GNIS point is one spot inside it, so a lake label may also sit anywhere
# within this many miles of the point when the map is zoomed in far enough for that to be wider.
LAKE_MILES = 3.0
LAKE_REACH_CAP_PX = 220.0
# A pin is the town itself, so it sits ON its point: this many CSS px on a screen map, this many miles on
# a world-space plan. assets/js/txgeo.js holds the same two numbers for its in-page check.
PIN_PX = 6.0
PIN_MILES = 2.0
# Coordinates from the page must match the gazetteer to this many degrees (about ten metres).
LONLAT_EPS = 1e-4
# A projection is screen space when its fitted extent sits inside the frame, give or take this much.
SCREEN_SLACK = 0.25
# A raster that covers more than this share of a map scene, from outside the committed assets, is
# treated as painted map art.
RASTER_SHARE = 0.35

FURNITURE = ".hook, .dek, .kick, .count, .src, .tx-site"

# Incorporated Texas towns whose names are ordinary words. Text that says exactly one of these on a
# map is far more often a word than a town, so it is matched only when the page itself marked that
# town through TXGeo.
COMMON_WORDS = {
    "ALBANY", "ANDERSON", "AURORA", "BAILEY", "BELLS", "BISHOP", "BLANKET", "BUFFALO", "CACTUS",
    "CAMPBELL", "CARBON", "CENTER", "CHANDLER", "CHINA", "COLEMAN", "COMBINE", "COMMERCE", "COOL",
    "COOPER", "CORRAL", "COTTONWOOD", "COVE", "CRANE", "DEAN", "DENNIS", "DETROIT", "EARLY",
    "EARTH", "ENERGY", "EUREKA", "FAIRVIEW", "FRANKLIN", "GARRETT", "GORDON", "HAMILTON", "HAPPY",
    "HARDIN", "HAYS", "HEATH", "HOLLAND", "HOOKS", "HUBBARD", "HUDSON", "IMPACT", "INDUSTRY",
    "ITALY", "JEFFERSON", "JOLLY", "JUNCTION", "LAKESIDE", "LAKEVIEW", "LAWN", "LIBERTY", "LUCAS",
    "MAGNOLIA", "MARION", "MART", "MEADOW", "MIAMI", "MIDWAY", "MILES", "MORGAN", "MURPHY",
    "MUSTANG", "NASH", "NEVADA", "NEWTON", "ORANGE", "ORCHARD", "PALMER", "PANHANDLE", "PARADISE",
    "PARKER", "PATTISON", "PLAINS", "POETRY", "POINT", "POST", "POWELL", "RETREAT", "RICE",
    "RICHLAND", "RIVERSIDE", "ROBINSON", "ROGERS", "ROSS", "RULE", "SANCTUARY", "SANFORD",
    "SCOTLAND", "STAR", "TRINITY", "UNCERTAIN", "VENUS", "WASHINGTON", "WEST", "WHITE", "WILSON",
    "WOODS",
}

_MAP_SIGNS = re.compile(
    r"TXGeo\.|txgeo\.js|txgazetteer\.js|tx-counties\.topo|\bd3\.geo[A-Z]|data-archetype\s*=\s*[\"']?map\b|"
    r"Archetype\s+MAP\b", re.I)
_RAW_PROJECTION = re.compile(
    r"\bd3\.geo(Mercator|TransverseMercator|Albers|AlbersUsa|ConicEqualArea|ConicConformal|"
    r"ConicEquidistant|Equirectangular|NaturalEarth1|Orthographic|Stereographic|AzimuthalEqualArea|"
    r"AzimuthalEquidistant|Gnomonic|EqualEarth|Identity)\s*\(")
# A typed Texas coordinate: longitude -93 to -119 and latitude 20 to 37, each with two or more
# decimals, which is what a coordinate copied from somewhere looks like and a layout number does not.
_COORD_PAIR = re.compile(r"\[\s*(-(?:1[01]\d|9\d)\.\d{2,})\s*,\s*((?:2\d|3[0-7])\.\d{2,})\s*\]")
_COORD_KEY = re.compile(r"\b(?:lon|lng|long|longitude|lat|latitude)\b[\"']?\s*[:=]\s*(-?(?:1[01]\d|9\d|2\d|3[0-7])\.\d{2,})",
                        re.I)
_NAMED_CALL = re.compile(
    r"TXGeo\.(place|lake|river|riverPoint|mark)\(\s*(?:[A-Za-z_$][\w$.\[\]]*\s*,\s*)?([\"'])((?:(?!\2).)+)\2")
_ROUTE_CALL = re.compile(r"TXGeo\.route\(\s*[A-Za-z_$][\w$.]*\s*,\s*\[([^\]]*)\]")
_RASTER = re.compile(r"[\"'(]([^\"'()\s]*\.(?:png|jpe?g|webp|gif|avif))[\"')]", re.I)
_MAP_WORD = re.compile(r"(?<![a-z])(maps?|mapped|cartograph\w*|atlas)(?![a-z])", re.I)
_PROMPT_KEY = re.compile(r"prompt|image_request|generate_image|art_request", re.I)
_PROMPT_MAP = re.compile(
    r"(?<![a-z])(maps?|mapped|cartograph\w*|atlas|county lines?|state outline|outline of texas|"
    r"towns? (?:on|of|across) (?:a|the)|pins? on|route (?:from|between|to)|aerial view of texas)(?![a-z])",
    re.I)
_ALT = re.compile(r"\balt\s*=\s*([\"'])((?:(?!\1).)*)\1", re.I)


# --------------------------------------------------------------------------- names
def normalize(text: str) -> str:
    s = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    s = s.upper().replace("\u2019", "'")
    s = re.sub(r"[^A-Z0-9' -]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"(?:,? ?\bTX\b|,? ?\bTEXAS\b)$", "", s).strip()
    s = re.sub(r"^CITY OF ", "", s)
    return s


def bare(key: str) -> str:
    return re.sub(r" \([^)]*County[^)]*\)$", "", key)


_INDEX: dict = {}


def label_index(rec: dict | None = None) -> dict[str, list[tuple[str, str]]]:
    """Normalized label text -> [(gazetteer key, kind), ...] for every name a label could mean."""
    rec = rec or _gaz.load()
    if id(rec) in _INDEX:
        return _INDEX[id(rec)]
    idx: dict[str, list[tuple[str, str]]] = {}
    for key, row in rec["places"].items():
        idx.setdefault(normalize(bare(key)), []).append((key, "place"))
    for key in rec["lakes"]:
        idx.setdefault(normalize(bare(key)), []).append((key, "lake"))
    for key in rec["rivers"]:
        idx.setdefault(normalize(key), []).append((key, "river"))
    _INDEX[id(rec)] = idx
    return idx


def place_label(text: str, rec: dict, marked: set[str]) -> list[tuple[str, str]]:
    """The gazetteer entries a piece of text names, when it is a map label and nothing else.

    A town counts when it is incorporated or when the page marked it; a lake or river always counts,
    because "Lake" and "River" are in the name. A town whose name is an ordinary word counts only when
    marked. Text longer than a label is not a label."""
    n = normalize(text)
    if not n or len(n) > 40:
        return []
    hits = label_index(rec).get(n, [])
    out = []
    for key, kind in hits:
        if kind == "place":
            row = rec["places"][key]
            if key in marked or bare(key) in marked:
                out.append((key, kind))
            elif row[4] and n not in COMMON_WORDS:
                out.append((key, kind))
        else:
            out.append((key, kind))
    return out


# --------------------------------------------------------------------------- static rules
def is_map_scene(html: str) -> bool:
    return bool(_MAP_SIGNS.search(html or ""))


def _strip_comments(html: str) -> str:
    html = re.sub(r"<!--.*?-->", " ", html, flags=re.S)
    html = re.sub(r"/\*.*?\*/", " ", html, flags=re.S)
    return re.sub(r"(?m)(^|[^:\"'\\])//[^\n]*", r"\1", html)


def _strip_geometry(src: str) -> str:
    """Drop inlined GeoJSON line and polygon coordinates, which a slide extracts from the committed
    county geometry so it can open over file://. A POINT is not dropped: a typed point is a town
    placed by hand whatever it is wrapped in."""
    out, i = [], 0
    for m in re.finditer(r"[\"']?coordinates[\"']?\s*[:=]\s*\[", src):
        start = m.end() - 1
        if start < i:
            continue
        j, depth = start, 0
        while j < len(src):
            depth += {"[": 1, "]": -1}.get(src[j], 0)
            j += 1
            if depth == 0:
                break
        if re.match(r"\[\s*\[", src[start:j]):
            out.append(src[i:start] + "[]")
            i = j
    out.append(src[i:])
    return "".join(out)


def static_problems(html: str, rec: dict | None = None) -> list[str]:
    """Rules 1, 2 and 4 as far as the source can show them. Empty means nothing to refuse."""
    rec = rec or _gaz.load()
    src = _strip_geometry(_strip_comments(html or ""))
    out: list[str] = []
    for m in _RASTER.finditer(src):
        path = m.group(1)
        if path.startswith("data:"):
            continue
        if _MAP_WORD.search(Path(path).name):
            out.append(f"the picture {Path(path).name} is named as a map; an image model cannot put a town "
                       f"where it is, so draw the map as code through TXGeo")
    for m in re.finditer(r"<img\b[^>]*>", src, re.I):
        alt = _ALT.search(m.group(0))
        if alt and _MAP_WORD.search(alt.group(2)):
            out.append(f"an <img> whose alt text is a map ({alt.group(2)[:60]!r}); draw the map through TXGeo, "
                       f"never as a picture")
    if not is_map_scene(src):
        return out
    for m in _RAW_PROJECTION.finditer(src):
        out.append(f"d3.geo{m.group(1)}() is a projection the slide built itself; use "
                   f"TXGeo.texasProjection so every map shares the site's Albers fit and is checked")
    for m in _COORD_PAIR.finditer(src):
        if re.search(r"centroid[\"']?\s*[:=]\s*$", src[max(0, m.start() - 40):m.start()]):
            continue                      # computed from the county geometry, which the slide names
        out.append(f"a typed coordinate [{m.group(1)}, {m.group(2)}]; name the place and take it from the "
                   f"gazetteer (TXGeo.place, TXGeo.mark), or compute it from geometry")
    for m in _COORD_KEY.finditer(src):
        out.append(f"a typed coordinate {m.group(0)[:40]!r}; name the place and take it from the gazetteer")
    names = [(m.group(1), m.group(3)) for m in _NAMED_CALL.finditer(src)]
    for m in _ROUTE_CALL.finditer(src):
        names += [("place", q[1]) for q in re.findall(r"([\"'])((?:(?!\1).)+)\1", m.group(1))]
    for fn, name in names:
        try:
            hit = _gaz.lookup(name, rec)
        except LookupError as e:
            out.append(f"TXGeo.{fn}({name!r}): {e}")
            continue
        if not hit:
            out.append(f"TXGeo.{fn}({name!r}): not a Texas place, lake or river in the gazetteer; check "
                       f"it with scripts/shared/gazetteer.py lookup")
        elif fn == "lake" and hit["kind"] != "lake":
            out.append(f"TXGeo.lake({name!r}) is a {hit['kind']}, not a lake")
        elif fn in ("river", "riverPoint") and hit["kind"] != "river":
            out.append(f"TXGeo.{fn}({name!r}) has no river line in the gazetteer")
    return sorted(set(out), key=out.index)


def prompt_problems(obj, where: str = "") -> list[str]:
    """Rule 4 for plans and art files: an image-generation prompt that asks for a map is refused."""
    out: list[str] = []

    def walk(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                p = f"{path}.{k}" if path else str(k)
                if isinstance(v, str) and _PROMPT_KEY.search(str(k)) and _PROMPT_MAP.search(v):
                    out.append(f"{where}{p} asks an image model for a map ({_PROMPT_MAP.search(v).group(0)!r}); "
                               f"image models cannot place towns, so the map is drawn as code through TXGeo")
                else:
                    walk(v, p)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")
    walk(obj, "")
    return out


# --------------------------------------------------------------------------- the page
# Installed before any slide script: canvas text with where it was drawn, so a label painted with
# fillText is measured like an SVG one. It only observes and forwards.
HOOK_JS = """
(() => {
  try {
    window.__txMapText = [];
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto) return;
    for (const fn of ['fillText', 'strokeText']) {
      const orig = proto[fn];
      if (typeof orig !== 'function') continue;
      proto[fn] = function (text, x, y) {
        try {
          const s = (text == null ? '' : String(text)).trim();
          if (s && s.length <= 60 && window.__txMapText.length < 3000) {
            const m = this.getTransform ? this.getTransform() : null;
            const size = parseFloat((String(this.font || '').match(/([\\d.]+)px/) || [0, 10])[1]);
            let w = 0;
            try { w = this.measureText(s).width; } catch (e) {}
            window.__txMapText.push({ text: s, x: +x, y: +y, w: w, size: size,
              align: this.textAlign || 'start', canvas: this.canvas,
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
(furniture) => {
  const W = window.innerWidth, H = window.innerHeight;
  const T = window.TXGeo;
  const out = { W: W, H: H, txgeo: !!T, projections: [], marks: [], pins: [], texts: [], rasters: [] };
  if (T && T.drawn) {
    out.pins = (T.drawn.pins || []).slice(0, 4000).map(p => ({ proj: p.proj, name: p.name, kind: p.kind,
      lonlat: p.lonlat, xy: p.xy || null, world: p.world || null, frame: p.frame || null }));
    out.projections = (T.drawn.projections || []).map(p => ({ id: p.id, extent: p.extent }));
    out.marks = (T.drawn.marks || []).slice(0, 4000).map(m => ({ proj: m.proj, name: m.name,
      kind: m.kind, lonlat: m.lonlat, xy: m.xy }));
  }
  const seen = new Set();
  const push = (text, box, via) => {
    text = String(text || '').replace(/\\s+/g, ' ').trim();
    if (!text || text.length > 60) return;
    const k = text + '|' + (box ? box.map(v => Math.round(v)).join(',') : 'none');
    if (seen.has(k) || out.texts.length >= 1500) return;
    seen.add(k);
    out.texts.push({ text: text, box: box, via: via });
  };
  const walk = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_ELEMENT);
  let el;
  while ((el = walk.nextNode())) {
    const own = Array.from(el.childNodes).filter(n => n.nodeType === 3).map(n => n.textContent).join(' ');
    if (!own.trim()) continue;
    if (furniture && el.closest(furniture)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue;
    push(el.tagName.toLowerCase() === 'tspan' && el.parentNode ? el.parentNode.textContent : own,
         [r.left, r.top, r.right, r.bottom], el.namespaceURI && el.namespaceURI.indexOf('svg') >= 0 ? 'svg' : 'html');
  }
  for (const e of (window.__txMapText || [])) {
    const c = e.canvas, m = e.m;
    let x0 = e.x;
    if (e.align === 'center') x0 = e.x - e.w / 2;
    else if (e.align === 'right' || e.align === 'end') x0 = e.x - e.w;
    const pts = [[x0, e.y - e.size], [x0 + e.w, e.y - e.size], [x0, e.y + e.size * 0.3], [x0 + e.w, e.y + e.size * 0.3]]
      .map(([x, y]) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]);
    let sx = null, sy = null, ox = 0, oy = 0;
    if (c && c.isConnected) {
      const r = c.getBoundingClientRect();
      if (r.width > 0 && c.width > 0) { sx = r.width / c.width; sy = r.height / c.height; ox = r.left; oy = r.top; }
    } else if (c && c.width > 0 && Math.abs(c.width / c.height - W / H) < 0.02) {
      sx = W / c.width; sy = H / c.height;
    }
    if (sx === null) { push(e.text, null, 'canvas-offscreen'); continue; }
    const xs = pts.map(p => ox + p[0] * sx), ys = pts.map(p => oy + p[1] * sy);
    push(e.text, [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)], 'canvas');
  }
  const area = W * H;
  for (const im of Array.from(document.images)) {
    const r = im.getBoundingClientRect();
    if (r.width * r.height > 0) out.rasters.push({ src: im.currentSrc || im.src, share: r.width * r.height / area });
  }
  for (const e of Array.from(document.querySelectorAll('body *'))) {
    const bg = getComputedStyle(e).backgroundImage || '';
    const m = bg.match(/url\\(["']?([^"')]+)["']?\\)/);
    if (!m || m[1].startsWith('data:')) continue;
    const r = e.getBoundingClientRect();
    if (r.width * r.height > 0) out.rasters.push({ src: m[1], share: r.width * r.height / area });
  }
  return out;
}
"""

PROJECT_JS = """
(cands) => {
  const T = window.TXGeo;
  const projs = (T && T.drawn && T.drawn.projections) || [];
  return cands.map(c => ({ key: c.key, hits: projs.map(p => {
    const raw = p.proj.txRaw || p.proj;
    if (c.line) return { proj: p.id, parts: c.line.map(part => part.map(ll => raw(ll))) };
    const a = raw(c.lonlat), b = raw([c.lonlat[0], c.lonlat[1] + 1 / 69.05]);
    return { proj: p.id, xy: a, ppm: (a && b) ? Math.hypot(b[0] - a[0], b[1] - a[1]) : null };
  }) }));
}
"""


def _box_point(box, x, y) -> float:
    l, t, r, b = box
    return math.hypot(max(l - x, 0.0, x - r), max(t - y, 0.0, y - b))


def _seg_point(ax, ay, bx, by, px, py) -> float:
    dx, dy = bx - ax, by - ay
    den = dx * dx + dy * dy
    u = 0.0 if den == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / den))
    return math.hypot(ax + u * dx - px, ay + u * dy - py)


def _box_segment(box, a, b) -> float:
    l, t, r, bt = box
    if l <= a[0] <= r and t <= a[1] <= bt or l <= b[0] <= r and t <= b[1] <= bt:
        return 0.0
    corners = [(l, t), (r, t), (l, bt), (r, bt)]
    edges = [(corners[0], corners[1]), (corners[1], corners[3]), (corners[3], corners[2]), (corners[2], corners[0])]

    def cross(p, q, s, e):
        def o(a1, a2, a3):
            return (a2[0] - a1[0]) * (a3[1] - a1[1]) - (a2[1] - a1[1]) * (a3[0] - a1[0])
        return (o(p, q, s) * o(p, q, e) < 0) and (o(s, e, p) * o(s, e, q) < 0)
    if any(cross(a, b, s, e) for s, e in edges):
        return 0.0
    return min([_seg_point(a[0], a[1], b[0], b[1], cx, cy) for cx, cy in corners]
               + [_box_point(box, a[0], a[1]), _box_point(box, b[0], b[1])])


def screen_projection(extent, W: float, H: float) -> bool:
    (x0, y0), (x1, y1) = extent
    return (x0 >= -SCREEN_SLACK * W and y0 >= -SCREEN_SLACK * H and x1 <= (1 + SCREEN_SLACK) * W
            and y1 <= (1 + SCREEN_SLACK) * H and x1 > x0 and y1 > y0)


def candidates_for(collected: dict, rec: dict) -> tuple[list[dict], list[tuple[dict, list]]]:
    """The gazetteer entries the page must project, and each label with the entries it may mean."""
    marked = {m.get("name") for m in collected.get("marks", []) if m.get("name")}
    marked |= {bare(n) for n in marked}
    labels, keys = [], {}
    for t in collected.get("texts", []):
        hits = place_label(t["text"], rec, marked)
        if hits:
            labels.append((t, hits))
            for key, kind in hits:
                keys[key] = kind
    for pn in collected.get("pins", []):
        if pn.get("name") in rec["lakes" if pn.get("kind") == "lake" else "places"]:
            keys.setdefault(pn["name"], "lake" if pn.get("kind") == "lake" else "place")
    cands = []
    for key, kind in sorted(keys.items()):
        if kind == "river":
            cands.append({"key": key, "kind": kind, "line": rec["rivers"][key]["line"]})
        else:
            row = rec["places" if kind == "place" else "lakes"][key]
            cands.append({"key": key, "kind": kind, "lonlat": [row[0], row[1]]})
    return cands, labels


def judge(collected: dict, projected: list[dict], rec: dict, map_scene: bool = True) -> dict:
    """Rules 2 to 4 on what a page drew. Pure, so the self-test can replay a page without one."""
    W, H = float(collected.get("W") or 1080), float(collected.get("H") or 1350)
    problems, notes = [], []
    # Rule 2: a place recorded at the gazetteer's coordinates, never at a copy that drifted.
    for m in collected.get("marks", []):
        name, kind, ll = m.get("name"), m.get("kind"), m.get("lonlat") or [None, None]
        if kind == "river":
            r = rec["rivers"].get(name)
            ok = r and any(abs(v[0] - ll[0]) < LONLAT_EPS and abs(v[1] - ll[1]) < LONLAT_EPS
                           for part in r["line"] for v in part)
            if not ok:
                problems.append(f"{name} was marked at {ll}, which is not on its river line in the gazetteer")
            continue
        row = rec["lakes" if kind == "lake" else "places"].get(name)
        if not row:
            problems.append(f"{name} was drawn as a {kind} but is not one in the gazetteer")
        elif abs(row[0] - ll[0]) > LONLAT_EPS or abs(row[1] - ll[1]) > LONLAT_EPS:
            problems.append(f"{name} was drawn at {ll[0]}, {ll[1]}; USGS puts it at {row[0]}, {row[1]} "
                            f"({_gaz.km(ll[0], ll[1], row[0], row[1]):.1f} km away)")
    # Rule 5: every pin where its place is, on screen or in world space.
    by_key5 = {h["key"]: h["hits"] for h in projected}
    pins_checked = 0
    for pn in collected.get("pins", []):
        name, kind = pn.get("name"), pn.get("kind") or "place"
        if name not in rec["lakes" if kind == "lake" else "places"]:
            problems.append(f"{name} was pinned as a {kind} but is not one in the gazetteer")
            continue
        hit = next((h for h in by_key5.get(name, []) if h.get("proj") == pn.get("proj")), None)
        if not hit or not hit.get("xy"):
            problems.append(f"the pin for {name} names a projection the page did not register with TXGeo")
            continue
        a, ppm = hit["xy"], hit.get("ppm") or 0.0
        if pn.get("world") and pn.get("frame"):
            fr = pn["frame"]
            u = float(fr.get("unit") or 0) or 1.0
            ex, ez = (a[0] - fr["origin"][0]) * u, (a[1] - fr["origin"][1]) * u
            d = math.hypot(pn["world"][0] - ex, pn["world"][1] - ez) / u
            allowed, where = PIN_MILES * ppm, f"world ({pn['world'][0]:.2f}, {pn['world'][1]:.2f})"
            want = f"({ex:.2f}, {ez:.2f})"
        elif pn.get("xy"):
            d = math.hypot(pn["xy"][0] - a[0], pn["xy"][1] - a[1])
            allowed, where, want = PIN_PX, f"({pn['xy'][0]:.0f}, {pn['xy'][1]:.0f})", f"({a[0]:.0f}, {a[1]:.0f})"
        else:
            continue
        pins_checked += 1
        if d > allowed:
            miles = f", about {d / ppm:.1f} miles" if ppm else ""
            problems.append(f"MISPLACED PIN: {name} is drawn at {where} but projects to {want}: {d:.1f} px off "
                            f"where {allowed:.1f} is the most allowed{miles}. Place it with TXGeo.mark or "
                            f"TXGeo.world(proj).at({name!r}).")
    # Rule 4: a painted map.
    if map_scene:
        for r in collected.get("rasters", []):
            src = str(r.get("src") or "")
            local = src.replace("file://", "")
            ours = local.startswith(str(ASSETS_DIR))
            if not ours and float(r.get("share") or 0) > RASTER_SHARE:
                problems.append(f"a raster picture ({Path(local).name}) covers {r['share']:.0%} of a map scene; "
                                f"image art cannot place towns, so the map is drawn as code through TXGeo")
    # Rule 3: every label where its place is.
    _, labels = candidates_for(collected, rec)
    projs = {p["id"]: p for p in collected.get("projections", [])}
    screen = {i for i, p in projs.items() if screen_projection(p["extent"], W, H)}
    by_key = {h["key"]: h["hits"] for h in projected}
    checked = 0
    for t, hits in labels:
        names = ", ".join(sorted({bare(k) for k, _ in hits}))
        if not projs:
            if map_scene:
                problems.append(f"the label {t['text']!r} names {names} on a map that was not drawn through "
                                f"TXGeo.texasProjection, so where it sits cannot be true by construction")
            continue
        if not screen:
            notes.append(f"{t['text']!r}: world-space map, held by gazetteer provenance"
                         + (f" and {pins_checked} measured pin(s)" if pins_checked else " only"))
            continue
        if t.get("box") is None:
            notes.append(f"{t['text']!r} is drawn on an offscreen canvas, so its position was not measured")
            continue
        checked += 1
        best = None
        for key, kind in hits:
            for h in by_key.get(key, []):
                if h["proj"] not in screen:
                    continue
                if kind == "river":
                    d = min((_box_segment(t["box"], a, b) for part in h.get("parts") or []
                             for a, b in zip(part, part[1:]) if a and b), default=math.inf)
                    allowed, at, ppm = REACH_PX, None, None
                else:
                    xy, ppm = h.get("xy"), h.get("ppm") or 0.0
                    if not xy:
                        continue
                    if not (-0.1 * W <= xy[0] <= 1.1 * W and -0.1 * H <= xy[1] <= 1.1 * H):
                        d, at = math.inf, xy
                    else:
                        d, at = _box_point(t["box"], xy[0], xy[1]), xy
                    allowed = REACH_PX
                    if kind == "lake" and ppm:
                        allowed = max(REACH_PX, min(LAKE_REACH_CAP_PX, LAKE_MILES * ppm))
                cand = (d - allowed, d, allowed, key, kind, at, ppm)
                if best is None or cand[0] < best[0]:
                    best = cand
        if best is None or best[0] > 0:
            l, tp, r, b = t["box"]
            cx, cy = (l + r) / 2, (tp + b) / 2
            if best is None or best[1] == math.inf:
                problems.append(f"the label {t['text']!r} at ({cx:.0f}, {cy:.0f}) names {names}, which this map "
                                f"does not show: it projects outside the frame")
            else:
                _, d, allowed, key, kind, at, ppm = best
                miles = f", about {d / ppm:.0f} miles on this map" if ppm else ""
                where = f"projects to ({at[0]:.0f}, {at[1]:.0f})" if at else "runs elsewhere"
                problems.append(f"MISPLACED: the label {t['text']!r} at ({cx:.0f}, {cy:.0f}) names {bare(key)}, "
                                f"which {where}: {d:.0f} px from its label where {allowed:.0f} is the most "
                                f"allowed{miles}. Place it with TXGeo.mark(proj, {bare(key)!r}).")
    return {"map": bool(map_scene or projs), "ok": not problems, "problems": problems, "notes": notes[:20],
            "labels_checked": checked, "marks": len(collected.get("marks", [])), "pins_checked": pins_checked}


def audit_page(page, html: str | None = None, rec: dict | None = None) -> dict:
    """Run on a loaded, ready page (playwright). Returns judge()'s verdict plus the static rules.

    `html` is the scene's source; without it the page's own markup is read."""
    rec = rec or _gaz.load()
    if html is None:
        html = page.content()
    statics = static_problems(html, rec)
    collected = page.evaluate(COLLECT_JS, FURNITURE)
    map_scene = is_map_scene(html) or bool(collected.get("projections"))
    if not map_scene and not statics:
        return {"map": False, "ok": True, "problems": [], "notes": [], "labels_checked": 0, "marks": 0}
    cands, _ = candidates_for(collected, rec)
    projected = page.evaluate(PROJECT_JS, cands) if (cands and collected.get("projections")) else []
    verdict = judge(collected, projected, rec, map_scene)
    verdict["problems"] = statics + verdict["problems"]
    verdict["ok"] = not verdict["problems"]
    return verdict


# --------------------------------------------------------------------------- the Reel
def sidecar_path(out_dir: Path, stem: str) -> Path:
    return out_dir / f"{stem}-map.json"


def html_sha(html_path: Path) -> str:
    return hashlib.sha256(html_path.read_bytes()).hexdigest()


def write_sidecar(out_dir: Path, scene_html: Path, verdict: dict) -> Path:
    stem = scene_html.stem[:-len("-plate")] if scene_html.stem.endswith("-plate") else scene_html.stem
    p = sidecar_path(out_dir, stem)
    p.write_text(json.dumps({"scene": scene_html.name, "html_sha256": html_sha(scene_html), **verdict},
                            indent=1) + "\n", encoding="utf-8")
    return p


def reel_problems(slides: list[Path], plates_dir: Path | None = None) -> list[str]:
    """What deck_reel.py refuses before it assembles a Reel: a scene whose HTML sits beside its
    picture and breaks a static rule, or a map scene the renderer never measured at this exact HTML."""
    out = []
    for s in slides:
        homes = [s.parent] + ([plates_dir] if plates_dir else [])
        html = next((d / f"{s.stem}.html" for d in homes if (d / f"{s.stem}.html").is_file()), None)
        if html is None:
            continue
        text = html.read_text(encoding="utf-8", errors="ignore")
        out += [f"{html.name}: {p}" for p in static_problems(text)]
        if not is_map_scene(text):
            continue
        side = next((sidecar_path(d, s.stem) for d in homes if sidecar_path(d, s.stem).is_file()), None)
        if side is None:
            out.append(f"{html.name} draws a map and was never measured: render it with "
                       f"scripts/carousel/motion_plates.py, which checks every place on it")
            continue
        v = json.loads(side.read_text(encoding="utf-8"))
        if v.get("html_sha256") != html_sha(html):
            out.append(f"{html.name} changed after its map was measured; render it again with motion_plates.py")
        elif not v.get("ok"):
            out += [f"{html.name}: {p}" for p in v.get("problems", [])] or [f"{html.name}: map check failed"]
    return out


# --------------------------------------------------------------------------- CLI
def scan(paths: list[Path]) -> list[str]:
    out = []
    files = []
    for p in paths:
        files += sorted(q for q in p.rglob("*") if q.suffix in (".html", ".json")) if p.is_dir() else [p]
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        if f.suffix == ".html":
            out += [f"{f}: {p}" for p in static_problems(text)]
        elif f.suffix == ".json":
            try:
                out += prompt_problems(json.loads(text), f"{f}: ")
            except ValueError:
                continue
    return out


def _albers_page(fit_extent=(80, 250, 1000, 1160)):
    """A stand-in for the page's TXGeo projection in the self-test: the site's own Albers, fitted to
    the state the way texas_map.py fits it. Close enough to d3's for pixels to mean what they mean."""
    sys.path.insert(0, str(REPO_ROOT / "scripts" / "site"))
    import texas_map
    rings = texas_map.county_rings()
    xs = [x for _, _, rs in rings for r in rs for x, _ in r]
    ys = [y for _, _, rs in rings for r in rs for _, y in r]
    x0, y0, x1, y1 = fit_extent
    k = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)))
    dx, dy = x0 - min(xs) * k, y0 - min(ys) * k

    def proj(ll):
        x, y = texas_map.albers(ll[0], ll[1])
        return [x * k + dx, y * k + dy]
    return proj


def _fake_page(rec, texts, marks, proj, extent=((80, 250), (1000, 1160)), pins=None):
    collected = {"W": 1080, "H": 1350, "txgeo": True, "projections": [{"id": 0, "extent": extent}],
                 "marks": marks, "pins": pins or [], "texts": texts, "rasters": []}
    cands, _ = candidates_for(collected, rec)
    projected = []
    for c in cands:
        if "line" in c:
            projected.append({"key": c["key"], "hits": [{"proj": 0, "parts": [[proj(v) for v in part]
                                                                               for part in c["line"]]}]})
        else:
            a, b = proj(c["lonlat"]), proj([c["lonlat"][0], c["lonlat"][1] + 1 / 69.05])
            projected.append({"key": c["key"], "hits": [{"proj": 0, "xy": a,
                                                          "ppm": math.hypot(b[0] - a[0], b[1] - a[1])}]})
    return collected, projected


def self_test() -> int:
    bad = 0

    def check(label, cond, extra=""):
        nonlocal bad
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + str(extra)[:400]}")
        bad += 0 if cond else 1

    rec = _gaz.load()
    proj = _albers_page()
    row = lambda n: rec["places"][n]                                   # noqa: E731
    ab, mid = proj(row("Abilene")[:2]), proj(row("Midland")[:2])

    def label_at(text, xy, dx=14, w=110, h=26):
        return {"text": text, "box": [xy[0] + dx, xy[1] - h / 2, xy[0] + dx + w, xy[1] + h / 2], "via": "svg"}

    def mark(name, kind="place"):
        r = rec["places" if kind == "place" else "lakes"][name]
        return {"proj": 0, "name": name, "kind": kind, "lonlat": [r[0], r[1]], "xy": proj(r[:2])}

    # THE REPLAY. The sister brand's defect, in this brand's coordinates: a town's label set where a
    # different town is. MIDLAND printed beside Abilene's dot.
    c, p = _fake_page(rec, [label_at("MIDLAND", ab)], [mark("Abilene")], proj)
    v = judge(c, p, rec)
    check("REPLAY: a town labelled at another town's position is refused", not v["ok"]
          and any("MISPLACED" in x and "Midland" in x for x in v["problems"]), v)
    check("...and the refusal says how far, in pixels and in miles",
          any("px" in x and "miles" in x for x in v["problems"]), v["problems"])
    c, p = _fake_page(rec, [label_at("MIDLAND", mid), label_at("Abilene, TX", ab)],
                      [mark("Midland"), mark("Abilene")], proj)
    v = judge(c, p, rec)
    check("the same labels at their own towns pass", v["ok"] and v["labels_checked"] == 2, v)
    # The coordinate copied wrong: Abilene recorded at Lubbock's numbers.
    wrong = dict(mark("Abilene"), lonlat=list(row("Lubbock")[:2]))
    c, p = _fake_page(rec, [], [wrong], proj)
    v = judge(c, p, rec)
    check("a place drawn at coordinates that are not the gazetteer's is refused",
          not v["ok"] and "USGS puts it" in " ".join(v["problems"]), v)
    # A label for a place the map does not show at all.
    c, p = _fake_page(rec, [label_at("Austin", [900, 300])], [], lambda ll: [ll[0] * 0 - 5000, -5000])
    v = judge(c, p, rec)
    check("a label for a place that projects off the frame is refused", not v["ok"], v)
    # A lake label inside the lake, a river label on and off its river.
    lt = rec["lakes"]["Lake Travis"]
    c, p = _fake_page(rec, [label_at("LAKE TRAVIS", proj(lt[:2]), dx=20)], [mark("Lake Travis", "lake")], proj)
    check("a lake label beside its lake passes", judge(c, p, rec)["ok"], judge(c, p, rec))
    br = rec["rivers"]["Brazos River"]["line"][0]
    on = proj(br[len(br) // 2])
    c, p = _fake_page(rec, [label_at("Brazos River", on, dx=6)], [], proj)
    check("a river label on its river passes", judge(c, p, rec)["ok"], judge(c, p, rec))
    c, p = _fake_page(rec, [label_at("Brazos River", proj(row("El Paso")[:2]))], [], proj)
    v = judge(c, p, rec)
    check("a river label set in El Paso is refused", not v["ok"] and "Brazos River" in " ".join(v["problems"]), v)
    # A word that is also a town is not a label unless the page marked that town.
    c, p = _fake_page(rec, [label_at("POST", [40, 1300]), label_at("Center", [40, 1250])], [], proj)
    check("a common word that is also a town name is not taken for a label", judge(c, p, rec)["ok"])
    c, p = _fake_page(rec, [label_at("POST", [40, 1300])], [mark("Post")], proj)
    check("...until the page marks that town, and then it is measured", not judge(c, p, rec)["ok"])
    # World-space maps hold by provenance; a hand-drawn map with town labels does not pass.
    c, p = _fake_page(rec, [label_at("MIDLAND", ab)], [mark("Midland")], proj,
                      extent=((-500, -500), (500, 500)))
    v = judge(c, p, rec)
    check("a world-space map is held by provenance and says so", v["ok"] and v["notes"], v)
    c = {"W": 1080, "H": 1350, "projections": [], "marks": [], "texts": [label_at("Odessa", [500, 500])],
         "rasters": []}
    check("a map scene that labels towns without TXGeo is refused", not judge(c, [], rec, True)["ok"])
    check("...and a frame that is not a map is left alone", judge(c, [], rec, False)["ok"])
    c = {"W": 1080, "H": 1350, "projections": [{"id": 0, "extent": [[0, 0], [1080, 1350]]}], "marks": [],
         "texts": [], "rasters": [{"src": "file:///tmp/out/velocity/1/texas.png", "share": 0.8},
                                  {"src": f"file://{ASSETS_DIR}/textures/paper.png", "share": 1.0}]}
    v = judge(c, [], rec, True)
    check("a raster filling a map scene from outside the committed assets is refused, a texture is not",
          len(v["problems"]) == 1 and "texas.png" in v["problems"][0], v)

    # Rule 5, the pins: a town drawn as an object, on screen and in world space.
    def pin(name, xy=None, world=None, frame=None):
        r = row(name)
        return {"proj": 0, "name": name, "kind": "place", "lonlat": [r[0], r[1]],
                "xy": xy, "world": world, "frame": frame}
    bar, cc = proj(row("Barry")[:2]), proj(row("Corpus Christi")[:2])
    c, p = _fake_page(rec, [], [], proj, pins=[pin("Barry", bar), pin("Corpus Christi", cc)])
    v = judge(c, p, rec)
    check("pins drawn on their own towns pass and are counted", v["ok"] and v["pins_checked"] == 2, v)
    c, p = _fake_page(rec, [], [], proj, pins=[pin("Barry", [bar[0] + 40, bar[1]])])
    v = judge(c, p, rec)
    check("REPLAY: a town's dot set 40 px off its point is refused, with miles",
          not v["ok"] and any("MISPLACED PIN: Barry" in x and "miles" in x for x in v["problems"]), v)
    fr = {"origin": list(bar), "unit": 0.01}
    wx, wz = (cc[0] - bar[0]) * 0.01, (cc[1] - bar[1]) * 0.01
    c, p = _fake_page(rec, [label_at("Corpus Christi", [300, 300])], [], proj, extent=((-500, -500), (500, 500)),
                      pins=[pin("Corpus Christi", world=[wx, wz], frame=fr)])
    v = judge(c, p, rec)
    check("a world-space pin standing on its town passes, and the note says it was measured",
          v["ok"] and v["pins_checked"] == 1 and any("measured pin" in n for n in v["notes"]), v)
    c, p = _fake_page(rec, [], [], proj, extent=((-500, -500), (500, 500)),
                      pins=[pin("Corpus Christi", world=[0.0, 0.0], frame=fr)])
    v = judge(c, p, rec)
    check("a world-space object standing at Barry but pinned as Corpus Christi is refused",
          not v["ok"] and any("MISPLACED PIN: Corpus Christi" in x for x in v["problems"]), v)

    # The static rules.
    ok_src = ('<script src="@@ASSETS@@/js/txgazetteer.js"></script><script src="@@ASSETS@@/js/txgeo.js"></script>'
              '<script>const proj = TXGeo.texasProjection(state, [[0,0],[1080,1350]]);'
              'const a = TXGeo.mark(proj, "Silverton"); TXGeo.route(proj, ["Midland", "Odessa"]);'
              'svg.append("path").attr("d", path(TXGeo.river("Pecos River")));</script>')
    check("a scene that names its places passes the static rules", not static_problems(ok_src, rec),
          static_problems(ok_src, rec))
    typed = ok_src.replace('TXGeo.mark(proj, "Silverton")', 'proj([-101.304049, 34.471372])')
    check("a typed coordinate is refused (2026-10-29's Silverton was typed)",
          any("typed coordinate" in x for x in static_problems(typed, rec)))
    check("a coordinate typed as lon: is refused",
          any("typed coordinate" in x for x in static_problems(ok_src + "<script>const c={lon: -97.7431}</script>", rec)))
    check("a projection the slide built itself is refused",
          any("geoMercator" in x for x in static_problems(ok_src + "<script>d3.geoMercator().fitSize()</script>", rec)))
    check("a place the gazetteer does not hold is refused",
          any("not a Texas place" in x for x in static_problems(ok_src.replace("Silverton", "Silvertown"), rec)))
    check("an ambiguous name is refused until the county is named",
          any("more than once" in x or "ambiguous" in x
              for x in static_problems(ok_src.replace('"Silverton"', '"Mud Lake"'), rec)))
    check("a route stop that is not a Texas place is refused",
          any("Odesa" in x for x in static_problems(ok_src.replace('"Odessa"', '"Odesa"'), rec)))
    check("a picture named as a map is refused, even outside a map scene",
          any("named as a map" in x for x in static_problems('<img src="out/hero_texas_map.png">', rec)))
    check("an <img> whose alt says map is refused",
          any("alt text" in x for x in static_problems('<img src="a.png" alt="Map of Texas towns">', rec)))
    check("a normal map texture name is not mistaken for a map",
          not static_problems('<script>loader.load("@@ASSETS@@/tex/normalmap.png")</script>', rec))
    geo = ('<script>window.G = {"type":"Feature","geometry":{"type":"MultiPolygon","coordinates":'
           '[[[[-96.568453,30.695843],[-96.457185,30.744809],[-96.388988,30.864219]]]]}};</script>')
    check("county geometry inlined from the committed atlas is not a typed town",
          not static_problems(ok_src + geo, rec), static_problems(ok_src + geo, rec))
    pt = '<script>const P = {"type":"Point","coordinates":[-101.304049, 34.471372]};</script>'
    check("...but a GeoJSON Point is, whatever it is wrapped in",
          any("typed coordinate" in x for x in static_problems(ok_src + pt, rec)))
    check("a comment that mentions a coordinate is not code", not static_problems(
        ok_src + "<script>/* was [-101.304049, 34.471372] */</script>", rec))
    plan = {"scenes": [{"n": 2, "image_prompt": "a painted map of West Texas with Midland and Odessa"},
                       {"n": 3, "image_prompt": "a lineman on a pole at dusk"}],
            "notes": "the map is drawn in code"}
    pp = prompt_problems(plan, "art.json: ")
    check("an image prompt that asks for a map is refused", len(pp) == 1 and "scenes[0].image_prompt" in pp[0], pp)

    # The wiring, so a nightly run cannot skip this: every renderer and the Reel call it.
    for path, needle in ((".claude/skills/carousel-engine/render.py", "map_check.audit_page("),
                         ("scripts/carousel/motion_plates.py", "map_check.audit_page("),
                         ("scripts/deck_reel.py", "map_check.reel_problems("),
                         ("scripts/director_room.py", "map_check.prompt_problems(")):
        text = (REPO_ROOT / path).read_text(encoding="utf-8")
        check(f"{path} runs the map check", needle in text)
    print(f"map_check self-test: {'PASS' if not bad else str(bad) + ' FAILED'}")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("scan", help="static rules over scene HTML and plan or art JSON")
    s.add_argument("paths", nargs="+", type=Path)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "scan":
        problems = scan(a.paths)
        for p in problems:
            print(f"FAIL  {p}")
        print(json.dumps({"ok": not problems, "problems": len(problems)}))
        return 1 if problems else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
