/* txgeo.mjs — the slide cartography helper, tested where it actually runs.
 *
 * WHY THIS EXISTS. The Python map builder for the website has its own orientation test, and it
 * has it because the first Texas map rendered UPSIDE DOWN: Albers y grows northward and SVG y
 * grows downward, and nothing in either library objects. The slide engine reaches the same
 * geometry through a different path, d3 in a browser rather than Python, so it can be wrong in
 * exactly the same way while the Python test stays green.
 *
 * A map that is flipped, mirrored or mis-fitted does not throw. It renders, it looks like a
 * map, and it is wrong. Only an assertion about where a known place lands can catch it, so
 * that is what this does: Amarillo must sit above Laredo and El Paso must sit left of Houston.
 *
 *     node tests/txgeo.mjs
 */
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);

// The libraries are UMD builds. In a browser they attach to window; under Node they take the
// CommonJS branch, so the globals a slide would rely on are bound here by hand.
global.window = global;
global.d3 = require("../assets/js/d3.v7.min.js");
global.topojson = require("../assets/js/topojson-client.min.js");
require("../assets/js/txgeo.js");

const topo = require("../assets/geo/tx-counties.topo.json");

let failures = 0;
const check = (label, cond, extra = "") => {
  console.log(`  ${cond ? "ok  " : "FAIL"}  ${label}${cond ? "" : "  " + extra}`);
  if (!cond) failures++;
};

const state = TXGeo.outline(topo);
const counties = TXGeo.counties(topo);

check("all 254 counties come through the topology", counties.features.length === 254,
      String(counties.features.length));
check("the outline merges to one shape, not 254", state.type === "MultiPolygon" ||
      state.type === "Polygon", state.type);
check("interior borders come back as a single mesh, so shared edges stroke once",
      TXGeo.borders(topo).type === "MultiLineString");

const EXT = [[80, 250], [1000, 1160]];
const proj = TXGeo.texasProjection(state, EXT);
const path = d3.geoPath(proj);
const b = path.bounds(state);
const w = b[1][0] - b[0][0], h = b[1][1] - b[0][1];

check("the fit stays inside the extent it was given",
      b[0][0] >= 79.9 && b[0][1] >= 249.9 && b[1][0] <= 1000.1 && b[1][1] <= 1160.1,
      JSON.stringify(b));
check("...and fills it on the constraining axis rather than floating in the middle",
      Math.abs(w - 920) < 0.5 || Math.abs(h - 910) < 0.5, `w=${w.toFixed(1)} h=${h.toFixed(1)}`);

// THE ORIENTATION CHECK. This is the whole reason the file exists.
const amarillo = proj(TXGeo.place("Amarillo"));
const laredo = proj(TXGeo.place("Laredo"));
const elPaso = proj(TXGeo.place("El Paso"));
const houston = proj(TXGeo.place("Houston"));

check("north renders above south, so the map is not upside down",
      amarillo[1] < laredo[1], `Amarillo y=${amarillo[1].toFixed(1)} Laredo y=${laredo[1].toFixed(1)}`);
check("west renders left of east, so the map is not mirrored",
      elPaso[0] < houston[0], `El Paso x=${elPaso[0].toFixed(1)} Houston x=${houston[0].toFixed(1)}`);
check("every anchor lands inside the frame it was fitted to",
      Object.keys(TXGeo.PLACES).every(k => {
        const p = proj(TXGeo.place(k));
        return p[0] > 60 && p[0] < 1020 && p[1] > 230 && p[1] < 1180;
      }),
      Object.keys(TXGeo.PLACES).filter(k => {
        const p = proj(TXGeo.place(k));
        return !(p[0] > 60 && p[0] < 1020 && p[1] > 230 && p[1] < 1180);
      }).join(", "));

