#!/usr/bin/env node
/* kit_sedan_nose_check.mjs: the support check for the kit sedan's nose (assets/js/kit/vehicles.js), lifted by the
 * weekly machine pass of 2026-12-17.
 *
 *   node scripts/carousel/kit_sedan_nose_check.mjs              exit 0 when every check holds
 *   node scripts/carousel/kit_sedan_nose_check.mjs --self-test  replays the defects it exists for and must see them fail
 *
 * WHY. No. 102's cover (2026-12-16 slide 1) put the kit sedan in the curb lane coming at the camera, and the round 3
 * craft judge ranked it: "The passing sedan is a low-poly box with a flat black grille slab and no headlamp spill. FIX:
 * Model a chamfered bumper and split grille." The sedan's grille was one satin box 0.95 x 0.2 m standing 4 cm off the
 * nose. The week's digest counted "primitive or low-poly model where a kit model belongs" on three runs of three.
 *
 * So, for several seeds and paints, this casts rays at the built sedan's nose from straight ahead, in the real kit
 * (assets/js/txkit.js and the engine, in node, textures stubbed), and proves with no measurement typed in:
 *   SPLIT    a vertical scan of the nose meets two separate dark openings with body paint between them (an upper grille
 *            and a lower intake), never the one dark run the slab made
 *   RECESS   each opening holds the dark cavity material (v-well) set behind its own frame's face, so it has depth
 *   FRAMED   each opening's top and bottom rays meet its surround (v-grille-frame), so no edge of a frame is buried in
 *            the nose's curve (the first build of this lift tilted the intake the wrong way and lost its top edge)
 *   LAMPS    the lamp lenses keep their v-lens, v-drl and v-amber names, which no. 102's shipped slide 1 finds and swaps
 * The self-test plants HEAD's slab and the wrong-way tilt in a copy of the source; each must be reported.
 * The render proof is examples/kit/build.py through the carousel engine.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const ctx = new Proxy({}, {
  get: (t, k) => k === 'createImageData' || k === 'getImageData' ? (...a) => ({ data: new Uint8ClampedArray(Math.max(1, a[a.length - 2] * a[a.length - 1]) * 4) })
    : k === 'measureText' ? () => ({ width: 1 })
    : k === 'createLinearGradient' || k === 'createRadialGradient' || k === 'createPattern' ? () => ({ addColorStop() {} })
    : () => {},
  set: () => true,
});
globalThis.document = { createElement: () => ({ width: 1, height: 1, getContext: () => ctx, style: {} }) };
globalThis.window = globalThis;
const THREE = await import(pathToFileURL(path.join(REPO, 'assets', 'js', 'three.module.min.js')).href);
const { init } = await import(pathToFileURL(path.join(REPO, 'assets', 'js', 'txthree.js')).href);
const { initKit } = await import(pathToFileURL(path.join(REPO, 'assets', 'js', 'txkit.js')).href);
const SRC_PATH = path.join(REPO, 'assets', 'js', 'kit', 'vehicles.js');
const TXT = init(THREE);

const VARIANTS = [{ seed: 1 }, { seed: 2 }, { seed: 7 }, { seed: 97 }, { seed: 3, color: '#9aa7b8', metallic: true }];
const DARK = /^v-(well|satin|trim|grille-frame)$/;

let n = 0;
async function kitFrom(src) {
  const K = initKit(THREE, TXT);
  if (src == null) return K;
  const dir = path.join(REPO, 'out', 'kit_sedan_nose_check');
  fs.mkdirSync(dir, { recursive: true });
  const f = path.join(dir, `vehicles-${process.pid}-${n++}.mjs`);
  fs.writeFileSync(f, src);
  // the registry refuses a second definition, so the vehicles' names are cleared before the copy installs
  for (const m of src.matchAll(/K\.define\(\s*['"]([a-z0-9_]+)['"]/g)) delete K.registry[m[1]];
  try { (await import(pathToFileURL(f).href)).install(K, THREE, TXT); } finally { fs.rmSync(f, { force: true }); }
  return K;
}

function check(K) {
  const bad = [], rc = new THREE.Raycaster();
  for (const o of VARIANTS) {
    const tag = `seed ${o.seed}${o.color ? ', ' + o.color : ''}`;
    const g = K.make('sedan', o);
    g.updateMatrixWorld(true);
    const meshes = []; g.traverse((m) => { if (m.isMesh) meshes.push(m); });
    const bb = new THREE.Box3().setFromObject(g), H = bb.max.y, zFront = bb.max.z + 1;
    // the plate is 0.305 m wide on the centreline, so the scan runs a plate's width off it, inside the lamps' span
    const plate = meshes.find((m) => m.material && m.material.name === 'v-plate' && new THREE.Box3().setFromObject(m).getCenter(new THREE.Vector3()).z > 0);
    const x = plate ? new THREE.Box3().setFromObject(plate).max.x + 0.1 : 0.25;
    // the nose starts in front of the front tyres; a ray that meets anything further back has gone under the car
    const tyreFront = Math.max(...meshes.filter((m) => m.material && m.material.name === 'v-tyre').map((m) => new THREE.Box3().setFromObject(m).max.z));
    const hits = [];
    const step = H / 600;                       // six hundred rays up the car's own height
    for (let y = step / 2; y < H * 0.6; y += step) {
      rc.set(new THREE.Vector3(x, y, zFront), new THREE.Vector3(0, 0, -1));
      const h = rc.intersectObjects(meshes, false)[0];
      if (!h || h.point.z <= tyreFront) continue;
      hits.push({ y, z: h.point.z, mat: (h.object.material && h.object.material.name) || '' });
    }
    // runs of dark material, merged across a single stray non-dark ray (a slat edge, a plate edge)
    const runs = [];
    let cur = null;
    hits.forEach((hh, i) => {
      const dark = DARK.test(hh.mat);
      if (dark) { if (!cur) { cur = { from: i, to: i }; runs.push(cur); } else cur.to = i; }
      else if (cur && !(i + 1 < hits.length && DARK.test(hits[i + 1].mat))) cur = null;
    });
    const openings = runs.map((r) => hits.slice(r.from, r.to + 1)).filter((r) => r.some((hh) => hh.mat !== 'v-trim' || r.length > 3));
    const paintBetween = (a, b) => hits.slice(runs[a].to + 1, runs[b].from).some((hh) => /paint/.test(hh.mat));
    if (openings.length < 2) bad.push(`${tag}: SPLIT a scan up the nose at x ${x.toFixed(3)} meets ${openings.length} dark opening(s), not an upper grille and a lower intake`);
    else if (!runs.slice(1).some((r, i) => paintBetween(i, i + 1))) bad.push(`${tag}: SPLIT the dark openings touch with no body paint between them`);
    for (const [k, op] of openings.entries()) {
      const well = op.filter((hh) => hh.mat === 'v-well'), fr = op.filter((hh) => hh.mat === 'v-grille-frame');
      if (!well.length) bad.push(`${tag}: RECESS opening ${k + 1} (y ${op[0].y.toFixed(3)} to ${op[op.length - 1].y.toFixed(3)}) shows no cavity, a dark face with nothing behind it`);
      else if (fr.length && Math.max(...fr.map((hh) => hh.z)) <= Math.max(...well.map((hh) => hh.z))) bad.push(`${tag}: RECESS opening ${k + 1}'s cavity stands level with or proud of its frame`);
      if (op[0].mat !== 'v-grille-frame' || op[op.length - 1].mat !== 'v-grille-frame') bad.push(`${tag}: FRAMED opening ${k + 1}'s ${op[0].mat !== 'v-grille-frame' ? 'bottom' : 'top'} edge meets ${op[0].mat !== 'v-grille-frame' ? op[0].mat : op[op.length - 1].mat}, not its frame, so the frame is buried there`);
    }
    let lamps = 0; g.traverse((m) => { if (m.isMesh && m.material && /^v-(lens|drl|amber)/.test(m.material.name || '')) lamps++; });
    if (lamps < 2) bad.push(`${tag}: LAMPS ${lamps} lamp meshes by name, and no. 102's slide 1 throws under two`);
  }
  return bad;
}

function mutate(src, from, to, what) {
  if (!src.includes(from)) throw new Error(`self-test mutation "${what}" no longer matches vehicles.js; update the self-test`);
  return src.replace(from, to);
}

const HEAD_NOSE = `      const gr = RB(0.95, 0.2, 0.04, 0.05, M.satin()); gr.position.set(0, 0.5, nose(0, 0.5) + 0.005); G.add(gr);
      box(0.6, 0.05, 0.03, M.chrome(), 0, 0.63, nose(0, 0.65) + 0.004, 0.02, G);
      plate(G, 0.4, nose(0, 0.4) + 0.008, 1);
      if (false) {`;

async function main() {
  const src = fs.readFileSync(SRC_PATH, 'utf8');
  if (process.argv.includes('--self-test')) {
    let failed = 0;
    const clean = check(await kitFrom(null));
    console.log(`${clean.length ? 'FAIL' : 'ok  '}  the shipped sedan passes${clean.length ? ': ' + clean.slice(0, 3).join('; ') : ''}`);
    failed += clean.length ? 1 : 0;
    const start = src.indexOf('      const onNose = (yb, yt) => {');
    const end = src.indexOf("      lamp(G, 0.34, 0.11, hw - 0.25, 0.66, nose, 'head');", start);
    if (start < 0 || end < 0) throw new Error('self-test: the sedan nose block moved; update the self-test');
    const cases = [
      ['no. 102\'s slab: HEAD\'s one satin box and chrome bar', src.slice(0, start) + HEAD_NOSE + src.slice(start, end) + '      }\n' + src.slice(end), /SPLIT|RECESS/],
      ['the wrong-way tilt that buried the intake\'s top edge',
        mutate(src, 'g.rotation.x = a; G.add(g);', 'g.rotation.x = -a; G.add(g);', 'tilt'), /FRAMED/],
      ['an opening with no cavity behind its frame',
        mutate(src, "box(wb - 0.04, ih - 0.006, 0.014, M.well(), 0, -ih / 2 + 0.003, 0.0, 0, g);", '', 'cavity'), /RECESS/],
      ['the lamp lenses renamed',
        mutate(src, "lens: () => K.mat('v-lens',", "lens: () => K.mat('v-glass-lens',", 'lens').replace("drl: () => K.mat('v-drl',", "drl: () => K.mat('v-led',"), /LAMPS/],
    ];
    for (const [what, s2, want] of cases) {
      const got = check(await kitFrom(s2));
      const ok = got.some((b) => want.test(b));
      console.log(`${ok ? 'ok  ' : 'FAIL'}  goes red on ${what}${ok ? '' : ' (reported: ' + (got.slice(0, 2).join('; ') || 'nothing') + ')'}`);
      failed += ok ? 0 : 1;
    }
    console.log(`\nkit_sedan_nose_check self-test: ${failed ? failed + ' FAILED' : 'all passed'}`);
    process.exit(failed ? 1 : 0);
  }
  const bad = check(await kitFrom(null));
  bad.forEach((b) => console.log('FAIL ' + b));
  console.log(bad.length ? `kit_sedan_nose_check: ${bad.length} problem(s)` : `kit_sedan_nose_check: the sedan's nose holds on ${VARIANTS.length} builds (split, recessed, framed, lamps named)`);
  process.exit(bad.length ? 1 : 0);
}
main();
