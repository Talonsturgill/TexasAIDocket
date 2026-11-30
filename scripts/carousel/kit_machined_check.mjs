#!/usr/bin/env node
/* kit_machined_check.mjs: the check for the kit's machined metal (assets/js/kit/industry.js, installMachined), the
 * K.machinedFinish helper and the machined_plate the weekly machine pass lifted on 2026-11-29 from carousel no. 90.
 *
 *   node scripts/carousel/kit_machined_check.mjs              exit 0 when every check holds
 *   node scripts/carousel/kit_machined_check.mjs --self-test  replays the defects it exists for and must see them fail
 *
 * WHY. No. 90's frame 5 painted its own copper map with 46 overlapping spot-face swirls, and all three judges in
 * round 2 read moire rings. Frame 8's pocket floors drew one texel scratches that banded into stripes, and the
 * round 3 craft judge ranked that frame first (queue procedural-metal-texture-aliases-to-moire). So this proves,
 * for every finish, metal and subject scale:
 *   1. every map is a power of two square, mipmapped, trilinear, anisotropy 16, repeat wrapped, the roughness map
 *      in no colour space and the albedo in sRGB;
 *   2. given the frame's pixels per metre, the finest period a finish draws spans at least two published pixels
 *      (the sampling theorem's floor, which the frame 8 floors broke);
 *   3. a finish draws only the arc families and pass counts no. 90's cure proved (the face mill's 4 passes at 22
 *      texels, the fly cut's 3 at 8), so a painter that piles swirls on swirls, as frame 5 did, is caught;
 *   4. the ground finish's scratches run at every angle, never one, which streaked under a grazing camera;
 *   5. machined_plate's pockets are where userData says, inside the plate, floors at height minus depth, and the
 *      walls are real geometry carrying their own material.
 * The self-test replays frame 8's floor scratch, frame 5's 46 swirls, one-direction scratches, mipmaps off and anisotropy 8.
 *
 * It runs in node with three.js and no browser. The canvas is a recording stub, because the check is about what is
 * drawn and how it is sampled, not about pixels. The render proof is examples/kit/build.py.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const THREE = await import(pathToFileURL(path.join(REPO, 'assets', 'js', 'three.module.min.js')).href);
const SRC = fs.readFileSync(path.join(REPO, 'assets', 'js', 'kit', 'industry.js'), 'utf8');
const NYQUIST = 2;
// No. 90 frame 5 framed 0.40 m across the 1080 px frame (its slide's own `1080 / 0.40`), the closest metal framing
// the week shipped. The sweep runs from that down to a plate a tenth of the frame wide.
const CLOSE_PX_PER_M = 1080 / 0.40;
const PROVEN = { face_mill: { spacing: 22, passes: 4 }, fly_cut: { spacing: 8, passes: 3 } };

function installerBody(src) {
  const a = src.indexOf('function installMachined(K, THREE, TXT) {');
  if (a < 0) throw new Error('installMachined not found in assets/js/kit/industry.js');
  const open = src.indexOf('{', a);
  let depth = 0;
  for (let i = open; i < src.length; i++) {
    if (src[i] === '{') depth++;
    else if (src[i] === '}') { depth--; if (depth === 0) return src.slice(open + 1, i); }
  }
  throw new Error('installMachined is not closed');
}

function rng(seed) { let t = seed >>> 0 || 1; return () => { t = (t + 0x6D2B79F5) >>> 0; let r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; }

/* A canvas that records what is drawn on it: every arc's centre, radius and stroke, every rect's height. */
function stubDocument() {
  return {
    createElement() {
      const log = { arcs: [], rects: [], angles: [] };
      let pending = null;
      const ctx = {
        filter: 'none', fillStyle: '', strokeStyle: '', lineWidth: 1,
        fillRect(x, y, w, h) { log.rects.push({ w, h }); },
        save() {}, restore() {}, translate() {}, rotate(a) { log.angles.push(a); },
        beginPath() { pending = null; },
        arc(cx, cy, r) { pending = { cx, cy, r, lw: ctx.lineWidth }; },
        stroke() { if (pending) log.arcs.push(pending); },
      };
      return { width: 0, height: 0, log, getContext: () => ctx };
    },
  };
}

function kit(body) {
  globalThis.document = stubDocument();
  const K = { registry: {} };
  K.define = (n, spec) => { K.registry[n] = spec; };
  K.make = (n, o) => {
    const s = K.registry[n], opts = Object.assign({ seed: 1 }, s.options, o || {});
    const g = s.make(opts, rng(opts.seed * 7919 + n.length * 131)); g.userData.kit = n; return g;
  };
  K.rng = rng;
  K.mat = (key, p, phys) => { const m = phys ? new THREE.MeshPhysicalMaterial(p) : new THREE.MeshStandardMaterial(p); m.name = key; return m; };
  K.uvBox = (geo) => geo;
  const TXT = { roundedBox: (w, h, d, r, mat) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat) };
  new Function('K', 'THREE', 'TXT', body)(K, THREE, TXT);
  return K;
}

