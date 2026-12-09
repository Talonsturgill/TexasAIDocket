/* txgeo.js — Texas cartography helpers for slide code (requires d3 loaded).
 *
 * THE PROJECTION IS NOT A PREFERENCE. Texas spans roughly 13 degrees of
 * longitude and 11 of latitude, so a plate carree of lon/lat straight into
 * screen space stretches the Panhandle sideways and squashes the Valley. The
 * standard answer for a mid-latitude area this shape is an Albers equal-area
 * conic with the standard parallels set inside the state's own latitude range.
 * These numbers are the same ones scripts/site/texas_map.py uses to render the
 * 254-county map on the website, so a slide and the site agree about where
 * places are:
 *
 *     standard parallels   27.6 N and 35.0 N
 *     central meridian     99.9 W
 *     latitude of origin   31.2 N
 *
 * THE TRAP, WHICH IS WORTH MORE THAN THE PARAMETERS. Calling fitExtent with a
 * SMALL lon/lat bounding polygon distorts a conic fit badly: the result is a
 * giant fill disc and a mis-scaled map, and it does it without erroring. The
 * reliable recipe is to fit the FULL state first, then scale by a zoom factor
 * and re-translate so a chosen lon/lat lands at a chosen screen point.
 *
 * AT ZOOM ABOVE ROUGHLY 2, DRAW LAND AS STROKE ONLY. The polygon's far edges
 * project to enormous coordinates and any fill reads as a solid disc across
 * the whole frame.
 *
 * Usage:
 *   <script src="@@ASSETS@@/js/d3.v7.min.js"></script>
 *   <script src="@@ASSETS@@/js/topojson-client.min.js"></script>
 *   <script src="@@ASSETS@@/js/txgeo.js"></script>
 *
 *   const topo = await (await fetch("@@ASSETS@@/geo/tx-counties.topo.json")).json();
 *   const counties = TXGeo.counties(topo);          // FeatureCollection, 254
 *   const state    = TXGeo.outline(topo);           // merged state outline
 *
 *   const proj = TXGeo.texasProjection(state, [[80, 250], [1000, 1160]]);
 *   const path = d3.geoPath(proj);
 *   svg.append("path").attr("d", path(state)).attr("fill", "#241E2E");
 *
 *   // Regional zoom: put Abilene at screen (780, 470) at 6x.
 *   TXGeo.zoomTo(proj, state, TXGeo.place("Abilene"), [780, 470], 6);
 *
 * EVERY PLACE ON A MAP COMES FROM THE GAZETTEER, BY NAME (owner, December 9th, 2026: "it needs to
 * be geographically correct"). A commenter on the sister brand caught a town drawn in the wrong
 * place. So a slide never types a coordinate and never places a town by pixel. It loads the
 * gazetteer (USGS GNIS points and Natural Earth river lines, built by scripts/shared/gazetteer.py)
 * and asks for the place by name, and the projection puts it where it is:
 *
 *   <script src="@@ASSETS@@/js/txgazetteer.js"></script>   // before txgeo.js
 *
 *   const [x, y] = TXGeo.mark(proj, "Silverton");          // a town, projected
 *   TXGeo.mark(proj, "Lake Travis");                       // a lake
 *   svg.append("path").attr("d", path(TXGeo.river("Brazos River")));   // a river, from its line
 *   const [rx, ry] = TXGeo.mark(proj, "Brazos River", { near: "Waco" });  // a point ON the river
 *   const stops = TXGeo.route(proj, ["Midland", "Odessa"]);  // a route, stop by stop
 *
 * Every place projected through a TXGeo projection is recorded in TXGeo.drawn, and the renderer
 * (scripts/shared/map_check.py, run by render.py and motion_plates.py) refuses the frame when a
 * label that names a Texas place does not sit where that place projects, when a place is not in
 * the gazetteer, or when the slide typed a coordinate or built its own projection. A name USGS
 * holds twice (two Canyons) throws until the county is named: "Canyon (Lubbock County)".
 */
