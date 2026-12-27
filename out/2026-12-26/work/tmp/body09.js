<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

const FOV = 40;
const CAM = [0, 4.5, -60];          /* from a workboat's wheelhouse deck, 4.5 m over the water */
const AZ = 65 * Math.PI / 180;      /* looking along the coast toward the far shore; the low sun is behind and to the right */
const PILE_D = 20, PILE_R = -1.5;   /* the hanging pile: 20 m out, a little left of the line of sight */
const PILE_L = 8, PILE_W = 0.91;    /* an 8 m, 36 inch square precast pile */
const FOOT = PILE_L / 10;           /* its foot a tenth of its length above the water: lifted, not yet down */
const CAP_H = 0.42;                 /* the painted cap, the deck's accent */
const TIP_Y = 14.2;                 /* the boom tip, out of frame above the pile */

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  const keys = Object.keys(FIG).sort().join(',');
  if (keys !== 'payment_second') throw new Error('FIG must carry exactly payment_second: ' + keys);
  if (!Number.isFinite(FIG.payment_second) || FIG.payment_second <= 0) throw new Error('payment_second must be a positive amount');
  const PAYMENTS_DUE = Object.keys(FIG).length;   /* one payment named, one pile in the air */

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "Next on the page", counter: "09 / 09", src: "c8 c21", fit: { min: 56, max: 66, maxLines: 3 } });
  /* the type stack sits on the water, bottom right, its last line clear of the furniture band */
  { const hk = document.getElementById('hook'), dk = document.getElementById('dek');
    const stack = hk.getBoundingClientRect().height + (+dk.dataset.follow) + dk.getBoundingClientRect().height;
    hk.style.top = Math.round(CH.H - 150 - stack) + 'px'; CH.follow(); }
  const TYPE_TOP = document.getElementById('hook').getBoundingClientRect().top;
  const TYPE_LEFT = document.getElementById('hook').getBoundingClientRect().left;

  const fx = Math.sin(AZ), fz = Math.cos(AZ), rx = -fz, rz = fx;
  const wp = (d, r, y) => [CAM[0] + fx * d + rx * r, y, CAM[2] + fz * d + rz * r];
  const FACE = AZ + Math.PI;          /* an object's +z turned to face the camera */

  const W2 = Object.assign({}, W, { horizon: 0xffa98e, haze: 0xff9d7c, clouds: 0.62, exposure: 1.04 });
  const R = CH.stage(TXT, gl, W2, { fov: FOV, near: 0.3, far: 6000, fog: W.fogDensity * 0.22 });
  const PILE_MID = wp(PILE_D, PILE_R, FOOT + PILE_L / 2);
  TXT.frame(R, { fov: FOV, from: CAM, look: PILE_MID });
  const look = CH.aim(THREE, R, TXT, CAM, PILE_MID, 392, 640, FOV);
  TXT.frame(R, { fov: FOV, from: CAM, look });
  TXT.sky(R, W2);

  /* ---- THE WATER: calm, turquoise to cobalt, a fine cat's paw ripple so it holds light, a little transparent for the reflections ---- */
  CH.sea(THREE, R, { calm: 1, x: 200, width: 520, opacity: 0.76, tint: 0x46d6c8, mid: 0x1fb0b4, deep: 0x1668b8, foam: 0.7, ripple: 0.55, rough: 0.05 });
  const bed = new THREE.Mesh(new THREE.PlaneGeometry(2000, 2000), new THREE.MeshBasicMaterial({ name: 'deep-water-column', color: 0x0e5c86 }));
  bed.rotation.x = -Math.PI / 2; bed.position.set(200, -40, -200); bed.material.userData.txSurface = false; bed.userData.txBevel = false; R.scene.add(bed);
  CH.beach(THREE, R, { x: 200, width: 520, back: 150, dune: 3.2, color: 0xf6c088 });

  /* ---- THE FAR SHORE: the empty form tower of the cover, tiny, left of the pile ---- */
  { const rc = new THREE.Raycaster(); R.camera.updateMatrixWorld(true);
    const hzY = CH.project(THREE, R, wp(3000, 0, 0))[1];
    rc.setFromCamera(new THREE.Vector2(205 / CH.W * 2 - 1, 1 - (hzY + 4) / CH.H * 2), R.camera);
    const zt = 96, t = (zt - rc.ray.origin.z) / rc.ray.direction.z, xt = rc.ray.origin.x + rc.ray.direction.x * t;
    const tw = K.make('form_tower', { h: 24, w: 6, pour: 5 / 24, seed: 3 }); tw.position.set(xt, CH.sandY(xt, zt) - 0.2, zt); tw.rotation.y = FACE + 0.6; R.scene.add(tw); }

  /* ---- MATERIALS ---- */
  const paintRed = new THREE.MeshStandardMaterial({ name: 'steel-paint-boom-red', color: 0xd8432e, roughness: 0.42, metalness: 0.3 });
  const rope = new THREE.MeshStandardMaterial({ name: 'galv-steel-wire-rope', color: 0xa9b2bc, roughness: 0.38, metalness: 0.85 });
  const forged = new THREE.MeshStandardMaterial({ name: 'cast-steel-hook', color: 0x8d95a2, roughness: 0.32, metalness: 0.9 });
  const ropeTex = CH.canvasTex(THREE, 256, 64, (g, w, h) => {   /* three strand manila: twisted strands with a fibre tooth */
    g.fillStyle = '#c99b5c'; g.fillRect(0, 0, w, h); const r = CH.rng(77);
    for (let k = -4; k < 12; k++) { g.strokeStyle = 'rgba(90,58,28,0.55)'; g.lineWidth = 4; g.beginPath(); g.moveTo(k * 24, 0); g.lineTo(k * 24 + 40, h); g.stroke();
      g.strokeStyle = 'rgba(255,232,190,0.45)'; g.lineWidth = 3; g.beginPath(); g.moveTo(k * 24 + 9, 0); g.lineTo(k * 24 + 49, h); g.stroke(); }
    for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? 'rgba(80,50,20,0.25)' : 'rgba(255,240,210,0.25)'; g.fillRect(r() * w, r() * h, 3, 1); }
  }, [6, 1]);
  const manila = new THREE.MeshStandardMaterial({ name: 'manila-rope-fender', color: 0xffffff, map: ropeTex, roughness: 0.92 });
  manila.userData.txSurface = 'fabric';
  const rustTex = CH.canvasTex(THREE, 1024, 256, (g, w, h) => {
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); const r = CH.rng(909);
    for (let i = 0; i < 220; i++) { const x = r() * w, y0 = r() * h * 0.25, l = 30 + r() * h * 0.8, gr = g.createLinearGradient(0, y0, 0, y0 + l);
      gr.addColorStop(0, 'rgba(176,84,40,' + (0.25 + r() * 0.4) + ')'); gr.addColorStop(1, 'rgba(176,84,40,0)'); g.fillStyle = gr; g.fillRect(x, y0, 1 + r() * 5, l); }
    for (let i = 0; i < 50; i++) { g.fillStyle = 'rgba(255,255,255,' + (0.1 + r() * 0.2) + ')'; g.fillRect(r() * w, r() * h, 6 + r() * 30, 2 + r() * 8); }
    g.strokeStyle = 'rgba(20,30,70,0.55)'; g.lineWidth = 3; for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(k * w / 4, 0); g.lineTo(k * w / 4, h); g.stroke(); }
    g.beginPath(); g.moveTo(0, h * 0.5); g.lineTo(w, h * 0.5); g.stroke();
  }, [1 / 8, 1 / 2.6]);
  const hullMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-barge-hull', color: 0x2f56c4, map: rustTex, roughness: 0.6, metalness: 0.25 });
  const plateTex = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => {   /* deck plating: 1.5 x 6 m plates, weld seams, scuffs and rust bloom */
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); const r = CH.rng(311);
    for (let i = 0; i < 70; i++) { const x = r() * w, y = r() * h, q = 20 + r() * 90, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, 'rgba(170,90,50,' + (0.2 + r() * 0.3) + ')'); gr.addColorStop(1, 'rgba(170,90,50,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
    g.strokeStyle = 'rgba(40,40,60,0.6)'; g.lineWidth = 3;
    for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(0, k * h / 4); g.lineTo(w, k * h / 4); g.stroke(); }
    for (let k = 0; k <= 4; k++) { const o = (k % 2) * w / 2; for (let j = 0; j < 2; j++) { g.beginPath(); g.moveTo(o + j * w / 2 - 0.0, k * h / 4); g.lineTo(o + j * w / 2, (k + 1) * h / 4); g.stroke(); } }
    for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? 'rgba(50,50,70,0.18)' : 'rgba(255,255,255,0.2)'; g.fillRect(r() * w, r() * h, 2 + r() * 20, 1 + r() * 2); }
  }, [1 / 6, 1 / 6]);
  const deckMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-deck', color: 0x7f8db0, map: plateTex, roughness: 0.72, metalness: 0.2 });
  const strakeMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-rubbing-strake', color: 0xf0e6d6, map: rustTex, roughness: 0.55, metalness: 0.25 });

  /* ---- THE BARGE: its corner far out at the right edge, the crane's foot on it off frame ---- */
  const barge = new THREE.Group(); barge.name = 'crane-barge';
  const BL = 40, BB = 14, BH = 2.6, DRAFT = 0.9, DY = BH - DRAFT;
  { const hull = TXT.roundedBox(BL, BH, BB, 0.35, hullMat); K.uvBox(hull.geometry, 1); hull.position.set(BL / 2, BH / 2 - DRAFT, -BB / 2); barge.add(hull);
    const deck = TXT.roundedBox(BL - 0.4, 0.1, BB - 0.4, 0.04, deckMat); K.uvBox(deck.geometry, 1); deck.position.set(BL / 2, DY + 0.03, -BB / 2); barge.add(deck);
    /* chamfered rubbing strakes along both visible sides, a half round fender bar below */
    const sF = TXT.roundedBox(BL + 0.4, 0.36, 0.4, 0.14, strakeMat); K.uvBox(sF.geometry, 1); sF.position.set(BL / 2, DY - 0.2, 0.08); barge.add(sF);
    const sS = TXT.roundedBox(0.4, 0.36, BB + 0.4, 0.14, strakeMat); K.uvBox(sS.geometry, 1); sS.position.set(-0.08, DY - 0.2, -BB / 2); barge.add(sS);
    const fbF = TXT.roundedBox(BL, 0.2, 0.24, 0.09, strakeMat); fbF.position.set(BL / 2, 0.75, 0.06); barge.add(fbF);
    const fbS = TXT.roundedBox(0.24, 0.2, BB, 0.09, strakeMat); fbS.position.set(-0.06, 0.75, -BB / 2); barge.add(fbS);
    const boot = TXT.roundedBox(BL + 0.06, 0.5, BB + 0.06, 0.2, new THREE.MeshStandardMaterial({ name: 'antifouling-paint-boot-top', color: 0xa8323a, roughness: 0.6 })); boot.position.set(BL / 2, 0.05, -BB / 2); barge.add(boot);
    /* rope fenders hung over the side on short lanyards */
    const fender = (x, z, ry) => { const f = new THREE.Group();
      const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.32, 0.7, 8, 20), manila); body.position.y = 0; f.add(body);
      K.bar([0, 0.6, 0], [0, 1.3, 0.12], 0.025, manila, 6, f); f.position.set(x, DY - 1.25, z); f.rotation.y = ry; barge.add(f); };
    [2.5, 7.5, 12.5, 17.5].forEach((x) => fender(x, 0.42, 0)); [-2.5, -7.5].forEach((z) => fender(-0.42, z, Math.PI / 2));
    /* double bitts at the corner: two posts with caps on a doubler plate */
    const bitts = (x, z) => { const b = new THREE.Group(); const plate = TXT.roundedBox(1.5, 0.05, 0.7, 0.02, deckMat); plate.position.y = 0.025; b.add(plate);
      [-0.42, 0.42].forEach((o) => { K.cyl(0.17, 0.19, 0.62, forged, o, 0.05, 0, 24, b); K.cyl(0.24, 0.24, 0.06, forged, o, 0.67, 0, 24, b); });
      b.position.set(x, DY + 0.08, z); barge.add(b); return b; };
    bitts(1.6, -1.1); bitts(-0.0 + 1.1, -4.6).rotation.y = Math.PI / 2;
    /* a mooring line from the bitts, faked over the side */
    K.cable([1.2, DY + 0.5, -1.1], [3.4, DY + 0.5, 0.3], 0.12, 0.04, manila, barge);
    /* pipe handrail along both edges */
    const railM = new THREE.MeshStandardMaterial({ name: 'steel-paint-handrail', color: 0xf2e9dc, roughness: 0.45, metalness: 0.3 });
    for (let i = 0; i <= 14; i++) K.cyl(0.035, 0.035, 1.05, railM, 4 + i * 2.2, DY + 0.08, -0.3, 8, barge);
    for (let i = 0; i <= 4; i++) K.cyl(0.035, 0.035, 1.05, railM, 0.3, DY + 0.08, -6 - i * 2, 8, barge);
    [0.55, 1.05].forEach((hy) => { K.bar([4, DY + 0.08 + hy, -0.3], [4 + 14 * 2.2, DY + 0.08 + hy, -0.3], 0.03, railM, 8, barge); K.bar([0.3, DY + 0.08 + hy, -6], [0.3, DY + 0.08 + hy, -14 + 0.6], 0.03, railM, 8, barge); });
    /* the red nav lamp on its stanchion at the corner */
    const lens = new THREE.Mesh(new THREE.SphereGeometry(0.16, 20, 14), new THREE.MeshStandardMaterial({ name: 'red-nav-lamp-glass', color: 0xff3a2a, emissive: 0xff1a10, emissiveIntensity: 1.8, roughness: 0.2 }));
    lens.material.userData.txSurface = false; lens.position.set(0.6, DY + 1.6, -0.6); barge.add(lens); barge.userData.lamp = lens;
    K.cyl(0.05, 0.05, 1.5, railM, 0.6, DY, -0.6, 10, barge);
    barge.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }
  { const c = wp(62, 13.6, 0); barge.position.set(c[0], 0, c[2]); barge.rotation.y = FACE + 0.35; }
  R.scene.add(barge);
  barge.updateMatrixWorld(true);

  /* ---- THE BOOM: a red lattice from the barge, off the right edge, up to its tip above the pile ---- */
  const T = wp(PILE_D, PILE_R, TIP_Y);
  const F0 = new THREE.Vector3(9, DY + 2.4, -7).applyMatrix4(barge.matrixWorld).toArray();
  const boom = new THREE.Group(); boom.name = 'crane-boom';
  { const A = new THREE.Vector3(...F0), B = new THREE.Vector3(...T), ax = B.clone().sub(A), len = ax.length(); ax.normalize();
    const u = new THREE.Vector3(0, 1, 0).cross(ax).normalize(), v = ax.clone().cross(u).normalize();
    const corner = (s, i, j) => { const a = 0.85 * (1 - 0.55 * Math.max(0, (s - 0.8) / 0.2)); return A.clone().addScaledVector(ax, s * len).addScaledVector(u, i * a).addScaledVector(v, j * a).toArray(); };
    const C4 = [[1, 1], [-1, 1], [-1, -1], [1, -1]];
    C4.forEach(([i, j]) => K.bar(corner(0, i, j), corner(1, i, j), 0.09, paintRed, 10, boom));
    const n = Math.round(len / 1.6);
    for (let k = 0; k < n; k++) { const s0 = k / n, s1 = (k + 1) / n;
      for (let f = 0; f < 4; f++) { const p = C4[f], q = C4[(f + 1) % 4]; K.bar(corner(k % 2 ? s1 : s0, p[0], p[1]), corner(k % 2 ? s0 : s1, q[0], q[1]), 0.04, paintRed, 6, boom); }
      if (k % 3 === 0) for (let f = 0; f < 4; f++) { const p = C4[f], q = C4[(f + 1) % 4]; K.bar(corner(s0, p[0], p[1]), corner(s0, q[0], q[1]), 0.035, paintRed, 6, boom); } }
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.24, 32), paintRed); sh.position.copy(B); sh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), u); boom.add(sh);
    const backstay = new THREE.Vector3(-4, DY + 9, -7).applyMatrix4(barge.matrixWorld).toArray();
    [0.7, -0.7].forEach((o) => K.bar(T, [backstay[0], backstay[1], backstay[2] + o], 0.03, rope, 6, boom));
  }
  R.scene.add(boom);

  /* ---- THE PILE'S FACE: board formed precast concrete, 1 m by the pile's whole length, canvas top is the pile's top ----
     0.15 m boards with fins and grain, bug holes, a wet darker foot that sheets water, a green brown tide band and barnacles at the toe */
  const PXM = 512, TEXH = PILE_L * PXM;
  const paintPile = (bump) => (g, w, h) => {
    const r = CH.rng(bump ? 4402 : 4401);
    g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    const bh = 0.15 * PXM;
    for (let y = 0, k = 0; y < h; y += bh, k++) {          /* each board its own tone and grain */
      if (!bump) { g.fillStyle = r() < 0.5 ? 'rgba(196,150,108,' + (0.04 + r() * 0.08) + ')' : 'rgba(255,248,236,' + (0.06 + r() * 0.1) + ')'; g.fillRect(0, y, w, bh); }
      for (let i = 0; i < 26; i++) { const yy = y + r() * bh; g.strokeStyle = bump ? 'rgba(60,60,60,0.35)' : 'rgba(150,110,78,0.10)'; g.lineWidth = 1 + r() * 1.5; g.beginPath(); g.moveTo(r() * w * 0.3, yy); g.bezierCurveTo(w * 0.4, yy + (r() - 0.5) * 8, w * 0.6, yy + (r() - 0.5) * 8, w, yy + (r() - 0.5) * 6); g.stroke(); }
      g.fillStyle = bump ? 'rgba(235,235,235,0.9)' : 'rgba(130,96,70,0.22)'; g.fillRect(0, y - 1.5, w, 3);   /* the board joint fin */
    }
    for (let i = 0; i < 1400; i++) { const s0 = 0.8 + Math.pow(r(), 3) * 4.5, x = r() * w, y = r() * h; g.fillStyle = bump ? 'rgba(10,10,10,0.9)' : 'rgba(110,80,60,0.6)'; g.beginPath(); g.ellipse(x, y, s0, s0 * 0.8, 0, 0, 7); g.fill(); }
    const wetTop = h - 1.7 * PXM, tideTop = h - 0.75 * PXM;
    if (!bump) {
      /* the wet foot: darker, with ragged tongues where the water sheets down */
      const gw = g.createLinearGradient(0, wetTop - 60, 0, h); gw.addColorStop(0, 'rgba(120,86,66,0)'); gw.addColorStop(0.12, 'rgba(120,86,66,0.32)'); gw.addColorStop(1, 'rgba(96,70,58,0.5)'); g.fillStyle = gw; g.fillRect(0, wetTop - 60, w, h - wetTop + 60);
      for (let i = 0; i < 40; i++) { const x = r() * w, l = 60 + r() * 380; const gr = g.createLinearGradient(0, wetTop - l, 0, wetTop + 40); gr.addColorStop(0, 'rgba(120,86,66,0)'); gr.addColorStop(1, 'rgba(120,86,66,0.35)'); g.fillStyle = gr; g.fillRect(x, wetTop - l, 4 + r() * 14, l + 40); }
      /* the tide band: green brown film, ragged top edge */
      g.fillStyle = 'rgba(92,104,62,0.55)'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += 16) g.lineTo(x, tideTop + Math.sin(x * 0.05) * 14 + (r() - 0.5) * 30); g.lineTo(w, h); g.closePath(); g.fill();
      g.fillStyle = 'rgba(70,80,50,0.4)'; g.fillRect(0, h - 0.25 * PXM, w, 0.25 * PXM);
      /* bright water films catching the light */
      for (let i = 0; i < 120; i++) { g.fillStyle = 'rgba(255,255,255,' + (0.1 + r() * 0.25) + ')'; g.fillRect(r() * w, wetTop + r() * (h - wetTop), 1.5 + r() * 2.5, 10 + r() * 50); }
    }
    for (let i = 0; i < 320; i++) {   /* barnacles: white cones below the tide line */
      const x = r() * w, y = tideTop + 30 + r() * (h - tideTop - 34), s0 = 3 + r() * 7;
      if (bump) { const gr = g.createRadialGradient(x, y, 0, x, y, s0); gr.addColorStop(0, '#202020'); gr.addColorStop(0.35, '#f8f8f8'); gr.addColorStop(1, 'rgba(128,128,128,0)'); g.fillStyle = gr; }
      else g.fillStyle = 'rgba(244,236,220,0.85)';
      g.beginPath(); g.arc(x, y, s0, 0, 7); g.fill();
    }
  };
  const pileMap = CH.canvasTex(THREE, PXM, TEXH, paintPile(false), [1, 1 / PILE_L]);
  const pileBump = CH.dataTex(THREE, PXM, TEXH, paintPile(true), [1, 1 / PILE_L]);
  pileMap.offset.set(0.5, 0.5); pileBump.offset.set(0.5, 0.5);
  const pileMat = new THREE.MeshStandardMaterial({ name: 'cast-concrete-precast-pile', color: 0xf2d4a8, map: pileMap, bumpMap: pileBump, bumpScale: 2.2, roughness: 0.82 });
  pileMat.userData.txSurface = 'concrete';

  /* ---- THE PILE IN THE AIR: hook line, block, hook, two leg bridle, cast in lift loops, the pile ---- */
  function hanging() {
    const H = new THREE.Group(); H.name = 'hanging-pile';
    const base = FOOT - TIP_Y;                       /* the pile's foot, in the group's frame (origin at the boom tip) */
    const shaftL = PILE_L;
    const shaft = TXT.roundedBox(PILE_W, shaftL, PILE_W, 0.045, pileMat); K.uvBox(shaft.geometry, 1); shaft.position.y = base + shaftL / 2; shaft.name = 'precast-pile'; H.add(shaft);
    const cap = TXT.roundedBox(PILE_W + 0.014, CAP_H, PILE_W + 0.014, 0.05, CH.capPaint()); cap.position.y = base + PILE_L - CAP_H / 2 + 0.005; cap.name = 'pile-cap-required'; H.add(cap);
    const top = base + PILE_L, hookY = top + 1.75, blockY = hookY + 1.0;
    [1, -1].forEach((s) => {
      /* a galvanised strand lift loop cast into the top face */
      const loop = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.022, 10, 26, Math.PI), rope); loop.position.set(s * PILE_W * 0.27, top + 0.005, 0); loop.rotation.y = Math.PI / 2 * 0; H.add(loop);
      /* the shackle through it, and the bridle leg up to the hook */
      const bow = new THREE.Mesh(new THREE.TorusGeometry(0.075, 0.02, 10, 22, Math.PI * 1.3), forged); bow.position.set(s * PILE_W * 0.27, top + 0.16, 0); bow.rotation.set(0, Math.PI / 2, -Math.PI * 0.15); H.add(bow);
      K.bar([s * PILE_W * 0.27, top + 0.23, 0], [s * 0.05, hookY - 0.06, 0], 0.026, rope, 8, H);
      K.bar([s * PILE_W * 0.27 + s * 0.02, top + 0.23, 0.03], [s * 0.065, hookY - 0.07, 0.03], 0.017, rope, 6, H);
      const ferrule = K.cyl(0.04, 0.04, 0.12, forged, s * PILE_W * 0.24, top + 0.32, 0, 12, H); ferrule.rotation.z = s * 0.25;
    });
    const hook = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.06, 14, 40, Math.PI * 1.45), forged); hook.rotation.z = Math.PI * 0.78; hook.position.set(0.04, hookY + 0.02, 0); H.add(hook);
    K.bar([0.2, hookY + 0.1, 0], [0.02, hookY + 0.26, 0], 0.018, forged, 8, H);
    K.cyl(0.07, 0.07, 0.5, forged, 0, hookY + 0.2, 0, 16, H);
    K.cyl(0.12, 0.12, 0.12, forged, 0, hookY + 0.62, 0, 20, H);
    const block = TXT.roundedBox(0.6, 1.0, 0.44, 0.09, paintRed); block.position.set(0, blockY + 0.3, 0); H.add(block);
    [0.24, -0.24].forEach((z) => { const ch = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.05, 32), paintRed); ch.rotation.x = Math.PI / 2; ch.position.set(0, blockY + 0.42, z); H.add(ch);
      const boss = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.08, 16), forged); boss.rotation.x = Math.PI / 2; boss.position.set(0, blockY + 0.42, z * 1.2); H.add(boss);
      [[0.2, 0.1], [-0.2, 0.1], [0.2, 0.7], [-0.2, 0.7]].forEach(([bx, by]) => { const bolt = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.06, 10), forged); bolt.rotation.x = Math.PI / 2; bolt.position.set(bx, blockY + by, z * 0.98); H.add(bolt); }); });
    [0.17, -0.17].forEach((x) => K.bar([x, blockY + 0.8, 0], [x * 0.3, 0, 0], 0.028, rope, 8, H));
    H.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    return H;
  }
  const piles = [];
  for (let i = 0; i < PAYMENTS_DUE; i++) { const H = hanging(); H.position.set(...T); H.rotation.y = FACE - 0.42; R.scene.add(H); piles.push(H); }
  if (piles.length !== PAYMENTS_DUE || piles.length !== 1) throw new Error('drew ' + piles.length + ' piles in the air for ' + PAYMENTS_DUE + ' payment due');
  if (Math.abs(FOOT - PILE_L / 10) > 1e-9 || FOOT <= 0) throw new Error('the pile must hang clear of the water by a tenth of its length');

  /* ---- REFLECTIONS in the calm water ---- */
  const pileMirror = CH.mirror(THREE, R, piles[0], { a: 0.45 });
  const bargeMirror = CH.mirror(THREE, R, barge, { a: 0.55 });
  const fadeMirror = (root, depth, key) => root.traverse((m) => { if (!m.isMesh) return; const mt = m.material;
    mt.onBeforeCompile = (sh) => {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vMY;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvMY = (modelMatrix * vec4(transformed, 1.0)).y;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vMY;').replace('#include <dithering_fragment>', '#include <dithering_fragment>\ngl_FragColor.a *= smoothstep(-' + depth.toFixed(1) + ', -0.2, vMY);');
    };
    mt.customProgramCacheKey = () => 'mirrorfade-' + key + '-' + mt.name; mt.needsUpdate = true; });
  fadeMirror(pileMirror, 6.5, 'pile'); fadeMirror(bargeMirror, 3.0, 'barge');

  /* ---- DRIPS off the wet foot, falling through the gap into the water ---- */
  const dropM = new THREE.MeshPhysicalMaterial({ name: 'water-drop-glass', color: 0xf2fdff, roughness: 0.04, transmission: 0.4, transparent: true, opacity: 0.95, ior: 1.33, emissive: 0xfff0dc, emissiveIntensity: 0.35 });
  dropM.userData.txSurface = false;
  const footC = wp(PILE_D, PILE_R, 0), Y0 = FOOT - 0.03;
  for (let i = 0; i < 9; i++) {
    const d = new THREE.Mesh(new THREE.SphereGeometry(0.035, 12, 10), dropM); d.scale.y = 2.2; d.userData.txBevel = false;
    const ang = i * 2.1 + 0.4, rr = PILE_W * (0.2 + 0.07 * (i % 3));
    d.position.set(footC[0] + Math.cos(ang) * rr, Y0, footC[2] + Math.sin(ang) * rr); R.scene.add(d);
    const ph0 = i / 9, P = 0.8 + 0.13 * i;
    const dropPose = (t, o) => { const ph = ((t / P + ph0) % 1 + 1) % 1; o.position.y = Y0 * (1 - ph * ph); };
    dropPose(0, d); TXT.act(R, d, 'fn', { name: 'drip-' + i, fn: dropPose });
  }

  /* ---- RIPPLE RINGS where the foot dripped ---- */
  const foot = wp(PILE_D, PILE_R, 0.02), rings = [];
  for (let i = 0; i < 5; i++) {
    const g = new THREE.RingGeometry(0.9, 1.0, 128); g.rotateX(-Math.PI / 2);
    const m = new THREE.MeshBasicMaterial({ name: 'ripple-ring-light', color: 0xfff2dc, transparent: true, opacity: 0.6, depthWrite: false });
    m.userData.txSurface = false; const ring = new THREE.Mesh(g, m); ring.userData.txBevel = false; ring.position.set(foot[0], 0.03, foot[2]); R.scene.add(ring); rings.push(ring);
  }
  const RING_P = 3.2;
  const ringPose = (t, ring, i) => { const ph = ((t / RING_P + i / rings.length) % 1 + 1) % 1, s = 0.3 + ph * 1.6; ring.scale.set(s, 1, s); ring.material.opacity = 0.9 * Math.pow(1 - ph, 1.2); };
  rings.forEach((ring, i) => { ringPose(0, ring, i); TXT.act(R, ring, 'fn', { name: 'ripple-ring-' + i, fn: (t, o) => ringPose(t, o, i) }); });

  /* ---- THE LIGHT: last light from behind and to the right, low and warm ---- */
  const spec = CH.rigSpec(W2, 70, 4096); spec.key = Object.assign({}, spec.key, { color: 0xffbf80 });
  TXT.deckRig(R, spec, Object.assign(CH.rigOpts(wp(PILE_D + 6, PILE_R + 2, 4), { distance: 140, shadowFar: 320, normalBias: 0.03 }), { light: { az: -50, el: 10 } }));
  CH.unacne(R, 0.03);
  /* a warm kicker low behind the pile so its foot and the drips glow against the water */
  { const kick = new THREE.SpotLight(0xffc890, 60, 30, 0.35, 0.6, 1.6); const kp = wp(PILE_D + 8, PILE_R + 5, 1.2); kick.position.set(...kp); kick.target.position.set(...wp(PILE_D, PILE_R, FOOT + 0.8)); R.scene.add(kick, kick.target); }

  /* ---- THE FILM: the pile sways and turns on the hook, drips fall, rings spread, the barge's lamp blinks ---- */
  const sway = (t, o, rest, sgn) => { o.rotation.z = rest.rotation.z + sgn * 0.006 * Math.sin(2 * Math.PI * t / 6.4); o.rotation.x = rest.rotation.x + sgn * 0.004 * Math.sin(2 * Math.PI * t / 8.1); o.rotation.y = rest.rotation.y + 0.07 * Math.sin(2 * Math.PI * t / 9.5); };
  TXT.act(R, piles[0], 'fn', { name: 'pile-on-the-hook', fn: (t, o, rest) => sway(t, o, rest, 1) });
  TXT.act(R, pileMirror, 'fn', { name: 'pile-reflection', fn: (t, o, rest) => sway(t, o, rest, -1) });
  TXT.act(R, barge.userData.lamp, 'blink', { name: 'barge-nav-lamp', period: 1.6, duty: 0.5, low: 0.1 });

  /* ---- the type stays on the water, clear of the pile and the barge ---- */
  { const hz = CH.project(THREE, R, wp(3000, 0, 0))[1]; if (TYPE_TOP < hz + 50) throw new Error('the headline starts above the waterline: ' + TYPE_TOP + ' vs ' + hz);
    const pr = CH.project(THREE, R, wp(PILE_D, PILE_R + PILE_W, FOOT))[0]; if (pr > TYPE_LEFT - 20) throw new Error('the pile runs into the type column: ' + pr + ' vs ' + TYPE_LEFT); }
  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    ['.kick', '.count', '.tx-site', '.src'].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.5, fade: 90 }); });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.4, fade: 200 });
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