const isPow2 = (n) => n > 0 && (n & (n - 1)) === 0;

function textureProblems(t, tag, grey) {
  const bad = [], img = t.image || {};
  if (!(img.width === img.height && isPow2(img.width))) bad.push(`${tag}: ${img.width} x ${img.height} is not a power of two square, so it can't mip cleanly`);
  if (t.generateMipmaps !== true) bad.push(`${tag}: mipmaps off`);
  if (t.minFilter !== THREE.LinearMipmapLinearFilter) bad.push(`${tag}: minification is not trilinear`);
  if (!(t.anisotropy >= 16)) bad.push(`${tag}: anisotropy ${t.anisotropy}, under 16`);
  if (t.wrapS !== THREE.RepeatWrapping || t.wrapT !== THREE.RepeatWrapping) bad.push(`${tag}: not repeat wrapped`);
  if (grey ? t.colorSpace !== THREE.NoColorSpace : t.colorSpace !== THREE.SRGBColorSpace) bad.push(`${tag}: wrong colour space`);
  return bad;
}

/* The arc families a canvas holds: rings grouped by centre, each centre's ring spacing. */
function families(log) {
  const byCentre = new Map();
  for (const a of log.arcs) {
    const k = a.cx.toFixed(2) + ',' + a.cy.toFixed(2);
    if (!byCentre.has(k)) byCentre.set(k, []);
    byCentre.get(k).push(a.r);
  }
  const fam = new Map();
  for (const rs of byCentre.values()) {
    rs.sort((x, y) => x - y);
    const sp = rs.length > 1 ? +(rs[1] - rs[0]).toFixed(3) : 0;
    fam.set(sp, (fam.get(sp) || 0) + 1);
  }
  return fam;   // spacing -> passes
}

function finishProblems(K, finish, metal, pxPerMetre, tile) {
  const tag = `${finish} ${metal} tile ${tile} m at ${pxPerMetre ? pxPerMetre.toFixed(0) + ' px/m' : 'no scale'}`, bad = [];
  const f = K.machinedFinish(finish, { metal, tile, pxPerMetre });
  bad.push(...textureProblems(f.map, tag + ' map', false), ...textureProblems(f.roughnessMap, tag + ' roughness', true));
  if (pxPerMetre) {
    if (!(f.finish.periodPx >= NYQUIST - 1e-9)) bad.push(`${tag}: finest period ${f.finish.periodPx} published px, under the ${NYQUIST} px sampling floor`);
    const texelPx = tile / f.map.image.width * pxPerMetre;
    if (Math.abs(f.finish.periodTexels * texelPx - f.finish.periodPx) > 1e-9) bad.push(`${tag}: periodPx disagrees with periodTexels`);
    if (finish === 'ground') {
      const thinnest = Math.min(...f.map.image.log.rects.slice(1).map((r) => r.h));
      if (2 * thinnest * texelPx < NYQUIST - 1e-9) bad.push(`${tag}: a scratch ${thinnest} texels wide is ${(thinnest * texelPx).toFixed(2)} px, so its cycle is under ${NYQUIST} px`);
    }
  }
  if (finish === 'ground') {
    // the first proof drew every scratch horizontal, and a grazing camera merged them into frame 8's streaks
    const as = f.map.image.log.angles, scratchCount = f.map.image.log.rects.length - 1;
    if (as.length !== scratchCount || Math.max(...as) - Math.min(...as) < Math.PI / 2) bad.push(`${tag}: the ground scratches run in one direction, which streaks under a grazing camera`);
  }
  const fam = families(f.map.image.log), k = f.finish.coarsen;
  const want = finish === 'ground' ? [] : finish === 'face_mill' ? ['face_mill'] : ['face_mill', 'fly_cut'];
  if (fam.size !== want.length) bad.push(`${tag}: draws ${fam.size} arc families, the proven cure draws ${want.length}`);
  for (const w of want) {
    const sp = +(PROVEN[w].spacing * k).toFixed(3);
    if (fam.get(sp) !== PROVEN[w].passes) bad.push(`${tag}: ${w} draws ${fam.get(sp) || 0} passes at ${sp} texels, the proven cure draws ${PROVEN[w].passes}`);
  }
  return bad;
}

