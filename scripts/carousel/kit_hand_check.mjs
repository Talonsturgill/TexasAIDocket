#!/usr/bin/env node
/* kit_hand_check.mjs: the contact check for the kit person's open resting hand (assets/js/kit/people.js,
 * handShape 'rest'), which the weekly machine pass added on 2026-12-08.
 *
 *   node scripts/carousel/kit_hand_check.mjs              exit 0 when every check holds
 *   node scripts/carousel/kit_hand_check.mjs --self-test  replays the defect it exists for and must see it fail
 *
 * THE DEFECT. Queue kit-person-reads-as-mannequin-within-two-metres, repeat 12. Carousel no. 93 (2026-12-03) frame 2
 * put a resident's hands on a lectern through the person's `hands` option. The only shapes a hand on a point could
 * take were a grip (a fist closed round it) and a press (one finger), so both hands became fists, and every judge in
 * all three rounds read "clenched mitts held level like a T-pose". The round 3 craft judge's named fix was "hands
 * resting on the lectern edge". 'rest' lays an open hand palm down on the point.
 *
 * WHAT IS MEASURED, on the merged skin the deck renders, never on numbers the model reports about itself:
 *   CONTACT  the lowest skin over the palm's own footprint around the point sits within a quarter of the hand's own
 *            palm thickness of the point's height, neither floating over the lectern nor sunk through it
 *   FLAT     the skin standing over that footprint is no taller than the hand is broad, which a hand lying on its
 *            palm meets and a fist standing on its knuckles does not
 *   PLACED   the published palm centre is over the point, the reach did not fall short, and the last settle the
 *            model made to meet the surface is under the palm's own thickness, so the wrist did not part from it
 *   DEFAULT  a person built without handShape 'rest' never takes the rest branch, so a deck under an accepted review
 *            moves no pixel (checked by building the same seeds from git HEAD's people.js when --against-head is given)
 *
 * The palm thickness and breadth are read out of hand() in people.js (`B = 0.084 * k, T = 0.03 * k`), so no bar here
 * is typed: a quarter of the palm's thickness is the depth a resting hand's flesh flattens by, and the hand's breadth
 * is its own width. They are taken at k = 1, the 1.75 m adult, and every seed in SEEDS is within the kit's height
 * range of it.
 *
 *   NEAR     (weekly pass 2026-12-09) handDetail 'near' draws no knuckle bead: no. 99's slide critic named a seam at the
 *            wrist and the proof of no. 99 frame 9's own sitter showed four low-poly knuckle spheres on the back of every
 *            close hand. Counted by the bead's own construction, so the count is what the model built, not what it says.
 *            A near rest hand must still pass CONTACT, FLAT and PLACED. The wrist half (the palm's root starts inside the
 *            forearm at the wrist's own thickness, domed) is judged on the render proof, out/2026-12-09/tmp/kit-wrist.
 *   DEFAULT  also covers handShape 'rest' WITHOUT 'near', so the no. 99 frames already scored build as they shipped.
 *
 * It runs in node with three.js and no browser: canvas textures are stubbed, because the check is about where skin
 * is. The render proof is examples/kit/build.py (out/<date>/tmp/kit-hand in the pass that added it).
 */
import fs from 'fs';
import os from 'os';
import path from 'path';
import { execFileSync } from 'child_process';
import { fileURLToPath, pathToFileURL } from 'url';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const THREE = await import(pathToFileURL(path.join(REPO, 'assets', 'js', 'three.module.min.js')).href);
const PEOPLE = path.join(REPO, 'assets', 'js', 'kit', 'people.js');
const SEEDS = [1, 2, 3, 5, 8, 13];
// two lectern edges and a desk top in the person's own frame, the reaches no. 93 and a reader at a table ask for
const POSES = [
  { pose: 'stand', pts: [[0.22, 1.02, 0.38], [-0.22, 1.02, 0.38]] },
  { pose: 'stand', pts: [[0.16, 1.08, 0.3], [-0.2, 1.05, 0.34]] },
  { pose: 'sit_read', pts: [[0.2, 0.74, 0.4], [-0.2, 0.74, 0.4]] },
];

