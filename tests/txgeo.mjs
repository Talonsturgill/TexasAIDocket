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

console.log(failures ? `\ntxgeo: ${failures} FAILED` : "\ntxgeo: all passed");
process.exit(failures ? 1 : 0);