// THE TRAP THE HEADER WARNS ABOUT, asserted rather than only described.
const full = TXGeo.texasProjection(state, [[0, 0], [1080, 1350]]);
const zoomed = TXGeo.zoomTo(full, state, TXGeo.place("Abilene"), [780, 470], 6);
const landed = zoomed(TXGeo.place("Abilene"));
check("zoomTo lands the target exactly where it was asked to",
      Math.abs(landed[0] - 780) < 0.5 && Math.abs(landed[1] - 470) < 0.5,
      JSON.stringify(landed.map(v => +v.toFixed(1))));
check("...and zooming actually scales rather than only panning",
      zoomed.scale() > TXGeo.texasProjection(state, [[0, 0], [1080, 1350]]).scale() * 5.9);

check("the projection agrees with the website's, so a slide and the site place things alike",
      TXGeo.FIT.parallels[0] === 27.6 && TXGeo.FIT.parallels[1] === 35.0 &&
      TXGeo.FIT.lon0 === 99.9 && TXGeo.FIT.lat0 === 31.2,
      JSON.stringify(TXGeo.FIT));

let threw = false;
try { TXGeo.place("Nome"); } catch { threw = true; }
check("an unknown place throws rather than returning a silent wrong point", threw);

// EVERY PLACE FROM THE GAZETTEER (owner, December 9th, 2026: "it needs to be geographically
// correct"). The anchors above are typed in txgeo.js; from here on the USGS gazetteer is loaded the
// way a slide loads it, and the helper is held to it.
require("../assets/js/txgazetteer.js");
const G = globalThis.TX_GAZETTEER;
check("the gazetteer loads as a browser global", G && Object.keys(G.places).length > 5000,
      G ? Object.keys(G.places).length : "missing");
check("every typed anchor is the gazetteer's own point",
      Object.entries(TXGeo.PLACES).every(([n, p]) => G.places[n] &&
        Math.abs(G.places[n][0] - p[0]) < 1e-4 && Math.abs(G.places[n][1] - p[1]) < 1e-4),
      Object.keys(TXGeo.PLACES).filter(n => !G.places[n] ||
        Math.abs(G.places[n][0] - TXGeo.PLACES[n][0]) > 1e-4).join(", "));
const sil = TXGeo.place("Silverton");
check("a town outside the anchors comes from USGS by name",
      Math.abs(sil[0] - G.places.Silverton[0]) < 1e-9 && sil.txPlace === "Silverton", JSON.stringify(sil));
let unknown = "";
try { TXGeo.place("Atlantis"); } catch (e) { unknown = String(e.message); }
check("a name USGS does not hold in Texas throws and says where to check", /not a Texas place/.test(unknown), unknown);
const twice = Object.keys(G.ambiguous.places)[0];
let amb = "";
try { TXGeo.place(twice); } catch (e) { amb = String(e.message); }
check("a name held twice throws until the county is named", /more than one/.test(amb) && /County/.test(amb), amb);

const before = TXGeo.drawn.marks.length;
const P = TXGeo.texasProjection(state, EXT);
check("the recording projection is the d3 projection it wraps",
      P.scale() === P.txRaw.scale() && d3.geoPath(P)(state) === d3.geoPath(P.txRaw)(state) &&
      P.fitExtent(EXT, state) === P);
const mid = TXGeo.mark(P, "Midland");
const rec = TXGeo.drawn.marks[TXGeo.drawn.marks.length - 1];
check("a marked town is recorded with the gazetteer's point and where it landed",
      rec.name === "Midland" && rec.lonlat[0] === G.places.Midland[0] &&
      Math.abs(rec.xy[0] - mid[0]) < 1e-9 && TXGeo.drawn.marks.length === before + 1, JSON.stringify(rec));
const stops = TXGeo.route(P, ["Midland", "Odessa"]);
check("a route's stops are projected from the gazetteer, west to east", stops.length === 2 && stops[1][0] < stops[0][0],
      JSON.stringify(stops));
const lt = TXGeo.mark(P, "Lake Travis");
check("a lake comes from the gazetteer", TXGeo.drawn.marks.some(m => m.name === "Lake Travis" && m.kind === "lake")
      && lt[0] > 0, JSON.stringify(lt));
