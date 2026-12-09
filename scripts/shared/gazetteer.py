#!/usr/bin/env python3
"""gazetteer.py — where Texas towns, lakes and rivers really are, read from USGS and nowhere else.

WHY THIS EXISTS (owner, December 9th, 2026): "for future reference when we're generating images, it
needs to be geographically correct." A commenter on the sister brand caught a town drawn in the wrong
place on a map. A misplaced town does not throw, does not fail a render and does not look wrong to
anyone who does not live there, and the one reader who does live there is the one who comments. So
every map this project draws takes its places from this file, through the projection, and
scripts/shared/map_check.py refuses a map whose labelled place is not in here or does not sit where
the projection puts it.

THE SOURCES, both public domain, both named in the built file with the hash of the bytes read:

  USGS Geographic Names Information System (GNIS), Domestic Names, Texas file
      https://prd-tnm.s3.amazonaws.com/StagedProducts/GeographicNames/DomesticNames/DomesticNames_TX_Text.zip
      Populated Place features give town points, Civil features say which towns are incorporated,
      Lake and Reservoir features give lake points, and Stream features named "... River" give
      each river's mouth. Only rows whose state is Texas (FIPS 48) are kept.
  Natural Earth 1:10m rivers (lake centerlines and the North America supplement)
      https://github.com/nvkelso/natural-earth-vector (geojson/ne_10m_rivers_lake_centerlines.geojson
      and geojson/ne_10m_rivers_north_america.geojson)
      The line a river is drawn along. A line is kept only when its name matches a Texas GNIS river,
      so a river is never drawn from one source and named from a guess.

Borders come from assets/geo/tx-counties.topo.json (US Census cartographic boundaries), which the
site and every slide already draw through TXGeo.outline, TXGeo.counties and TXGeo.borders.

NAMES. A town whose name is unique in Texas is found by its name. A name GNIS holds more than once
resolves to the one that is an incorporated city, town or village (a GNIS Civil feature of that name
within 15 km); every copy is also reachable as "Name (County County)", and a name with no incorporated
copy is AMBIGUOUS, so TXGeo.place refuses it until the county is named. Guessing between two
Canyons is how a town ends up in the wrong place.

    gazetteer.py build --gnis DomesticNames_TX_Text.zip --rivers ne_10m_rivers_lake_centerlines.geojson \\
                       --rivers-na ne_10m_rivers_north_america.geojson
    gazetteer.py verify          # the committed file, its browser twin and txgeo.js agree
    gazetteer.py lookup Abilene  # where a place is, before a slide names it
    gazetteer.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import re
import sys
import zipfile
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
GAZETTEER = REPO_ROOT / "assets" / "geo" / "tx-gazetteer.json"
TWIN = REPO_ROOT / "assets" / "js" / "txgazetteer.js"
TXGEO = REPO_ROOT / "assets" / "js" / "txgeo.js"

GNIS_URL = ("https://prd-tnm.s3.amazonaws.com/StagedProducts/GeographicNames/DomesticNames/"
            "DomesticNames_TX_Text.zip")
NE_URLS = {
    "rivers": ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
               "ne_10m_rivers_lake_centerlines.geojson"),
    "rivers_na": ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
                  "ne_10m_rivers_north_america.geojson"),
}

# Texas and a margin, for rivers that cross the line. Places and lakes are filtered by state code,
# never by box, because a box keeps Oklahoma towns and a state code does not.
BOX = (-107.2, 25.3, -93.0, 37.0)
TX_FIPS = "48"
INCORPORATED_KM = 15.0
DIGITS = 5            # about a metre; GNIS publishes seven
LINE_DIGITS = 3       # about a hundred metres, finer than any river line drawn at 1080 pixels
LINE_TOLERANCE = 0.004  # degrees, Douglas-Peucker on the river lines (well under a pixel statewide)

# Natural Earth's spellings, mapped to the GNIS name the line is checked against.
NE_RENAME = {"Fk.": "Fork", "W.": "West", "E.": "East", "N.": "North", "S.": "South"}


def _r(x: float, d: int = DIGITS) -> float:
    return round(float(x), d)


def km(lon1: float, lat1: float, lon2: float, lat2: float) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 6371.0088 * 2 * math.asin(math.sqrt(a))


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# --------------------------------------------------------------------------- reading GNIS
def gnis_rows(raw: bytes) -> tuple[list[dict], str]:
    """Rows of the GNIS Texas text file, Texas only, and the file's own publication date."""
    pubdate = ""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        txt = next(n for n in z.namelist() if n.endswith(".txt"))
        text = z.read(txt).decode("utf-8-sig")
        xml = next((n for n in z.namelist() if n.endswith(".xml")), None)
        if xml:
            m = re.search(r"<pubdate>(\d{8})</pubdate>", z.read(xml).decode("utf-8", "ignore"))
            pubdate = m.group(1) if m else ""
    lines = text.splitlines()
    head = lines[0].split("|")
    rows = []
    for line in lines[1:]:
        cells = line.split("|")
        if len(cells) != len(head):
            continue
        row = dict(zip(head, cells))
        if row.get("state_numeric") != TX_FIPS:
            continue
        try:
            row["lat"], row["lon"] = float(row["prim_lat_dec"]), float(row["prim_long_dec"])
        except ValueError:
            continue
        if row["lat"] == 0 or row["lon"] == 0:
            continue                      # GNIS writes 0 for "unknown", never a real Texas point
        rows.append(row)
    return rows, pubdate


