/* THE QUILT, stated. Square patches P metres on a side (a 4 inch block), COLS across. The rows fill from the far edge toward
 * the camera; the count decides how many full rows there are and how many patches the last row has. The count's last patch
 * is the one being sewn on now: it lies loose on the batting, pinned along two seams, a corner still lifted, the needle in it. */
const P = 0.1, COLS = 19;
const ELEV = 25;              /* the camera's angle above the bed at the patch being sewn, degrees */
const AZ = -30;               /* and its turn off the quilt's axis, degrees: a three quarter look along the last row */
const FOV = 40;
const PPM = 1150;             /* texture pixels per metre */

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
  const LC = REM - 1, LR = FULL;                                  /* the last patch, the one being sewn on */
  const sewn = (c, r) => filled(c, r) && !(c === LC && r === LR); /* the patches already quilted into the top */
  let cnt = 0, cntSewn = 0; for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) { if (filled(c, r)) cnt++; if (sewn(c, r)) cntSewn++; }
  if (cnt !== NP) throw new Error('the quilt has ' + cnt + ' patches, FIG says ' + NP);
  if (cntSewn + 1 !== NP) throw new Error('sewn patches ' + cntSewn + ' plus the one on the needle must make ' + NP);

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "The scale", counter: "02 / 09", src: "c5", fit: { min: 72, max: 94, maxLines: 2 } });

  /* ---- THE STAGE: the deck's dusk for the light it gives, a low three quarter camera close over the bed ---- */
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.02, far: 60, fog: 0 });
  TXT.studio(R, Object.assign(CH.studioOpts({ w: 14, d: 14 }), { y: -0.6 }));   /* the sweep stands well under the bed */
  const F = [X0 + (LC + 0.5) * P, 0.01, Z1 - P * 0.5];          /* the patch on the needle */
  const e = ELEV * Math.PI / 180, az = AZ * Math.PI / 180, DH = 1.22;
  const from = [F[0] + DH * Math.sin(az), DH * Math.tan(e), F[2] + DH * Math.cos(az)];
  CH.aim(THREE, R, TXT, from, F, 400, 770, FOV);
  R.camera.updateMatrixWorld(true);

  /* ---- THE HEIGHT OF THE CLOTH: backing, batting, patches, seams, hand quilting, the slow sag of a quilt on a bed,
   *      and past the far edge the backing rolled back on itself, a soft quiet bank under the kicker ---- */
  const rnd = CH.rng(20261227);
  const amp = [], tilt = [];
  for (let i = 0; i < ROWS * COLS; i++) { amp.push(0.8 + 0.45 * rnd()); tilt.push([(rnd() - 0.5) * 0.5, (rnd() - 0.5) * 0.5]); }
  const sstep = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
  const fold = (x, z) => {
    let g = 0.030 * TX.fbm2(x * 0.9 + 3.1, z * 0.9 - 1.7, { octaves: 3 }) + 0.005 * TX.fbm2(x * 3.2, z * 3.2 + 9, { octaves: 2 });
    const d1 = (x * 0.55 + z * 0.83 + 0.95); g += 0.050 * Math.exp(-((d1 / 0.20) ** 2));          /* a soft roll across the field */
    const d2 = (x * 0.75 + z * 0.66 + 1.75); g += 0.040 * Math.exp(-((d2 / 0.16) ** 2));          /* and one further back */
    const d3 = (x * -0.35 + z * 0.94 + 0.55); g -= 0.022 * Math.exp(-((d3 / 0.25) ** 2));         /* a sag between them */
    g += 0.15 * Math.exp(-(((z + 2.55 + 0.08 * Math.sin(x * 1.7)) / 0.30) ** 2));                   /* the turned back roll */
    return g;
  };
  const DX0 = -1.25, DX1 = 1.25, DZ0 = -2.25, DZ1 = 1.15;      /* the dense, painted part of the cloth */
  const dense = (x, z) => sstep(DX0, DX0 + 0.12, x) * sstep(DX1, DX1 - 0.12, x) * sstep(DZ0, DZ0 + 0.12, z) * sstep(DZ1, DZ1 - 0.12, z);
  const QP = 0.085;    /* the backing's hand quilting: a diamond grid this many metres on a side */
  const inTop = (x, z) => x >= X0 && x <= X0 + COLS * P && z >= Z0 && z <= Z1;
  function batting(x, z) {
    if (!inTop(x, z)) return 0;
    const c = Math.floor((x - X0) / P), r = Math.floor((z - Z0) / P);
    if (sewn(c, r)) return 0;
    const d = Math.min(x - (X0 + LC * P), Z1 - z, z - (Z1 - P), X0 + COLS * P - x);
    return 0.0018 + 0.0042 * sstep(0, 0.012, d) + 0.0024 * TX.fbm2(x * 45, z * 45, { octaves: 3 });
  }
  function border(x, z) {
    if (inTop(x, z)) return 0.0016;
    const a = (x + z) / QP, b = (x - z) / QP, fa = a - Math.floor(a), fb = b - Math.floor(b);
    const s = Math.sin(Math.PI * fa) * Math.sin(Math.PI * fb);
    return 0.0016 + 0.0052 * Math.pow(s, 0.5) * dense(x, z);
  }
  function patch(x, z) {
    const c = Math.floor((x - X0) / P), r = Math.floor((z - Z0) / P);
    if (!sewn(c, r)) return 0;
    const u = (x - X0) / P - c, v = (z - Z0) / P - r, i = r * COLS + c;
    const s = Math.sin(Math.PI * u) * Math.sin(Math.PI * v), pf = Math.pow(s, 0.62);
    const q = Math.min(Math.abs(u - 0.16), Math.abs(u - 0.84), Math.abs(v - 0.16), Math.abs(v - 0.84));
    const inSq = u > 0.12 && u < 0.88 && v > 0.12 && v < 0.88;
    const dimple = inSq ? 0.0028 * Math.exp(-((q / 0.035) ** 2)) : 0;
    const t = tilt[i];
    return 0.0032 + 0.0135 * amp[i] * pf * (1 + t[0] * (u - 0.5) + t[1] * (v - 0.5)) - dimple;
  }
  const ground = (x, z) => fold(x, z) + border(x, z) + batting(x, z);
  const height = (x, z) => ground(x, z) + patch(x, z);

  /* the cloth as one mesh, dense where the camera is close and the patches are, coarse out where the bank blurs away */
  const axis = (segs) => { const out = []; segs.forEach(([a, b, st], k) => { const n = Math.max(1, Math.round((b - a) / st)); for (let i = (k ? 1 : 0); i <= n; i++) out.push(a + (b - a) * i / n); }); return out; };
  const XS = axis([[-3.4, DX0, 0.03], [DX0, DX1, 1 / 175], [DX1, 3.4, 0.03]]);
  const ZS = axis([[-9, -3.2, 0.06], [-3.2, DZ0, 0.012], [DZ0, DZ1, 1 / 175], [DZ1, 3.0, 0.02]]);
  const MW = DX1 - DX0, MD = DZ1 - DZ0;
  const geo = new THREE.BufferGeometry();
  { const nx = XS.length, nz = ZS.length, pos = new Float32Array(nx * nz * 3), uv = new Float32Array(nx * nz * 2), idx = new Uint32Array((nx - 1) * (nz - 1) * 6);
    let k = 0; for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++, k++) { const x = XS[i], z = ZS[j];
      pos[k * 3] = x; pos[k * 3 + 1] = height(x, z); pos[k * 3 + 2] = z;
      uv[k * 2] = Math.min(0.999, Math.max(0.001, (x - DX0) / MW)); uv[k * 2 + 1] = Math.min(0.999, Math.max(0.001, 1 - (z - DZ0) / MD)); }
    let m = 0; for (let j = 0; j < nz - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i, b = a + 1, c = a + nx, d = c + 1; idx[m++] = a; idx[m++] = c; idx[m++] = b; idx[m++] = b; idx[m++] = c; idx[m++] = d; }
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(new THREE.BufferAttribute(idx, 1)); geo.computeVertexNormals(); }
  /* the painted, dense part must cover every bit of floor the camera sees below the bank, or the bank's plain plum shows in focus */
  { const ray = new THREE.Raycaster(); [[-1, -1], [1, -1], [-1, 0.2], [1, 0.2]].forEach(([sx, sy]) => { ray.setFromCamera(new THREE.Vector2(sx, sy), R.camera);
      const o = ray.ray.origin, d = ray.ray.direction, t = -o.y / d.y, x = o.x + d.x * t, z = o.z + d.z * t;
      if (sy < 0 && (x < DX0 || x > DX1 || z > DZ1)) throw new Error('the frame corner ' + sx + ',' + sy + ' sees the cloth at ' + x.toFixed(2) + ',' + z.toFixed(2) + ', outside the painted part'); }); }

  /* ---- THE CLOTH'S FACE: one painted map, every patch its own scrap of a Texas print ---- */
  const COL = ['#ff6f59', '#ffc145', '#d9263b', '#ff9ecb', '#ff8a2a', '#1593b8', '#1b3f9c', '#8d6bff', '#f6efe0', '#e0407a', '#6fb8f0', '#e3a51c', '#3a68c8', '#b5368f', '#ffd9a8'];
  const LIGHT = { '#ffc145': 1, '#ff9ecb': 1, '#f6efe0': 1, '#6fb8f0': 1, '#ffd9a8': 1, '#e3a51c': 1 };
  const KINDS = ['solid', 'gingham', 'dots', 'stripe', 'calico', 'stars', 'bandana', 'bloom', 'check'];
  const pick = [];
  for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
    let ci, tries = 0; do { ci = Math.floor(rnd() * COL.length); tries++; } while (tries < 40 && ((c > 0 && pick[r * COLS + c - 1] && pick[r * COLS + c - 1][0] === ci) || (r > 0 && pick[(r - 1) * COLS + c][0] === ci)));
    pick.push([ci, Math.floor(rnd() * KINDS.length), Math.floor(rnd() * COL.length)]);
  }
  const star = (g, cx0, cy0, rr) => { g.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, q = k % 2 ? rr * 0.42 : rr; g.lineTo(cx0 + q * Math.cos(a), cy0 + q * Math.sin(a)); } g.closePath(); g.fill(); };
  /* one scrap of print in the square x0,y0,S */
  function paintPrint(g, pr, x0, y0, S, base, kind, mot) {
    g.fillStyle = base; g.fillRect(x0, y0, S, S);
    g.fillStyle = mot;
    const rot = pr() < 0.5 ? 0 : Math.PI / 4;
    if (kind === 'gingham' || kind === 'check') { const n = kind === 'gingham' ? 8 : 4, st = S / n; g.globalAlpha = 0.55; for (let k = 0; k < n; k += 2) { g.fillRect(x0 + k * st, y0, st, S); g.fillRect(x0, y0 + k * st, S, st); } g.globalAlpha = 1; }
    else if (kind === 'dots') { const st = S / 6; for (let a = 0; a < 7; a++) for (let b = 0; b < 7; b++) { g.beginPath(); g.arc(x0 + a * st + (b % 2) * st / 2, y0 + b * st, st * 0.2, 0, 7); g.fill(); } }
    else if (kind === 'stripe') { const st = S / 9; g.save(); g.translate(x0 + S / 2, y0 + S / 2); g.rotate(rot); for (let k = -9; k < 9; k += 2) g.fillRect(k * st, -S, st * 0.7, 2 * S); g.restore(); }
    else if (kind === 'calico') { for (let k = 0; k < 26; k++) { const fx = x0 + pr() * S, fy = y0 + pr() * S, fr = S * 0.025; for (let p2 = 0; p2 < 5; p2++) { const a = p2 * 1.2566; g.beginPath(); g.arc(fx + Math.cos(a) * fr * 1.4, fy + Math.sin(a) * fr * 1.4, fr, 0, 7); g.fill(); } } }
    else if (kind === 'stars') { const st = S / 3.2; for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) star(g, x0 + (a + 0.3 + (b % 2) * 0.5) * st, y0 + (b + 0.4) * st, st * 0.26); }
    else if (kind === 'bandana') { for (let k = 0; k < 10; k++) { const fx = x0 + pr() * S, fy = y0 + pr() * S; g.save(); g.translate(fx, fy); g.rotate(pr() * 6.28); g.beginPath(); g.ellipse(0, 0, S * 0.07, S * 0.035, 0, 0, 7); g.fill(); g.beginPath(); g.arc(S * 0.06, -S * 0.02, S * 0.02, 0, 7); g.fill(); g.restore(); }
      g.fillStyle = 'rgba(255,248,236,0.85)'; for (let k = 0; k < 40; k++) { g.beginPath(); g.arc(x0 + pr() * S, y0 + pr() * S, S * 0.008, 0, 7); g.fill(); } }
    else if (kind === 'bloom') { for (let k = 0; k < 5; k++) { const fx = x0 + pr() * S, fy = y0 + pr() * S, fr = S * (0.06 + 0.04 * pr()); for (let p2 = 0; p2 < 6; p2++) { const a = p2 * 1.047 + k; g.beginPath(); g.ellipse(fx + Math.cos(a) * fr, fy + Math.sin(a) * fr, fr * 0.75, fr * 0.45, a, 0, 7); g.fill(); } g.fillStyle = LIGHT[base] ? '#d9263b' : '#ffc145'; g.beginPath(); g.arc(fx, fy, fr * 0.45, 0, 7); g.fill(); g.fillStyle = mot; } }
    for (let n = 0; n < 500; n++) { g.fillStyle = pr() < 0.5 ? 'rgba(255,255,255,0.07)' : 'rgba(40,10,40,0.07)'; g.fillRect(x0 + pr() * S, y0 + pr() * S, 2 + pr() * 3, 1); }
  }
  const dashLine = (g, ax, ay, bx, by, sl, gp) => { const L = Math.hypot(bx - ax, by - ay), n = Math.floor(L / (sl + gp)); for (let k = 0; k < n; k++) { const t0 = (k * (sl + gp) + gp / 2) / L, t1 = t0 + sl / L; g.beginPath(); g.moveTo(ax + (bx - ax) * t0, ay + (by - ay) * t0); g.lineTo(ax + (bx - ax) * t1, ay + (by - ay) * t1); g.stroke(); } };
  const map = CH.canvasTex(THREE, Math.round(MW * PPM), Math.round(MD * PPM), (g, w, h) => {
    const pr = CH.rng(7711);
    g.fillStyle = '#5b2f83'; g.fillRect(0, 0, w, h);
    for (let n = 0; n < 60000; n++) { g.fillStyle = pr() < 0.5 ? 'rgba(255,220,255,0.05)' : 'rgba(30,0,60,0.06)'; g.fillRect(pr() * w, pr() * h, 2 + pr() * 4, 1); }
    const X = (x) => (x - DX0) * PPM, Y = (z) => (z - DZ0) * PPM;
    /* the backing's hand quilting, a lighter plum thread on the diagonal grid, kept off the outer margin so the edge stays plain */
    g.save(); g.beginPath(); g.rect(40, 40, w - 80, h - 80); g.clip();
    g.strokeStyle = 'rgba(214,170,240,0.55)'; g.lineWidth = 2.4; g.lineCap = 'round';
    { const sl = 0.004 * PPM, gp = 0.0032 * PPM;
      for (let k = -80; k < 80; k++) for (const sgn of [1, -1]) {
        const c0 = k * QP, zA = DZ0, zB = DZ1, xA = sgn > 0 ? c0 - zA : c0 + zA, xB = sgn > 0 ? c0 - zB : c0 + zB;
        const ax = X(xA), ay = Y(zA), bx = X(xB), by = Y(zB), L = Math.hypot(bx - ax, by - ay), n = Math.floor(L / (sl + gp));
        g.beginPath(); for (let q = 0; q < n; q++) { const t0 = q * (sl + gp) / L, t1 = t0 + sl / L; g.moveTo(ax + (bx - ax) * t0, ay + (by - ay) * t0); g.lineTo(ax + (bx - ax) * t1, ay + (by - ay) * t1); } g.stroke(); } }
    g.restore();
    const S = P * PPM;
    g.fillStyle = '#5b2f83'; g.fillRect(X(X0), Y(Z0), COLS * P * PPM, ROWS * P * PPM);
    /* the batting in the unfinished row, under the loose patch too */
    const BX = X(X0 + LC * P), BY = Y(Z1 - P), BW = (COLS - LC) * S, BH = S;
    g.fillStyle = '#f3eadb'; g.fillRect(BX, BY, BW, BH);
    for (let n = 0; n < 16000; n++) { const x = BX + pr() * BW, y = BY + pr() * BH; g.fillStyle = pr() < 0.5 ? 'rgba(255,255,255,0.35)' : 'rgba(190,160,140,0.18)'; g.beginPath(); g.ellipse(x, y, 1 + pr() * 3, 1 + pr() * 2, pr() * 3, 0, 7); g.fill(); }
    g.strokeStyle = 'rgba(140,96,200,0.42)'; g.lineWidth = 3; g.setLineDash([10, 7]);
    for (let c = LC; c < COLS; c++) g.strokeRect(X(X0 + c * P) + 0.006 * PPM, Y(Z1 - P) + 0.006 * PPM, (P - 0.012) * PPM, (P - 0.012) * PPM);
    g.setLineDash([]);
    for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
      if (!sewn(c, r)) continue;
      const [ci, ki, mi] = pick[r * COLS + c], base = COL[ci], kind = KINDS[ki];
      let mot = COL[mi]; if (mot === base) mot = LIGHT[base] ? '#5b2f83' : '#f6efe0';
      const x0 = X(X0 + c * P), y0 = Y(Z0 + r * P);
      g.save(); g.beginPath(); g.rect(x0, y0, S, S); g.clip();
      paintPrint(g, pr, x0, y0, S, base, kind, mot);
      g.strokeStyle = 'rgba(40,12,50,0.35)'; g.lineWidth = 3; g.strokeRect(x0 + 1.5, y0 + 1.5, S - 3, S - 3);
      const q0 = 0.16 * S, q1 = 0.84 * S;
      g.strokeStyle = LIGHT[base] ? 'rgba(160,40,90,0.85)' : 'rgba(255,246,230,0.92)'; g.lineWidth = 2.6; g.lineCap = 'round';
      const sl = S * 0.035, gp = S * 0.03;
      dashLine(g, x0 + q0, y0 + q0, x0 + q1, y0 + q0, sl, gp); dashLine(g, x0 + q1, y0 + q0, x0 + q1, y0 + q1, sl, gp); dashLine(g, x0 + q1, y0 + q1, x0 + q0, y0 + q1, sl, gp); dashLine(g, x0 + q0, y0 + q1, x0 + q0, y0 + q0, sl, gp);
      g.restore();
    }
  });
  map.anisotropy = 8;
  const clothM = new THREE.MeshPhysicalMaterial({ map, roughness: 0.9, sheen: 0.18, sheenColor: new THREE.Color(0xffd8c8), sheenRoughness: 0.7 });
  clothM.name = 'quilt-cotton-cloth'; clothM.userData.txSurface = 'fabric'; clothM.userData.txRelief = 0.5;
  const cloth = new THREE.Mesh(geo, clothM); cloth.castShadow = true; cloth.receiveShadow = true; cloth.userData.txBevel = false; cloth.name = 'quilt';
  R.scene.add(cloth);

  /* ---- THE LAST PATCH, being sewn on: pinned along its far and left seams, stitched halfway along the near one, its loose
   *      corner lifted off the batting. A coral bloom print so the eye finds it among the many. ---- */
  const LX0 = X0 + LC * P - 0.004, LZ0 = Z1 - P - 0.004, LS = P + 0.008, NS = 44;
  const lastG = new THREE.PlaneGeometry(LS, LS, NS, NS); lastG.rotateX(-Math.PI / 2); lastG.translate(LX0 + LS / 2, 0, LZ0 + LS / 2);
  const lastRest = Float32Array.from(lastG.attributes.position.array);
  const NEEDLE_U = 0.5;                                          /* how far along the near seam the stitching has come */
  const shapeLast = (lift) => {
    const pa = lastG.attributes.position;
    for (let k = 0; k < pa.count; k++) { const x = lastRest[k * 3], z = lastRest[k * 3 + 2], u = (x - LX0) / LS, v = (z - LZ0) / LS;
      const puff = 0.0035 * Math.pow(Math.max(0, Math.sin(Math.PI * u) * Math.sin(Math.PI * v)), 0.7);
      const free = sstep(NEEDLE_U - 0.05, 1, u) * Math.pow(sstep(0.25, 1, v), 1.4);    /* the corner past the needle, toward the camera */
      const curl = lift * free * (1 + 0.6 * free) + 0.004 * free * Math.sin(u * 9);
      pa.setY(k, ground(x, z) + 0.0026 + puff + curl); }
    pa.needsUpdate = true; lastG.computeVertexNormals();
  };
  shapeLast(0.016);
  const lastTex = CH.canvasTex(THREE, 512, 512, (g, w, h) => {
    const pr = CH.rng(349), m = w * 0.04, S = w - 2 * m;
    g.fillStyle = '#ff6f59'; g.fillRect(0, 0, w, h);
    paintPrint(g, pr, 0, 0, w, '#ff6f59', 'bloom', '#ffd9a8');
    /* raw edges: a fringe of loose threads on the two edges not yet sewn */
    g.strokeStyle = 'rgba(255,230,210,0.8)'; g.lineWidth = 1.4;
    for (let k = 0; k < 220; k++) { const y = pr() * h; g.beginPath(); g.moveTo(w - 2, y); g.lineTo(w - 2 - 4 - pr() * 9, y + (pr() - 0.5) * 3); g.stroke(); }
    for (let k = 0; k < 110; k++) { const x = w * NEEDLE_U + pr() * w * (1 - NEEDLE_U); g.beginPath(); g.moveTo(x, h - 2); g.lineTo(x + (pr() - 0.5) * 3, h - 2 - 4 - pr() * 9); g.stroke(); }
    /* the seam stitches: along the far and left edges, and along the near edge up to the needle */
    g.strokeStyle = 'rgba(255,248,236,0.95)'; g.lineWidth = 4; g.lineCap = 'round';
    dashLine(g, m, m, w - m, m, 13, 11); dashLine(g, m, m, m, h - m, 13, 11); dashLine(g, m, h - m, w * NEEDLE_U, h - m, 13, 11);
    g.strokeStyle = 'rgba(80,20,30,0.28)'; g.lineWidth = 3; g.strokeRect(1.5, 1.5, w - 3, h - 3);
    void S;
  });
  const lastM = new THREE.MeshPhysicalMaterial({ map: lastTex, roughness: 0.88, sheen: 0.25, sheenColor: new THREE.Color(0xffd8c8), side: THREE.DoubleSide });
  lastM.name = 'patch-cotton-cloth'; lastM.userData.txSurface = 'fabric';
  const lastPatch = new THREE.Mesh(lastG, lastM); lastPatch.castShadow = true; lastPatch.receiveShadow = true; lastPatch.userData.txBevel = false; lastPatch.name = 'last-patch';
  R.scene.add(lastPatch);

  /* ---- THE NEEDLE, mid stitch in the near seam, and its thread drawn taut up out of frame to the hand doing the sewing ---- */
  const steel = new THREE.MeshPhysicalMaterial({ color: 0xeef2f8, metalness: 1, roughness: 0.12 }); steel.name = 'needle-steel';
  const NL = 0.052;
  const needle = new THREE.Group(); needle.name = 'needle';
  { const sg = new THREE.CylinderGeometry(0.00085, 0.0001, NL, 18); sg.rotateZ(-Math.PI / 2); const sh = new THREE.Mesh(sg, steel); sh.position.x = NL / 2; needle.add(sh);
    const eg = new THREE.TorusGeometry(0.0017, 0.00055, 10, 24); const eye = new THREE.Mesh(eg, steel); eye.scale.set(1.6, 0.7, 1); eye.position.x = NL + 0.0012; eye.rotation.x = Math.PI / 2; needle.add(eye);
    needle.traverse((m) => { if (m.isMesh) m.castShadow = true; }); }
  const nPt = [LX0 + LS * NEEDLE_U + 0.004, 0, LZ0 + LS - 0.006];
  needle.position.set(nPt[0], ground(nPt[0], nPt[2]) + 0.0015, nPt[2]);
  needle.rotation.set(0, -0.55, 0.42, 'YZX');                   /* point down into the seam, eye up and back toward the sewer */
  R.scene.add(needle);
  const nAx = new THREE.Vector3(1, 0, 0).applyEuler(needle.rotation);
  const PULL = new THREE.Vector3(0.62, 0.70, 0.36).normalize();  /* where the thread runs: up and out of frame to the right */
  const tc = new THREE.MeshPhysicalMaterial({ color: 0xfff1dc, roughness: 0.5, sheen: 1, sheenColor: new THREE.Color(0xffffff), name: 'thread-cotton' });
  const threadGeo = () => {
    needle.updateMatrixWorld(true);
    const eyeW = new THREE.Vector3(NL + 0.0012, 0, 0).applyMatrix4(needle.matrixWorld);
    const end = eyeW.clone().add(PULL.clone().multiplyScalar(2.4));
    return new THREE.TubeGeometry(new THREE.LineCurve3(eyeW, end), 8, 0.0011, 8, false);
  };
  const thread = new THREE.Mesh(threadGeo(), tc); thread.castShadow = true; thread.name = 'thread'; R.scene.add(thread);

  /* ---- THE PINCUSHION and THE SPOOL in the unfinished row's empty places ---- */
  const zRow = Z1 - P / 2;
  const pinX = X0 + (LC + 5.6) * P, pinZ = zRow + 0.004;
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
  pinc.position.set(pinX, ground(pinX, pinZ) - 0.003, pinZ); pinc.rotation.y = 0.3; pinc.scale.setScalar(1.6); R.scene.add(pinc);
  const spX = X0 + (LC + 2.7) * P, spZ = zRow - 0.004;
  const spool = new THREE.Group(); spool.name = 'spool';
  { const wood = new THREE.MeshPhysicalMaterial({ color: 0xd9a46a, roughness: 0.55, clearcoat: 0.3, name: 'spool-wood' });
    const prof = [[0.0035, -0.026], [0.019, -0.026], [0.0205, -0.0245], [0.0205, -0.0215], [0.0135, -0.0195], [0.0135, 0.0195], [0.0205, 0.0215], [0.0205, 0.0245], [0.019, 0.026], [0.0035, 0.026]];
    const lg = new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 64); spool.add(new THREE.Mesh(lg, wood));
    const thr = CH.canvasTex(THREE, 64, 256, (g, w, h) => { g.fillStyle = '#fff1dc'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 3) { g.fillStyle = y % 6 ? 'rgba(255,255,255,0.4)' : 'rgba(150,110,80,0.25)'; g.fillRect(0, y, w, 1); } });
    const tm = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: thr, roughness: 0.5, sheen: 1, sheenColor: new THREE.Color(0xffffff), name: 'thread-cotton-cloth' });
    spool.add(new THREE.Mesh(new THREE.CylinderGeometry(0.0178, 0.0178, 0.0405, 64, 1, true), tm));
    const notch = new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.003, 0.006), new THREE.MeshStandardMaterial({ color: 0x7a4a2a, roughness: 0.7, name: 'spool-wood-notch' })); notch.position.set(0.019, 0.0245, 0); spool.add(notch);
    spool.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }
  const spoolPivot = new THREE.Group(); spoolPivot.name = 'spool-pivot';
  spoolPivot.scale.setScalar(1.7); spoolPivot.position.set(spX, ground(spX, spZ) + 0.0205 * 1.7, spZ); spoolPivot.rotation.y = 0.35;
  const spoolTilt = new THREE.Group(); spoolTilt.rotation.z = Math.PI / 2; spoolTilt.add(spool); spoolPivot.add(spoolTilt);
  R.scene.add(spoolPivot);

  /* ---- THE LIGHT: the deck's coral key turned to rake across the cloth from the right, so every puff has a lit and a shaded side ---- */
  const spec = CH.rigSpec(W, 5.5, 4096);
  spec.key = Object.assign({}, spec.key, { color: 0xffe6cc, i: (spec.key.i || 3) * 1.35 });
  TXT.deckRig(R, spec, { light: { az: 68, el: 19 }, target: [F[0] + 0.3, 0, -0.8], distance: 10, shadowFar: 30, normalBias: 0.0012 });
  if ('environmentIntensity' in R.scene) R.scene.environmentIntensity = 0.42;
  R.scene.traverse((l) => { if (l.isHemisphereLight || l.isAmbientLight) l.intensity *= 0.5; });
  CH.pool(THREE, TXT, R, [F[0] + 0.15, 0, F[2] - 0.05], { radius: 0.55, i: 2.0, color: 0xffd9b0, normalBias: 0.0012 });
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) { l.shadow.bias = -0.00015; l.shadow.normalBias = 0.0012; } });

  /* ---- THE ACT: the hand off frame draws the thread, the needle slides through the seam and the loose corner lifts with it;
   *      the spool rolls a little on the batting ---- */
  const tug = (t) => (1 - Math.cos(2 * Math.PI * t / 2.6)) / 2;
  TXT.act(R, needle, 'fn', { name: 'needle-draws', fn: (t, obj, rest) => { const k = tug(t);
    obj.position.set(rest.position.x + nAx.x * 0.014 * k, rest.position.y + nAx.y * 0.014 * k, rest.position.z + nAx.z * 0.014 * k);
    obj.rotation.set(rest.rotation.x, rest.rotation.y, rest.rotation.z + 0.18 * k, 'YZX'); } });
  TXT.act(R, thread, 'fn', { name: 'thread-taut', fn: (t, obj) => { obj.geometry.dispose(); obj.geometry = threadGeo(); } });
  TXT.act(R, lastPatch, 'fn', { name: 'corner-lifts', fn: (t) => { shapeLast(0.016 + 0.014 * tug(t)); } });
  const rollDir = new THREE.Vector3(Math.sin(spoolPivot.rotation.y), 0, Math.cos(spoolPivot.rotation.y)), SPR = 0.0205 * spoolPivot.scale.x;
  TXT.act(R, spoolPivot, 'fn', { name: 'spool-rolls', fn: (t, obj, rest) => { const d = 0.03 * Math.sin(2 * Math.PI * t / 3.1);
    obj.position.set(rest.position.x + rollDir.x * d, rest.position.y, rest.position.z + rollDir.z * d); spool.rotation.y = -d / SPR; } });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  /* the lens: focused on the row being sewn, the far field and the bank going soft above it, the near backing soft below */
  const GW = CH.W * 2, GH = CH.H * 2, soft = document.createElement('canvas'); soft.width = GW; soft.height = GH; const sx = soft.getContext('2d');
  const FOCUS_Y = 770 / CH.H;
  function lens(cx, px, stops) {
    sx.setTransform(1, 0, 0, 1, 0, 0); sx.globalCompositeOperation = 'source-over'; sx.clearRect(0, 0, GW, GH);
    sx.filter = 'blur(' + px + 'px)'; sx.drawImage(gl, 0, 0, GW, GH); sx.filter = 'none';
    sx.globalCompositeOperation = 'destination-in';
    const g = sx.createLinearGradient(0, 0, 0, GH); stops.forEach(([p, a]) => g.addColorStop(Math.min(1, Math.max(0, p)), 'rgba(0,0,0,' + a + ')'));
    sx.fillStyle = g; sx.fillRect(0, 0, GW, GH); sx.globalCompositeOperation = 'source-over';
    cx.drawImage(soft, 0, 0);
  }
  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, GW, GH);
    lens(cx, 7, [[0, 1], [FOCUS_Y - 0.36, 0.9], [FOCUS_Y - 0.2, 0.35], [FOCUS_Y - 0.1, 0], [FOCUS_Y + 0.1, 0], [FOCUS_Y + 0.2, 0.55], [1, 0.9]]);
    lens(cx, 18, [[0, 1], [FOCUS_Y - 0.5, 0.7], [FOCUS_Y - 0.34, 0], [FOCUS_Y + 0.2, 0], [FOCUS_Y + 0.32, 0.6], [1, 0.8]]);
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