const brazos = TXGeo.river("Brazos River");
check("a river is drawn from its line, never freehand", brazos.geometry.type === "MultiLineString" &&
      d3.geoPath(P)(brazos).length > 100);
const onRiver = TXGeo.riverPoint("Brazos River", "Waco");
const waco = TXGeo.place("Waco");
check("a river label point near Waco is on the Brazos, within a few km of town",
      d3.geoDistance(onRiver, waco) * 6371 < 8, (d3.geoDistance(onRiver, waco) * 6371).toFixed(1) + " km");
const n0 = TXGeo.drawn.marks.length;
TXGeo.zoomTo(P, state, TXGeo.place("Abilene"), [540, 600], 4);
check("a zoom target is not recorded as a drawn place", TXGeo.drawn.marks.length === n0);
check("every projection is registered with the extent it was fitted to",
      TXGeo.drawn.projections.length >= 2 && TXGeo.drawn.projections.every(p => p.extent && p.proj));


// THE PARTS (2026-12-29): counties, regions, fits, the locator, pins and world space.
const all = [].concat(...Object.values(TXGeo.REGIONS));
const names = counties.features.map(f => f.properties.name);
check("every one of the 254 counties is in exactly one land region",
      all.length === 254 && new Set(all).size === 254 && names.every(n => all.includes(n)),
      `listed ${all.length}, distinct ${new Set(all).size}, missing ${names.filter(n => !all.includes(n)).join(", ")}`);
const cbsa = require("../assets/geo/tx-cbsa-2023.json");
const metroBad = Object.entries(TXGeo.METROS).filter(([k, m]) => {
  const a = cbsa.areas.find(x => x.kind === "cbsa" && x.code === m.cbsa);
  return !a || a.counties.slice().sort().join("|") !== m.counties.slice().sort().join("|");
}).map(([k]) => k);
check("every metro is its OMB 2023 statistical area, county for county", metroBad.length === 0, metroBad.join(", "));
const expect = { Abilene: "rolling_plains", Georgetown: "blackland", Barry: "blackland", "Corpus Christi": "gulf_coast",
  Amarillo: "panhandle", "El Paso": "west_texas", Lufkin: "piney_woods", Kerrville: "hill_country", Laredo: "south_texas",
  Stephenville: "cross_timbers", Bryan: "post_oak", Midland: "west_texas", Lubbock: "panhandle", Tyler: "piney_woods" };
const wrongRegion = Object.entries(expect).filter(([n, r]) => TXGeo.region(n).land !== r)
  .map(([n, r]) => `${n} ${TXGeo.region(n).land} (want ${r})`);
check("known towns fall in the region they are in", wrongRegion.length === 0, wrongRegion.join("; "));
check("a metro edge comes with its county", TXGeo.region("Houston").metro === "houston" &&
      TXGeo.region("Georgetown").metro === "austin" && TXGeo.region("Fort Worth").metro === "dfw" &&
      TXGeo.region("Barry").metro === null, JSON.stringify(TXGeo.region("Houston")));
check("Barry is in Navarro County, by the gazetteer", TXGeo.countyOf("Barry") === "Navarro");
check("a bare county name that is also a hamlet elsewhere means the county",
      TXGeo.region("Travis").county === "Travis" && TXGeo.region("Travis County").county === "Travis");
check("...and an incorporated town with a county's name means the town", TXGeo.region("Houston").county === "Harris");
const nav = TXGeo.county(counties, "Navarro County");
check("a county comes by name, with or without the word County",
      TXGeo.county(topo, "Navarro").properties.name === "Navarro" && d3.geoContains(nav, TXGeo.place("Barry")));
