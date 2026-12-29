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
 *
 * THE PARTS EVERY NIGHT USED TO WRITE AGAIN (2026-12-29). Each deck's artists rebuilt the same map
 * code in their own chassis: find a county by name, fit a few counties to a panel without the
 * conic trap, carry the plan into three.js world units, extrude county rings, check a town falls
 * in its county. They are here now, as parts, never a scene:
 *
 *   const nav  = TXGeo.county(counties, "Navarro");          // "Navarro County" works too; throws if unknown
 *   TXGeo.countyOf("Barry");                                  // "Navarro", the gazetteer's own county
 *   TXGeo.region("Barry");                                    // { county, land: "blackland", metro: null }
 *   const z = TXGeo.fitTo(state, [nav], [[80, 300], [1000, 1100]], { pad: 0.08 });   // focus fills the panel
 *   const inset = TXGeo.locator(topo, { extent: [[760, 90], [1020, 330]], focus: ["Navarro"] });
 *   //   inset.proj (the whole state in the inset box), inset.state, inset.borders, inset.focus
 *   TXGeo.pin(proj, "Barry", [x, y]);                         // records WHERE THE SLIDE DREW the town
 *   const Wd = TXGeo.world(proj, { origin: nav, unit: 1 / 100 });   // plan px to world units, origin a feature or place
 *   const [wx, wz] = Wd.at("Barry");                          // +x east, +z south, y up
 *   Wd.rings(nav);                                            // polygons of [x, z] rings to extrude
 *   Wd.pin("Barry", tower.position.x, tower.position.z);      // records where the object STANDS
 *   TXGeo.assertPins();                                       // throws on a town off its real point
 *
 * A PIN IS THE TOWN AS DRAWN, which a label check cannot see: a dot, a column, a beacon, a glass
 * slide standing on a county. Every pin is held to the gazetteer twice: TXGeo.assertPins() in the
 * page, so the artist sees it before the render, and scripts/shared/map_check.py on every frame,
 * which reprojects the gazetteer's point through the page's own projection and refuses a pin more
 * than PIN_PX (screen) or PIN_MILES (world) from it. A world-space map with pins is measured, not
 * held by provenance only.
 *
 * REGIONS. Every one of the 254 counties belongs to one land region, after the Gould ecoregions
 * TPWD maps (High Plains, Rolling Plains, Trans-Pecos, Edwards Plateau, Cross Timbers, Blackland
 * Prairie, Post Oak Savannah, Piney Woods, Gulf Prairies and Marshes, South Texas Plains), each
 * county given the region most of it lies in, the Permian counties counted with the desert they
 * look like. METROS are the 2023 OMB metropolitan statistical areas (assets/geo/tx-cbsa-2023.json,
 * tests/txgeo.mjs holds them to it). assets/js/txregion.js dresses a frame from these.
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
  var drawn = { projections: [], marks: [], pins: [] };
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
    p.txId = id;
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


  /* ---- counties, regions, fits, pins and world space (2026-12-29) ------------------------- */

  /* Land regions, county by county. Keys are the names assets/js/txregion.js dresses. */
  var REGIONS = {
    panhandle: ["Dallam", "Sherman", "Hansford", "Ochiltree", "Lipscomb", "Hartley", "Moore", "Hutchinson",
      "Roberts", "Hemphill", "Oldham", "Potter", "Carson", "Gray", "Wheeler", "Deaf Smith", "Randall",
      "Armstrong", "Donley", "Collingsworth", "Parmer", "Castro", "Swisher", "Briscoe", "Bailey", "Lamb",
      "Hale", "Floyd", "Cochran", "Hockley", "Lubbock", "Crosby", "Yoakum", "Terry", "Lynn", "Garza",
      "Gaines", "Dawson"],
    rolling_plains: ["Hall", "Childress", "Hardeman", "Cottle", "Wilbarger", "Foard", "Motley", "Wichita",
      "Clay", "Archer", "Baylor", "King", "Knox", "Dickens", "Kent", "Stonewall", "Haskell", "Throckmorton",
      "Scurry", "Fisher", "Jones", "Shackelford", "Mitchell", "Nolan", "Taylor", "Callahan", "Coke",
      "Runnels", "Tom Green", "Borden", "Sterling", "Coleman", "Concho"],
    west_texas: ["El Paso", "Hudspeth", "Culberson", "Jeff Davis", "Presidio", "Brewster", "Terrell", "Pecos",
      "Reeves", "Loving", "Winkler", "Ward", "Crane", "Ector", "Midland", "Andrews", "Martin", "Howard",
      "Glasscock", "Upton", "Reagan", "Val Verde"],
    hill_country: ["Irion", "Schleicher", "Sutton", "Crockett", "Menard", "Kimble", "Mason", "McCulloch",
      "Llano", "Gillespie", "Kerr", "Real", "Edwards", "Bandera", "Kendall", "Blanco", "Burnet", "San Saba",
      "Lampasas", "Hays", "Comal", "Travis"],
    cross_timbers: ["Montague", "Cooke", "Jack", "Wise", "Denton", "Young", "Palo Pinto", "Parker", "Tarrant",
      "Stephens", "Eastland", "Erath", "Hood", "Somervell", "Johnson", "Comanche", "Brown", "Hamilton",
      "Mills", "Bosque", "Coryell"],
    blackland: ["Grayson", "Fannin", "Lamar", "Delta", "Collin", "Hunt", "Rockwall", "Dallas", "Kaufman",
      "Ellis", "Navarro", "Hill", "McLennan", "Falls", "Limestone", "Bell", "Williamson", "Milam",
      "Caldwell", "Guadalupe", "Bexar"],
    post_oak: ["Red River", "Hopkins", "Rains", "Van Zandt", "Henderson", "Anderson", "Freestone", "Leon",
      "Robertson", "Madison", "Brazos", "Burleson", "Grimes", "Washington", "Lee", "Bastrop", "Fayette",
      "Austin", "Colorado", "Lavaca", "Gonzales", "DeWitt", "Wilson"],
    piney_woods: ["Bowie", "Cass", "Morris", "Titus", "Franklin", "Camp", "Marion", "Upshur", "Wood",
      "Harrison", "Gregg", "Smith", "Rusk", "Panola", "Cherokee", "Nacogdoches", "Shelby", "San Augustine",
      "Sabine", "Angelina", "Houston", "Trinity", "Polk", "Tyler", "Jasper", "Newton", "Walker",
      "San Jacinto", "Montgomery", "Hardin", "Liberty"],
    gulf_coast: ["Orange", "Jefferson", "Chambers", "Harris", "Galveston", "Brazoria", "Fort Bend", "Waller",
      "Wharton", "Matagorda", "Jackson", "Calhoun", "Victoria", "Goliad", "Refugio", "Aransas",
      "San Patricio", "Nueces", "Kleberg", "Kenedy", "Willacy", "Cameron"],
    south_texas: ["Maverick", "Kinney", "Uvalde", "Medina", "Zavala", "Frio", "Atascosa", "Dimmit",
      "La Salle", "McMullen", "Live Oak", "Karnes", "Bee", "Webb", "Duval", "Jim Wells", "Zapata",
      "Jim Hogg", "Brooks", "Starr", "Hidalgo"]
  };

  /* Metro edges: the OMB 2023 metropolitan statistical areas, by CBSA code, as their counties. */
  var METROS = {
    dfw: { cbsa: "19100", city: "dallas", counties: ["Collin", "Dallas", "Denton", "Ellis", "Hunt", "Johnson",
      "Kaufman", "Parker", "Rockwall", "Tarrant", "Wise"] },
    houston: { cbsa: "26420", city: "houston", counties: ["Austin", "Brazoria", "Chambers", "Fort Bend",
      "Galveston", "Harris", "Liberty", "Montgomery", "San Jacinto", "Waller"] },
    austin: { cbsa: "12420", city: "austin", counties: ["Bastrop", "Caldwell", "Hays", "Travis", "Williamson"] },
    san_antonio: { cbsa: "41700", city: "san_antonio", counties: ["Atascosa", "Bandera", "Bexar", "Comal",
      "Guadalupe", "Kendall", "Medina", "Wilson"] }
  };

  var LAND_OF = {}, METRO_OF = {};
  Object.keys(REGIONS).forEach(function (r) { REGIONS[r].forEach(function (c) { LAND_OF[c] = r; }); });
  Object.keys(METROS).forEach(function (m) { METROS[m].counties.forEach(function (c) { METRO_OF[c] = m; }); });

  function countyName(name) {
    var n = String(name || "").replace(/\s+County$/i, "").trim();
    if (!LAND_OF[n]) throw new Error("TXGeo: " + name + " is not one of the 254 Texas counties");
    return n;
  }

  function featuresOf(geo) {
    if (geo && geo.type === "Topology") return counties(geo).features;
    if (geo && geo.type === "FeatureCollection") return geo.features;
    if (Array.isArray(geo)) return geo;
    throw new Error("TXGeo.county needs the county topology or TXGeo.counties(topo)");
  }

  /* One county's feature by name ("Navarro" or "Navarro County"). Throws on a name that is not one
   * of the 254, or that the topology does not hold exactly once. */
  function county(geo, name) {
    var n = countyName(name);
    var hits = featuresOf(geo).filter(function (f) { return f.properties && f.properties.name === n; });
    if (hits.length !== 1) throw new Error("TXGeo.county: " + n + " found " + hits.length + " times in the topology");
    return hits[0];
  }

  /* The county a gazetteer place lies in, as USGS records it ("Barry" -> "Navarro"). */
  function countyOf(name) {
    var g = needGaz("countyOf"), row = g.places[name] || (g.lakes[name] && !g.places[name] ? g.lakes[name] : null);
    if (!row) { place(name); }                     // throws the place error, ambiguity included
    return row[2];
  }

  /* The region a place or county is in: { county, land, metro }. `name` is a gazetteer place or a
   * county ("Navarro County", or a bare county name that is not also a place). */
  function region(name) {
    var c = resolve(name, "region").county;
    return { county: c, land: LAND_OF[c], metro: METRO_OF[c] || null };
  }

  /* A name as a county and, when it is a place, the place. "Navarro County" is the county. A bare
   * name that is only a place gives its county; one that is only a county is the county. A bare name
   * that is both takes the INCORPORATED town when there is one ("Houston" is the city, in Harris), and
   * otherwise the county ("Travis" is Travis County, not the hamlet in Falls County). */
  function resolve(name, what) {
    var n = String(name || ""), g = gaz();
    if (/\s+County$/i.test(n)) return { county: countyName(n), place: null };
    if (!g) throw new Error("TXGeo." + what + " needs @@ASSETS@@/js/txgazetteer.js loaded, or a name ending in County");
    var row = g.places[n], isCounty = !!LAND_OF[n];
    if (isCounty && !(row && row[4] === 1)) return { county: n, place: null };
    return { county: countyOf(n), place: n };
  }

  /* A projection of the WHOLE STATE (so the conic trap cannot bite), zoomed and moved so `features`
   * (one or many counties, any GeoJSON) fill `extent` = [[x0,y0],[x1,y1]], centred, with `pad` as a
   * share of the extent left clear on the constraining axis. Exact, because zoom and translate are
   * affine on a fitted projection. Draw land as stroke only above a zoom of about 2 (header). */
  function fitTo(stateGeo, features, extent, opts) {
    opts = opts || {};
    var ext = extent || [[0, 0], [1080, 1350]], pad = opts.pad != null ? opts.pad : 0.06;
    var fc = { type: "FeatureCollection", features: (Array.isArray(features) ? features : [features]).map(feature) };
    var proj = texasProjection(stateGeo, ext), path = d3.geoPath(proj.txRaw);
    var b = path.bounds(fc), bw = b[1][0] - b[0][0], bh = b[1][1] - b[0][1];
    var ew = ext[1][0] - ext[0][0], eh = ext[1][1] - ext[0][1];
    var z = Math.min(ew / Math.max(bw, 1e-9), eh / Math.max(bh, 1e-9)) * (1 - 2 * pad);
    if (opts.maxZoom) z = Math.min(z, opts.maxZoom);
    proj.scale(proj.scale() * z);
    var b2 = path.bounds(fc), t = proj.translate();
    proj.translate([t[0] + ((ext[0][0] + ext[1][0]) - (b2[0][0] + b2[1][0])) / 2,
                    t[1] + ((ext[0][1] + ext[1][1]) - (b2[0][1] + b2[1][1])) / 2]);
    proj.txZoom = z;
    return proj;
  }

  /* A locator inset: the whole state fitted into `extent`, with the counties or places it points
   * at. opts.focus is a list of county names ("Navarro County") or gazetteer places (their county
   * is the focus). Returns parts, never a drawing: { proj, state, counties, borders, focus, places }
   * where places holds { name, xy } for every place named in focus, each pinned. */
  function locator(topo, opts) {
    opts = opts || {};
    var st = outline(topo), all = counties(topo), proj = texasProjection(st, opts.extent || [[760, 90], [1020, 330]]);
    var focus = [], places = [], seen = {};
    (opts.focus || []).forEach(function (n) {
      var r = resolve(n, "locator");
      if (!seen[r.county]) { seen[r.county] = 1; focus.push(county(all, r.county)); }
      if (r.place) places.push({ name: n, xy: pin(proj, n) });
    });
    return { proj: proj, state: st, counties: all, borders: borders(topo), focus: focus, places: places };
  }

  function projId(proj) {
    if (!proj || proj.txId == null) throw new Error("TXGeo.pin needs a projection from TXGeo.texasProjection");
    return proj.txId;
  }

  function lonlatOf(name, kind) {
    return kind === "lake" ? lake(name) : place(name);
  }

  /* Record where the slide DREW a place: `at` = [x, y] on screen, as the dot or object was placed.
   * Without `at`, the place's own projected point is recorded and returned, so a pin drawn there is
   * right by construction. opts.kind "lake" for a lake. Returns the projected point. */
  function pin(proj, name, at, opts) {
    opts = opts || {};
    var id = projId(proj), ll = lonlatOf(name, opts.kind), xy = (proj.txRaw || proj)(ll);
    var drawnAt = at ? [+at[0], +at[1]] : [xy[0], xy[1]];
    drawn.pins.push({ proj: id, name: name, kind: opts.kind || "place", lonlat: [ll[0], ll[1]], xy: drawnAt });
    return xy;
  }

  /* Plan pixels to three.js world units: x east, z south (y up, so a model's +z front faces south
   * and north is -z). origin is [px, py], a place name, or a feature (its plan centroid). */
  function world(proj, opts) {
    opts = opts || {};
    var id = projId(proj), raw = proj.txRaw || proj, U = opts.unit || 1 / 100, o = opts.origin;
    var O;
    if (Array.isArray(o)) O = [o[0], o[1]];
    else if (typeof o === "string") O = raw(lonlatOf(o));            // a gazetteer place; a county is passed as its feature
    else if (o && o.type) O = d3.geoPath(raw).centroid(o);
    else O = [0, 0];
    function xz(p) { return [(p[0] - O[0]) * U, (p[1] - O[1]) * U]; }
    var frame = { origin: [O[0], O[1]], unit: U };
    return {
      origin: frame.origin, unit: U, proj: proj,
      /* [x, z] of a lon/lat, never typed: pass TXGeo.place(...) or a geometry vertex */
      ll: function (lonlat) { return xz(raw(lonlat)); },
      /* [x, z] of a gazetteer place, by name */
      at: function (name, kind) { return xz(raw(lonlatOf(name, kind))); },
      /* a feature's polygons as arrays of rings of [x, z], outer ring first */
      rings: function (f) {
        var g = f.geometry || f, polys = g.type === "Polygon" ? [g.coordinates] : g.type === "MultiPolygon" ? g.coordinates : [];
        return polys.map(function (poly) { return poly.map(function (r) { return r.map(function (ll) { return xz(raw(ll)); }); }); });
      },
      /* record where an object STANDS in world space, for the pin check */
      pin: function (name, x, z, kind) {
        var ll = lonlatOf(name, kind);
        drawn.pins.push({ proj: id, name: name, kind: kind || "place", lonlat: [ll[0], ll[1]],
                          world: [+x, +z], frame: frame });
        return xz(raw(ll));
      }
    };
  }

  /* How far each pin is from where its place really projects; the in-page half of the pin check
   * (scripts/shared/map_check.py is the other, with the same limits). Returns problem strings. */
  var PIN_PX = 6, PIN_MILES = 2;
  function pinProblems() {
    var out = [];
    drawn.pins.forEach(function (p) {
      var pr = drawn.projections[p.proj], raw = pr && (pr.proj.txRaw || pr.proj);
      if (!raw) { out.push(p.name + ": pinned on a projection TXGeo did not make"); return; }
      var ll = lonlatOf(p.name, p.kind), a = raw(ll), b = raw([ll[0], ll[1] + 1 / 69.05]);
      var ppm = Math.hypot(b[0] - a[0], b[1] - a[1]), d, allowed, miles;
      if (p.world) {
        var ex = (a[0] - p.frame.origin[0]) * p.frame.unit, ez = (a[1] - p.frame.origin[1]) * p.frame.unit;
        d = Math.hypot(p.world[0] - ex, p.world[1] - ez) / p.frame.unit; allowed = PIN_MILES * ppm;
      } else {
        d = Math.hypot(p.xy[0] - a[0], p.xy[1] - a[1]); allowed = PIN_PX;
      }
      miles = ppm ? d / ppm : 0;
      if (d > allowed) out.push("MISPLACED PIN: " + p.name + " is drawn " + d.toFixed(1) + " px (" + miles.toFixed(1) +
                                " miles) from where it is; the most allowed is " + allowed.toFixed(1) + " px");
    });
    return out;
  }
  function assertPins() {
    var pr = pinProblems();
    if (pr.length) throw new Error("TXGeo: " + pr.join("; "));
    return drawn.pins.length;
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
    county: county,
    countyOf: countyOf,
    region: region,
    fitTo: fitTo,
    locator: locator,
    pin: pin,
    world: world,
    pinProblems: pinProblems,
    assertPins: assertPins,
    drawn: drawn,
    REGIONS: REGIONS,
    METROS: METROS,
    PIN_PX: PIN_PX,
    PIN_MILES: PIN_MILES,
    PLACES: PLACES,
    FIT: FIT
  };
})(typeof window !== "undefined" ? window : globalThis);