const ctx = new Proxy({}, {
  get: (t, k) => k === 'createImageData' || k === 'getImageData' ? (...a) => ({ data: new Uint8ClampedArray(a[a.length - 2] * a[a.length - 1] * 4) })
    : k === 'measureText' ? () => ({ width: 1 })
    : k === 'createLinearGradient' || k === 'createRadialGradient' || k === 'createPattern' ? () => ({ addColorStop() {} })
    : () => {},
  set: () => true,
});
globalThis.document = { createElement: () => ({ width: 1, height: 1, getContext: () => ctx }) };

// the knuckle bead's own sphere, read out of people.js where it is built (the ears share it, which the count subtracts)
function beadSeg(src) {
  const m = src.match(/const kb = new THREE\.Mesh\(new THREE\.SphereGeometry\(1, (\d+), (\d+)\), mat\);/);
  if (!m) throw new Error('the knuckle bead was not found in people.js hand(); NEAR reads its construction rather than typing it');
  return [+m[1], +m[2]];
}
let BEAD = [0, 0];

function handDims(src) {
  const m = src.match(/const L = ([\d.]+) \* k, B = ([\d.]+) \* k, T = ([\d.]+) \* k;/);
  if (!m) throw new Error('hand() dimensions not found in people.js; this check reads them rather than typing them');
  return { L: +m[1], B: +m[2], T: +m[3] };
}

