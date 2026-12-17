/* THE STREET FRAME: the camera looks down local -z, right is +x. The near curb face runs along z at x = 0, the street to the
 * left (its centreline at x = -4.28), the sidewalk from x = 0.08 to 1.58 with its top at 0.19 m. The whole frame is turned
 * about y so the deck's key (az -70 el 14) arrives from the camera's left and a little behind it.
 * PANEL 2: his car is parked at the curb, its front toward the camera and its rear at z = -3; the camera stands on the
 * sidewalk beside its front door, eye 1.55 m, and looks back along the car. He stands on the sidewalk at the rear corner, one
 * hand on the trunk lid. The Falcon stands at the sidewalk's back edge just behind the car, its head yawed and tilted down at
 * his rear plate, so its lens faces him, and us, from about four metres. */
const FOV = 36;
const SIDE_Y = 0.19;
const CAR = [-1.15, 0, -0.56];        /* unrotated kit sedan: rear at local z -2.44, so the bumper sits at z -3.0 */
const MAN = [0.42, SIDE_Y, -3.35];    /* on the sidewalk at the car's rear corner */
const POLE = [1.3, SIDE_Y, -5.6];     /* the sidewalk's back edge, just behind the car */
const PLATE = [CAR[0], 0.62, CAR[2] - 2.46];   /* the rear plate, where the lens aims */
const EYE = [0.95, 1.55, -0.9];
const LENS_PRE = 0xc69a7e;   /* measured: renders as the deck accent after the grade */
let A = 0;
const toW = (p) => { const c = Math.cos(A), s = Math.sin(A); return [p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c]; };
const turn = (obj, p, rot) => { const w = toW(p); obj.position.set(w[0], w[1], w[2]); obj.rotation.y = (rot || 0) + A; return obj; };