def keyed(entries: list[dict], prefer) -> tuple[dict, dict]:
    """Name -> entry, with every same-named entry also kept as "Name (County County)".

    `prefer(name, group)` returns the one entry the bare name should reach, or None for ambiguous."""
    by_name: dict[str, list[dict]] = {}
    for e in entries:
        by_name.setdefault(e["name"], []).append(e)
    out, ambiguous = {}, {}
    for name in sorted(by_name):
        group = sorted(by_name[name], key=lambda e: (e["county"], e["gnis"]))
        if len(group) == 1:
            out[name] = group[0]
            continue
        counts: dict[str, int] = {}
        for e in group:
            counts[e["county"]] = counts.get(e["county"], 0) + 1
        seen: dict[str, int] = {}
        keys = []
        for e in group:
            k = f"{name} ({e['county']} County)"
            if counts[e["county"]] > 1:
                seen[e["county"]] = seen.get(e["county"], 0) + 1
                k = f"{name} ({e['county']} County {seen[e['county']]})"
            out[k] = e
            keys.append(k)
        pick = prefer(name, group)
        if pick is not None:
            out[name] = pick
        else:
            ambiguous[name] = keys
    return out, ambiguous


def ne_name(raw: str) -> str:
    words = [NE_RENAME.get(w, w) for w in raw.split()]
    s = " ".join(words)
    if s.startswith("Rio ") or s.endswith((" Bayou", " Creek", " Draw")):
        return s
    return s + " River"


