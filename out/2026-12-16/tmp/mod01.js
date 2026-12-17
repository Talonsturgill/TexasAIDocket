<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

/* ---- REWORK r2: over the Falcon's shoulder. The camera stands at the lens's own height, a metre off the head, on the road side of
 * the pole; the head fills the left of the frame with its lit dusk gold glass bulging past the cowl, and its sightline runs down the
 * near lane to the silver blue sedan coming on with its headlamps lit. The pole stands on the left curb (v < 0) so right hand
 * traffic in the curb lane comes toward the lens. Local street frame: u along the road (the camera looks roughly +u), v across. ---- */
const LANES = 4, LANE_W = 3.6, PARKWAY = 1.8;
const RW = LANES * LANE_W;
const POLE_V = -(RW / 2 + 0.76 + PARKWAY / 2);   /* the Falcon mid parkway on the left curb */
const CAR_V = -(RW / 2 - LANE_W / 2);            /* the curb lane, traffic toward the lens */
const CAR_FRONT_U = 15;                          /* the sedan's nose 15 m down the lane from the pole */
const OFF_AXIS = 124 * Math.PI / 180;            /* the camera sits this far round from the lens axis, toward the road */
const CAM_D = 1.15;                              /* camera to lens, metres */
const HEAD_X = 236, CAR_X = 872;                 /* where the lens and the sedan land across the frame */
const HOR = 790;                                 /* the horizon's row: the camera is level at the lens's height */
const SUN_TURN = 122;

