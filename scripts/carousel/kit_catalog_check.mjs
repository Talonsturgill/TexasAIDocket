#!/usr/bin/env node
/* kit_catalog_check.mjs: the support check for the kit's card_catalog (assets/js/kit/interior.js), the cabinet the
 * weekly machine pass of 2026-12-11 lifted from carousel no. 97's frame 9.
 *
 *   node scripts/carousel/kit_catalog_check.mjs              exit 0 when every check holds
 *   node scripts/carousel/kit_catalog_check.mjs --self-test  replays the defects it exists for and must see them fail
 *
 * WHY. No. 97 closed on an index card drawer pulled out of a cabinet its chassis built by hand, and the judges ranked
 * that frame the deck's first artwork defect in round 1 and again in round 3: "a flat chunky drawer front on legs with
 * no carcass", "a short drawer on posts". The integrity judge's last fix was "stand frame 9's cabinet on feet with
 * contact and mate the runners to the drawer". The chassis's drawer stood on two drop legs in front of the cabinet,
 * and its runners ran beside the drawer without touching it. The week's digest counted the themes on five decks of
 * five (a primitive model where a kit model belongs, no contact where things meet the ground).
 *
 * So, for every layout here (the default, a steel 5 x 4 catalog with a long drawer, the bottom row, a drawer pushed
 * home, every bay closed) and several seeds, this proves from the built geometry, with no measurement typed in:
 *   GROUND    the glides are the lowest thing and stand at y = 0, and the plinth sits on them with no air between
 *   CARRIED   nothing in front of the cabinet face reaches lower than the drawer's own bottom, so no leg props it
 *   MATED     each inner slide member lies against the drawer's side, no further off it than its own thickness,
 *             inside the drawer's length; each outer member lies inside the cabinet; the middle member overlaps both
 *   FLUSH     a drawer pushed home (pull 0) stands where the closed fronts stand, within their own seeded ajar range
 *   CUP       index_card_drawer's default still builds exactly one cup pull, which no. 97's shipped frame 9 finds
 *             and replaces, so the new `pull` option changed no shipped deck
 * The self-test plants each defect in a copy of the source: no. 97's drop legs, a slide moved off the drawer, a
 * plinth lifted off its glides, a drawer that ignores pull 0, and a default that lost its cup. Each must be reported.
 *
 * It runs in node with three.js and no browser: textures are stubbed, because the check is about where geometry is.
 * The render proof is examples/kit/build.py.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const THREE = await import(pathToFileURL(path.join(REPO, 'assets', 'js', 'three.module.min.js')).href);
const SRC_PATH = path.join(REPO, 'assets', 'js', 'kit', 'interior.js');
const EPS = 1e-6;   // float noise, not a tolerance: every comparison below is against the model's own geometry

const ctx = new Proxy({}, {
  get: (t, k) => k === 'createImageData' || k === 'getImageData' ? (...a) => ({ data: new Uint8ClampedArray(a[a.length - 2] * a[a.length - 1] * 4) })
    : k === 'measureText' ? () => ({ width: 1 })
    : k === 'createLinearGradient' || k === 'createRadialGradient' || k === 'createPattern' ? () => ({ addColorStop() {} })
    : () => {},
  set: () => true,
});
globalThis.document = { createElement: () => ({ width: 1, height: 1, getContext: () => ctx }) };

function rng(seed) { let t = seed >>> 0 || 1; return () => { t = (t + 0x6D2B79F5) >>> 0; let r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; }

let n = 0;
async function kitFrom(src) {
  const dir = path.join(REPO, 'out', 'kit_catalog_check');
  fs.mkdirSync(dir, { recursive: true });
  const f = path.join(dir, `interior-${process.pid}-${n++}.mjs`);
  fs.writeFileSync(f, src);
  try {
    const { install } = await import(pathToFileURL(f).href);
    const K = { registry: {} };
    K.define = (name, spec) => { K.registry[name] = spec; };
    K.rng = rng;
    K.matKey = (key) => key;
    K.uvBox = () => {};
    K.tex = () => null;
    K.mat = (key, p, phys) => { const m = phys ? new THREE.MeshPhysicalMaterial(p) : new THREE.MeshStandardMaterial(p); m.name = key; return m; };
    K.finish = new Proxy({}, { get: (t, name) => () => K.mat('f-' + String(name), { color: 0x888888 }) });
    K.make = (name, o) => { const s = K.registry[name]; const oo = Object.assign({ seed: 1 }, s.options, o || {}); const g = s.make(oo, rng(oo.seed * 7919 + name.length * 131)); g.userData.kit = name; return g; };
    const TXT = { roundedBox: (w, h, d, r, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m), extrude: () => new THREE.Group() };
    install(K, THREE, TXT);
    return K;
  } finally { fs.rmSync(f, { force: true }); }
}

const LAYOUTS = [
  { tag: 'default', o: {} },
  { tag: 'steel 5 x 4, long drawer', o: { finish: 'steel', color: 0x2F5F86, hardware: 'nickel', rows: 5, cols: 4, open: [1, 2], pull: 0.75, length: 0.6, blocks: 10, per: 14 } },
  { tag: 'bottom row, left bay', o: { open: [5, 0], pull: 0.5 } },
  { tag: 'top row, right bay, tall plinth', o: { open: [0, 2], plinth: 0.3 } },
  { tag: 'pushed home', o: { pull: 0 } },
  { tag: 'every bay closed', o: { open: null } },
];
const SEEDS = [1, 2, 7, 97];

function box(o) { return new THREE.Box3().setFromObject(o); }

async function check(src) {
  const K = await kitFrom(src), bad = [];
  if (!K.registry.card_catalog) return ['card_catalog is not defined in assets/js/kit/interior.js'];
  for (const L of LAYOUTS) for (const seed of SEEDS) {
    const tag = `${L.tag}, seed ${seed}`;
    const g = K.make('card_catalog', Object.assign({ seed }, L.o));
    g.updateMatrixWorld(true);
    const named = (nm) => { const out = []; g.traverse((m) => { if (m.name === nm) out.push(m); }); return out; };
    const all = box(g), glides = named('cc-glide'), plinth = named('cc-plinth'), sides = named('cc-side');
    // GROUND
    if (glides.length < 4) bad.push(`${tag}: GROUND ${glides.length} glides, so the cabinet has nothing to stand on`);
    const gb = glides.map(box), gTop = Math.max(...gb.map((b) => b.max.y));
    if (Math.abs(all.min.y) > EPS) bad.push(`${tag}: GROUND the lowest point is at y ${all.min.y.toFixed(4)}, not on the ground`);
    gb.forEach((b, i) => { if (Math.abs(b.min.y) > EPS) bad.push(`${tag}: GROUND glide ${i} stands at y ${b.min.y.toFixed(4)}, off the ground`); });
    if (!plinth.length) bad.push(`${tag}: GROUND no plinth`);
    else { const pb = box(plinth[0]); if (pb.min.y > gTop + EPS) bad.push(`${tag}: GROUND the plinth floats ${(pb.min.y - gTop).toFixed(4)} m over its glides`); }
    const face = Math.max(...sides.map((s) => box(s).max.z));
    const dr = named('cc-drawer')[0];
    if (L.o.open === null) {
      if (dr) bad.push(`${tag}: open null still built a drawer`);
      continue;
    }
    if (!dr) { bad.push(`${tag}: no drawer in the open bay`); continue; }
    const db = box(dr), floor = db.min.y;
    // CARRIED: under the pulled drawer, anything wholly in front of the closed fronts (their pulls included) must stay
    // at or above the drawer's own bottom. The closed fronts' hardware below it is the cabinet, not a prop.
    const frontsZ = Math.max(face, ...named('cc-front').map((f) => box(f).max.z));
    g.traverse((m) => {
      if (!m.isMesh) return;
      const b = box(m);
      if (b.max.x < db.min.x + EPS || b.min.x > db.max.x - EPS) return;
      if (b.min.z > frontsZ + EPS && b.min.y < floor - EPS) bad.push(`${tag}: CARRIED ${m.name || 'a mesh'} in front of the cabinet reaches y ${b.min.y.toFixed(4)}, below the drawer's bottom at ${floor.toFixed(4)}, so something props the drawer`);
    });
    // MATED
    const inner = named('cc-slide-inner'), outer = named('cc-slide-outer'), mid = named('cc-slide-mid');
    if (inner.length !== 2 || outer.length !== 2 || mid.length !== 2) bad.push(`${tag}: MATED ${inner.length} inner, ${mid.length} middle, ${outer.length} outer slide members, not two of each`);
    // the drawer BODY's sides: the drawer group's extent without its front panel, i.e. its meshes behind the front
    let bodyMinX = Infinity, bodyMaxX = -Infinity, bodyMinZ = Infinity, bodyMaxZ = -Infinity;
    dr.traverse((m) => { if (!m.isMesh || m.isInstancedMesh) return; const b = box(m); if (b.max.z < db.max.z - (db.max.z - db.min.z) / 4) { bodyMinX = Math.min(bodyMinX, b.min.x); bodyMaxX = Math.max(bodyMaxX, b.max.x); } bodyMinZ = Math.min(bodyMinZ, b.min.z); bodyMaxZ = Math.max(bodyMaxZ, b.max.z); });
    for (const s of inner) {
      const b = box(s), th = b.max.x - b.min.x, off = b.min.x >= bodyMaxX - EPS ? b.min.x - bodyMaxX : b.max.x <= bodyMinX + EPS ? bodyMinX - b.max.x : -1;
      if (off < 0) bad.push(`${tag}: MATED an inner slide member cuts into the drawer body`);
      else if (off > th + EPS) bad.push(`${tag}: MATED an inner slide member stands ${(off * 1000).toFixed(1)} mm off the drawer's side, more than its own ${(th * 1000).toFixed(1)} mm thickness, so it does not carry the drawer`);
      if (b.min.z < bodyMinZ - EPS || b.max.z > bodyMaxZ + EPS) bad.push(`${tag}: MATED an inner slide member runs past the drawer's ends`);
    }
    for (const s of outer) { const b = box(s); if (b.max.z > face + EPS) bad.push(`${tag}: MATED an outer slide member leaves the cabinet`); }
    for (const s of mid) {
      const b = box(s), ob = outer.map(box), ib = inner.map(box);
      const lap = (x) => x.some((q) => q.max.z > b.min.z + EPS && q.min.z < b.max.z - EPS);
      if (!lap(ob) || !lap(ib)) bad.push(`${tag}: MATED a middle slide member does not overlap both the outer and the inner member`);
    }
    // FLUSH
    if (L.o.pull === 0) {
      const fronts = named('cc-front').map((f) => box(f).max.z);
      const lo = Math.min(...fronts), hi = Math.max(...fronts);
      if (db.max.z < lo - (g.userData.ajar || 0) - EPS || db.max.z > hi + EPS) bad.push(`${tag}: FLUSH a drawer pushed home stands at z ${db.max.z.toFixed(4)}, outside the closed fronts' ${lo.toFixed(4)} to ${hi.toFixed(4)}`);
    }
  }
  // CUP: no. 97's frame 9 removes exactly one half cylinder from the default drawer
  const d = K.make('index_card_drawer', {});
  let cups = 0; d.traverse((o) => { const p = o.isMesh && o.geometry && o.geometry.parameters; if (p && p.thetaLength && Math.abs(p.thetaLength - Math.PI) < EPS) cups++; });
  if (cups !== 1) bad.push(`CUP index_card_drawer's default builds ${cups} cup pulls, and no. 97's shipped frame 9 throws unless it finds exactly one`);
  return bad;
}

function mutate(src, from, to, what) {
  if (!src.includes(from)) throw new Error(`self-test mutation "${what}" no longer matches interior.js; update the self-test`);
  return src.replace(from, to);
}

async function main() {
  const src = fs.readFileSync(SRC_PATH, 'utf8');
  if (process.argv.includes('--self-test')) {
    let failed = 0;
    const clean = await check(src);
    console.log(`  ${clean.length ? 'FAIL' : 'ok  '}  the real card_catalog passes${clean.length ? ': ' + clean[0] : ''}`);
    failed += clean.length ? 1 : 0;
    const PLANTS = [
      ['CARRIED', "no. 97's drop legs: a leg under the drawer front, standing on the ground",
        "g.userData.drawer = dr;",
        "{ const leg = new THREE.Mesh(new THREE.BoxGeometry(0.009, yb(open[0]), 0.011), slideM); leg.position.set(xc(open[1]), yb(open[0]) / 2, dr.position.z + L / 2 - 0.04); g.add(leg); } g.userData.drawer = dr;"],
      ['MATED', "no. 97's runners beside the drawer: the inner member moved off its side",
        "xi = xc(open[1]) + sx * (half + gap * 0.2);", "xi = xc(open[1]) + sx * (half + gap * 0.2 + 0.03);"],
      ['GROUND', 'a plinth lifted off its glides',
        "rbox(W - 0.03, P - GL, D - 0.05, 0.004, inside, 0, GL, -0.01, g)", "rbox(W - 0.03, P - GL, D - 0.05, 0.004, inside, 0, GL + 0.02, -0.01, g)"],
      ['FLUSH', 'a drawer that ignores pull 0',
        "pullF = Math.max(0, Math.min(0.92, o.pull == null ? 0.62 : +o.pull))", "pullF = Math.max(0, Math.min(0.92, o.pull || 0.62))"],
      ['CUP', 'the default drawer lost its cup pull',
        "if (o.pull === 'bar') {", "if (o.pull !== 'none') {"],
    ];
    for (const [kind, what, from, to] of PLANTS) {
      const bad = await check(mutate(src, from, to, what));
      const hit = bad.some((b) => b.includes(kind));
      console.log(`  ${hit ? 'ok  ' : 'FAIL'}  ${kind} reports ${what}${hit ? '' : ' (not reported)'}`);
      failed += hit ? 0 : 1;
    }
    console.log(`\nkit_catalog_check self-test: ${failed ? failed + ' FAILED' : 'all passed'}`);
    process.exit(failed ? 1 : 0);
  }
  const bad = await check(src);
  for (const b of bad.slice(0, 40)) console.log('  FAIL  ' + b);
  console.log(bad.length ? `\nkit_catalog_check: ${bad.length} failure(s)` : `kit_catalog_check: card_catalog stands on its glides and carries its drawer on mated slides in ${LAYOUTS.length} layouts x ${SEEDS.length} seeds; index_card_drawer keeps its one cup`);
  process.exit(bad.length ? 1 : 0);
}

await main();
