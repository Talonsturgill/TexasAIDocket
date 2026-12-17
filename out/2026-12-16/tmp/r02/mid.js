/* ---- the set, world metres. The road runs along x, its two lanes span z -3.6 to 3.6, the skip line on z = 0.
   2010 is the skip at x = 0, each later year PITCH further along +x. The camera stands 7.7 m up past the decision
   on the near (-z) verge and looks back down the road into the past, a raked side view that keeps all the skips apart. ---- */
const PITCH = 2.4;            /* metres between skips: ILLUSTRATIVE, said so in the dek */
const SKIP_L = 1.3;           /* each skip's length, illustrative */
const HALF = 3.6;
const FOV = 37;
const KEY = { az: 182, el: 13 };   /* this frame's own low key from the near verge's side: the Falcon's shadow runs straight across both lanes to its own skip */

window.renderReady = (async () => {
  const TXT = init(THREE);
  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "The long road", counter: "02 / 09", src: "c53 c56", fit: { min: 50, max: 60, maxLines: 4 } });
  const FIG = window.FIG;
  /* HONEST: one skip per year from FIG.alpr_since, FIG.skip_lines of them, the pole at the FIG.flock_since skip */
  if (Object.keys(FIG).length !== 3) throw new Error("frame 2 carries exactly three figures");
  const NSKIP = FIG.skip_lines, I_FLOCK = FIG.flock_since - FIG.alpr_since;
  if (!(Number.isInteger(NSKIP) && NSKIP > 1 && I_FLOCK > 0 && I_FLOCK < NSKIP)) throw new Error("the Flock year must fall inside the skip run");
  const skipX = (i) => i * PITCH;
  const yearOf = (i) => FIG.alpr_since + i;
  if (yearOf(I_FLOCK) !== FIG.flock_since || yearOf(0) !== FIG.alpr_since) throw new Error("skip years do not match FIG");

  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.5, far: 4000, fog: W.fogDensity * 0.5 });
  const CAM = [skipX(NSKIP - 1) + 16.3, 7.7, -9.8];
  CH.aim(THREE, R, TXT, CAM, [skipX(8), 0, 0], 652, 640, FOV);
  TXT.sky(R, 'v2watch');
  CH.KEY_SCALE = 1.45;
  const PK = -(HALF + 0.76 + 1.1);   /* the Falcon's line on the near verge */
  TXT.deckRig(R, CH.rigSpec(W, 70, 4096), Object.assign(CH.rigOpts([skipX(I_FLOCK) - 6, 0, 0], { distance: 90, shadowFar: 220, normalBias: 0.02 }), { light: KEY }));
  CH.unacne(R, 0.02);

  /* planar UVs in metres for a mapped box: TXT.roundedBox keeps BoxGeometry's grid UVs squeezed into its edge bands,
     which magnified the old road's map nine times into blocks. u runs with x, v with z (and y on the sides). */
  const planarUV = (mesh, tu, tv) => { const g = mesh.geometry, p = g.attributes.position, uv = g.attributes.uv;
    for (let k = 0; k < p.count; k++) uv.setXY(k, p.getX(k) / tu, (p.getZ(k) + p.getY(k)) / tv); uv.needsUpdate = true; };

  /* ---- the land: mown St Augustine either side, out to the haze ---- */
  TXT.ground(R, { surface: 'lawn', color: 0x5e8a3a, size: 3000, tile: 6, seed: 20261202 });

  /* ---- the road: plum leaned asphalt from behind the camera back to the horizon, gutters and curbs ---- */
  const XMAX = CAM[0] + 40, XMIN = -1800, LEN = XMAX - XMIN, RX = (XMAX + XMIN) / 2;
  const ASPH_BASE = new THREE.Color(CH.ASPHALT).lerp(new THREE.Color(0x9a80b4), 0.2);
  const hsl = {}; ASPH_BASE.getHSL(hsl); hsl.l += 0.15;
  const col = (dl, a, ds) => "hsla(" + Math.round(hsl.h * 360) + "," + Math.round(Math.max(0, Math.min(1, hsl.s + (ds || 0))) * 100) + "%," + Math.round(Math.max(0, Math.min(1, hsl.l + dl)) * 100) + "%," + (a == null ? 1 : a) + ")";
  /* fine aggregate: a 2.4 m tile at about 1.2 mm a texel, round shaded stones of 4 to 22 mm in a dark binder, mipmapped */
  const T_FINE = 2.4, T_WEAR = 48;
  const asphTex = CH.canvasTex(THREE, 2048, 2048, (g, w, h) => {
    const rnd = CH.rng(2026162), px = w / T_FINE;
    g.fillStyle = col(-0.04); g.fillRect(0, 0, w, h);
    const stone = (x, y, r, dl, ds) => { for (const ox of [0, -w, w]) for (const oy of [0, -h, h]) { if (x + ox < -r || x + ox > w + r || y + oy < -r || y + oy > h + r) continue;
      const gr = g.createRadialGradient(x + ox - r * 0.35, y + oy - r * 0.35, r * 0.1, x + ox, y + oy, r);
      gr.addColorStop(0, col(dl + 0.1, 1, ds)); gr.addColorStop(0.7, col(dl, 1, ds)); gr.addColorStop(1, col(dl - 0.12, 0.9, ds));
      g.fillStyle = gr; g.beginPath(); g.ellipse(x + ox, y + oy, r, r * (0.6 + rnd() * 0.4), rnd() * Math.PI, 0, 2 * Math.PI); g.fill(); } };
    for (let k = 0; k < 26000; k++) { const v = rnd(); stone(rnd() * w, rnd() * h, (0.002 + rnd() * 0.0035) * px, v < 0.45 ? -0.1 : v < 0.92 ? 0.08 : 0.24, v < 0.92 ? -0.05 : -0.2); }
    for (let k = 0; k < 5200; k++) { const v = rnd(); stone(rnd() * w, rnd() * h, (0.0055 + rnd() * 0.0055) * px, v < 0.5 ? -0.06 : 0.14, v < 0.5 ? 0 : -0.12); }
    for (let k = 0; k < 120000; k++) { g.fillStyle = rnd() < 0.5 ? col(-0.18, 0.5) : col(0.2, 0.35, -0.1); g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 1.5, 1 + rnd() * 1.5); }
  });
  asphTex.wrapS = asphTex.wrapT = THREE.RepeatWrapping; asphTex.anisotropy = 16; asphTex.minFilter = THREE.LinearMipmapLinearFilter; asphTex.generateMipmaps = true;
  const wearTex = CH.canvasTex(THREE, 4096, 1024, (g, w, h) => {
    const rnd = CH.rng(2026163), zy = (z) => (z + HALF) / (2 * HALF) * h, mx = w / T_WEAR, mz = h / (2 * HALF);
    const wrap = (fn) => { fn(0); fn(-w); fn(w); };
    const blob = (x, y, rx, ry, c0, c1) => wrap((o) => { g.save(); g.translate(x + o, y); g.scale(1, ry / rx); const gr = g.createRadialGradient(0, 0, 0, 0, 0, rx); gr.addColorStop(0, c0); gr.addColorStop(1, c1); g.fillStyle = gr; g.fillRect(-rx, -rx, 2 * rx, 2 * rx); g.restore(); });
    for (let k = 0; k < 160; k++) { const r = (0.3 + rnd() * 1.4), dl = (rnd() - 0.5) * 0.12; blob(rnd() * w, rnd() * h, r * mx, r * mz, col(dl, 0.45), col(dl, 0)); }            /* broad mottle */
    [-2.7, -0.9, 0.9, 2.7].forEach((z) => { const y = zy(z), hw = 0.34 * mz;                                                        /* wheel paths, polished pale */
      const gr = g.createLinearGradient(0, y - hw, 0, y + hw); gr.addColorStop(0, col(0.08, 0)); gr.addColorStop(0.5, col(0.1, 0.45, -0.06)); gr.addColorStop(1, col(0.08, 0)); g.fillStyle = gr; g.fillRect(0, y - hw, w, 2 * hw); });
    [-1.8, 1.8].forEach((z) => { for (let k = 0; k < 900; k++) { const r = 0.05 + rnd() * 0.3; blob(rnd() * w, zy(z + (rnd() - 0.5) * 0.7), r * mx, r * 0.5 * mz, col(-0.16, 0.4, -0.1), col(-0.16, 0)); } });   /* oil drip strip */
    const seal = (pts, wz) => wrap((o) => { g.lineCap = g.lineJoin = "round";                                                     /* crack sealant: a dark band with a glossy edge */
      g.strokeStyle = col(-0.17, 0.85, -0.1); g.lineWidth = wz; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0] + o, p[1]) : g.moveTo(p[0] + o, p[1])); g.stroke();
      g.strokeStyle = col(0.1, 0.3); g.lineWidth = 1; g.stroke(); });
    const wander = (x0, y0, dx, dy, n, jx, jy) => { const p = [[x0, y0]]; for (let i = 1; i < n; i++) { const q = p[i - 1]; p.push([q[0] + dx + (rnd() - 0.5) * jx, q[1] + dy + (rnd() - 0.5) * jy]); } return p; };
    seal(wander(0, zy(0.12), w / 160, 0, 161, 0.02 * mx, 0.025 * mz), 0.03 * mz);                                                 /* the paving seam beside the crown */
    for (let k = 0; k < 14; k++) seal(wander(rnd() * w, zy(-3.3 + rnd() * 6.6), (rnd() - 0.5) * 0.4 * mx, (rnd() < 0.5 ? -1 : 1) * 0.25 * mz, 6 + (rnd() * 10 | 0), 0.12 * mx, 0.12 * mz), (0.02 + rnd() * 0.015) * mz);
  }, [LEN / T_WEAR, 1]);
  wearTex.anisotropy = 16;
  const asph = K.mat('dl02-asphalt', { color: 0xffffff, map: asphTex, roughness: 0.93, metalness: 0 }); asph.userData.txSurface = 'concrete';
  /* concrete gutter pans and curb: a tooled joint every few metres (irregular spacing), leaf stain and tyre scuffs */
  const concTex = (base, seed) => CH.canvasTex(THREE, 2048, 256, (g, w, h) => {
    const rnd = CH.rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let k = 0; k < 60; k++) { const x = rnd() * w, r = 20 + rnd() * 120; const gr = g.createRadialGradient(x, h * rnd(), 0, x, h / 2, r); gr.addColorStop(0, "rgba(90,70,100," + (0.05 + rnd() * 0.14) + ")"); gr.addColorStop(1, "rgba(90,70,100,0)"); g.fillStyle = gr; g.fillRect(x - r, 0, 2 * r, h); }
    for (let k = 0; k < 16000; k++) { g.fillStyle = rnd() < 0.5 ? "rgba(70,55,80,0.35)" : "rgba(255,250,240,0.35)"; g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 2, 1 + rnd() * 2); }
    let x = 30 + rnd() * 40; while (x < w - 20) { g.fillStyle = "rgba(60,45,72,0.85)"; g.fillRect(x, 0, 4, h); g.fillStyle = "rgba(255,255,255,0.4)"; g.fillRect(x + 4, 0, 2, h); x += 380 + rnd() * 180; }
  });
  const conc = K.mat('dl02-conc-pad', { color: 0xffffff, map: concTex("#d9d0c0", 7101), roughness: 0.88 }); conc.userData.txSurface = 'concrete';
  const gutter = K.mat('dl02-conc-gutter', { color: 0xffffff, map: concTex("#bcb2a4", 7102), roughness: 0.9 }); gutter.userData.txSurface = 'concrete';
  const slab = TXT.roundedBox(LEN, 0.08, 2 * HALF, 0.02, asph); slab.position.set(RX, 0.04, 0); slab.receiveShadow = true; planarUV(slab, T_FINE, T_FINE); TXT.add(R, slab);
  { const wm = new THREE.MeshStandardMaterial({ map: wearTex, transparent: true, roughness: 0.9, metalness: 0, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    wm.name = "dl02-asphalt-wear"; wm.userData.txSurface = false;
    const wear = new THREE.Mesh(new THREE.PlaneGeometry(LEN, 2 * HALF), wm); wear.rotation.x = -Math.PI / 2; wear.position.set(RX, 0.0802, 0);
    wear.receiveShadow = true; wear.userData.txBevel = false; TXT.add(R, wear); }
  [-1, 1].forEach((s) => {
    const g = TXT.roundedBox(LEN, 0.08, 0.6, 0.02, gutter); g.position.set(RX, 0.04, s * (HALF + 0.3)); g.receiveShadow = true; planarUV(g, 12, 0.9); TXT.add(R, g);
    const c = TXT.roundedBox(LEN, 0.24, 0.16, 0.04, conc); c.position.set(RX, 0.12, s * (HALF + 0.68)); c.receiveShadow = true; planarUV(c, 12, 0.5); TXT.add(R, c);
  });
  /* curb inlets: a dark throat in the curb face and a dished apron in the gutter, one every block or so */
  { const throat = K.mat('dl02-inlet-throat', { color: 0x2e2340, roughness: 0.95 }); throat.userData.txSurface = 'concrete';
    const apron = K.mat('dl02-conc-apron', { color: 0x9c8e98, roughness: 0.92 }); apron.userData.txSurface = 'concrete';
    [-1, 1].forEach((s) => { for (let x = CAM[0] - 9 - (s > 0 ? 13 : 0); x > -400; x -= 34 + (s > 0 ? 7 : 0)) {
      const t = TXT.roundedBox(1.5, 0.12, 0.05, 0.01, throat); t.position.set(x, 0.12, s * (HALF + 0.59)); TXT.add(R, t);
      const a = TXT.roundedBox(2.2, 0.012, 0.56, 0.01, apron); a.position.set(x, 0.083, s * (HALF + 0.3)); a.receiveShadow = true; TXT.add(R, a); } }); }

  /* ---- the markings: solid edge lines to the horizon, and the skip line, one skip per year.
     Every skip a whole thermoplastic bar with a sharp shoulder; the value steps from a worn, chalky 2010 to bead white
     at the decision. Before 2010 the lane runs on unmarked into the haze. ---- */
  const bar = (w, l, opts) => K.make('pavement_bar', Object.assign({ w, l }, opts));
  { const e1 = bar(0.15, LEN, { wear: 'fresh' }); e1.rotation.y = Math.PI / 2; e1.position.set(RX, 0.081, -HALF + 0.35); TXT.add(R, e1);
    const e2 = bar(0.15, LEN, { wear: 'worn', color: '#d9cf9e' }); e2.rotation.y = Math.PI / 2; e2.position.set(RX, 0.081, HALF - 0.35); TXT.add(R, e2); }
  const OLD = new THREE.Color(0xb7adbd), BEAD = new THREE.Color(CH.PAINT);
  const rw = CH.rng(2026160);
  const skips = [];
  for (let i = 0; i < NSKIP; i++) {
    const t = i / (NSKIP - 1), c = OLD.clone().lerp(BEAD, Math.pow(t, 0.8));
    const sk = new THREE.Group();
    /* the oldest skips carry one transverse crack, healed into a hairline by the decision */
    const crack = t < 0.5 ? 0.05 * (1 - t / 0.5) : 0, at = -SKIP_L / 2 + SKIP_L * (0.35 + rw() * 0.3);
    const parts = crack > 0.004 ? [[-SKIP_L / 2, at - crack / 2], [at + crack / 2, SKIP_L / 2]] : [[-SKIP_L / 2, SKIP_L / 2]];
    parts.forEach(([a, b], f) => { const b0 = bar(0.2, b - a, { color: '#' + c.getHexString(), wear: t < 0.35 ? 'worn' : 'fresh', t: 0.009, seed: 200 + i * 10 + f });
      b0.rotation.y = Math.PI / 2 + (rw() - 0.5) * 0.02 * (1 - t); b0.position.set((a + b) / 2, 0, 0); sk.add(b0); });
    sk.position.set(skipX(i), 0.081, 0); TXT.add(R, sk); skips.push(sk);
  }
  if (skips.length !== FIG.skip_lines) throw new Error("drew " + skips.length + " skips, FIG says " + FIG.skip_lines);

  /* ---- the one Falcon, on the near verge level with the Flock skip, its lens turned up the road at oncoming traffic ---- */
  const pole = K.make('plate_reader', Object.assign({}, CH.POLE, { state: 'on', yaw: 0.62, face: 2.6 }));
  pole.position.set(skipX(I_FLOCK), 0.0, PK); TXT.add(R, pole); TXT.contact(R, pole);
  let lensMesh = (pole.userData.lens && pole.userData.lens.isMesh) ? pole.userData.lens : null;
  if (!lensMesh) pole.traverse((m) => { if (!lensMesh && m.isMesh && m.geometry.type === 'CylinderGeometry' && Math.abs(m.geometry.parameters.radiusTop - 0.019) < 1e-6) lensMesh = m; });
  if (!lensMesh) throw new Error("no lens mesh on the Falcon");
  /* THE RECORDING LENS: the glass in the accent (input compensated for the grade, #C69779 renders within 6 Lab of #E0956A),
     and a short forward cone of the same light leaving the housing along the lens axis, solid at the glass and gone within
     two metres. The accent is used nowhere else. */
  const LENS_IN = 0xc69779;
  lensMesh.material = CH.accentMat().clone(); lensMesh.material.name = "dl-accent"; lensMesh.material.color.setHex(LENS_IN);
  lensMesh.scale.set(1.8, 1, 1.8);
  pole.updateMatrixWorld(true);
  const lensW = new THREE.Vector3(); lensMesh.getWorldPosition(lensW);
  const CONE_L = 2.1, CONE_R = 0.62;
  { const c = document.createElement("canvas"); c.width = 8; c.height = 256; const g = c.getContext("2d");
    const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "#fff"); gr.addColorStop(0.55, "#fff"); gr.addColorStop(0.8, "#777"); gr.addColorStop(1, "#000");
    g.fillStyle = gr; g.fillRect(0, 0, 8, 256);
    const am = new THREE.CanvasTexture(c);
    const cm = new THREE.MeshBasicMaterial({ color: LENS_IN, alphaMap: am, transparent: true, side: THREE.DoubleSide, depthWrite: false, fog: false, toneMapped: false });
    cm.name = "dl-accent-cone"; cm.userData.txSurface = false;
    /* ConeGeometry: apex at +h/2, v runs 0 at the base mouth? set it so alpha is 1 at the apex and 0 at the mouth */
    const geo = new THREE.ConeGeometry(CONE_R, CONE_L, 40, 1, true); geo.translate(0, -CONE_L / 2, 0);
    const uv = geo.attributes.uv, p = geo.attributes.position; for (let k = 0; k < p.count; k++) uv.setXY(k, 0.5, -p.getY(k) / CONE_L); uv.needsUpdate = true;
    const cone = new THREE.Mesh(geo, cm); cone.userData.txBevel = false; cone.renderOrder = 10;
    /* the lens axis: +z of the head before yaw and tilt, so the cone opens along it */
    const ax = new THREE.Vector3(0, 0, 1).applyQuaternion(lensMesh.getWorldQuaternion(new THREE.Quaternion())).normalize();
    const fwd = Math.abs(ax.y) > 0.9 ? new THREE.Vector3(Math.sin(0.62), -0.14, Math.cos(0.62)).normalize() : ax;
    cone.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), fwd);
    cone.position.copy(lensW).addScaledVector(fwd, 0.02); R.scene.add(cone); }

  /* ---- the verge: two crape myrtles far down the road toward the past, yaupon at the pole's foot ---- */
  [[-70, -(HALF + 6.5), 31, 5.4], [-150, HALF + 7, 32, 5.6], [-34, -(HALF + 9), 34, 5.0]].forEach(([x, z, sd, ht]) => {
    const t = K.make('crape_myrtle', { bloom: false, seed: sd, height: ht }); t.position.set(x, 0.0, z); TXT.add(R, t); TXT.contact(R, t); });
  const rr = CH.rng(2026021);
  for (let k = 0; k < 3; k++) { const s = K.make('shrub', { kind: k % 2 ? 'yaupon' : 'boxwood', form: 'mound', length: 1.1 + rr() * 0.5, height: 0.75, seed: 60 + k }); s.position.set(skipX(I_FLOCK) - 2.6 - k * 2.2, 0, PK - 2.4 - rr() * 1.2); TXT.add(R, s); TXT.contact(R, s); }
  TXT.scatter(R, { kind: 'grass', count: 2600, area: [-160, -40, CAM[0] + 10, -HALF - 1.0], seed: 2202, scale: [0.3, 0.5] });
  TXT.scatter(R, { kind: 'grass', count: 2600, area: [-200, HALF + 1.0, CAM[0] + 10, 40], seed: 2203, scale: [0.3, 0.5] });
  TXT.weather(R, { grime: 0.1, height: 0.5, mottle: 0.03 });

  /* ---- type: upper left over the far verge and the sky, the road falling away from it ---- */
  const hook = document.getElementById("hook");
  hook.style.top = "196px"; CH.follow();

  /* ---- the years, as pills seated on their own skips, each just on the far lane side of it ---- */
  const place = (id, text, i, dx, dy) => { const el = document.getElementById(id); el.textContent = text; const q = CH.project(THREE, R, [skipX(i), 0.09, 0]), r = el.getBoundingClientRect();
    el.style.left = Math.round(q[0] + dx - r.width / 2) + "px"; el.style.top = Math.round(q[1] + dy - r.height / 2) + "px"; return q; };
  const q0 = place("l-first", String(FIG.alpr_since), 0, 0, -40);
  const qF = place("l-flock", String(FIG.flock_since), I_FLOCK, -14, -46);
  console.log("FRAME02 skip0 " + JSON.stringify(q0.map(Math.round)) + " skipF " + JSON.stringify(qF.map(Math.round)) + " skipN " + JSON.stringify(CH.project(THREE, R, [skipX(NSKIP - 1), 0, 0]).map(Math.round)) + " pole " + JSON.stringify(CH.project(THREE, R, [skipX(I_FLOCK), 0, PK]).map(Math.round)) + " lens " + JSON.stringify(CH.project(THREE, R, [lensW.x, lensW.y, lensW.z]).map(Math.round)));
  /* every skip must stand apart on screen: the reader counts them */
  for (let i = 1; i < NSKIP; i++) { const a = CH.project(THREE, R, [skipX(i - 1), 0, 0]), b = CH.project(THREE, R, [skipX(i), 0, 0]);
    if (Math.hypot(b[0] - a[0], b[1] - a[1]) < 18) throw new Error("skips " + (i - 1) + " and " + i + " fall within 18 px"); }
  const tb = (() => { const a = hook.getBoundingClientRect(), b = document.querySelector(".dek").getBoundingClientRect(); return [Math.min(a.left, b.left), a.top, Math.max(a.right, b.right), b.bottom]; })();
  document.querySelectorAll(".lab").forEach((el) => { const r = el.getBoundingClientRect();
    if (r.left < 64 || r.right > 1016 || r.top < 120 || r.bottom > 1220) throw new Error(el.id + " leaves the safe frame " + JSON.stringify([r.left, r.top, r.right, r.bottom].map(Math.round)));
    if (!(r.right < tb[0] || r.left > tb[2] || r.bottom < tb[1] || r.top > tb[3])) throw new Error(el.id + " strikes the type"); });

  /* develop without the chassis' round furniture seats: the kicker and counter share one soft wash across the top of the sky */
  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error("the GPU frame came back black: " + JSON.stringify(shot));
  const cx = document.getElementById("art").getContext("2d"); cx.scale(2, 2); cx.drawImage(gl, 0, 0, CH.W, CH.H);
  CH.seat(cx, { box: { x: -200, y: -120, w: CH.W + 400, h: 250 }, a: 0.4, fade: 220 });
  [".tx-site", ".src"].forEach((s) => CH.seat(cx, { sel: s, a: 0.45, fade: 90 }));
  CH.seat(cx, { sel: '.hook, .dek', a: 0.5, fade: 150 });
  CH.seat(cx, { sel: '#l-first', a: 0.3, fade: 40 });
  CH.seat(cx, { sel: '#l-flock', a: 0.3, fade: 40 });
  TXLOOK.footWash(cx, { tone: CH.TONE, a: 0.38, height: 190 });
  TXDECK.finish(cx);
  return true;
})();
</script>
</body>
</html>
