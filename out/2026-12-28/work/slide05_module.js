<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

/* THE SCALE, stated: every pillar's cap stands K_M metres above the floor per percentage point of its share, and the white rules on
 * the wall sit every RULE_STEP points (RULE_STEP * K_M metres), so the wall is the scale. The camera looks level along -z and is
 * lens shifted down, so the wall plane (z 0) is drawn at one scale from floor to ceiling: the heights compare honestly. */
const K_M = 0.14, RULE_STEP = 10;
const SX = [0, 4.6, 6.75, 8.3];          /* pillar centres along the wall, metres */
const PW = 1.1, PD = 0.42, PL_H = 0.11, CAP_H = 0.11;
const X_L = -1.35, X_R = 10.75;           /* the wall plane's left and right frame edges */
const CAM_D = 36, CAM_Y = 7.0, BASE_PX = 792;
const KEY = { az: -58, el: 38 };

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  /* ---- THE FIGURES ---- */
  const KEYS = ['share_other_vehicles', 'share_real', 'share_false', 'share_animals_people'];
  if (Object.keys(FIG).join(',') !== KEYS.join(',')) throw new Error('FIG must carry exactly ' + KEYS.join(', ') + ': ' + Object.keys(FIG).join(','));
  const SH = [FIG.share_other_vehicles, FIG.share_real, FIG.share_false, FIG.share_animals_people];
  if (!SH.every((v) => Number.isFinite(v) && v > 0)) throw new Error('a share is not a positive number');
  const tot = SH.reduce((a, b) => a + b, 0);
  if (tot !== 100) throw new Error('the four shares sum to ' + tot + ', not 100');
  const HT = SH.map((v) => v * K_M);
  if (Math.min(...HT) < PL_H + CAP_H + 0.08) throw new Error('the shortest pillar is too short for its plinth and cap at K_M ' + K_M);
  const labs = ['lab0', 'lab1', 'lab2', 'lab3'].map((id) => document.getElementById(id));
  labs.forEach((el, i) => { if (el.textContent !== SH[i] + '%') throw new Error('label ' + i + ' reads ' + el.textContent + ', FIG says ' + SH[i] + '%'); });

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "Before the AI", counter: "05 / 09", src: "c21 c25 c26 c27 c28 c29", fit: { min: 72, max: 88, maxLines: 2 } });

  const XC = (X_L + X_R) / 2, halfW = (X_R - X_L) / 2;
  const tanV = halfW * (CH.H / CH.W) / CAM_D, FOV = 2 * Math.atan(tanV) * 180 / Math.PI, F = (CH.H / 2) / tanV;
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.5, far: 400, fog: 0 });
  TXT.frame(R, { fov: FOV, from: [XC, CAM_Y, CAM_D], look: [XC, CAM_Y, 0] });
  /* THE LENS SHIFT: the window slides down the image plane so the wall's foot lands at BASE_PX with the camera still level */
  const DY = (CH.H / 2) + F * CAM_Y / CAM_D - BASE_PX;
  R.camera.setViewOffset(CH.W, CH.H, 0, DY, CH.W, CH.H); R.camera.updateProjectionMatrix();
  { const q0 = CH.project(THREE, R, [XC, 0, 0]), q1 = CH.project(THREE, R, [XC, HT[0], 0]), q2 = CH.project(THREE, R, [X_L, 0, 0]);
    if (Math.abs(q0[1] - BASE_PX) > 1 || Math.abs(q2[0]) > 1) throw new Error('the lens shift missed: base ' + q0[1].toFixed(1) + ' left ' + q2[0].toFixed(1));
    /* straight on: one scale on the wall plane, so pixel height over metres is the same for every pillar */
    const pxm = (q0[1] - q1[1]) / HT[0];
    [1, 2, 3].forEach((i) => { const a = CH.project(THREE, R, [SX[i], 0, 0]), b = CH.project(THREE, R, [SX[i], HT[i], 0]); if (Math.abs((a[1] - b[1]) / HT[i] - pxm) > 0.01 * pxm) throw new Error('pillar ' + i + ' is drawn at another scale'); }); }

  /* ---- THE ROOM: the tone's studio behind the lineup wall ---- */
  CH.KEY_SCALE = 1.4;
  TXT.studio(R, Object.assign(CH.studioOpts(), { w: 60, d: 50, h: 22, radius: 2.0, env: 0.6, hemi: 0.42 }));
  R.scene.traverse((m) => { if (m.userData && m.userData.txStudio) m.position.z = -1.2; });

  /* THE FLOOR: scuffed sealed concrete, tyre arcs and broom swirls ground in, saw cut joints */
  const floorPaint = (bump) => (g, w, h) => {
    const r = CH.rng(505);
    g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 30; i++) { const x = r() * w, y = r() * h, rr = 60 + r() * 260;
      const gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, bump ? 'rgba(0,0,0,.08)' : 'rgba(170,110,80,' + (0.05 + 0.08 * r()) + ')'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
    g.lineCap = 'round';
    for (let i = 0; i < 46; i++) { g.strokeStyle = bump ? 'rgba(0,0,0,.12)' : 'rgba(80,60,110,' + (0.05 + 0.08 * r()) + ')'; g.lineWidth = 6 + r() * 14;
      g.beginPath(); const cx = r() * w, cy = r() * h, rad = 200 + r() * 600, a0 = r() * 6.28; g.arc(cx, cy, rad, a0, a0 + 0.4 + r() * 0.9); g.stroke(); }
    for (let i = 0; i < 10; i++) { const cx = r() * w, cy = r() * h;
      for (let k = 0; k < 30; k++) { g.strokeStyle = bump ? 'rgba(0,0,0,.05)' : 'rgba(120,90,80,.05)'; g.lineWidth = 1.5; g.beginPath(); g.arc(cx, cy, 20 + k * 3.2, r() * 6, r() * 6 + 2.4); g.stroke(); } }
    for (let n = 0; n < 30000; n++) { g.fillStyle = r() < 0.5 ? (bump ? 'rgba(0,0,0,.25)' : 'rgba(130,90,70,.12)') : 'rgba(255,255,255,.2)'; g.fillRect(r() * w, r() * h, 1.6, 1.6); }
    g.fillStyle = bump ? 'rgba(0,0,0,.7)' : 'rgba(70,55,95,.35)';
    g.fillRect(0, h / 2 - 2, w, 4); g.fillRect(w / 2 - 2, 0, 4, h);
  };
  const fMap = CH.canvasTex(THREE, 1024, 1024, floorPaint(false), [5, 3]);
  const fBumpT = CH.canvasTex(THREE, 1024, 1024, floorPaint(true), [5, 3]); fBumpT.colorSpace = THREE.NoColorSpace;
  const floorMat = new THREE.MeshStandardMaterial({ name: 'conc-pad-floor', color: 0x8c7ae8, map: fMap, bumpMap: fBumpT, bumpScale: 1.2, roughness: 0.7 });
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), floorMat); floor.rotation.x = -Math.PI / 2; floor.position.set(XC, 0.002, 11); floor.receiveShadow = true; floor.userData.txBevel = false; TXT.add(R, floor);

  /* THE WALL: the kit's painted block (its own rules off), wider and taller than the frame, its joints softened to read as mortar */
  const wall = K.make('lineup_wall', { w: 30, h: 16, pitch: RULE_STEP * K_M, steps: 0, color: 0x2c64d4 });
  wall.position.set(XC, 0, 0); TXT.add(R, wall);
  wall.traverse((m) => { if (m.isMesh && m.material && m.material.name === 'rw-joint') { m.material = m.material.clone(); m.material.color.setHex(0x2c64d4).multiplyScalar(0.8); } });
  /* the wall's life: sun faded patches, touch up paint, scuffs at bumper height, rub marks and drips under the rules */
  { const WW = 30, WH = 16;
    const tex = CH.canvasTex(THREE, 3072, 1640, (g, w, h) => {
      const r = CH.rng(905), X = (x) => (x - (XC - WW / 2)) / WW * w, Y = (y) => (1 - y / WH) * h;
      for (let i = 0; i < 70; i++) { const x = r() * w, y = r() * h, rr = 80 + r() * 320, lite = r() < 0.45;
        const gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, lite ? 'rgba(170,200,255,' + (0.05 + 0.06 * r()) + ')' : 'rgba(18,22,80,' + (0.05 + 0.07 * r()) + ')'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
      for (let i = 0; i < 9; i++) { g.fillStyle = 'rgba(60,110,230,' + (0.18 + 0.12 * r()) + ')'; const x = r() * w, y = Y(1 + r() * 9); g.fillRect(x, y, 40 + r() * 120, 22 + r() * 60); }
      g.lineCap = 'round';
      SX.forEach((sx) => { for (let k = 0; k < 26; k++) { g.strokeStyle = 'rgba(20,20,60,' + (0.06 + 0.12 * r()) + ')'; g.lineWidth = 1.5 + r() * 4; const x = X(sx - 2.2 + r() * 4.4), y = Y(0.25 + r() * 0.8); g.beginPath(); g.moveTo(x, y); g.lineTo(x + 20 + r() * 90, y + (r() - 0.5) * 6); g.stroke(); } });
      for (let s = 1; s * RULE_STEP * K_M < WH; s++) { const y = Y(s * RULE_STEP * K_M); for (let k = 0; k < 40; k++) { const x = r() * w, L = 6 + r() * 40; g.strokeStyle = 'rgba(245,245,240,' + (0.08 + 0.14 * r()) + ')'; g.lineWidth = 1 + r() * 1.6; g.beginPath(); g.moveTo(x, y + 3); g.lineTo(x + (r() - 0.5) * 2, y + 3 + L); g.stroke(); } }
      g.fillStyle = 'rgba(15,20,60,0.22)'; g.fillRect(0, Y(0.28), w, Y(0) - Y(0.28));
    });
    const gm = new THREE.MeshStandardMaterial({ name: 'paint-wear-film', map: tex, transparent: true, depthWrite: false, roughness: 0.8 });
    gm.userData.txSurface = false;
    const grime = new THREE.Mesh(new THREE.PlaneGeometry(WW, WH), gm); grime.position.set(XC, WH / 2, 0.004); grime.receiveShadow = true; grime.userData.txBevel = false; R.scene.add(grime); }
  /* a coved concrete base course where the wall meets the floor */
  { const base = TXT.roundedBox(30, 0.16, 0.2, 0.03, new THREE.MeshStandardMaterial({ name: 'conc-base', color: 0xd9a888, roughness: 0.85 })); base.position.set(XC, 0.08, 0.06); base.castShadow = base.receiveShadow = true; TXT.add(R, base); }

  /* THE HEIGHT RULES: one raised white line every ten points across the whole wall, each casting a hairline shadow */
  const ruleMat = new THREE.MeshStandardMaterial({ name: 'white-line-paint', color: 0xf6f4ec, roughness: 0.45 });
  for (let s = 1; s * RULE_STEP * K_M < 15; s++) { const y = s * RULE_STEP * K_M;
    const l = TXT.roundedBox(30, 0.045, 0.022, 0.007, ruleMat); l.position.set(XC, y, 0.014); l.castShadow = true; l.name = 'rule-' + s; R.scene.add(l);
    /* a short tick at each half step, as a lineup wall carries */
    const t = TXT.roundedBox(30, 0.02, 0.016, 0.005, ruleMat); t.position.set(XC, y - RULE_STEP * K_M / 2, 0.012); t.name = 'half-' + s; R.scene.add(t); }

  /* THE PILLARS: painted cast pillars standing proud of the wall, scuffed concrete plinth, gloss enamel shaft, bullnosed cap.
   * The cap's top is exactly HT[i] above the floor. */
  const COLC = [0xff5a4a, 0x14b4a8, 0xffc22e, 0x9a5cf6];
  const plMat = new THREE.MeshStandardMaterial({ name: 'conc-plinth', color: 0xe6b894, roughness: 0.86 });
  const cols = [];
  for (let i = 0; i < 4; i++) {
    const c = new THREE.Group(); c.name = 'pillar-' + i; c.position.set(SX[i], 0, 0); TXT.add(R, c);
    const em = new THREE.MeshPhysicalMaterial({ name: 'enamel-paint-pillar-' + i, color: COLC[i], roughness: 0.32, clearcoat: 0.7, clearcoatRoughness: 0.22 });
    const cm = new THREE.MeshPhysicalMaterial({ name: 'enamel-paint-cap-' + i, color: new THREE.Color(COLC[i]).multiplyScalar(0.88), roughness: 0.28, clearcoat: 0.85, clearcoatRoughness: 0.18 });
    const pl = TXT.roundedBox(PW + 0.18, PL_H, PD + 0.16, 0.03, plMat); pl.position.set(0, PL_H / 2, (PD + 0.16) / 2); c.add(pl);
    const shH = HT[i] - PL_H - CAP_H;
    const sh = TXT.roundedBox(PW, shH, PD, 0.07, em); sh.position.set(0, PL_H + shH / 2, PD / 2); c.add(sh);
    /* two raked flutes down the face, one lit wall and one shadowed wall each */
    [-0.27, 0.27].forEach((fx) => { const fl = TXT.roundedBox(0.05, Math.max(0.02, shH - 0.16), 0.03, 0.012, new THREE.MeshPhysicalMaterial({ name: 'enamel-paint-flute-' + i, color: new THREE.Color(COLC[i]).multiplyScalar(0.8), roughness: 0.4, clearcoat: 0.5 })); fl.position.set(fx, PL_H + shH / 2, PD - 0.005); c.add(fl); });
    const nk = TXT.roundedBox(PW + 0.06, 0.035, PD + 0.06, 0.016, cm); nk.position.set(0, HT[i] - CAP_H + 0.0175, PD / 2 + 0.01); c.add(nk);
    const tpH = CAP_H - 0.035;
    const tp = TXT.roundedBox(PW + 0.16, tpH, PD + 0.16, tpH / 2 - 0.002, cm); tp.position.set(0, HT[i] - tpH / 2, PD / 2 + 0.02); c.add(tp);
    c.traverse((m) => { if (m.isMesh) { m.castShadow = m.receiveShadow = true; } });
    cols.push(c);
  }
  /* THE CHECK: each pillar's drawn height is its share times K_M, and they stand in the order of the shares */
  cols.forEach((c, i) => { c.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(c); if (Math.abs(bb.max.y - HT[i]) > 0.003 || bb.min.y > 0.003) throw new Error('pillar ' + i + ' spans ' + bb.min.y.toFixed(3) + ' to ' + bb.max.y.toFixed(3) + ', FIG gives ' + HT[i].toFixed(3)); });
  if (!(HT[0] > HT[1] && HT[1] > HT[2] && HT[2] > HT[3])) throw new Error('the pillars are not in the order of the shares');

  /* ---- THE SUSPECTS ---- */
  /* the sweeper in side profile, cab toward the rest of the lineup, its hopper running off the left edge */
  const sw = K.make('street_sweeper', { driver: false, beacon: true }); sw.rotation.y = Math.PI / 2; sw.position.set(0.55, 0, 2.05); TXT.add(R, sw); TXT.contact(R, sw);
  /* a red crossover, nose to the camera and turned a little so its panels read */
  const car = K.make('crossover', { color: 0xd02c44, metallic: true }); car.rotation.y = -0.32; car.position.set(SX[1] + 0.05, 0, 3.0); TXT.add(R, car); TXT.contact(R, car);
  /* the bicycle side on beside its stub of a pillar, a grackle on the saddle */
  const bike = K.make('bicycle', {}); bike.rotation.y = Math.PI / 2; bike.position.set(SX[3] + 1.35, 0, 0.75); TXT.add(R, bike); TXT.contact(R, bike);
  bike.updateMatrixWorld(true);
  const seatW = new THREE.Vector3(0, 0.975, -0.26).applyMatrix4(bike.matrixWorld);
  const bird = K.make('grackle', { headYaw: -0.5, beakOpen: 0.3 }); bird.scale.setScalar(1.75); bird.position.copy(seatW); bird.rotation.y = 0.75; TXT.add(R, bird);

  /* THE RINGS: the accent, painted in light on the floor round every thing the sensor flagged, the empty spot included */
  const RD = [{ x: 0.55, z: 2.05, rx: 3.45, rz: 1.75 }, { x: SX[1] + 0.05, z: 3.0, rx: 1.75, rz: 2.55 }, { x: SX[2], z: 1.35, rx: 0.95, rz: 0.92 }, { x: SX[3] + 1.35, z: 0.95, rx: 1.15, rz: 0.72 }];
  const rings = RD.map((d, i) => { const g = new THREE.Group(); g.add(CH.flag(THREE, { rx: d.rx, rz: d.rz, w: 0.34 })); g.position.set(d.x, 0.006, d.z); g.name = 'flag-' + i; R.scene.add(g); return g; });

  /* ---- THE LIGHT ---- */
  TXT.deckRig(R, CH.rigSpec(W, 30, 4096), Object.assign(CH.rigOpts([XC, 2.5, 1], { distance: 44, shadowFar: 120, normalBias: 0.02 }), { light: KEY }));
  CH.unacne(R, 0.02);
  /* THE LINEUP LAMPS: a hard downlight over each spot, above the frame, so each suspect stands in its own scallop of light */
  SX.forEach((x, i) => { const L = new THREE.SpotLight(0xfff1dc, 230, 0, 0.3, 0.5, 2); L.position.set(x + (i === 3 ? 0.6 : 0), 9.5, 2.4); L.target.position.set(x + (i === 3 ? 0.6 : 0), 2.2, 0.0); L.castShadow = false; L.name = 'lineup-lamp-' + i; R.scene.add(L); R.scene.add(L.target); });

  /* ---- THE LABELS at the head of each pillar ---- */
  [0, 1, 2, 3].forEach((i) => CH.pin(THREE, R, 'lab' + i, [SX[i], HT[i] + 0.16, PD], 0, 0));
  /* ---- THE TYPE: low over the floor, its top clear of the nearest ring and the car's nose ---- */
  { const lowest = Math.max(...RD.map((d) => CH.project(THREE, R, [d.x, 0, d.z + d.rz])[1]));
    const hk = document.getElementById('hook'), dk = document.getElementById('dek');
    const hh = hk.getBoundingClientRect().height, dh = dk.getBoundingClientRect().height;
    const top = Math.max(Math.round(lowest + 34), Math.round(1182 - dh - 18 - hh));
    hk.style.top = top + 'px'; CH.follow();
    document.title = JSON.stringify({ lowest: Math.round(lowest), top, foot: Math.round(top + hh + 18 + dh) }); }

  /* ---- THE FILM: the gutter brooms turn, the beacons flash, the grackle looks about and hops, the rings breathe ---- */
  const brooms = []; sw.traverse((o) => { if (o.name === 'gutter-broom') brooms.push(o); });
  if (brooms.length < 2) throw new Error('the sweeper has ' + brooms.length + ' gutter brooms');
  brooms.forEach((b, n) => TXT.act(R, b, 'spin', { name: 'gutter-broom-' + n, axis: 'y', speed: n % 2 ? -5 : 5 }));
  const beacons = []; sw.traverse((o) => { if (o.isMesh && o.geometry && o.geometry.type === 'CapsuleGeometry') beacons.push(o); });
  beacons.forEach((b, n) => TXT.act(R, b, 'blink', { name: 'beacon-' + n, period: 0.9, duty: 0.5, low: 0.15 }));
  TXT.act(R, bird, 'fn', { name: 'grackle', fn: (t, obj, rest) => { const k = Math.sin(2 * Math.PI * t / 2.2); obj.rotation.y = rest.rotation.y + 0.9 * k; obj.position.y = rest.position.y + 0.06 * Math.max(0, Math.sin(2 * Math.PI * t / 1.1)); } });
  rings.forEach((g, n) => TXT.act(R, g, 'pulse', { name: 'flag-' + n, amp: 0.06, period: 1.6 + 0.2 * n }));

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    [".kick", ".count"].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.45, fade: 90 }); });
    TXLOOK.footWash(cx, { tone: "explainer", w: CH.W, h: CH.H, height: 210, a: 0.72 });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.5, fade: 130 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
</script>