(function (global) {
  "use strict";

  /* Standard parallels, central meridian and latitude of origin. Kept as one
   * object so a slide can read them rather than retyping them, which is the
   * only way two files stay in agreement over time. */
  var FIT = { parallels: [27.6, 35.0], lon0: 99.9, lat0: 31.2 };

  /* The anchors a slide could always reach without the gazetteer loaded. They are the
   * gazetteer's own numbers (USGS GNIS Populated Place points), and scripts/shared/gazetteer.py
   * verify fails if one of them drifts from it, which four did until 2026-12-09: Fort Worth sat
   * 3.5 km from where USGS puts it. Any other name needs txgazetteer.js loaded first. */
  var PLACES = {
    "Abilene": [-99.73314, 32.44874],
    "Amarillo": [-101.8313, 35.222],
    "Austin": [-97.74306, 30.26715],
    "Childress": [-100.204, 34.42645],
    "Corpus Christi": [-97.39638, 27.80058],
    "Dallas": [-96.80667, 32.78306],
    "El Paso": [-106.48693, 31.75872],
    "Fort Worth": [-97.32085, 32.72541],
    "Houston": [-95.36327, 29.76328],
    "Laredo": [-99.50754, 27.50641],
    "Lubbock": [-101.85517, 33.57786],
    "Midland": [-102.07791, 31.99735],
    "Odessa": [-102.36764, 31.84568],
    "San Antonio": [-98.49363, 29.42412],
    "Waco": [-97.14667, 31.54933]
  };

  /* What this page has drawn, for the renderer's map check: every TXGeo projection with the
   * extent it was fitted to, and every gazetteer place projected through one of them. */
  var drawn = { projections: [], marks: [] };
  var MAX_MARKS = 4000;

  function gaz() { return global.TX_GAZETTEER || null; }

  function tag(lonlat, name, kind) {
    Object.defineProperty(lonlat, "txPlace", { value: name });
    Object.defineProperty(lonlat, "txKind", { value: kind });
    return lonlat;
  }

  function ambiguity(kind, name) {
    var g = gaz(), a = g && g.ambiguous && g.ambiguous[kind] && g.ambiguous[kind][name];
    return a ? new Error("TXGeo: " + name + " names more than one Texas place; name one of " +
                         a.join(", ")) : null;
  }

  function feature(geo) {
    if (geo && geo.type === "FeatureCollection") return geo;
    if (geo && geo.type === "Feature") return geo;
    return { type: "Feature", geometry: geo };
  }

  /* Canonical Texas projection, fitted to whatever `geo` is inside `extent`
   * = [[x0,y0],[x1,y1]]. Pass the STATE outline, not a county, or see the trap
   * in the header. The projection behaves exactly like the d3 one it wraps, and
   * also records each gazetteer place it projects, for the map check. */
  function texasProjection(geo, extent) {
    if (typeof d3 === "undefined") throw new Error("TXGeo requires d3");
    var ext = extent || [[0, 0], [1080, 1350]];
    var raw = d3.geoConicEqualArea()
      .parallels(FIT.parallels)
      .rotate([FIT.lon0, 0])
      .center([0, FIT.lat0])
      .fitExtent(ext, feature(geo));
    return recorded(raw, ext);
  }

  function recorded(raw, extent) {
    var id = drawn.projections.length;
    function p(point) {
      var xy = raw(point);
      if (point && point.txPlace && drawn.marks.length < MAX_MARKS) {
        drawn.marks.push({ proj: id, name: point.txPlace, kind: point.txKind,
                           lonlat: [point[0], point[1]], xy: xy ? [xy[0], xy[1]] : null });
      }
      return xy;
    }
    Object.keys(raw).forEach(function (k) {
      if (typeof raw[k] !== "function") return;
      p[k] = function () {
        var r = raw[k].apply(raw, arguments);
        return r === raw ? p : r;
      };
    });
    p.txRaw = raw;
    drawn.projections.push({ id: id, extent: [[extent[0][0], extent[0][1]], [extent[1][0], extent[1][1]]],
                             proj: p });
    return p;
  }

  /* Zoom an already fitted projection so `lonlat` lands at screen `targetXY`
   * at `zoom` times the full-state scale. Mutates and returns `proj`. */
  function zoomTo(proj, geo, lonlat, targetXY, zoom) {
    if (!proj) proj = texasProjection(geo, [[0, 0], [1080, 1350]]);
    proj.scale(proj.scale() * (zoom || 1));
    var s = (proj.txRaw || proj)(lonlat);   // the raw one, so a zoom target is not recorded as a mark
    var t = proj.translate();
    proj.translate([t[0] + (targetXY[0] - s[0]), t[1] + (targetXY[1] - s[1])]);
    return proj;
  }

  /* The 254 counties as a FeatureCollection, from the committed TopoJSON. */
  function counties(topo) {
    if (typeof topojson === "undefined") throw new Error("TXGeo.counties requires topojson");
    var key = Object.keys(topo.objects)[0];
    return topojson.feature(topo, topo.objects[key]);
  }

  /* The state outline, merged from the county mesh. One polygon, no interior
   * borders, which is what a hero map wants behind everything else. */
  function outline(topo) {
    if (typeof topojson === "undefined") throw new Error("TXGeo.outline requires topojson");
    var key = Object.keys(topo.objects)[0];
    var o = topo.objects[key];
    return topojson.merge(topo, o.geometries || [o]);
  }

  /* Interior borders only, as a single mesh path. Drawing these as one path
   * rather than 254 strokes means a shared border is stroked once instead of
   * twice, which is the difference between a clean hairline and a doubled one. */
  function borders(topo) {
    if (typeof topojson === "undefined") throw new Error("TXGeo.borders requires topojson");
    var key = Object.keys(topo.objects)[0];
    return topojson.mesh(topo, topo.objects[key], function (a, b) { return a !== b; });
  }

  /* A town, by name, as [lon, lat] from the gazetteer. Throws on a name USGS does not hold in
   * Texas and on a name it holds twice, because both are how a town lands in the wrong place. */
  function place(name) {
    var g = gaz();
    if (g) {
      var row = g.places[name];
      if (row) return tag([row[0], row[1]], name, "place");
      var amb = ambiguity("places", name);
      if (amb) throw amb;
      throw new Error("TXGeo.place: " + name + " is not a Texas place in the gazetteer " +
                      "(assets/geo/tx-gazetteer.json); check the spelling with " +
                      "scripts/shared/gazetteer.py lookup");
    }
    var p = PLACES[name];
    if (!p) throw new Error("TXGeo.place: unknown place " + name + "; load " +
                            "@@ASSETS@@/js/txgazetteer.js before txgeo.js for every Texas town");
    return tag(p.slice(), name, "place");
  }

  function needGaz(what) {
    var g = gaz();
    if (!g) throw new Error("TXGeo." + what + " needs @@ASSETS@@/js/txgazetteer.js loaded before txgeo.js");
    return g;
  }

  /* A lake or reservoir, by name, as [lon, lat]. */
  function lake(name) {
    var row = needGaz("lake").lakes[name];
    if (row) return tag([row[0], row[1]], name, "lake");
    throw ambiguity("lakes", name) ||
      new Error("TXGeo.lake: " + name + " is not a Texas lake or reservoir in the gazetteer");
  }

  /* A river, by name, as a GeoJSON feature to draw with d3.geoPath. Never draw a river freehand. */
  function river(name) {
    var r = needGaz("river").rivers[name];
    if (!r) throw new Error("TXGeo.river: " + name + " has no line in the gazetteer");
    return { type: "Feature", properties: { name: name },
             geometry: { type: "MultiLineString", coordinates: r.line } };
  }

  /* A point ON a river, for its label: the vertex nearest `near` (a place name or [lon, lat]),
   * or the middle of its longest part. */
  function riverPoint(name, near) {
    var r = needGaz("river").rivers[name];
    if (!r) throw new Error("TXGeo.riverPoint: " + name + " has no line in the gazetteer");
    var best = r.line[0][Math.floor(r.line[0].length / 2)];
    if (near) {
      var n = typeof near === "string" ? place(near) : near, d = Infinity;
      r.line.forEach(function (part) {
        part.forEach(function (v) {
          var dd = (v[0] - n[0]) * (v[0] - n[0]) + (v[1] - n[1]) * (v[1] - n[1]);
          if (dd < d) { d = dd; best = v; }
        });
      });
    }
    return tag([best[0], best[1]], name, "river");
  }

  /* Where a named place, lake or river point lands on `proj`: the one way a label gets its
   * position. `opts.kind` forces place, lake or river; `opts.near` picks the river point. */
  function mark(proj, name, opts) {
    opts = opts || {};
    var g = gaz(), kind = opts.kind;
    if (!kind) {
      kind = (g && g.rivers[name]) ? "river" : (g && g.lakes[name] && !g.places[name]) ? "lake" : "place";
    }
    var ll = kind === "river" ? riverPoint(name, opts.near) : kind === "lake" ? lake(name) : place(name);
    return proj(ll);
  }

  /* A route through named stops, as screen points in order. The line between them is the
   * drawing's own; the stops are the gazetteer's. */
  function route(proj, names) {
    return names.map(function (n) { return proj(place(n)); });
  }

  global.TXGeo = {
    texasProjection: texasProjection,
    zoomTo: zoomTo,
    counties: counties,
    outline: outline,
    borders: borders,
    place: place,
    lake: lake,
    river: river,
    riverPoint: riverPoint,
    mark: mark,
    route: route,
    drawn: drawn,
    PLACES: PLACES,
    FIT: FIT
  };
})(typeof window !== "undefined" ? window : globalThis);
