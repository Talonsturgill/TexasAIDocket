/* THE QUILT, stated. Square patches P metres on a side (a 4 inch block), COLS across. The rows fill from the far edge toward
 * the camera; the count decides how many full rows there are and how many patches the last row has. */
const P = 0.1, COLS = 19;
const ELEV = 46;              /* the parallel camera's angle above the bed, degrees */
const SPAN = 1.84;            /* metres across the frame: the outer columns bleed a little off both sides */
const PPM = 1300;             /* texture pixels per metre */

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  /* ---- THE FIGURE ---- */
  const keys = Object.keys(FIG).join(',');
  if (keys !== 'patches') throw new Error('FIG must carry exactly patches: ' + keys);
  const NP = FIG.patches;
  if (!Number.isInteger(NP) || NP <= 0) throw new Error('patches must be a positive whole number: ' + NP);
  const FULL = Math.floor(NP / COLS), REM = NP - FULL * COLS;
  if (REM === 0) throw new Error('the count fills its rows exactly, so there is no unfinished row to draw');
  const ROWS = FULL + 1;
  /* the cells: row 0 is the far edge, row FULL the unfinished row nearest the camera */
  const X0 = -COLS * P / 2, Z1 = 0, Z0 = Z1 - ROWS * P;
  const filled = (c, r) => c >= 0 && c < COLS && r >= 0 && r < ROWS && (r < FULL || c < REM);
  let cnt = 0; for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) if (filled(c, r)) cnt++;
  if (cnt !== NP) throw new Error('the quilt has ' + cnt + ' patches, FIG says ' + NP);

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "The scale", counter: "02 / 09", src: "c5", fit: { min: 78, max: 98, maxLines: 2 } });

  /* ---- THE STAGE: the deck's dusk for the light it gives, a parallel camera raked over the bed ---- */
  const R = CH.stage(TXT, gl, W, { fov: 30, near: 0.01, far: 60, fog: 0 });
  TXT.studio(R, Object.assign(CH.studioOpts({ w: 6, d: 6 }), { y: -0.4 }));   /* the sweep's floor stands well under the bed's folds */
  const e = ELEV * Math.PI / 180;
  /* the far edge of row 0 sits just above the frame top, the near edge of the unfinished row at y 792 */
  const hh = SPAN * CH.H / CH.W / 2, kpx = CH.H / (2 * hh);
  const yNear = 792, zc = Z1 - ((yNear - CH.H / 2) / kpx) / Math.sin(e);
  CH.ortho(THREE, R, SPAN);
  R.camera.position.set(0, 6 * Math.sin(e), zc + 6 * Math.cos(e)); R.camera.lookAt(0, 0, zc); R.camera.updateProjectionMatrix(); R.camera.updateMatrixWorld(true);

  /* ---- THE HEIGHT OF THE CLOTH: backing, batting, patches, seams, hand quilting, and the slow folds of a quilt on a bed ---- */
  const rnd = CH.rng(20261227);
  const amp = [], tilt = [];
  for (let i = 0; i < ROWS * COLS; i++) { amp.push(0.8 + 0.45 * rnd()); tilt.push([(rnd() - 0.5) * 0.5, (rnd() - 0.5) * 0.5]); }
  const fold = (x, z) => {
    let g = 0.028 * TX.fbm2(x * 0.9 + 3.1, z * 0.9 - 1.7, { octaves: 3 }) + 0.005 * TX.fbm2(x * 3.2, z * 3.2 + 9, { octaves: 2 });
    const d1 = (x * 0.55 + z * 0.83 + 0.62); g += 0.060 * Math.exp(-((d1 / 0.17) ** 2));          /* a soft roll across the top right */
    const d2 = (x * 0.62 + z * 0.78 + 1.55); g += 0.045 * Math.exp(-((d2 / 0.14) ** 2));          /* and one across the far left */
    const d3 = (x * -0.2 + (z - 0.75) * 0.98); g += 0.016 * Math.exp(-((d3 / 0.22) ** 2));         /* a slow swell in the border */
    return g;
  };
  const sstep = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
  const BM = 0.028;   /* the batting runs this far past the pieced top */
  const QP = 0.085;    /* the border's hand quilting: a diamond grid this many metres on a side */
  const inTop = (x, z) => x >= X0 && x <= X0 + COLS * P && z >= Z0 && z <= Z1;
  function batting(x, z) {
    /* the empty places of the unfinished row show the cream batting, soft and a little lumpy */
    if (!inTop(x, z)) return 0;
    const c = Math.floor((x - X0) / P), r = Math.floor((z - Z0) / P);
    if (filled(c, r)) return 0;
    const d = Math.min(x - (X0 + REM * P), Z1 - z, z - (Z1 - P), X0 + COLS * P - x);
    return 0.0018 + 0.0042 * sstep(0, 0.012, d) + 0.0024 * TX.fbm2(x * 45, z * 45, { octaves: 3 });
  }
  function border(x, z) {
    if (inTop(x, z)) return 0.0016;
    const a = (x + z) / QP, b = (x - z) / QP, fa = a - Math.floor(a), fb = b - Math.floor(b);
    const s = Math.sin(Math.PI * fa) * Math.sin(Math.PI * fb);
    return 0.0016 + 0.0052 * Math.pow(s, 0.5);
  }
  function patch(x, z) {
    const c = Math.floor((x - X0) / P), r = Math.floor((z - Z0) / P);
    if (!filled(c, r)) return 0;
    const u = (x - X0) / P - c, v = (z - Z0) / P - r, i = r * COLS + c;
    const s = Math.sin(Math.PI * u) * Math.sin(Math.PI * v), pf = Math.pow(s, 0.62);
    /* the hand quilting line, an inset square 1.6 cm in from the seam, pulls the puff down */
    const q = Math.min(Math.abs(u - 0.16), Math.abs(u - 0.84), Math.abs(v - 0.16), Math.abs(v - 0.84));
    const inSq = u > 0.12 && u < 0.88 && v > 0.12 && v < 0.88;
    const dimple = inSq ? 0.0028 * Math.exp(-((q / 0.035) ** 2)) : 0;
    const t = tilt[i];
    return 0.0032 + 0.0135 * amp[i] * pf * (1 + t[0] * (u - 0.5) + t[1] * (v - 0.5)) - dimple;
  }
  const height = (x, z) => fold(x, z) + border(x, z) + batting(x, z) + patch(x, z);

  const PX0 = -1.1, PX1 = 1.1, PZ0 = -2.0, PZ1 = 1.5, PW = PX1 - PX0, PD = PZ1 - PZ0;
  const geo = new THREE.PlaneGeometry(PW, PD, Math.round(PW * 175), Math.round(PD * 175));
  geo.rotateX(-Math.PI / 2); geo.translate((PX0 + PX1) / 2, 0, (PZ0 + PZ1) / 2);
  { const pa = geo.attributes.position; for (let k = 0; k < pa.count; k++) pa.setY(k, height(pa.getX(k), pa.getZ(k))); geo.computeVertexNormals(); }

  /* ---- THE CLOTH'S FACE: one painted map, every patch its own scrap of a Texas print ---- */
  const COL = ['#ff6f59', '#ffc145', '#d9263b', '#ff9ecb', '#ff8a2a', '#1593b8', '#1b3f9c', '#8d6bff', '#f6efe0', '#e0407a', '#6fb8f0', '#e3a51c', '#3a68c8', '#b5368f', '#ffd9a8'];
  const LIGHT = { '#ffc145': 1, '#ff9ecb': 1, '#f6efe0': 1, '#6fb8f0': 1, '#ffd9a8': 1, '#e3a51c': 1 };
  const KINDS = ['solid', 'gingham', 'dots', 'stripe', 'calico', 'stars', 'bandana', 'bloom', 'check'];
  const pick = [];   /* colour and print per cell, no colour repeated beside or above */
  for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
    let ci, tries = 0; do { ci = Math.floor(rnd() * COL.length); tries++; } while (tries < 40 && ((c > 0 && pick[r * COLS + c - 1] && pick[r * COLS + c - 1][0] === ci) || (r > 0 && pick[(r - 1) * COLS + c][0] === ci)));
    pick.push([ci, Math.floor(rnd() * KINDS.length), Math.floor(rnd() * COL.length)]);
  }
  const map = CH.canvasTex(THREE, Math.round(PW * PPM), Math.round(PD * PPM), (g, w, h) => {
    const pr = CH.rng(7711);
    /* the backing: a plain plum cotton, faded a little along the folds */
    g.fillStyle = '#5b2f83'; g.fillRect(0, 0, w, h);
    for (let n = 0; n < 60000; n++) { g.fillStyle = pr() < 0.5 ? 'rgba(255,220,255,0.05)' : 'rgba(30,0,60,0.06)'; g.fillRect(pr() * w, pr() * h, 2 + pr() * 4, 1); }
    const X = (x) => (x - PX0) * PPM, Y = (z) => (z - PZ0) * PPM;
    /* the batting: cream fluff */
    /* the border's hand quilting, a lighter plum thread on the diagonal grid */
    g.strokeStyle = 'rgba(214,170,240,0.55)'; g.lineWidth = 2.4; g.lineCap = 'round';
    { const sl = 0.004 * PPM, gp = 0.0032 * PPM, step = QP * PPM / Math.SQRT2 * Math.SQRT2;
      for (let k = -80; k < 80; k++) for (const sgn of [1, -1]) {
        /* lines x + z = k*QP (sgn 1) and x - z = k*QP (sgn -1), drawn across the whole map */
        const c0 = k * QP; const zA = PZ0, zB = PZ1; const xA = sgn > 0 ? c0 - zA : c0 + zA, xB = sgn > 0 ? c0 - zB : c0 + zB;
        const ax = X(xA), ay = Y(zA), bx = X(xB), by = Y(zB), L = Math.hypot(bx - ax, by - ay), n = Math.floor(L / (sl + gp));
        g.beginPath(); for (let q = 0; q < n; q++) { const t0 = q * (sl + gp) / L, t1 = t0 + sl / L; g.moveTo(ax + (bx - ax) * t0, ay + (by - ay) * t0); g.lineTo(ax + (bx - ax) * t1, ay + (by - ay) * t1); } g.stroke(); void step; } }
    const BX = X(X0 + REM * P), BY = Y(Z1 - P), BW = (COLS - REM) * P * PPM, BH = P * PPM;
    g.fillStyle = '#5b2f83'; g.fillRect(X(X0), Y(Z0), COLS * P * PPM, ROWS * P * PPM);
    g.fillStyle = '#f3eadb'; g.fillRect(BX, BY, BW, BH);
    for (let n = 0; n < 16000; n++) { const x = BX + pr() * BW, y = BY + pr() * BH; g.fillStyle = pr() < 0.5 ? 'rgba(255,255,255,0.35)' : 'rgba(190,160,140,0.18)'; g.beginPath(); g.ellipse(x, y, 1 + pr() * 3, 1 + pr() * 2, pr() * 3, 0, 7); g.fill(); }
    /* the quilter's chalk: each empty place marked out where its patch will go, faint lavender, nothing written */
    g.strokeStyle = 'rgba(140,96,200,0.42)'; g.lineWidth = 3; g.setLineDash([10, 7]);
    for (let c = REM; c < COLS; c++) g.strokeRect(X(X0 + c * P) + 0.006 * PPM, Y(Z1 - P) + 0.006 * PPM, (P - 0.012) * PPM, (P - 0.012) * PPM);
    g.setLineDash([]);
    const S = P * PPM;
    const star = (cx0, cy0, rr) => { g.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, q = k % 2 ? rr * 0.42 : rr; g.lineTo(cx0 + q * Math.cos(a), cy0 + q * Math.sin(a)); } g.closePath(); g.fill(); };
    for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
      if (!filled(c, r)) continue;
      const [ci, ki, mi] = pick[r * COLS + c], base = COL[ci], kind = KINDS[ki];
      let mot = COL[mi]; if (mot === base) mot = LIGHT[base] ? '#5b2f83' : '#f6efe0';
      const x0 = X(X0 + c * P), y0 = Y(Z0 + r * P);
      g.save(); g.beginPath(); g.rect(x0, y0, S, S); g.clip();
      g.fillStyle = base; g.fillRect(x0, y0, S, S);
      g.fillStyle = mot;
      const rot = pr() < 0.5 ? 0 : Math.PI / 4;
      if (kind === 'gingham' || kind === 'check') { const n = kind === 'gingham' ? 8 : 4, st = S / n; g.globalAlpha = 0.55; for (let k = 0; k < n; k += 2) { g.fillRect(x0 + k * st, y0, st, S); g.fillRect(x0, y0 + k * st, S, st); } g.globalAlpha = 1; }
      else if (kind === 'dots') { const st = S / 6; for (let a = 0; a < 7; a++) for (let b = 0; b < 7; b++) { g.beginPath(); g.arc(x0 + a * st + (b % 2) * st / 2, y0 + b * st, st * 0.2, 0, 7); g.fill(); } }
      else if (kind === 'stripe') { const st = S / 9; g.save(); g.translate(x0 + S / 2, y0 + S / 2); g.rotate(rot); for (let k = -9; k < 9; k += 2) g.fillRect(k * st, -S, st * 0.7, 2 * S); g.restore(); }
      else if (kind === 'calico') { for (let k = 0; k < 26; k++) { const fx = x0 + pr() * S, fy = y0 + pr() * S, fr = S * 0.025; for (let p2 = 0; p2 < 5; p2++) { const a = p2 * 1.2566; g.beginPath(); g.arc(fx + Math.cos(a) * fr * 1.4, fy + Math.sin(a) * fr * 1.4, fr, 0, 7); g.fill(); } } }
      else if (kind === 'stars') { const st = S / 3.2; for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) star(x0 + (a + 0.3 + (b % 2) * 0.5) * st, y0 + (b + 0.4) * st, st * 0.26); }
      else if (kind === 'bandana') { for (let k = 0; k < 10; k++) { const fx = x0 + pr() * S, fy = y0 + pr() * S; g.save(); g.translate(fx, fy); g.rotate(pr() * 6.28); g.beginPath(); g.ellipse(0, 0, S * 0.07, S * 0.035, 0, 0, 7); g.fill(); g.beginPath(); g.arc(S * 0.06, -S * 0.02, S * 0.02, 0, 7); g.fill(); g.restore(); }
        g.fillStyle = 'rgba(255,248,236,0.85)'; for (let k = 0; k < 40; k++) { g.beginPath(); g.arc(x0 + pr() * S, y0 + pr() * S, S * 0.008, 0, 7); g.fill(); } }
      else if (kind === 'bloom') { for (let k = 0; k < 5; k++) { const fx = x0 + pr() * S, fy = y0 + pr() * S, fr = S * (0.06 + 0.04 * pr()); for (let p2 = 0; p2 < 6; p2++) { const a = p2 * 1.047 + k; g.beginPath(); g.ellipse(fx + Math.cos(a) * fr, fy + Math.sin(a) * fr, fr * 0.75, fr * 0.45, a, 0, 7); g.fill(); } g.fillStyle = LIGHT[base] ? '#d9263b' : '#ffc145'; g.beginPath(); g.arc(fx, fy, fr * 0.45, 0, 7); g.fill(); g.fillStyle = mot; } }
      /* the weave and a little wear */
      for (let n = 0; n < 500; n++) { g.fillStyle = pr() < 0.5 ? 'rgba(255,255,255,0.07)' : 'rgba(40,10,40,0.07)'; g.fillRect(x0 + pr() * S, y0 + pr() * S, 2 + pr() * 3, 1); }
      /* the seam: the fabric turns down into the ditch */
      const sg = g.createLinearGradient(0, 0, 0, 0); void sg;
      g.strokeStyle = 'rgba(40,12,50,0.35)'; g.lineWidth = 3; g.strokeRect(x0 + 1.5, y0 + 1.5, S - 3, S - 3);
      /* the hand quilting stitches on the inset square, a cream thread */
      const q0 = 0.16 * S, q1 = 0.84 * S, sl = S * 0.035, gp = S * 0.03;
      g.strokeStyle = LIGHT[base] ? 'rgba(160,40,90,0.85)' : 'rgba(255,246,230,0.92)'; g.lineWidth = 2.6; g.lineCap = 'round';
      const dash = (ax, ay, bx, by) => { const L = Math.hypot(bx - ax, by - ay), n = Math.floor(L / (sl + gp)); for (let k = 0; k < n; k++) { const t0 = (k * (sl + gp) + gp / 2) / L, t1 = t0 + sl / L; g.beginPath(); g.moveTo(ax + (bx - ax) * t0, ay + (by - ay) * t0); g.lineTo(ax + (bx - ax) * t1, ay + (by - ay) * t1); g.stroke(); } };
      dash(x0 + q0, y0 + q0, x0 + q1, y0 + q0); dash(x0 + q1, y0 + q0, x0 + q1, y0 + q1); dash(x0 + q1, y0 + q1, x0 + q0, y0 + q1); dash(x0 + q0, y0 + q1, x0 + q0, y0 + q0);
      g.restore();
    }
  });
  const clothM = new THREE.MeshPhysicalMaterial({ map, roughness: 0.9, sheen: 0.18, sheenColor: new THREE.Color(0xffd8c8), sheenRoughness: 0.7 });
  clothM.name = 'quilt-cotton-cloth'; clothM.userData.txSurface = 'fabric'; clothM.userData.txRelief = 0.5;
  const cloth = new THREE.Mesh(geo, clothM); cloth.castShadow = true; cloth.receiveShadow = true; cloth.userData.txBevel = false; cloth.name = 'quilt';
  R.scene.add(cloth);

  /* ---- THE SEWING THINGS in the unfinished row's empty places ---- */
  const zRow = Z1 - P / 2;                                   /* the unfinished row's centre line */
  const steel = new THREE.MeshPhysicalMaterial({ color: 0xe6ebf2, metalness: 1, roughness: 0.16 }); steel.name = 'needle-steel';
  /* the needle, threaded, its point gone under the last patch's raw edge */
  const xLast = X0 + REM * P;                                /* the right edge of the last patch */
  const needle = new THREE.Group(); needle.name = 'needle';
  { const L = 0.058, sh = new THREE.Mesh(new THREE.CylinderGeometry(0.0017, 0.0002, L, 16), steel); sh.rotation.z = Math.PI / 2; sh.position.x = -L / 2; needle.add(sh);
    const eye = new THREE.Mesh(new THREE.TorusGeometry(0.0022, 0.0007, 10, 20), steel); eye.position.x = 0.0008; eye.rotation.y = Math.PI / 2; needle.add(eye);
    sh.castShadow = true; eye.castShadow = true; }
  const nx = xLast + 0.018, nz = zRow + 0.012;
  needle.position.set(nx, height(nx, nz) + 0.004, nz); needle.rotation.y = -0.5; needle.rotation.z = -0.12;
  R.scene.add(needle);
  /* the pincushion: a red tomato in satin, eight lobes, a sun yellow felt cap, glass headed pins */
  const pinX = X0 + (REM + 6.2) * P, pinZ = zRow + 0.004;
  const pinc = new THREE.Group(); pinc.name = 'pincushion';
  { const sg = new THREE.SphereGeometry(0.052, 72, 48), pa = sg.attributes.position;
    for (let k = 0; k < pa.count; k++) { const x = pa.getX(k), y = pa.getY(k), z = pa.getZ(k), a = Math.atan2(z, x), lobe = 1 - 0.075 * Math.pow(Math.abs(Math.cos(4 * a)), 18) * (1 - Math.abs(y) / 0.052);
      const flat = y < 0 ? 0.55 : 0.68, dip = y > 0.04 ? 1 - 0.25 * (y - 0.04) / 0.012 : 1; pa.setXYZ(k, x * lobe, y * flat * dip, z * lobe); }
    sg.computeVertexNormals();
    const tm = new THREE.MeshPhysicalMaterial({ color: 0xd9263b, roughness: 0.48, sheen: 0.8, sheenColor: new THREE.Color(0xff9a8a) }); tm.name = 'pincushion-satin-cushion';
    const t = new THREE.Mesh(sg, tm); t.position.y = 0.052 * 0.55; t.castShadow = t.receiveShadow = true; pinc.add(t);
    const capShape = new THREE.Shape(); for (let k = 0; k <= 10; k++) { const a = k * Math.PI / 5, q = k % 2 ? 0.008 : 0.019; capShape[k ? 'lineTo' : 'moveTo'](q * Math.cos(a), q * Math.sin(a)); }
    const capG = new THREE.ExtrudeGeometry(capShape, { depth: 0.003, bevelEnabled: true, bevelThickness: 0.0012, bevelSize: 0.0015, bevelSegments: 3 }); capG.rotateX(-Math.PI / 2);
    const cap = new THREE.Mesh(capG, new THREE.MeshPhysicalMaterial({ color: 0xffc145, roughness: 0.95, sheen: 0.6, name: 'cap-felt' })); cap.rotation.x = -0.12;
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.0022, 0.003, 0.012, 12), new THREE.MeshPhysicalMaterial({ color: 0xe3a51c, roughness: 0.9, name: 'stem-felt' })); stem.position.y = 0.052 * 0.55 + 0.052 * 0.68 * 0.86 + 0.007; pinc.add(stem); cap.position.y = 0.052 * 0.55 + 0.052 * 0.68 * 0.86; pinc.add(cap);
    const heads = [0xffc145, 0xf6f2ea, 0xff9ecb, 0x1b3f9c, 0xff8a2a, 0x8d6bff, 0xf6f2ea, 0xffc145, 0x1593b8, 0xff6f59];
    const pr = CH.rng(99);
    heads.forEach((hc, k) => { const a = k * 2.399 + 0.4, el = 0.35 + 0.8 * pr(), dir = new THREE.Vector3(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el));
      const base = new THREE.Vector3(0, 0.052 * 0.55, 0).add(new THREE.Vector3(dir.x * 0.048, dir.y * 0.052 * 0.62, dir.z * 0.048));
      const out = base.clone().add(dir.clone().multiplyScalar(0.012 + 0.006 * pr()));
      const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.0005, 0.0005, base.distanceTo(out), 8), steel); sh.position.copy(base).add(out).multiplyScalar(0.5); sh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir); pinc.add(sh);
      const hm = new THREE.MeshPhysicalMaterial({ color: hc, roughness: 0.12, clearcoat: 1, name: 'pin-glass-head' }); hm.userData.txSurface = false;
      const hd = new THREE.Mesh(new THREE.SphereGeometry(0.0036, 18, 12), hm); hd.position.copy(out); hd.castShadow = true; pinc.add(hd); });
    pinc.traverse((m) => { if (m.isMesh) m.castShadow = true; });
  }
  pinc.position.set(pinX, height(pinX, pinZ) - 0.003, pinZ); pinc.rotation.y = 0.3; pinc.scale.setScalar(1.75); R.scene.add(pinc);
  /* the spool: turned wood flanges, coral thread wound on, lying on its side on the batting */
  const spX = X0 + (REM + 3.4) * P, spZ = zRow - 0.006;
  const spool = new THREE.Group(); spool.name = 'spool';
  { const wood = new THREE.MeshPhysicalMaterial({ color: 0xd9a46a, roughness: 0.55, clearcoat: 0.3, name: 'spool-wood' });
    const prof = [[0.0035, -0.026], [0.019, -0.026], [0.0205, -0.0245], [0.0205, -0.0215], [0.0135, -0.0195], [0.0135, 0.0195], [0.0205, 0.0215], [0.0205, 0.0245], [0.019, 0.026], [0.0035, 0.026]];
    const lg = new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 64); const body = new THREE.Mesh(lg, wood); spool.add(body);
    const thr = CH.canvasTex(THREE, 64, 256, (g, w, h) => { g.fillStyle = '#ff6f59'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 3) { g.fillStyle = y % 6 ? 'rgba(255,220,200,0.35)' : 'rgba(120,20,20,0.3)'; g.fillRect(0, y, w, 1); } g.fillStyle = 'rgba(255,240,220,0.6)'; g.fillRect(0, 60, w, 4); g.fillRect(0, 180, w, 3); });
    const tm = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: thr, roughness: 0.5, sheen: 1, sheenColor: new THREE.Color(0xffd0c0), name: 'thread-cotton-cloth' });
    const wound = new THREE.Mesh(new THREE.CylinderGeometry(0.0178, 0.0178, 0.0405, 64, 1, true), tm); spool.add(wound);
    /* a notch in one flange, so the turning shows */
    const notch = new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.003, 0.006), new THREE.MeshStandardMaterial({ color: 0x7a4a2a, roughness: 0.7 })); notch.position.set(0.019, 0.0245, 0); spool.add(notch);
    spool.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }
  const spoolPivot = new THREE.Group(); spoolPivot.name = 'spool-pivot';
  spoolPivot.scale.setScalar(1.85); spoolPivot.position.set(spX, height(spX, spZ) + 0.0205 * 1.85, spZ); spoolPivot.rotation.y = 0.35; const spoolTilt = new THREE.Group(); spoolTilt.rotation.z = Math.PI / 2; spoolTilt.add(spool); spoolPivot.add(spoolTilt);
  R.scene.add(spoolPivot);
  /* the thread, from the needle's eye across the empty places to the spool, rebuilt as either end moves */
  const tc = new THREE.MeshPhysicalMaterial({ color: 0xff6f59, roughness: 0.55, sheen: 1, name: 'thread-cotton' });
  const threadGeo = () => {
    needle.updateMatrixWorld(true); spoolPivot.updateMatrixWorld(true);
    const eyeW = new THREE.Vector3(0.0008, 0, 0).applyMatrix4(needle.matrixWorld);
    const end = new THREE.Vector3(0, 0, 0.0179).applyMatrix4(spool.matrixWorld);   /* where the thread leaves the wound core */
    const pts = []; for (let k = 0; k <= 40; k++) { const t = k / 40, x = eyeW.x + (end.x - eyeW.x) * t + 0.03 * Math.sin(Math.PI * t * 1.5) * (1 - t * t), z = eyeW.z + (end.z - eyeW.z) * t + 0.035 * Math.sin(Math.PI * t);
      const yb = height(x, z) + 0.0012, lift = (1 - sstep(0, 0.12, t)) * (eyeW.y - height(eyeW.x, eyeW.z)) + sstep(0.85, 1, t) * (end.y - height(end.x, end.z));
      pts.push(new THREE.Vector3(x, yb + Math.max(0, lift), z)); }
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 160, 0.0011, 8, false);
  };
  const thread = new THREE.Mesh(threadGeo(), tc); thread.castShadow = true; thread.name = 'thread'; R.scene.add(thread);

  /* ---- THE LIGHT: the deck's coral key, turned a little higher and warmer so the cloth keeps its own colours, raking across every puff ---- */
  const spec = CH.rigSpec(W, 4.6, 4096);
  spec.key = Object.assign({}, spec.key, { color: 0xffe6cc, i: (spec.key.i || 3) * 1.35 });
  TXT.deckRig(R, spec, { light: { az: -58, el: 22 }, target: [0, 0, -0.3], distance: 10, shadowFar: 30, normalBias: 0.0012 });
  if ('environmentIntensity' in R.scene) R.scene.environmentIntensity = 0.38;
  R.scene.traverse((l) => { if (l.isHemisphereLight || l.isAmbientLight) l.intensity *= 0.45; });
  /* the key's own pool, gathered on the unfinished row where the work is going on */
  CH.pool(THREE, TXT, R, [0.15, 0, -0.15], { radius: 0.75, i: 2.2, color: 0xffd9b0, normalBias: 0.0012 });
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) { l.shadow.bias = -0.00015; l.shadow.normalBias = 0.0012; } });

  /* ---- THE ACT: the spool turns as the thread is drawn, the needle rocks in the cloth ---- */
  /* the spool rolls to and fro on the batting as the thread pays out, turning on its axle as it goes */
  const rollDir = new THREE.Vector3(Math.sin(spoolPivot.rotation.y), 0, Math.cos(spoolPivot.rotation.y)), SPR = 0.0205 * spoolPivot.scale.x;
  TXT.act(R, spoolPivot, 'fn', { name: 'spool-rolls', fn: (t, obj, rest) => { const d = 0.034 * Math.sin(2 * Math.PI * t / 3.1);
    obj.position.set(rest.position.x + rollDir.x * d, rest.position.y, rest.position.z + rollDir.z * d); spool.rotation.y = -d / SPR + 1.1 * t; } });
  /* the needle works in and out of the last patch's edge, rocking as it goes */
  const nAx = new THREE.Vector3(1, 0, 0).applyEuler(needle.rotation);
  TXT.act(R, needle, 'fn', { name: 'needle-works', fn: (t, obj, rest) => { const w = Math.sin(2 * Math.PI * t / 1.6), k = 0.011 * (1 - Math.cos(2 * Math.PI * t / 1.6)) / 2;
    obj.position.set(rest.position.x + nAx.x * k, rest.position.y + 0.004 * k / 0.011, rest.position.z + nAx.z * k); obj.rotation.z = rest.rotation.z + 0.2 * w; obj.rotation.y = rest.rotation.y + 0.1 * Math.sin(2 * Math.PI * t / 3.2); } });
  TXT.act(R, thread, 'fn', { name: 'thread-follows', fn: (t, obj) => { obj.geometry.dispose(); obj.geometry = threadGeo(); } });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    ['.kick', '.count', '.src', '.tx-site'].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.64, fade: 90 }); });
    TXLOOK.footWash(cx, { tone: 'watch', w: CH.W, h: CH.H, height: 170, a: 0.45 });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.42, fade: 130 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