def simplify(pts: list, tol: float) -> list:
    """Douglas-Peucker, iterative so a long river cannot hit the recursion limit."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]
        bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        den = math.hypot(dx, dy) or 1e-12
        far, idx = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs(dy * px - dx * py + bx * ay - by * ax) / den
            if d > far:
                far, idx = d, i
        if far > tol and idx > 0:
            keep[idx] = True
            stack.append((a, idx))
            stack.append((idx, b))
    return [p for p, k in zip(pts, keep) if k]


def river_lines(fc: dict) -> dict[str, list]:
    """GNIS-style name -> list of line parts inside the box, from one Natural Earth collection."""
    out: dict[str, list] = {}
    for f in fc.get("features", []):
        g, props = f.get("geometry"), f.get("properties") or {}
        name = props.get("name")
        if not g or not name:
            continue
        parts = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
        for part in parts:
            run = []
            for x, y in part:
                inside = BOX[0] <= x <= BOX[2] and BOX[1] <= y <= BOX[3]
                if inside:
                    run.append((x, y))
                elif run:
                    out.setdefault(ne_name(name), []).append(run)
                    run = []
            if len(run) > 1:
                out.setdefault(ne_name(name), []).append(run)
    return out


# --------------------------------------------------------------------------- build
def build_record(gnis_raw: bytes, ne: dict[str, bytes], retrieved: str) -> dict:
    rows, pubdate = gnis_rows(gnis_raw)

    civil = []
    for r in rows:
        if r["feature_class"] != "Civil":
            continue
        m = re.match(r"^(City|Town|Village) of (.+)$", r["feature_name"])
        if m:
            civil.append((m.group(2), r["lon"], r["lat"]))

    def entry(r: dict) -> dict:
        return {"name": r["feature_name"], "lon": _r(r["lon"]), "lat": _r(r["lat"]),
                "county": r["county_name"], "gnis": int(r["feature_id"])}

    towns = [entry(r) for r in rows if r["feature_class"] == "Populated Place"]
    for t in towns:
        t["inc"] = any(n == t["name"] and km(t["lon"], t["lat"], x, y) <= INCORPORATED_KM
                       for n, x, y in civil)

    def prefer_town(name, group):
        inc = [e for e in group if e["inc"]]
        return inc[0] if len(inc) == 1 else None

    places, amb_places = keyed(towns, prefer_town)

    water = [entry(r) for r in rows if r["feature_class"] in ("Lake", "Reservoir")
             and re.search(r"\b(Lake|Reservoir)\b", r["feature_name"])]
    lakes, amb_lakes = keyed(water, lambda name, group: None)

    streams = [entry(r) for r in rows if r["feature_class"] == "Stream"
               and (r["feature_name"].endswith(" River") or r["feature_name"].startswith("Rio "))]
    gnis_rivers, amb_rivers = keyed(streams, lambda name, group: None)

    lines: dict[str, list] = {}
    for key in ("rivers", "rivers_na"):
        for name, parts in river_lines(json.loads(ne[key])).items():
            lines.setdefault(name, []).extend(parts)
    rivers = {}
    for name in sorted(lines):
        if name not in gnis_rivers and name not in amb_rivers:
            continue                      # Natural Earth names it, GNIS has no Texas river by it
        parts = [[[_r(x, LINE_DIGITS), _r(y, LINE_DIGITS)] for x, y in simplify(p, LINE_TOLERANCE)]
                 for p in lines[name]]
        parts = [p for p in parts if len(p) > 1]
        if not parts:
            continue
        parts.sort(key=lambda p: (-len(p), p[0]))
        g = gnis_rivers.get(name)
        rivers[name] = {"gnis": g["gnis"] if g else None,
                        "mouth": [g["lon"], g["lat"]] if g else None,
                        "line": parts}

    def compact(d: dict, inc: bool) -> dict:
        out = {}
        for k in sorted(d):
            e = d[k]
            row = [e["lon"], e["lat"], e["county"], e["gnis"]]
            if inc:
                row.append(1 if e.get("inc") else 0)
            out[k] = row
        return out

    return {
        "_spec": {
            "purpose": ("Where Texas places are, for every map this project draws. A map takes a "
                        "place from here by name and projects it with TXGeo; scripts/shared/map_check.py "
                        "refuses a labelled place that is not here or not where the projection puts it."),
            "places": "name -> [lon, lat, county, GNIS feature id, incorporated 1 or 0], GNIS Populated Place",
            "lakes": "name -> [lon, lat, county, GNIS feature id], GNIS Lake and Reservoir",
            "rivers": ("name -> {gnis, mouth [lon, lat] from GNIS, line [[[lon, lat], ...], ...] "
                       "from Natural Earth}"),
            "ambiguous": "a bare name GNIS holds more than once with no single incorporated copy",
            "never_hand_edited": "Rebuilt by scripts/shared/gazetteer.py build from the sources below.",
        },
        "sources": [
            {"name": "USGS Geographic Names Information System, Domestic Names, Texas",
             "url": GNIS_URL, "publisher": "U.S. Geological Survey", "license": "public domain",
             "pubdate": pubdate, "retrieved": retrieved, "sha256": sha256(gnis_raw)},
            {"name": "Natural Earth 1:10m rivers and lake centerlines",
             "url": NE_URLS["rivers"], "publisher": "Natural Earth", "license": "public domain",
             "retrieved": retrieved, "sha256": sha256(ne["rivers"])},
            {"name": "Natural Earth 1:10m rivers, North America supplement",
             "url": NE_URLS["rivers_na"], "publisher": "Natural Earth", "license": "public domain",
             "retrieved": retrieved, "sha256": sha256(ne["rivers_na"])},
        ],
        "generated_by": "scripts/shared/gazetteer.py build",
        "counts": {"places": len(places), "lakes": len(lakes), "rivers": len(rivers),
                   "ambiguous": len(amb_places) + len(amb_lakes)},
        "places": compact(places, True),
        "lakes": compact(lakes, False),
        "rivers": rivers,
        "ambiguous": {"places": amb_places, "lakes": amb_lakes},
    }


def dumps(rec: dict) -> str:
    """One entry per line, so a rebuild's diff reads as places that moved, not as one long line."""
    out = ["{"]
    keys = list(rec)
    for i, k in enumerate(keys):
        v = rec[k]
        tail = "," if i < len(keys) - 1 else ""
        if k in ("places", "lakes", "rivers") and isinstance(v, dict) and v:
            out.append(f" {json.dumps(k)}: {{")
            items = list(v.items())
            for j, (name, row) in enumerate(items):
                sep = "," if j < len(items) - 1 else ""
                out.append(f"  {json.dumps(name, ensure_ascii=False)}: "
                           f"{json.dumps(row, ensure_ascii=False, separators=(',', ':'))}{sep}")
            out.append(f" }}{tail}")
        else:
            out.append(f" {json.dumps(k)}: {json.dumps(v, ensure_ascii=False, sort_keys=True)}{tail}")
    out.append("}")
    return "\n".join(out) + "\n"


