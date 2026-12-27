  /* the sheet: a re-opened tri-fold standing on the open door. Its lower two thirds lean back a little, its top third
     still bends back hard at the upper crease to rest on the brick above the mouth, the lower crease shows as a kink,
     the sheet bows across, and its top right corner is dog-eared forward. */
  const ALPHA = 9 * Math.PI / 180, BETA = 58 * Math.PI / 180, KINK = 7 * Math.PI / 180, CR = 0.004;
  const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  const theta = (s) => ALPHA + KINK * (ss(PL / 3 - CR, PL / 3 + CR, s) - 1) + (BETA - ALPHA) * ss(2 * PL / 3 - CR, 2 * PL / 3 + CR, s);   /* lean from vertical along the sheet */
  const SPINE = []; { let y = 0, z = 0; const N = 560; SPINE.push([0, 0, theta(0)]); for (let i = 1; i <= N; i++) { const s0 = PL * (i - 0.5) / N, th = theta(s0); y += PL / N * Math.cos(th); z -= PL / N * Math.sin(th); SPINE.push([y, z, theta(PL * i / N)]); } }
  const spineAt = (s) => { const f = Math.min(1, Math.max(0, s / PL)) * (SPINE.length - 1), i = Math.min(SPINE.length - 2, Math.floor(f)), k = f - i, A = SPINE[i], B = SPINE[i + 1]; return [A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k, A[2] + (B[2] - A[2]) * k]; };
  const sheetLocal = (x, s, lift) => {   /* a point on the sheet: x across from the middle, s up from the foot, lift along its front normal */
    const [y, z, th] = spineAt(s), bow = 0.005 * (1 - Math.pow(2 * x / PW, 2)) + 0.003 * Math.pow(Math.max(0, 1 - s / 0.03), 2) * (0.5 - x / PW);
    const n = [0, Math.sin(th), Math.cos(th)], l = bow + (lift || 0);
    return new THREE.Vector3(x, y + n[1] * l, z + n[2] * l); };
  const sheetUV = (u, v, lift) => sheetLocal((u - 0.5) * PW, (1 - v) * PL, lift);
  const pg = new THREE.PlaneGeometry(PW, PL, 60, 220); pg.translate(0, PL / 2, 0);
  { const p = pg.attributes.position;
    for (let i = 0; i < p.count; i++) {
      let x = p.getX(i), s = p.getY(i), lift = 0;
      const d = (x + s) - (PW / 2 + PL - DOG);   /* past the dog-ear line: mirror the corner forward across it */
      if (d > 0) { x -= d; s -= d; lift = 0.0012 + d * 0.22; }
      const v = sheetLocal(x, s, lift); p.setXYZ(i, v.x, v.y, v.z);
    }
    pg.computeVertexNormals(); }
  const sheet = new THREE.Mesh(pg, paperMat); sheet.name = 'tax-statement'; sheet.userData.txBevel = false;
  const SHEET_X = 0.05, SHEET_YAW = -0.10;   /* stood right of the mouth's middle so the dark throat shows on its near side */
  const sheetG = new THREE.Group(); sheetG.name = 'statement-lean'; sheetG.add(sheet); hero.add(sheetG);
  sheetG.position.set(SHEET_X, MB + 0.0095, 0); sheetG.rotation.set(0, SHEET_YAW, 0.01); sheetG.updateMatrixWorld(true);
  { /* push it back until its head just touches the brick above the mouth */
    const head = [sheetUV(0, 0), sheetUV(1, 0)].map((v) => { const w = v.clone(); sheetG.localToWorld(w); hero.worldToLocal(w); return w; });
    const zmin = Math.min(head[0].z, head[1].z), hy = Math.min(head[0].y, head[1].y);
    sheetG.position.z = ZF + 0.004 - zmin; sheetG.updateMatrixWorld(true);
    if (hy < MT + 0.03) throw new Error('the sheet head must rest on brick above the mouth, it lands at ' + hy.toFixed(3));
    const foot = [sheetUV(0, 1), sheetUV(1, 1)].map((v) => { const w = v.clone(); sheetG.localToWorld(w); hero.worldToLocal(w); return w; });
    for (const f of foot) if (f.z > ZF + 0.014 + DH - 0.01 || Math.abs(f.x) > DW / 2 - 0.004) throw new Error('the sheet foot is off the door at ' + [f.x, f.z - ZF].map((n) => n.toFixed(3))); }