function plateProblems(K) {
  const bad = [];
  for (let n = 1; n <= 8; n++) {
    const o = { pockets: n, w: 0.12 + 0.06 * n, seed: n };
    const g = K.make('machined_plate', o), u = g.userData, spec = Object.assign({}, K.registry.machined_plate.options, o), tag = `machined_plate ${n} pockets`;
    if (!Array.isArray(u.pockets) || u.pockets.length !== n) { bad.push(`${tag}: publishes ${u.pockets && u.pockets.length} pockets`); continue; }
    const bb = new THREE.Box3().setFromObject(g);
    if (Math.abs(bb.min.y) > 1e-6 || Math.abs(bb.max.y - spec.h) > 1e-6) bad.push(`${tag}: stands ${bb.min.y} to ${bb.max.y}, not 0 to ${spec.h}`);
    for (const p of u.pockets) {
      if (Math.abs(p.floorY - (spec.h - spec.pocketDepth)) > 1e-9) bad.push(`${tag}: a floor at ${p.floorY}, not ${spec.h - spec.pocketDepth}`);
      if (p.x - p.w / 2 < bb.min.x + spec.wall - 1e-7 || p.x + p.w / 2 > bb.max.x - spec.wall + 1e-7 || p.d / 2 > bb.max.z - spec.wall + 1e-7) bad.push(`${tag}: a pocket runs into the wall`);
    }
    const walls = [];
    g.traverse((m) => { if (m.isMesh && Array.isArray(m.material)) walls.push(m); });
    if (walls.length !== 1 || !walls[0].geometry.groups.some((gr) => gr.materialIndex === 1)) bad.push(`${tag}: the pocket walls are not real geometry with their own material`);
    if (u.keepOrigin !== true) bad.push(`${tag}: publishes pockets but would be re-centred`);
  }
  return bad;
}

function check(body) {
  const K = kit(body), bad = [];
  for (const finish of ['face_mill', 'fly_cut', 'ground'])
    for (const metal of ['copper', 'steel', 'aluminium', 'blued'])
      for (const scale of [null, 1, 0.5, 0.25, 0.1])
        for (const tile of [0.2, 0.4, 0.78])
          bad.push(...finishProblems(K, finish, metal, scale ? CLOSE_PX_PER_M * scale : null, tile));
  bad.push(...plateProblems(K));
  return bad;
}

function mutate(body, from, to) {
  if (!body.includes(from)) throw new Error('self-test mutation anchor not found: ' + from);
  return body.split(from).join(to);
}

function selfTest(body) {
  let fails = 0;
  const t = (label, ok) => { console.log((ok ? 'ok   ' : 'FAIL ') + label); if (!ok) fails++; };
  t('the shipped kit is clean', check(body).length === 0);
  // Frame 8's pocket floors: one texel scratches, never coarsened, at the closest framing.
  const frame8 = mutate(body, 'const w = FINEST.ground / 2 * k;', 'const w = 1;');
  t("frame 8's one texel floor scratch is caught", check(frame8).some((m) => m.includes('ground') && m.includes('scratch')));
  // The Nyquist floor removed: every mark at its cure size whatever the subject's size.
  const noFloor = mutate(body, 'const k = texelPx ? Math.max(1, NYQUIST / (FINEST[finish] * texelPx)) : 1;', 'const k = 1;');
  t('a finish that is never coarsened for a small subject is caught', check(noFloor).some((m) => m.includes('sampling floor')));
  // Frame 5's 46 overlapping spot-face swirls in place of the fly cut's 3 passes.
  const frame5 = mutate(body, "if (finish === 'fly_cut') arcs(g, 'fly_cut', k, lite(0.2), dark(0.2), 3);", "if (finish === 'fly_cut') arcs(g, 'fly_cut', k, lite(0.2), dark(0.2), 46);");
  t("frame 5's 46 overlapping swirls are caught", check(frame5).some((m) => m.includes('fly_cut') && m.includes('passes')));
  t('ground scratches all in one direction are caught', check(mutate(body, 'g.rotate(a);', '')).some((m) => m.includes('one direction')));
  t('mipmaps off is caught', check(mutate(body, 't.generateMipmaps = true;', 't.generateMipmaps = false;')).some((m) => m.includes('mipmaps off')));
  t("the chassis's anisotropy 8 is caught", check(mutate(body, 't.anisotropy = 16;', 't.anisotropy = 8;')).some((m) => m.includes('anisotropy 8')));
  t('a plate whose pockets lose their wall material is caught',
    check(mutate(body, 'new THREE.Mesh(geo, [landMat, wallMat])', 'new THREE.Mesh(geo, [landMat, landMat]).geometry.clearGroups() || new THREE.Mesh(geo, landMat)')).some((m) => m.includes('real geometry')));
  console.log(fails ? `${fails} self-test case(s) failed` : 'self-test: every replayed defect is caught and the shipped kit is clean');
  return fails ? 1 : 0;
}

const body = installerBody(SRC);
if (process.argv.includes('--self-test')) process.exit(selfTest(body));
const bad = check(body);
for (const b of bad) console.log('FAIL ' + b);
console.log(bad.length ? `${bad.length} problem(s) in the kit's machined metal` : 'kit machined metal: every finish mips, holds the sampling floor and the proven passes; every plate is where it says');
process.exit(bad.length ? 1 : 0);