window.renderReady = (async () => {
  const TXT = init(THREE);
  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "A Round Rock curb", counter: "01 / 09", src: "c58 c52 c55 c61", fit: { min: 52, max: 66, maxLines: 6 } });
  const FIG = window.FIG;
  if (Object.keys(FIG).length !== 0) throw new Error('frame 1 FIG must be exactly {}: the cover draws no figure');

  const fb = CH.bearing(TXT, SUN_TURN), fx = fb[0], fz = fb[1], TH = Math.atan2(-fz, fx);
  const Wp = (u, y, v) => [u * fx - v * fz, y, u * fz + v * fx];
  const toUV = (x, z) => [x * fx + z * fz, -x * fz + z * fx];
  const place = (obj, u, v, yaw, y) => { const p = Wp(u, y || 0, v); obj.position.set(p[0], p[1], p[2]); obj.rotation.y = TH + (yaw || 0); TXT.add(R, obj); return obj; };

  const R = CH.stage(TXT, gl, W, { fov: 60, near: 0.02, far: 3000 });
  TXT.frame(R, { fov: 60, from: Wp(-1, 2.95, POLE_V + 1), look: Wp(20, 2.9, CAR_V) });
  TXT.sky(R, 'v2watch');
  TXT.deckRig(R, CH.rigSpec(W, 30, 4096), CH.rigOpts(Wp(7, 0, POLE_V + 3), { distance: 70, shadowFar: 160, normalBias: 0.02 }));
  CH.unacne(R, 0.02);

  /* ---- the land ---- */
  TXT.ground(R, { surface: 'lawn', color: 0x86a23c, size: 900, tile: 6, seed: 121601 });
  const road = K.make('road', { length: 220, lanes: LANES, sidewalk: true, parkway: PARKWAY, seed: 1216 });
  place(road, 40, 0, 0, 0.005);
  { const done = new Map();
    road.traverse((m) => { if (!m.isMesh || !m.material) return;
      if (!done.has(m.material)) { let c = null; const hx = m.material.color.getHexString();
        if (hx === '5b5237') { c = m.material.clone(); c.color = new THREE.Color(0x86a23c); c.name = 'turf-parkway'; }
        done.set(m.material, c || m.material); }
      m.material = done.get(m.material); }); }

  /* ---- the sedan in the curb lane, nose 15 m down from the pole, coming toward the lens with its headlamps lit ---- */
  const car = K.make('sedan', Object.assign({}, CH.CAR, { metallic: true }));
  const cs = car.userData.size || [2.05, 1.44, 4.88];
  place(car, CAR_FRONT_U + cs[2] / 2, CAR_V, -Math.PI / 2, 0.06); TXT.contact(R, car);
  car.updateMatrixWorld(true);
  for (const sx of [-1, 1]) { const p = car.localToWorld(new THREE.Vector3(sx * cs[0] * 0.33, cs[1] * 0.47, cs[2] * 0.49)); CH.lampGlow(THREE, R, [p.x, p.y, p.z], CH.LED, 0.85, 1.2); }
  const target = [CAR_FRONT_U, 0.5, CAR_V];   /* the front plate's height: what a plate reader reads */

  /* ---- THE FALCON. Its head yawed and tilted onto the sedan's front plate ---- */
  const yc = CH.POLE.height ? CH.POLE.height - 0.75 : 12 * 0.3048 - 0.75;
  const du = target[0] - 0, dv = target[2] - POLE_V, dh = Math.hypot(du, dv);
  const yaw = Math.atan2(du, dv), tilt = Math.atan2(yc - target[1], dh);
  const pr = K.make('plate_reader', Object.assign({}, CH.POLE, { state: 'on', ir: 0, yaw, tilt: -tilt, face: Math.atan2(-0.35, 1), footing: true }));
  place(pr, 0, POLE_V, 0); TXT.contact(R, pr);
  const kitHead = pr.userData.head; if (!kitHead) throw new Error('the Falcon has no head');

  /* the head rebuilt where the eye lands: a powder coated body, a bevelled sun cowl with a drip lip, a satin bezel, an anodised
   * barrel with a bright rim, the lit glass domed past the rim, a row of IR emitters, a strain relieved cable to the pole */
  const IN = 0.0254, HL = 8.75 * IN, HH = 5 * IN, HW = 2.875 * IN;
  const sm = (name, color, rough, metal, extra) => { const m = new THREE.MeshStandardMaterial(Object.assign({ color, roughness: rough, metalness: metal }, extra || {})); m.name = name; return m; };
  const M = {
    body: sm('housing-powdercoat-plastic', 0x272a31, 0.48, 0.12),
    cowl: sm('cowl-powdercoat-paint', 0x2d3038, 0.42, 0.15),
    bezel: sm('bezel-plastic-satin', 0x1c1e24, 0.35, 0.05),
    barrel: sm('lens-barrel-cast-metal', 0x34373f, 0.32, 0.75),
    rim: sm('lens-rim-brushed-metal', 0xc8cbd3, 0.22, 0.92),
    ir: sm('ir-emitter-glass', 0x3b1830, 0.12, 0.1),
    strap: sm('stainless-strap-brushed-metal', 0xb4b8c0, 0.28, 0.9),
    bolt: sm('bolt-cast-metal', 0x8c9097, 0.35, 0.85),
    cable: sm('cable-rubber', 0x1b1c22, 0.7, 0.0),
    jbox: sm('junction-box-plastic', 0x24262d, 0.5, 0.05),
    back: sm('backsheet-plastic-black', 0x1f2130, 0.62, 0.05),
    rail: sm('panel-rail-brushed-metal', 0xb9bcc4, 0.3, 0.85),
  };
  const rb = (w, h, d, r, m, x, y, z, parent) => { const b = TXT.roundedBox(w, h, d, r, m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; parent.add(b); return b; };
  const head = new THREE.Group(); head.position.copy(kitHead.position); head.rotation.order = 'YXZ'; head.rotation.y = kitHead.rotation.y; head.rotation.x = kitHead.rotation.x;
  pr.remove(kitHead); pr.add(head); pr.userData.head = head;
  rb(HW, HH, HL, 0.014, M.body, 0, 0, 0, head);
  rb(HW + 0.026, 0.012, HL + 0.075, 0.005, M.cowl, 0, HH / 2 + 0.011, 0.03, head);              /* the sun cowl */
  rb(HW + 0.026, 0.026, 0.01, 0.004, M.cowl, 0, HH / 2 + 0.001, HL / 2 + 0.066, head);           /* its drip lip */
  for (const s of [-1, 1]) rb(0.006, 0.03, HL + 0.06, 0.0025, M.cowl, s * (HW / 2 + 0.01), HH / 2 - 0.006, 0.025, head);  /* short skirts, above the glass */
  for (const s of [-1, 1]) rb(0.004, HH * 0.5, HL * 0.7, 0.0015, M.bezel, s * (HW / 2 + 0.001), -0.012, -0.01, head);     /* side seams */
  rb(HW - 0.004, HH - 0.004, 0.012, 0.005, M.bezel, 0, 0, HL / 2 + 0.004, head);                  /* the front bezel */
  const LZ = HL / 2 + 0.01, LY = 0.014;
  { const g = new THREE.CylinderGeometry(0.029, 0.031, 0.026, 32); const b = new THREE.Mesh(g, M.barrel); b.rotation.x = Math.PI / 2; b.position.set(0, LY, LZ + 0.013); b.castShadow = true; head.add(b); }
  { const t = new THREE.Mesh(new THREE.TorusGeometry(0.0295, 0.0035, 10, 40), M.rim); t.position.set(0, LY, LZ + 0.026); head.add(t); }
  const dome = new THREE.Mesh(new THREE.SphereGeometry(0.026, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2), CH.accentMat());
  dome.rotation.x = Math.PI / 2; dome.scale.set(1, 0.85, 1); dome.position.set(0, LY, LZ + 0.026); head.add(dome);
  for (let i = 0; i < 6; i++) { const e = new THREE.Mesh(new THREE.SphereGeometry(0.0042, 12, 8), M.ir); e.scale.z = 0.6; e.position.set(-0.0225 + i * 0.009, -0.035, LZ + 0.001); head.add(e); }
  for (const s of [-1, 1]) { const bt = new THREE.Mesh(new THREE.CylinderGeometry(0.0035, 0.0035, 0.004, 6), M.bolt); bt.rotation.x = Math.PI / 2; bt.position.set(s * 0.028, 0.05, LZ + 0.001); head.add(bt); }
  /* the cable: out of the body's rear foot, a sagging loop, into the pole under the lower band clamp */
  head.updateMatrix();
  { const a = new THREE.Vector3(0, -HH / 2 + 0.01, -HL / 2 + 0.03).applyMatrix4(head.matrix);
    const dir = new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw)), r = 2.875 * IN / 2;
    const b = new THREE.Vector3(dir.x * (r + 0.004), yc - 0.19, dir.z * (r + 0.004));
    const mid = a.clone().lerp(b, 0.5); mid.y -= 0.07;
    const cab = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([a, mid, b]), 24, 0.0045, 8), M.cable); cab.castShadow = true; pr.add(cab); }
  /* the battery box: two stainless band straps round box and pole, a bolt head on each */
  { const H = CH.POLE.height || 12 * 0.3048, r = 2.875 * IN / 2, bz = -(r + 0.045);
    for (const y of [H - 0.28, H - 0.42]) {
      rb(0.148, 0.02, 0.098, 0.003, M.strap, 0, y, bz, pr);
      const t = new THREE.Mesh(new THREE.TorusGeometry(r + 0.003, 0.004, 6, 24), M.strap); t.rotation.x = Math.PI / 2; t.position.y = y; pr.add(t);
      const bt = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.007, 0.008, 6), M.bolt); bt.rotation.x = Math.PI / 2; bt.position.set(0.04, y, bz - 0.051); pr.add(bt); } }
  /* the panels: a monocrystalline cell field under glass on the face, a black backsheet with a junction box and rails behind */
  { const cv = document.createElement('canvas'); cv.width = 600; cv.height = 1000; const g = cv.getContext('2d');
    g.fillStyle = '#b9bdd6'; g.fillRect(0, 0, 600, 1000);
    const cw = 600 / 6, ch = 1000 / 10;
    for (let i = 0; i < 6; i++) for (let j = 0; j < 10; j++) { const x = i * cw + 3, y = j * ch + 3, w = cw - 6, h = ch - 6, k = 9;
      const gr = g.createLinearGradient(x, y, x + w, y + h); gr.addColorStop(0, '#2a2f6e'); gr.addColorStop(1, '#1a1d4c'); g.fillStyle = gr;
      g.beginPath(); g.moveTo(x + k, y); g.lineTo(x + w - k, y); g.lineTo(x + w, y + k); g.lineTo(x + w, y + h - k); g.lineTo(x + w - k, y + h); g.lineTo(x + k, y + h); g.lineTo(x, y + h - k); g.lineTo(x, y + k); g.closePath(); g.fill();
      g.strokeStyle = 'rgba(190,196,230,0.16)'; g.lineWidth = 1; for (let f = 1; f < 16; f++) { g.beginPath(); g.moveTo(x, y + f * h / 16); g.lineTo(x + w, y + f * h / 16); g.stroke(); }
      g.strokeStyle = 'rgba(214,218,236,0.7)'; g.lineWidth = 2; for (const fb2 of [0.25, 0.5, 0.75]) { g.beginPath(); g.moveTo(x + fb2 * w, y); g.lineTo(x + fb2 * w, y + h); g.stroke(); } }
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const cellM = new THREE.MeshPhysicalMaterial({ map: tex, roughness: 0.14, metalness: 0.25, clearcoat: 1, clearcoatRoughness: 0.05 }); cellM.name = 'solar-glass-cells'; cellM.userData.txSurface = false;
    const panels = [];
    pr.traverse((m) => { if (m.isMesh && m.material && m.material.color && m.material.color.getHex() === 0x10151f) panels.push(m); });
    if (panels.length !== 2) throw new Error('expected two panel cell fields, found ' + panels.length);
    for (const cm of panels) { const p = cm.parent, pw = 21.25 * IN, ph = 28 * IN;
      const q = new THREE.Mesh(new THREE.PlaneGeometry(pw - 0.03, ph - 0.03), cellM); q.position.set(0, 0, 0.0226); q.userData.txBevel = false; p.add(q);
      p.traverse((m) => { if (m.isMesh && m.material && m.material.color && m.material.color.getHex() === 0xd8d8d2) m.material = M.back; });
      rb(0.12, 0.08, 0.024, 0.006, M.jbox, 0, ph * 0.28, -0.034, p);
      for (const y of [-ph * 0.3, ph * 0.3 - 0.06]) rb(pw - 0.05, 0.03, 0.022, 0.004, M.rail, 0, y, -0.032, p);
      for (const s of [-1, 1]) { const c = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(s * 0.04, ph * 0.28 - 0.04, -0.045), new THREE.Vector3(s * 0.07, ph * 0.05, -0.07), new THREE.Vector3(s * 0.02, -ph * 0.2, -0.05)]), 16, 0.004, 6), M.cable); p.add(c); } } }

  pr.updateMatrixWorld(true);
  const lensW = dome.getWorldPosition(new THREE.Vector3());
  { const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(dome.getWorldQuaternion(new THREE.Quaternion())).multiplyScalar(0.012);
    CH.lampGlow(THREE, R, [lensW.x + fwd.x, lensW.y + fwd.y, lensW.z + fwd.z], CH.ACCENT, 0.16, 0.12); }
  /* the lens must aim at the sedan: its axis within 2 degrees of the plate */
  { const ax = new THREE.Vector3(0, 1, 0).applyQuaternion(dome.getWorldQuaternion(new THREE.Quaternion()));
    const tw = Wp(target[0], target[1], target[2]); const to = new THREE.Vector3(tw[0], tw[1], tw[2]).sub(lensW).normalize();
    const err = Math.acos(Math.min(1, ax.dot(to))) * 180 / Math.PI; console.error('FRAME01 lens aim error ' + err.toFixed(2) + ' deg');
    if (err > 2) throw new Error('the lens does not aim at the sedan: ' + err.toFixed(1) + ' deg off'); }

  /* ---- the street behind: limestone ranch houses and live oaks, a cedar elm, one cool LED streetlight ---- */
  place(K.make('ranch_house', { material: 'limestone', seed: 3 }), 46, RW / 2 + 16, Math.PI);
  place(K.make('ranch_house', { material: 'limestone', seed: 7 }), 40, -RW / 2 - 15, 0);
  place(K.make('live_oak', { seed: 5, height: 9, spread: 15 }), 62, RW / 2 + 9, 0.6);
  place(K.make('live_oak', { seed: 9, height: 10, spread: 16 }), 26, -RW / 2 - 10, 2.1);
  place(K.make('cedar_elm', { seed: 2, height: 11, spread: 9 }), 95, RW / 2 + 12, 1.1);
  const sl = K.make('streetlight', {});
  place(sl, 58, POLE_V, 0); sl.updateMatrixWorld(true);
  { const s = sl.userData.size || [0.7, 9.1, 3.2]; const p = sl.localToWorld(new THREE.Vector3(0, s[1] - 0.35, s[2] - 0.45)); CH.lampGlow(THREE, R, [p.x, p.y, p.z], CH.LED, 1.4, 0); }

  /* ---- the camera: level at the lens's height, CAM_D off the glass, OFF_AXIS round from the lens's sightline toward the road ---- */
  const L2 = toUV(lensW.x, lensW.z), axA = Math.atan2(target[2] - L2[1], target[0] - L2[0]);
  const cA = axA + OFF_AXIS, CAM = [L2[0] + CAM_D * Math.cos(cA), lensW.y + 0.04, L2[1] + CAM_D * Math.sin(cA)];
  if (CAM[2] < POLE_V) throw new Error('the camera must stand on the road side of the pole');
  const aH = Math.atan2(L2[1] - CAM[2], L2[0] - CAM[0]), aC = Math.atan2(CAR_V - CAM[2], CAR_FRONT_U + 1 - CAM[0]);
  /* solve the look angle and focal length that put the lens at HEAD_X and the sedan at CAR_X */
  let lo = aH, hi = aC, aL = 0;
  for (let k = 0; k < 60; k++) { aL = (lo + hi) / 2; const fh = (HEAD_X - 540) / Math.tan(aH - aL), fc = (CAR_X - 540) / Math.tan(aC - aL); if (fh > fc) hi = aL; else lo = aL; }
  const FOC = (HEAD_X - 540) / Math.tan(aH - aL);
  if (!(FOC > 600 && FOC < 2000)) throw new Error('focal out of range ' + FOC);
  const FULLH = 2 * HOR, FULLFOV = 2 * Math.atan(HOR / FOC) * 180 / Math.PI, from = Wp(CAM[0], CAM[1], CAM[2]);
  TXT.frame(R, { fov: FULLFOV, from, look: Wp(CAM[0] + 50 * Math.cos(aL), CAM[1], CAM[2] + 50 * Math.sin(aL)) });
  R.camera.fov = FULLFOV; R.camera.aspect = 1080 / FULLH; R.camera.setViewOffset(1080, FULLH, 0, 0, 1080, 1350); R.camera.updateProjectionMatrix();
  const qL = CH.project(THREE, R, [lensW.x, lensW.y, lensW.z]), cw = Wp(CAR_FRONT_U, 0.7, CAR_V), qC = CH.project(THREE, R, cw);
  console.error('FRAME01 focal ' + FOC.toFixed(0) + ' px, lens at ' + qL.map(Math.round) + ', sedan nose at ' + qC.map(Math.round) + ', cam uv ' + CAM.map((x) => x.toFixed(2)));
  if (Math.abs(qL[0] - HEAD_X) > 6 || Math.abs(qC[0] - CAR_X) > 40) throw new Error('the lens or the sedan is not where the frame put it');

  /* the parkway turf, blade by blade: St. Augustine and taller dry bermuda heads, kept off the footing */
  { const rr = CH.rng(121616), blade = new THREE.ConeGeometry(0.008, 1, 4, 1); blade.translate(0, 0.5, 0);
    const greenM = new THREE.MeshStandardMaterial({ name: 'grass-blade-turf', color: 0x8fb046, roughness: 0.85 });
    const dryM = new THREE.MeshStandardMaterial({ name: 'grass-blade-dry', color: 0xc9b06a, roughness: 0.9 });
    const mk = (mat, n, hMin, hMax) => { const im = new THREE.InstancedMesh(blade, mat, n), q = new THREE.Object3D(); let k = 0;
      while (k < n) { const u = -3 + rr() * 34, v = POLE_V + (rr() - 0.5) * (PARKWAY - 0.08);
        if (Math.hypot(u, v - POLE_V) < 0.3) continue;
        const p = Wp(u, 0.03, v); q.position.set(p[0], p[1], p[2]); q.rotation.set((rr() - 0.5) * 0.7, rr() * 6.28, (rr() - 0.5) * 0.7);
        const h = hMin + rr() * (hMax - hMin); q.scale.set(1, h, 1); q.updateMatrix(); im.setMatrixAt(k++, q.matrix); }
      im.castShadow = true; im.receiveShadow = true; im.userData.txBevel = false; R.scene.add(im); return im; };
    mk(greenM, 26000, 0.04, 0.1); mk(dryM, 700, 0.1, 0.2); }

  TXT.weather(R, { grime: 0.3, height: 0.5, mottle: 0.08 });

  CH.follow();
  const cx = CH.develop(await TXT.snapshot(R, { stage: false }), gl);
  CH.seat(cx, { sel: '.hook, .dek', a: 0.5, fade: 170 });
  CH.seat(cx, { sel: '.src', a: 0.7, fade: 70 });
  CH.seat(cx, { sel: '.tx-site', a: 0.6, fade: 70 });
  TXLOOK.footWash(cx, { tone: CH.TONE, a: 0.36, height: 180 });
  TXDECK.finish(cx);
  return true;
})();
</script>