function rng(seed) { let t = seed >>> 0 || 1; return () => { t = (t + 0x6D2B79F5) >>> 0; let r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; }

let n = 0;
async function kitFrom(src) {
  // each source variant is its own module, written beside the real one under out/ so its imports resolve the same way
  const dir = path.join(REPO, 'out', 'kit_hand_check');
  fs.mkdirSync(dir, { recursive: true });
  const f = path.join(dir, `people-${process.pid}-${n++}.mjs`);
  fs.writeFileSync(f, src);
  try {
    const { install } = await import(pathToFileURL(f).href);
    const K = { registry: {} };
    K.define = (name, spec) => { K.registry[name] = spec; };
    K.rng = rng;
    const MATS = new Map();
    K.mat = (key, p, phys) => {
      const k = key + '|' + (phys ? 1 : 0) + '|' + JSON.stringify(p && p.color != null ? p.color : null);
      if (!MATS.has(k)) { const P = Object.assign({}, p); const m = phys ? new THREE.MeshPhysicalMaterial(P) : new THREE.MeshStandardMaterial(P); m.name = key; MATS.set(k, m); }
      return MATS.get(k);
    };
    K.finish = new Proxy({}, { get: (t, name) => () => K.mat('f-' + String(name), { color: 0x888888 }) });
    K.make = (name, o) => { const s = K.registry[name]; const oo = Object.assign({ seed: 1 }, s.options, o || {}); return s.make(oo, rng(oo.seed * 7919 + name.length * 131)); };
    const TXT = { roundedBox: (w, h, d, r, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m), extrude: () => new THREE.Group() };
    K.beads = 0;
    const T3 = Object.create(THREE);
    T3.SphereGeometry = class extends THREE.SphereGeometry {
      constructor(...a) { super(...a); if (a[0] === 1 && a[1] === BEAD[0] && a[2] === BEAD[1]) K.beads++; }
    };
    install(K, T3, TXT);
    return K;
  } finally { fs.rmSync(f, { force: true }); }
}

function skinNear(person, q, radius) {
  person.updateMatrixWorld(true);
  let lo = Infinity, hi = -Infinity, count = 0;
  const v = new THREE.Vector3();
  person.traverse((m) => {
    if (!m.isMesh || !/skin/.test(m.material.name)) return;
    const a = m.geometry.attributes.position;
    for (let i = 0; i < a.count; i++) {
      v.fromBufferAttribute(a, i).applyMatrix4(m.matrixWorld);
      if (Math.hypot(v.x - q[0], v.z - q[2]) <= radius && v.y < q[1] + 0.3) { lo = Math.min(lo, v.y); hi = Math.max(hi, v.y); count++; }
    }
  });
  return { lo, hi, count };
}

async function check(src, shape, extra) {
  const D = handDims(src), K = await kitFrom(src), bad = [];
  const foot = D.B / 2, tol = D.T / 4;
  for (const P of POSES) for (const seed of SEEDS) {
    const p = K.make('person', Object.assign({ seed, pose: P.pose, hands: P.pts, handShape: [shape, shape] }, extra || {}));
    const hands = (p.userData.attach || {}).hands || [];
    P.pts.forEach((q, i) => {
      const tag = `seed ${seed} ${P.pose} hand ${i ? 'right' : 'left'} at [${q.join(', ')}]`;
      const s = skinNear(p, q, foot);
      if (!s.count) { bad.push(`${tag}: no skin within the palm's half breadth of the point`); return; }
      const gap = s.lo - q[1];
      if (Math.abs(gap) > tol) bad.push(`${tag}: CONTACT lowest skin ${(gap * 1000).toFixed(1)} mm from the surface (bar ${(tol * 1000).toFixed(1)} mm, a quarter of the palm's thickness)`);
      if (s.hi - s.lo > D.B) bad.push(`${tag}: FLAT skin stands ${((s.hi - s.lo) * 1000).toFixed(0)} mm over the palm's footprint, taller than the hand is broad (${(D.B * 1000).toFixed(0)} mm), a fist rather than a hand at rest`);
      const h = hands[i];
      if (!h || !h.rest) { bad.push(`${tag}: PLACED attach.hands[${i}] does not report a resting hand`); return; }
      const off = Math.hypot(h.palm[0] - q[0], h.palm[2] - q[2]);
      if (off > tol) bad.push(`${tag}: PLACED palm centre ${(off * 1000).toFixed(1)} mm off the point`);
      if (h.short > 0) bad.push(`${tag}: PLACED the reach fell ${h.short} m short`);
      if (Math.abs(h.settle) > D.T) bad.push(`${tag}: PLACED the hand moved ${(h.settle * 1000).toFixed(1)} mm after the reach to meet the surface, more than the palm is thick, so the wrist parts from it`);
    });
  }
  return bad;
}

async function nearNoBeads(src) {
  // the same person built twice, with and without 'near': the plain hand builds four knuckle beads a hand, the near none
  BEAD = beadSeg(src);
  const K = await kitFrom(src), bad = [];
  for (const seed of SEEDS) for (const o of [{ pose: 'stand' }, { pose: 'sit_read', hands: POSES[2].pts, handShape: ['rest', 'grip'] },
    { pose: 'read', hands: POSES[2].pts, handShape: ['press', 'rest'] }]) {
    K.beads = 0; K.make('person', Object.assign({ seed }, o)); const plain = K.beads;
    K.beads = 0; K.make('person', Object.assign({ seed, handDetail: 'near' }, o)); const near = K.beads;
    if (plain - near !== 8) bad.push(`NEAR seed ${seed} ${JSON.stringify(o)}: the near hands drew ${8 - (plain - near)} knuckle bead(s), where a near hand draws none`);
  }
  return bad;
}

async function defaultUnchanged(src) {
  // the same seeds built from git HEAD's file and this one, with no 'rest' asked for, must give byte-identical skin
  let head;
  try { head = execFileSync('git', ['-C', REPO, 'show', 'HEAD:assets/js/kit/people.js'], { encoding: 'utf8', maxBuffer: 64 << 20 }); }
  catch (e) { return ['--against-head: git show HEAD:assets/js/kit/people.js failed']; }
  const A = await kitFrom(head), B = await kitFrom(src), bad = [];
  const digest = (p) => { let h = 0; p.updateMatrixWorld(true); p.traverse((m) => { if (!m.isMesh) return; const a = m.geometry.attributes.position.array; for (let i = 0; i < a.length; i += 7) h = (h * 31 + Math.round(a[i] * 1e5)) | 0; }); return h; };
  for (const seed of SEEDS) for (const o of [{ pose: 'stand' }, { pose: 'read' }, { pose: 'stand', hands: POSES[0].pts }, { pose: 'stand', hands: POSES[0].pts, handShape: ['press', 'grip'] },
    { pose: 'sit_read', hands: POSES[2].pts, handShape: ['rest', 'grip'] }]) {
    const a = digest(A.make('person', Object.assign({ seed }, o))), b = digest(B.make('person', Object.assign({ seed }, o)));
    if (a !== b) bad.push(`DEFAULT seed ${seed} ${JSON.stringify(o)} builds different geometry from HEAD's people.js`);
  }
  return bad;
}

async function selfTest() {
  const src = fs.readFileSync(PEOPLE, 'utf8');
  let ok = true;
  const expect = (name, cond, detail) => { console.log(`${cond ? 'ok  ' : 'FAIL'} ${name}${cond ? '' : ': ' + detail}`); ok = ok && cond; };
  const good = await check(src, 'rest');
  expect('the resting hand passes on every seed and reach', good.length === 0, good.slice(0, 4).join('; '));
  // THE DEFECT: no. 93's hands at the lectern, closed by the default grip
  const fist = await check(src, 'grip');
  expect('no. 93\'s grip at the same lectern points is refused', fist.some((b) => /CONTACT|FLAT/.test(b)), 'nothing reported');
  // a rest hand built as a fist (the shape branch lost) is refused
  const lost = src.replace("const hp = A.rest ? 'rest' :", "const hp = A.rest ? 'fist' :");
  expect('a mutation that builds the rest hand as a fist is applied', lost !== src, 'replace found nothing');
  const lb = await check(lost, 'rest');
  expect('...and is refused', lb.some((b) => /CONTACT|FLAT/.test(b)), 'nothing reported');
  // the settle dropped: the hand left where the reach put it, with no.93-era thumb under the palm
  const unsettled = src.replace('hnd.position.y += A.settle;', '').replace("if (pose === 'rest') th.forEach((t, i) => { t.p[0] *= 0.45; t.p[2] += 0.006 * k * i / 4; });", '');
  expect('a mutation that drops the settle and the thumb fix is applied', unsettled !== src && unsettled.split('A.settle').length < src.split('A.settle').length, 'replace found nothing');
  const ub = await check(unsettled, 'rest');
  expect('...and is refused', ub.some((b) => /CONTACT|PLACED/.test(b)), 'nothing reported');
  // the DEFAULT guard can go red: a change to the default hang moves a default person
  const moved = src.replace("if (A.hand === 'relax') hnd.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(V3(0, 1, 0), -s * 0.25));",
    "if (A.hand === 'relax') hnd.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(V3(0, 1, 0), -s * 0.35));");
  expect('a mutation of the default relaxed hand is applied', moved !== src, 'replace found nothing');
  const A = await kitFrom(src), B = await kitFrom(moved);
  const box = (K) => { const p = K.make('person', { seed: 1 }); const b = new THREE.Box3(); p.traverse((m) => { if (m.isMesh && /skin/.test(m.material.name)) b.expandByObject(m); }); return b.min.toArray().concat(b.max.toArray()).map((v) => v.toFixed(5)).join(); };
  expect('...and builds a different default person, so DEFAULT can see a moved pixel', box(A) !== box(B), 'identical');
  // NEAR: the near hands pass, and a near hand that builds its beads again is refused
  const nb = await nearNoBeads(src);
  expect('near hands draw no knuckle bead on every seed', nb.length === 0, nb.slice(0, 3).join('; '));
  const nearRest = await check(src, 'rest', { handDetail: 'near' });
  expect('a near resting hand passes CONTACT, FLAT and PLACED', nearRest.length === 0, nearRest.slice(0, 3).join('; '));
  const beadsBack = src.replace('      if (NEAR) continue;\n', '');
  expect('a mutation that draws the beads on a near hand is applied', beadsBack !== src, 'replace found nothing');
  const bb = await nearNoBeads(beadsBack);
  expect('...and is refused', bb.some((b) => /NEAR/.test(b)), 'nothing reported');
  BEAD = beadSeg(src);
  return ok;
}

const args = process.argv.slice(2);
if (args.includes('--self-test')) {
  const ok = await selfTest();
  fs.rmSync(path.join(REPO, 'out', 'kit_hand_check'), { recursive: true, force: true });
  console.log(ok ? 'kit_hand_check self-test: PASS' : 'kit_hand_check self-test: FAIL');
  process.exit(ok ? 0 : 1);
}
const src = fs.readFileSync(PEOPLE, 'utf8');
const bad = await check(src, 'rest');
bad.push(...(await check(src, 'rest', { handDetail: 'near' })).map((b) => 'near ' + b));
bad.push(...await nearNoBeads(src));
if (args.includes('--against-head')) bad.push(...await defaultUnchanged(src));
fs.rmSync(path.join(REPO, 'out', 'kit_hand_check'), { recursive: true, force: true });
for (const b of bad) console.log('FAIL ' + b);
console.log(bad.length ? `kit_hand_check: FAIL, ${bad.length} finding(s)` : `kit_hand_check: PASS, ${SEEDS.length * POSES.length * 2} resting hands plain and near, near hands bead free`);
process.exit(bad.length ? 1 : 0);