def twin_text(gaz_text: str) -> str:
    """The browser copy: the same JSON, assigned to a global so a slide can read it synchronously."""
    return ("/* txgazetteer.js — GENERATED by scripts/shared/gazetteer.py from assets/geo/tx-gazetteer.json.\n"
            " * Never edit by hand; `gazetteer.py verify` fails on any byte that differs. Load it before\n"
            " * txgeo.js so TXGeo.place, TXGeo.lake and TXGeo.river can find every Texas name. */\n"
            "(function (g) { g.TX_GAZETTEER = " + gaz_text.rstrip("\n") + ";\n"
            "})(typeof window !== \"undefined\" ? window : globalThis);\n")


def write(rec: dict) -> None:
    text = dumps(rec)
    GAZETTEER.write_text(text, encoding="utf-8", newline="\n")
    TWIN.write_text(twin_text(text), encoding="utf-8", newline="\n")


# --------------------------------------------------------------------------- reading the record
_CACHE: dict = {}


def load(path: Path | None = None) -> dict:
    p = path or GAZETTEER
    if p not in _CACHE:
        _CACHE[p] = json.loads(p.read_text(encoding="utf-8"))
    return _CACHE[p]


def lookup(name: str, rec: dict | None = None) -> dict | None:
    """{kind, name, lon, lat, county} for a place, lake or river, or None. Ambiguous names raise."""
    rec = rec or load()
    for kind in ("places", "lakes"):
        row = rec[kind].get(name)
        if row:
            return {"kind": kind[:-1], "name": name, "lon": row[0], "lat": row[1], "county": row[2],
                    "incorporated": bool(row[4]) if kind == "places" else False}
    r = rec["rivers"].get(name)
    if r:
        mid = r["line"][0][len(r["line"][0]) // 2]
        return {"kind": "river", "name": name, "lon": mid[0], "lat": mid[1], "county": None,
                "line": r["line"]}
    for kind in ("places", "lakes"):
        if name in rec["ambiguous"].get(kind, {}):
            raise LookupError(f"{name} is ambiguous in Texas: name one of "
                              + ", ".join(rec["ambiguous"][kind][name]))
    return None


def txgeo_anchors(text: str | None = None) -> dict[str, tuple[float, float]]:
    """The fallback anchors typed into txgeo.js, read the way the browser reads them."""
    text = text if text is not None else TXGEO.read_text(encoding="utf-8")
    block = re.search(r"var PLACES = \{(.*?)\};", text, re.S)
    if not block:
        return {}
    return {m.group(1): (float(m.group(2)), float(m.group(3)))
            for m in re.finditer(r'"([^"]+)":\s*\[(-?[\d.]+),\s*(-?[\d.]+)\]', block.group(1))}


def verify(rec: dict | None = None, text: str | None = None) -> list[str]:
    problems = []
    text = text if text is not None else GAZETTEER.read_text(encoding="utf-8")
    rec = rec or json.loads(text)
    if dumps(rec) != text:
        problems.append("tx-gazetteer.json is not in the builder's own layout, so it was edited by hand")
    if not TWIN.is_file() or TWIN.read_text(encoding="utf-8") != twin_text(text):
        problems.append("assets/js/txgazetteer.js does not match tx-gazetteer.json; rebuild both with "
                        "gazetteer.py build, never one by hand")
    srcs = {s["url"]: s for s in rec.get("sources", [])}
    if GNIS_URL not in srcs or not re.fullmatch(r"[0-9a-f]{64}", srcs[GNIS_URL].get("sha256", "")):
        problems.append("the GNIS source is not named with the hash of the bytes it was built from")
    for kind in ("places", "lakes"):
        for name, row in rec[kind].items():
            lon, lat = row[0], row[1]
            if not (BOX[0] <= lon <= BOX[2] and BOX[1] <= lat <= BOX[3]):
                problems.append(f"{kind[:-1]} {name} sits outside Texas at {lon}, {lat}")
    for name, r in rec["rivers"].items():
        for part in r["line"]:
            for lon, lat in part:
                if not (BOX[0] - 0.01 <= lon <= BOX[2] + 0.01 and BOX[1] - 0.01 <= lat <= BOX[3] + 0.01):
                    problems.append(f"river {name} leaves the box at {lon}, {lat}")
                    break
    # Orientation of the data itself, the same test tests/txgeo.mjs makes of the projection.
    try:
        north, south = lookup("Amarillo", rec), lookup("Laredo", rec)
        west, east = lookup("El Paso", rec), lookup("Houston", rec)
        if not (north["lat"] > south["lat"] and west["lon"] < east["lon"]):
            problems.append("Amarillo is not north of Laredo or El Paso is not west of Houston")
    except (TypeError, LookupError) as e:
        problems.append(f"a reference town is missing: {e}")
    # The anchors typed into txgeo.js must be the gazetteer's own numbers, so a slide that never
    # loads txgazetteer.js still draws every anchor exactly where the record says.
    for name, (lon, lat) in txgeo_anchors().items():
        hit = rec["places"].get(name)
        if not hit:
            problems.append(f"txgeo.js anchor {name} is not a gazetteer place")
        elif abs(hit[0] - lon) > 1e-4 or abs(hit[1] - lat) > 1e-4:
            problems.append(f"txgeo.js anchor {name} is at {lon}, {lat}; the gazetteer says "
                            f"{hit[0]}, {hit[1]} ({km(lon, lat, hit[0], hit[1]):.2f} km apart)")
    for must in ("Brazos River", "Rio Grande", "Pecos River", "Colorado River", "Red River"):
        if must not in rec["rivers"]:
            problems.append(f"{must} has no line, so it cannot be drawn")
    return problems


# --------------------------------------------------------------------------- self-test
def self_test() -> int:
    bad = 0

    def check(label, cond, extra=""):
        nonlocal bad
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + str(extra)}")
        bad += 0 if cond else 1

    # A tiny GNIS file, built in memory, with the traps the real one holds.
    head = ("feature_id|feature_name|feature_class|state_name|state_numeric|county_name|county_numeric|"
            "map_name|date_created|date_edited|bgn_type|bgn_authority|bgn_date|prim_lat_dms|prim_long_dms|"
            "prim_lat_dec|prim_long_dec|source_lat_dms|source_long_dms|source_lat_dec|source_long_dec")

    def row(fid, name, cls, county, lat, lon, state="48"):
        return f"{fid}|{name}|{cls}|Texas|{state}|{county}|000|m||||||||{lat}|{lon}||||"

    rows = [
        row(1, "Canyon", "Populated Place", "Randall", 34.98033, -101.91880),
        row(2, "Canyon", "Populated Place", "Lubbock", 33.59286, -101.73155),
        row(3, "City of Canyon", "Civil", "Randall", 34.99049, -101.91912),
        row(4, "Abilene", "Populated Place", "Taylor", 32.44874, -99.73314),
        row(5, "Mud Lake", "Lake", "Hale", 34.1, -101.7),
        row(6, "Mud Lake", "Lake", "Lamb", 34.0, -102.3),
        row(7, "Brazos River", "Stream", "Brazoria", 28.87, -95.38),
        row(8, "Idabel", "Populated Place", "McCurtain", 33.9, -94.8, state="40"),
        row(9, "Lost", "Populated Place", "Nowhere", 0, 0),
        row(10, "Amarillo", "Populated Place", "Potter", 35.222, -101.8313),
        row(11, "Laredo", "Populated Place", "Webb", 27.5064, -99.5075),
        row(12, "El Paso", "Populated Place", "El Paso", 31.7619, -106.485),
        row(13, "Houston", "Populated Place", "Harris", 29.7604, -95.3698),
    ]
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("Text/DomesticNames_TX.txt", "﻿" + head + "\n" + "\n".join(rows) + "\n")
        z.writestr("DomesticNames_TX_Text.xml", "<pubdate>20261102</pubdate>")
    ne = {"rivers": json.dumps({"features": [
        {"properties": {"name": "Brazos"}, "geometry": {"type": "LineString", "coordinates":
            [[-101.0, 33.0], [-98.0, 32.0], [-96.0, 30.5], [-95.38, 28.87], [-90.0, 28.0]]}},
        {"properties": {"name": "Imaginary"}, "geometry": {"type": "LineString", "coordinates":
            [[-100.0, 30.0], [-99.0, 30.0]]}}]}).encode(),
          "rivers_na": json.dumps({"features": []}).encode()}
    rec = build_record(buf.getvalue(), ne, "2026-12-09")

    check("only Texas rows are kept", "Idabel" not in rec["places"])
    check("a GNIS zero coordinate is dropped, never drawn at 0, 0", "Lost" not in rec["places"])
    check("a twice-held name reaches its incorporated copy", rec["places"]["Canyon"][2] == "Randall",
          rec["places"].get("Canyon"))
    check("...and every copy stays reachable by county",
          "Canyon (Lubbock County)" in rec["places"] and "Canyon (Randall County)" in rec["places"])
    check("a twice-held name with no incorporated copy is ambiguous, never guessed",
          "Mud Lake" not in rec["lakes"] and "Mud Lake" in rec["ambiguous"]["lakes"])
    try:
        lookup("Mud Lake", rec)
        check("an ambiguous lookup raises", False)
    except LookupError as e:
        check("an ambiguous lookup raises and names the choices", "Hale County" in str(e), e)
    check("a river line is kept when GNIS names a Texas river by it", "Brazos River" in rec["rivers"])
    check("...and dropped when GNIS has no such Texas river", "Imaginary River" not in rec["rivers"])
    check("a river line is clipped to the box",
          all(BOX[0] <= x <= BOX[2] for p in rec["rivers"]["Brazos River"]["line"] for x, _ in p))
    check("the source is named with the hash of its bytes",
          rec["sources"][0]["sha256"] == sha256(buf.getvalue()) and rec["sources"][0]["pubdate"] == "20261102")
    check("the layout round-trips", json.loads(dumps(rec)) == rec)

    # The committed record, against the real towns the brand has drawn.
    if GAZETTEER.is_file():
        real = load()
        for name, (lon, lat) in {"Abilene": (-99.7331, 32.4487), "Midland": (-102.0779, 31.9973),
                                 "Silverton": (-101.3046, 34.4742)}.items():
            hit = lookup(name, real)
            check(f"{name} is where USGS puts it", hit and km(lon, lat, hit["lon"], hit["lat"]) < 0.2, hit)
        check("Canyon, the town that once had no coordinate at all, resolves to Randall County",
              lookup("Canyon", real)["county"] == "Randall")
        problems = verify()
        check("the committed gazetteer, its twin and txgeo.js agree", not problems, problems[:5])
        drift = dict(txgeo_anchors())
        drift["Abilene"] = (-101.8552, 33.5779)       # Lubbock's coordinate under Abilene's name
        typed = re.sub(r'"Abilene": \[[^\]]+\]', '"Abilene": [-101.8552, 33.5779]',
                       TXGEO.read_text(encoding="utf-8"))
        moved = [n for n, (x, y) in txgeo_anchors(typed).items()
                 if km(x, y, real["places"][n][0], real["places"][n][1]) > 0.1]
        check("a typed anchor that drifts to another town is caught", moved == ["Abilene"], moved)
    print(f"gazetteer self-test: {'PASS' if not bad else str(bad) + ' FAILED'}")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    b = sub.add_parser("build", help="rebuild the gazetteer and its browser twin from the source files")
    b.add_argument("--gnis", type=Path, required=True)
    b.add_argument("--rivers", type=Path, required=True)
    b.add_argument("--rivers-na", type=Path, required=True)
    b.add_argument("--retrieved", default=date.today().isoformat())
    sub.add_parser("verify", help="the committed gazetteer, its twin and txgeo.js agree")
    lk = sub.add_parser("lookup", help="where a Texas place, lake or river is")
    lk.add_argument("name")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "build":
        rec = build_record(a.gnis.read_bytes(), {"rivers": a.rivers.read_bytes(),
                                                 "rivers_na": a.rivers_na.read_bytes()}, a.retrieved)
        write(rec)
        print(json.dumps(rec["counts"]))
        return 0
    if a.cmd == "verify":
        problems = verify()
        for p in problems:
            print(f"FAIL  {p}")
        if not problems:
            rec = load()
            print(f"gazetteer verified: {rec['counts']}")
        return 1 if problems else 0
    if a.cmd == "lookup":
        try:
            hit = lookup(a.name)
        except LookupError as e:
            print(str(e))
            return 1
        if not hit:
            print(f"{a.name} is not in the Texas gazetteer")
            return 1
        hit.pop("line", None)
        print(json.dumps(hit))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
