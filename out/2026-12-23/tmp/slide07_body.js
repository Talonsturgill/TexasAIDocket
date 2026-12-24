<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

/* FRAME 7, THE SCORE (round 3, concept 2, THE EYEPIECE RETICLE). The view down the eyepiece: a lit round field of a stained
   aspirate, framed by the eyepiece's machined violet field stop. The system's gold detection boxes stand over the large cells;
   the large cell under the crosshair is missed and one small cell is boxed: some cells wrong. Engraved on the eyepiece reticle,
   in the field stop's own plane, a 100-graduation scale carries three filled rows: the top row runs the whole scale (every
   sample called right) and, set apart below it, the two cell-level scores read from window.FIG. One navy, no dial, no red.
   The field is flat in life (it is the image in the eyepiece), so the camera looks down the optical axis, tilted 14 degrees so
   every cell shows a lit dome, a side and a cast. Field radius is one scene unit. */
const RF = 1.0;                                     /* the field stop's radius */
const STOP_Y = 0.16, RET_Y = 0.152;                 /* the field stop plate and the reticle sit in one plane above the cells */
const LOOKP = [0, 0, -0.62], TILT = 14 * Math.PI / 180, DIST = 8.5, FOV = 24;
const CAM = [0.0, LOOKP[1] + DIST * Math.cos(TILT), LOOKP[2] + DIST * Math.sin(TILT)];
const KEY = { az: -55, el: 38 };
const SC_L = 1.2, SC_X0 = -SC_L / 2, SC_Z = 0.66;   /* the reticle scale: 100 graduations over SC_L, baseline at SC_Z */
const ROW_H = 0.036;

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  const shares = [['map50_pct', Number(FIG.map50_pct)], ['f1_pct', Number(FIG.f1_pct)]];
  shares.forEach(([k, v]) => { if (!(v > 0 && v < 100)) throw new Error('FIG.' + k + ' is not a share of the scale: ' + FIG[k]); });

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "The score", counter: "07 / 09", src: "c2 c3 c13 c14 c11", fit: { min: 74, max: 96, maxLines: 2 } });
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.5, far: 60, fog: 0.0 });
  TXT.frame(R, { fov: FOV, from: CAM, look: LOOKP });
  TXT.studio(R, Object.assign(CH.studioOpts(), { w: 30, d: 30, h: 14, radius: 3, y: -3.0 }));
  CH.KEY_SCALE = 0.7;
  TXT.deckRig(R, CH.rigSpec(W, 2.6, 4096), Object.assign(CH.rigOpts([0, 0, 0], { distance: 9, shadowFar: 22, normalBias: 0.002 }), { light: KEY }));
  CH.unacne(R, 0.002);

  const mat = (name, p, phys, surf) => { const m = phys ? new THREE.MeshPhysicalMaterial(p) : new THREE.MeshStandardMaterial(p); m.name = name; if (surf !== undefined) m.userData.txSurface = surf; return m; };
  const mesh = (geo, m, bevel) => { const me = new THREE.Mesh(geo, m); if (bevel === false) me.userData.txBevel = false; me.castShadow = me.receiveShadow = true; return me; };
  function rr(w, d, r) {
    const s = new THREE.Shape(), x = -w / 2, y = -d / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + d - r);
    s.quadraticCurveTo(x + w, y + d, x + w - r, y + d); s.lineTo(x + r, y + d); s.quadraticCurveTo(x, y + d, x, y + d - r);
    s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s;
  }
  const rng = CH.rng(7231);

  /* ---- THE FIELD: the lit glass of the aspirate, a pale rose ground with plasma mottling, glowing from the condenser below ---- */
  const plasma = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => {
    const bg = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w * 0.6); bg.addColorStop(0, '#fbf1f6'); bg.addColorStop(1, '#efd9ea');
    g.fillStyle = bg; g.fillRect(0, 0, w, h); const r = CH.rng(11);
    for (let i = 0; i < 900; i++) { const x = r() * w, y = r() * h, s = 6 + r() * 40; g.fillStyle = 'rgba(' + (200 + r() * 40 | 0) + ',150,200,' + (0.02 + r() * 0.05) + ')'; g.beginPath(); g.arc(x, y, s, 0, 7); g.fill(); }
    for (let i = 0; i < 2400; i++) { g.fillStyle = 'rgba(150,90,170,' + (0.05 + r() * 0.12) + ')'; g.fillRect(r() * w, r() * h, 1.6, 1.6); }
  });
  const fieldMat = mat('smear-field-glass', { color: 0xf6e6f0, map: plasma, emissive: 0xffeef6, emissiveMap: plasma, emissiveIntensity: 0.55, roughness: 0.7 }, false, false);
  const field = mesh(new THREE.CircleGeometry(RF * 1.25, 128), fieldMat, false); field.rotation.x = -Math.PI / 2; field.castShadow = false; field.name = 'field'; TXT.add(R, field, { cast: false });

  /* ---- THE CELLS: red cells as biconcave discs, lymphocytes as stained domes (violet clumped chromatin in rose cytoplasm) ---- */
  const chromatin = (seed, base, hi) => CH.canvasTex(THREE, 256, 256, (g, w, h) => {
    const r = CH.rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) { const x = r() * w, y = r() * h, s = 3 + r() * 14; g.fillStyle = r() < 0.5 ? 'rgba(40,10,80,' + (0.12 + r() * 0.25) + ')' : hi.replace('A', (0.1 + r() * 0.25).toFixed(2)); g.beginPath(); g.arc(x, y, s, 0, 7); g.fill(); }
  });
  const nucTex = chromatin(31, '#5b2a8c', 'rgba(150,100,210,A)');
  const nucMat = mat('stained-nucleus', { color: 0xffffff, map: nucTex, roughness: 0.38, emissive: 0x3a1470, emissiveIntensity: 0.25 }, false, 'skin');
  const cytoMat = mat('stained-cytoplasm', { color: CH.CYTO, roughness: 0.42, emissive: 0x7a2c5a, emissiveIntensity: 0.18, transparent: true, opacity: 0.92 }, false, 'skin');
  const rbcMat = mat('red-cell-eosin', { color: CH.RBC, roughness: 0.4, emissive: 0x8a3a3a, emissiveIntensity: 0.15 }, false, 'skin');
  const domeGeo = (r, hgt) => { const pts = []; for (let i = 0; i <= 20; i++) { const a = i / 20; pts.push(new THREE.Vector2(r * Math.sin(a * Math.PI / 2) , hgt * Math.cos(a * Math.PI / 2))); } pts.push(new THREE.Vector2(r * 1.0, 0)); return new THREE.LatheGeometry(pts.map((p, i) => new THREE.Vector2(r * Math.sin(Math.min(1, i / 20) * Math.PI / 2), hgt * Math.cos(Math.min(1, i / 20) * Math.PI / 2))), 64); };
  const rbcGeo = (() => { const r = 0.062, pts = []; for (let i = 0; i <= 24; i++) { const u = i / 24, x = r * u; const y = 0.006 + 0.012 * Math.pow(u, 2) * (1 - Math.pow(u, 6)) + 0.004 * (1 - u); pts.push(new THREE.Vector2(x, y)); } pts.push(new THREE.Vector2(r, 0.004)); pts.push(new THREE.Vector2(r * 0.98, 0)); return new THREE.LatheGeometry(pts, 48); })();

  const cells = [];
  const fits = (x, z, r) => {
    if (Math.hypot(x, z) > RF * 1.08 - r) return false;
    for (const c of cells) if (Math.hypot(c.x - x, c.z - z) < (c.r + r) * 1.12) return false;
    return true;
  };
  /* the two misreads sit where the eye lands: the large cell under the crosshair, missed; a small cell beside it, boxed */
  const MISSED = { x: 0.0, z: -0.12, r: 0.13, large: true, role: 'missed' };
  const WRONG = { x: 0.3, z: -0.02, r: 0.072, large: false, role: 'wrong' };
  cells.push(MISSED, WRONG);
  const LARGE_SPOTS = [[-0.52, -0.5], [0.42, -0.62], [-0.72, 0.02], [0.68, -0.18], [-0.3, 0.3], [0.5, 0.33], [-0.05, -0.78], [-0.4, -0.22]];
  LARGE_SPOTS.forEach(([x, z]) => cells.push({ x: x + (rng() - 0.5) * 0.06, z: z + (rng() - 0.5) * 0.06, r: 0.12 + rng() * 0.02, large: true, role: 'boxed' }));
  let tries = 0, nSmall = 0;
  while (nSmall < 13 && tries < 6000) { tries++; const x = (rng() * 2 - 1) * RF, z = (rng() * 2 - 1) * RF * 0.75 - 0.1, r = 0.066 + rng() * 0.012; if (z > 0.4) continue; if (fits(x, z, r)) { cells.push({ x, z, r, large: false, role: 'small' }); nSmall++; } }
  const nLarge = cells.filter((c) => c.large).length;
  if (nLarge !== 9 || nSmall !== 13) throw new Error('cells placed ' + nLarge + ' large, ' + nSmall + ' small');
  const rbcs = []; tries = 0;
  while (rbcs.length < 70 && tries < 20000) { tries++; const x = (rng() * 2 - 1) * RF * 1.1, z = (rng() * 2 - 1) * RF * 1.1, r = 0.062; if (fits(x, z, r)) { const c = { x, z, r, large: false, role: 'rbc' }; cells.push(c); rbcs.push(c); } }

  const cellGroup = new THREE.Group(); cellGroup.name = 'cells';
  cells.forEach((c, i) => {
    if (c.role === 'rbc') { const m = mesh(rbcGeo, rbcMat, false); m.position.set(c.x, 0.001, c.z); m.rotation.y = rng() * 6; m.scale.setScalar(0.9 + rng() * 0.2); cellGroup.add(m); return; }
    const g = new THREE.Group();
    if (c.large) { const cy = mesh(domeGeo(c.r * 1.0, 0.028), cytoMat, false); g.add(cy); const n = mesh(new THREE.SphereGeometry(c.r * 0.78, 48, 24), nucMat, false); n.scale.set(1, 0.42, 1); n.position.set((rng() - 0.5) * c.r * 0.15, 0.012, (rng() - 0.5) * c.r * 0.15); g.add(n); }
    else { const cy = mesh(domeGeo(c.r, 0.02), cytoMat, false); g.add(cy); const n = mesh(new THREE.SphereGeometry(c.r * 0.86, 40, 20), nucMat, false); n.scale.set(1, 0.48, 1); n.position.y = 0.006; g.add(n); }
    g.position.set(c.x, 0.0015, c.z); g.rotation.y = rng() * 6; cellGroup.add(g);
  });
  TXT.add(R, cellGroup);

  /* ---- THE SYSTEM'S CALLS: gold detection boxes, a bevelled frame standing over each cell it boxed. Gold means one thing on this
     deck, an intermediate-to-large lymphocyte as the system called it. ---- */
  const boxedCells = cells.filter((c) => c.role === 'boxed' || c.role === 'wrong');
  if (boxedCells.indexOf(MISSED) >= 0 || boxedCells.indexOf(WRONG) < 0 || WRONG.large || !MISSED.large || boxedCells.length !== nLarge) throw new Error('the misread cells are not drawn as planned');
  const goldMat = mat('detection-box-gold', { color: CH.ACCENT, emissive: CH.ACCENT, emissiveIntensity: 0.42, roughness: 0.5, metalness: 0.0 }, false, false);
  const boxes = [];
  boxedCells.forEach((c) => {
    const b = c.r * 1.42, s = 0.03, sh = rr(2 * b, 2 * b, b * 0.24), hole = rr(2 * b - 2 * s, 2 * b - 2 * s, Math.max(0.004, b * 0.24 - s));
    sh.holes.push(new THREE.Path(hole.getPoints(16)));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.006, bevelEnabled: true, bevelThickness: 0.003, bevelSize: 0.003, bevelSegments: 3, curveSegments: 12 });
    geo.rotateX(-Math.PI / 2);
    const m = mesh(geo, goldMat.clone(), false); m.material.name = 'detection-box-gold'; m.position.set(c.x, 0.05, c.z); m.name = 'box-' + c.role; cellGroup.add(m); boxes.push(m);
  });

  /* ---- THE FIELD STOP: the eyepiece's machined violet diaphragm, lathe-turned rings, a polished knife edge round the field ---- */
  const lathe = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => { const r = CH.rng(3); g.fillStyle = '#dcdcff'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 700; i++) { const rad = r() * w * 0.72; g.strokeStyle = r() < 0.5 ? 'rgba(255,255,255,' + (0.03 + r() * 0.06) + ')' : 'rgba(40,30,130,' + (0.03 + r() * 0.07) + ')'; g.lineWidth = 0.6 + r() * 1.6; g.beginPath(); g.arc(w / 2, h / 2, rad, 0, 7); g.stroke(); } });
  const stopMat = mat('anodized-alu-field-stop', { color: 0x7564f0, map: lathe, bumpMap: lathe, bumpScale: 0.4, metalness: 0.22, roughness: 0.44 }, false, 'brushed');
  { const outer = new THREE.Shape(); outer.absarc(0, 0, 9, 0, Math.PI * 2, false); const hole = new THREE.Path(); hole.absarc(0, 0, RF + 0.02, 0, Math.PI * 2, true); outer.holes.push(hole);
    const geo = new THREE.ExtrudeGeometry(outer, { depth: 0.05, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.02, bevelSegments: 5, curveSegments: 160 });
    geo.rotateX(-Math.PI / 2); const sm = mesh(geo, stopMat, false); sm.position.y = STOP_Y; sm.name = 'field-stop'; sm.receiveShadow = true; TXT.add(R, sm);
    lathe.wrapS = lathe.wrapT = THREE.ClampToEdgeWrapping; lathe.repeat.set(1 / 18, 1 / 18); lathe.offset.set(0.5, 0.5); }
  const chrome = mat('polished-steel-knife-edge', { color: 0xd2d8fa, metalness: 0.9, roughness: 0.2 }, false, 'metal');
  const knife = mesh(new THREE.TorusGeometry(RF + 0.012, 0.012, 16, 200), chrome, false); knife.rotation.x = Math.PI / 2; knife.position.y = STOP_Y + 0.005; TXT.add(R, knife);
  [1.28, 1.62].forEach((rad, i) => { const t = mesh(new THREE.TorusGeometry(rad, 0.008 - i * 0.002, 12, 220), chrome, false); t.rotation.x = Math.PI / 2; t.position.y = STOP_Y + 0.07; TXT.add(R, t); });
  const AQUA = mat('reticle-glass-edge', { color: 0x46c9b0, roughness: 0.1, emissive: 0x1f9e88, emissiveIntensity: 0.5 }, false, false);
  const fringe = mesh(new THREE.TorusGeometry(RF + 0.03, 0.006, 10, 200), AQUA, false); fringe.rotation.x = Math.PI / 2; fringe.position.y = STOP_Y + 0.072; fringe.castShadow = false; TXT.add(R, fringe);

  /* ---- THE RETICLE, engraved navy on the eyepiece glass in the field stop's plane: a crosshair through the missed cell, and a
     100-graduation scale with three filled rows. Top: the whole scale, every sample called right. Below, set apart: the two
     cell-level scores, read from FIG. One hue, one intensity. ---- */
  const ink = mat('reticle-engraving', { color: 0x141a62, roughness: 0.6, emissive: 0x0a0f45, emissiveIntensity: 0.4 }, false, false);
  const reticle = new THREE.Group(); reticle.name = 'reticle';
  const line = (x0, x1, z0, z1, y) => { const m = mesh(new THREE.BoxGeometry(Math.max(0.0001, x1 - x0), 0.0016, Math.max(0.0001, z1 - z0)), ink, false); m.position.set((x0 + x1) / 2, y || RET_Y, (z0 + z1) / 2); m.receiveShadow = false; reticle.add(m); return m; };
  const CW = 0.0055;
  line(-RF, -MISSED.r * 1.6, MISSED.z - CW / 2, MISSED.z + CW / 2); line(MISSED.r * 1.6, RF, MISSED.z - CW / 2, MISSED.z + CW / 2);
  line(-CW / 2, CW / 2, -RF, MISSED.z - MISSED.r * 1.6); line(-CW / 2, CW / 2, MISSED.z + MISSED.r * 1.6, SC_Z - 0.32);
  /* the scale's baseline and its 101 graduations */
  line(SC_X0, SC_X0 + SC_L, SC_Z - 0.003, SC_Z + 0.003);
  for (let i = 0; i <= 100; i++) {
    const x = SC_X0 + SC_L * i / 100, major = i % 10 === 0, mid = i % 5 === 0, L = major ? 0.07 : mid ? 0.045 : 0.026, w = major ? 0.0062 : 0.0036;
    line(x - w / 2, x + w / 2, SC_Z - 0.003, SC_Z - 0.003 + L * 0 + L);
  }
  /* the zero and hundred lines rise through all three rows */
  const ROWS_Z = [SC_Z - 0.30, SC_Z - 0.135, SC_Z - 0.075];     /* row centres: samples (apart), mAP50, F1 */
  [SC_X0, SC_X0 + SC_L].forEach((x) => line(x - 0.004, x + 0.004, ROWS_Z[0] - ROW_H, SC_Z));
  const fills = [];
  const rows = [['samples_all', 100], shares[0], shares[1]];
  rows.forEach(([key, pct], i) => {
    const len = SC_L * pct / 100;
    const geo = new THREE.BoxGeometry(len, 0.004, ROW_H); geo.translate(len / 2, 0, 0);
    const m = mesh(geo, ink.clone(), false); m.material.name = 'reticle-engraving'; m.position.set(SC_X0, RET_Y, ROWS_Z[i]); m.name = 'row-' + key; m.receiveShadow = false; reticle.add(m); fills.push(m);
    geo.computeBoundingBox(); const bb = geo.boundingBox, drawn = bb.max.x - bb.min.x;
    if (Math.abs(drawn - len) > 1e-6 || Math.abs(drawn / SC_L * 100 - pct) > 1e-4 || Math.abs(bb.min.x) > 1e-6) throw new Error('row ' + key + ' drawn at ' + (drawn / SC_L * 100) + ' of the scale for ' + pct);
  });
  if (fills.length !== 3 || Math.abs(fills[0].geometry.boundingBox.max.x - SC_L) > 1e-6) throw new Error('the sample row must run the whole scale');
  TXT.add(R, reticle);
  reticle.traverse((m) => { if (m.isMesh) m.receiveShadow = false; });

  CH.pool(THREE, TXT, R, [0, 0, -0.2], { radius: 1.6, i: 2.6, penumbra: 0.9, color: 0xf6f4ff, normalBias: 0.002 });

  /* ---- THE ACTING: the system sweeps the field, its gold boxes landing one after another; the two cell-level rows run out from the
     zero line to their scores while the sample row stays whole. t = 0 is the still. ---- */
  const CYCLE = 4.75;
  boxes.forEach((b, i) => {
    TXT.act(R, b, 'fn', { name: 'box-call-' + i, fn: (t, obj, rest) => {
      let k = 1; if (t > 0.01) { const u = (t % CYCLE) / CYCLE, on = 0.08 + i * 0.045; k = u < on ? 0.12 : 1 + 0.5 * Math.max(0, 1 - (u - on) * 12); }
      obj.material.emissiveIntensity = 0.42 * k; obj.position.y = rest.position.y + (k < 0.5 ? 0.04 : 0);
    } });
  });
  fills.slice(1).forEach((f, i) => {
    TXT.act(R, f, 'fn', { name: 'score-run-' + i, fn: (t, obj, rest) => {
      let k = 1; if (t > 0.01) { const u = (t % CYCLE) / CYCLE, a = Math.min(1, Math.max(0, (u - 0.5 - i * 0.06) / 0.35)); k = Math.max(0.002, a * a * (3 - 2 * a)); }
      obj.scale.x = rest.scale.x * k;
    } });
  });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.scale(2, 2);
    cx.drawImage(gl, 0, 0, CH.W, CH.H);
    [".kick", ".count", ".tx-site", ".src"].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.32, fade: 80 }); });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.4, fade: 170 });
    TXLOOK.footWash(cx, { tone: CH.TONE, a: 0.28, height: 160 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
</script>
</body>
</html>