let badCounty = "";
try { TXGeo.county(counties, "Navaro"); } catch (e) { badCounty = e.message; }
check("a county that does not exist throws", /not one of the 254/.test(badCounty), badCounty);
const PANEL = [[80, 300], [1000, 1100]];
const fit = TXGeo.fitTo(state, [nav], PANEL, { pad: 0.08 });
const fb = d3.geoPath(fit).bounds(nav);
const cx = (fb[0][0] + fb[1][0]) / 2, cy = (fb[0][1] + fb[1][1]) / 2;
check("fitTo centres the focus on the panel and fills it to the pad on one axis",
      Math.abs(cx - 540) < 0.5 && Math.abs(cy - 700) < 0.5 &&
      (Math.abs((fb[1][0] - fb[0][0]) - 920 * 0.84) < 0.5 || Math.abs((fb[1][1] - fb[0][1]) - 800 * 0.84) < 0.5),
      JSON.stringify(fb.map(p => p.map(v => +v.toFixed(1)))));
const barry = fit(TXGeo.place("Barry"));
check("...and a town in the focus county lands inside the panel", barry[0] > 80 && barry[0] < 1000 && barry[1] > 300 && barry[1] < 1100,
      JSON.stringify(barry));
check("...through the whole state's fit, so the conic trap cannot bite", fit.txZoom > 10 && fit.txZoom < 40, String(fit.txZoom));
const inset = TXGeo.locator(topo, { extent: [[760, 90], [1020, 330]], focus: ["Barry", "Travis County"] });
check("a locator fits the whole state in its box and holds the focus counties and pinned towns",
      inset.focus.length === 2 && inset.focus[0].properties.name === "Navarro" && inset.places.length === 1 &&
      inset.places[0].xy[0] > 760 && inset.places[0].xy[0] < 1020, JSON.stringify(inset.places));
const npin0 = TXGeo.drawn.pins.length;
const P2 = TXGeo.texasProjection(state, EXT);
const at = TXGeo.pin(P2, "Abilene");
TXGeo.pin(P2, "Georgetown", P2(TXGeo.place("Georgetown")));
check("a pin drawn at its own point passes", TXGeo.pinProblems().length === 0 && TXGeo.drawn.pins.length === npin0 + 2,
      TXGeo.pinProblems().join("; "));
TXGeo.pin(P2, "Amarillo", at);                                   // Amarillo drawn where Abilene is
const pp = TXGeo.pinProblems();
check("a town drawn at another town's point is refused, with the distance in miles",
      pp.length === 1 && /MISPLACED PIN: Amarillo/.test(pp[0]) && /miles/.test(pp[0]), pp.join("; "));
let threwPins = false;
try { TXGeo.assertPins(); } catch { threwPins = true; }
check("...and assertPins throws on it", threwPins);
TXGeo.drawn.pins.pop();
const PW = TXGeo.texasProjection(state, [[-500, -500], [500, 500]]);
const Wd = TXGeo.world(PW, { origin: nav, unit: 1 / 100 });
const [bx, bz] = Wd.at("Barry"), [ax, az] = Wd.at("Amarillo"), [cx2, cz2] = Wd.at("Corpus Christi");
check("world space runs x east and z south", ax < bx && az < bz && cz2 > bz && cx2 < bx + 3,
      JSON.stringify({ bx, bz, ax, az }));
const rings = Wd.rings(nav);
check("a county's rings come back in world units around the origin", rings.length >= 1 && rings[0][0].length > 10 &&
      rings[0][0].every(([x, z]) => Math.abs(x) < 1 && Math.abs(z) < 1), String(rings[0] && rings[0][0].length));
Wd.pin("Barry", bx, bz);
check("an object standing on its town passes the world pin check", TXGeo.pinProblems().length === 0, TXGeo.pinProblems().join("; "));
Wd.pin("Corpus Christi", bx + 0.3, bz);
check("an object 30 plan px off its town is refused in world space too",
      TXGeo.pinProblems().some(x => /Corpus Christi/.test(x)), TXGeo.pinProblems().join("; "));
TXGeo.drawn.pins.length = npin0;

console.log(failures ? `\ntxgeo: ${failures} FAILED` : "\ntxgeo: all passed");
process.exit(failures ? 1 : 0);