window.renderReady = (async () => {
  const TXT = init(THREE); window.TXT = TXT;
  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "One car", counter: "05 / 09", src: "c76", fit: { min: 56, max: 72, maxLines: 4 } });
  const FIG = window.FIG;
  if (Object.keys(FIG).length !== 0) throw new Error('frame 5 FIG must be exactly {}: nothing this frame draws is a count');

  { const sd = TXT.sunDir(), h = Math.hypot(sd.x, sd.z), want = [-0.82, 0.42];
    A = Math.atan2(sd.x / h, sd.z / h) - Math.atan2(want[0], want[1]); }

  const WORLD = Object.assign({}, TXT.worlds.v2watch, { zenith: 0x231a6c, horizon: 0x8e66d2, haze: 0xe898b8, ground: 0xb8607a, stars: 0.18, clouds: 0.08, exposure: 1.06 });
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.05, far: 3000, fog: 0.004 });
  TXT.frame(R, { fov: FOV, from: toW(EYE), look: toW([0.6, 1.6, -6]) });
  TXT.sky(R, WORLD);
  TXT.deckRig(R, CH.rigSpec(WORLD, 30, 4096), CH.rigOpts(toW([0, 0, -3]), { distance: 70, shadowFar: 180, normalBias: 0.02 }));
  CH.unacne(R, 0.02);
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) l.shadow.radius = 3; });
  { const hemi = new THREE.HemisphereLight(0x9c8ae8, 0x4a2f7a, 0.35); R.scene.add(hemi); }

  /* ---- the ground: lawns, the street with its curb and sidewalks ---- */
  { const g = TXT.ground(R, { surface: 'lawn', size: 700, tile: 6, seed: 51216, color: 0x5f7a3a }); if (g && g.position) g.position.y = -0.02; }
  const road = K.make('road', { length: 160, lanes: 2, sidewalk: true, parkway: 0, seed: 12 });
  turn(road, [-4.28, 0, -40], Math.PI / 2); TXT.add(R, road);
  road.updateMatrixWorld(true); road.traverse((m) => { if (m.isMesh) { const bb = new THREE.Box3().setFromObject(m); if (bb.max.y > 2.5) m.visible = false; } });
  road.traverse((m) => { if (!m.isMesh || !m.material || !m.material.color) return;
    if (/asph/i.test(m.material.name || '')) { m.material = m.material.clone(); m.material.color.multiply(new THREE.Color(0xb8a0d8)); } });

  /* ---- his car: the kit sedan, glass that carries the sky, the cabin readable through it ---- */
  const car = K.make('sedan', CH.CAR);
  car.updateMatrixWorld(true);
  const bodyMeshes = []; car.traverse((m) => { if (m.isMesh) bodyMeshes.push(m); });
  car.traverse((m) => { if (!m.isMesh || !m.material) return; const nm = m.material.name || '';
    if (nm === 'v-platetext') m.visible = false;
    if (/glass/i.test(nm)) { m.material = m.material.clone(); m.material.color.set(0x241d48); m.material.transparent = true; m.material.opacity = 0.7;
      m.material.envMapIntensity = 2.6; m.material.roughness = 0.03; m.material.depthWrite = false; }
    if (/satin/i.test(nm)) { m.material = m.material.clone(); m.material.color.set(0x4a3f5e); m.material.roughness = 0.62; m.material.metalness = 0.05; } });
  const ray = new THREE.Raycaster();
  const hitAt = (o, d) => { ray.set(new THREE.Vector3(o[0], o[1], o[2]), new THREE.Vector3(d[0], d[1], d[2]).normalize());
    const hs = ray.intersectObjects(bodyMeshes, false).filter((h) => !/glass|lamp|plate|chrome/i.test(h.object.material.name || ''));
    if (!hs.length) throw new Error('the sedan body was not found at ' + JSON.stringify(o));
    const h = hs[0], n = h.face.normal.clone().transformDirection(h.object.matrixWorld);
    return h.point.clone().addScaledVector(n, 0.004); };
  const deckAt = (x, z) => hitAt([x, 3, z], [0, -1, 0]);
  { const fab = new THREE.MeshStandardMaterial({ color: 0x3a2f52, roughness: 0.9 }); fab.name = 'v-seat-fabric'; fab.userData.txSurface = 'fabric';
    const rb = TXT.roundedBox(1.36, 0.5, 0.16, 0.06, fab); rb.position.set(0, 0.86, -0.92); rb.rotation.x = 0.22; car.add(rb);
    for (const x of [-0.42, 0.42]) { const hr = TXT.roundedBox(0.24, 0.15, 0.09, 0.04, fab); hr.position.set(x, 1.17, -0.86); car.add(hr);
      const fs = TXT.roundedBox(0.5, 0.56, 0.14, 0.06, fab); fs.position.set(x * 0.9, 0.88, 0.12); fs.rotation.x = 0.2; car.add(fs);
      const fh = TXT.roundedBox(0.24, 0.16, 0.1, 0.04, fab); fh.position.set(x * 0.9, 1.24, 0.18); car.add(fh); } }
  /* the trunk point his hand rests on, read off the body (car frame: right side +x, rear -z) */
  const trunkL = deckAt(0.55, -2.05);
  turn(car, CAR, 0); TXT.add(R, car); TXT.contact(R, car);
  car.updateMatrixWorld(true);

  /* ---- the Falcon, behind the car, its head yawed and tilted down at his rear plate: the frame's only accent ---- */
  const toPl = [PLATE[0] - POLE[0], PLATE[2] - POLE[2]];
  const LP0 = K.make('plate_reader', Object.assign({}, CH.POLE, { state: 'on', ir: 0, tilt: 0 })).userData.lens;
  const TILT = Math.atan2(POLE[1] + LP0.y - PLATE[1], Math.hypot(toPl[0], toPl[1]) - Math.hypot(LP0.x, LP0.z) - 0.11);
  const pole = K.make('plate_reader', Object.assign({}, CH.POLE, { state: 'on', ir: 0, tilt: -TILT }));
  turn(pole, POLE, Math.atan2(toPl[0], toPl[1])); TXT.add(R, pole); TXT.contact(R, pole);
  const LP = pole.userData.lens; if (!LP) throw new Error('the plate reader published no lens point');
  const lensG = new THREE.Group(); lensG.position.set(LP.x, LP.y - 0.012, LP.z); lensG.rotation.order = 'YXZ'; lensG.rotation.x = TILT;
  /* the lit lens: glass and IR ring together, in the accent pre-compensated for the deck grade */
  const aMat = CH.accentMat().clone(); aMat.name = CH.accentMat().name; aMat.fog = false; aMat.toneMapped = false; aMat.color.set(LENS_PRE);
  const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.031, 0.031, 0.006, 40), aMat);
  lens.rotation.x = Math.PI / 2; lens.position.set(0, 0.012, 0.1145); lens.userData.txBevel = false; lensG.add(lens);
  pole.add(lensG); pole.updateMatrixWorld(true);
  const lensW = new THREE.Vector3(); lens.getWorldPosition(lensW);
  /* a bloom with a flat core in the same accent, sat just in front of the glass, so the recording lens reads at feed size */
  { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.42, 'rgba(255,255,255,1)'); gr.addColorStop(0.6, 'rgba(255,255,255,0.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    const sm = new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), color: LENS_PRE, transparent: true, depthWrite: false, depthTest: true, fog: false, toneMapped: false });
    sm.name = CH.accentMat().name; sm.userData.txSurface = false;
    const sp = new THREE.Sprite(sm); const toCam = new THREE.Vector3(...toW(EYE)).sub(lensW).normalize();
    sp.position.copy(lensW).addScaledVector(toCam, 0.05); sp.scale.set(0.15, 0.15, 1); R.scene.add(sp); }
  CH.lampGlow(THREE, R, [lensW.x, lensW.y, lensW.z], CH.ACCENT, 0.7, 1.2);
  { const axis = new THREE.Vector3(0, 0, 1).applyQuaternion(lensG.getWorldQuaternion(new THREE.Quaternion()));
    const pw = new THREE.Vector3(...toW(PLATE)), t = pw.clone().sub(lensW).dot(axis), miss = lensW.clone().addScaledVector(axis, t).distanceTo(pw);
    if (!(t > 0) || miss > 0.3) throw new Error('the lens does not aim at the plate: miss ' + miss.toFixed(2) + ' m'); }

  /* ---- the man at the rear corner, his left hand on the trunk lid, looking up at the lens ---- */
  const lensL = [lensW.x, lensW.y, lensW.z];   /* world; convert to the street frame */
  const cA = Math.cos(-A), sA = Math.sin(-A);
  const lensS = [lensL[0] * cA + lensL[2] * sA, lensL[1], -lensL[0] * sA + lensL[2] * cA];
  const face = Math.atan2(lensS[0] - MAN[0], lensS[2] - MAN[2]);
  const tw = trunkL.clone(); car.localToWorld(tw);
  const tS = [tw.x * cA + tw.z * sA, tw.y, -tw.x * sA + tw.z * cA];
  const dxw = tS[0] - MAN[0], dzw = tS[2] - MAN[2];
  const c2 = Math.cos(-face), s2 = Math.sin(-face);
  const handP = [dxw * c2 + dzw * s2, tS[1] - MAN[1], -dxw * s2 + dzw * c2];
  const handIdx = handP[0] >= 0 ? 0 : 1;
  const hands = [null, null], shapes = [null, null]; hands[handIdx] = handP; shapes[handIdx] = 'rest';
  const rise = lensS[1] - (MAN[1] + 1.7), run = Math.hypot(lensS[0] - MAN[0], lensS[2] - MAN[2]);
  const man = K.make('person', { role: 'resident', pose: 'stand', seed: 7, detail: 'full', build: 'male', height: 1.8, hat: 'none',
    shirt: 0x3e5f8a, trousers: 0x3a3450, hands, handShape: shapes, headPitch: -Math.atan2(rise, run) - 0.15 });
  turn(man, MAN, face); TXT.add(R, man); TXT.contact(R, man);

  /* ---- the cool LED streetlight behind the camera, off frame, its pool on him and the car ---- */
  { const from = toW([1.9, 8.0, 3.0]), at = toW([0.0, 0.4, -3.0]);
    CH.flood(THREE, R, from, at, { color: CH.LED, i: 300, reach: 26, angle: 0.32, penumbra: 0.8 }); }

  /* ---- the block: limestone ranch houses across the street and behind the lawn, a brick mailbox, cedar elms ---- */
  const h1 = K.make('ranch_house', { material: 'limestone', color: CH.LIMESTONE, seed: 21, garage: 'left' });
  turn(h1, [14, 0, -22], -Math.PI / 2); TXT.add(R, h1);
  const h3 = K.make('ranch_house', { material: 'limestone', color: 0xe9dcc6, seed: 44 });
  turn(h3, [-20, 0, -26], Math.PI / 2); TXT.add(R, h3);
  const h4 = K.make('ranch_house', { material: 'limestone', color: 0xe4d8c0, seed: 33 });
  turn(h4, [-19, 0, -50], Math.PI / 2); TXT.add(R, h4);
  const mb = K.make('mailbox', { style: 'brick', seed: 5 });
  turn(mb, [1.9, 0, -13], -Math.PI / 2); TXT.add(R, mb); TXT.contact(R, mb);
  { const rr = CH.rng(5205); for (let i = 0; i < 8; i++) { const t = K.make('cedar_elm', { seed: 40 + i, height: 6 + rr() * 4, spread: 6 + rr() * 4 });
      turn(t, [-14 - rr() * 14, 0, -64 - i * 12 - rr() * 8], rr() * 6.28); TXT.add(R, t); } }

  TXT.weather(R, { grime: 0.06, height: 0.35, mottle: 0.1 });

  /* ---- camera: the lens high right, beside the type ---- */
  CH.aim(THREE, R, TXT, toW(EYE), lensL, 840, 430, FOV);

  CH.follow();
  const hk = document.getElementById('hook').getBoundingClientRect(), dk = document.querySelector('.dek').getBoundingClientRect();
  const P = (p) => CH.project(THREE, R, p);
  const head = [MAN[0], MAN[1] + 1.72, MAN[2]];
  const diag = { head: P(toW(head)).map(Math.round), lens: P(lensL).map(Math.round), plate: P(toW(PLATE)).map(Math.round),
    carRect: CH.rectOf(THREE, R, car, 0).map(Math.round), type: [hk.left, hk.top, hk.right, dk.bottom].map(Math.round), A: +A.toFixed(3),
    hand: handIdx, tilt: +TILT.toFixed(3), lensDist: +lensW.distanceTo(new THREE.Vector3(...toW(EYE))).toFixed(2) };
  console.log('frame5 diag ' + JSON.stringify(diag));
  window.__frame5 = diag;
  if (hk.right > 1016 || dk.right > 1016) throw new Error('the type leaves the safe margin');
  if (diag.lens[0] < hk.right + 20 && diag.lens[1] < dk.bottom + 20) throw new Error('the lens sits under the type ' + JSON.stringify(diag));

  /* develop by hand: the chassis develop seats the mono furniture at 0.52, which the panel read as dark blobs; here a soft
   * low seat is enough on this violet sky */
  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));
  const cx = document.getElementById('art').getContext('2d'); cx.scale(2, 2); cx.drawImage(gl, 0, 0, CH.W, CH.H);
  for (const s of ['.kick', '.count', '.src']) if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.16, fade: 150 });
  CH.seat(cx, { sel: '.hook, .dek', a: 0.3, fade: 190 });
  TXLOOK.footWash(cx, { tone: CH.TONE, a: 0.36, height: 190 });
  TXDECK.finish(cx);
