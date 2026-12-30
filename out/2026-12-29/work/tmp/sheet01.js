  /* ---- THE GIANT DESK: the chassis's oversized_desk at twice size, given a thick worn walnut slab under its laminate ---- */
  const DW = 1.2, DD = 0.9, DH = 0.775;
  const deskG = new THREE.Group(); deskG.name = 'giant-desk-group';
  const desk = K.make('oversized_desk', { w: DW }); desk.scale.setScalar(BIG); deskG.add(desk);
  /* the edge: dark walnut, its grain running along the edge, worn pale on the front arris where forearms rest */
  const edgeT = CH.canvasTex(THREE, 2048, 256, (g, w, h) => {
    const r = CH.rng(61); g.fillStyle = '#4c2232'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) { g.strokeStyle = 'rgba(' + (r() > 0.5 ? '120,62,58' : '36,14,30') + ',' + (0.15 + 0.25 * r()) + ')'; g.lineWidth = 1 + r() * 3; const y = r() * h; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * 0.3, y + (r() - 0.5) * 30, w * 0.7, y + (r() - 0.5) * 30, w, y + (r() - 0.5) * 20); g.stroke(); }
    for (let i = 0; i < 1400; i++) { const x = r() * w, y = r() * h * 0.28; g.fillStyle = 'rgba(206,150,110,' + (0.05 + 0.18 * r() * (1 - y / (h * 0.28))) + ')'; g.fillRect(x, y, 4 + r() * 60, 1 + r() * 2); }
    for (let i = 0; i < 90; i++) { g.strokeStyle = 'rgba(230,180,140,0.22)'; g.lineWidth = 1; const x = r() * w, y = r() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 8 + r() * 40, y + (r() - 0.5) * 6); g.stroke(); }
  }, [1, 1]);
  const edgeMat = new THREE.MeshPhysicalMaterial({ name: 'walnut-edge-worn', map: edgeT, roughness: 0.5, clearcoat: 0.35, clearcoatRoughness: 0.4 });
  edgeMat.userData.txSurface = 'wood';
  desk.traverse((m) => { if (m.isMesh && m.material && /rr-edge/.test(m.material.name || '')) m.material = edgeMat; });
  { const slab = TXT.roundedBox(DW, 0.056, DD, 0.02, edgeMat); slab.position.set(0, DH - 0.06, 0); slab.castShadow = slab.receiveShadow = true; slab.name = 'walnut-slab'; desk.add(slab); }
  deskG.position.set(-0.75, 0, -1.9); deskG.rotation.y = -0.2;   /* the desk turned about thirty degrees off the lens, toward the windows */

  /* ---- THE SHEET: one sheet of heavy paper, built here with real thickness. It lies on the top, rolls over the
   * walnut lip, falls in a soft J to the floor, lies flat on the boards and ends in a loose roll. Desk units, scaled by BIG. ---- */
  const SW = 0.74, TH = 0.0026, YT = DH + 0.0015 + TH / 2;
  const PROF = [[-0.30, YT], [0.05, YT], [0.38, YT], [0.44, YT - 0.002], [0.462, YT - 0.012], [0.474, YT - 0.035], [0.481, 0.70], [0.492, 0.60],
    [0.507, 0.48], [0.525, 0.36], [0.55, 0.24], [0.59, 0.135], [0.65, 0.058], [0.73, 0.016], [0.83, 0.0036], [0.96, 0.0036], [1.04, 0.0055],
    [1.10, 0.02], [1.137, 0.052], [1.143, 0.088], [1.122, 0.115], [1.088, 0.122], [1.062, 0.105], [1.058, 0.08]];
  const curve = new THREE.CatmullRomCurve3(PROF.map((p) => new THREE.Vector3(0, p[1], p[0])), false, 'centripetal');
  const SL = curve.getLength(), NU = 56, NV = 300;
  /* where along the sheet each part starts, measured on the curve, for the ripple and the act */
  const sAt = (zq) => { let best = 0, bd = 1e9; for (let j = 0; j <= 400; j++) { const p = curve.getPointAt(j / 400); const d = Math.abs(p.z - zq) + (p.y > 0.05 && zq > 0.8 ? 1 : 0); if (d < bd) { bd = d; best = j / 400; } } return best; };
  const S_LIP = sAt(0.44), S_FLOOR = sAt(0.96);
  const sm = (a, b, x) => { const q = Math.max(0, Math.min(1, (x - a) / (b - a))); return q * q * (3 - 2 * q); };
  const C = new Float32Array((NU + 1) * (NV + 1) * 3);
  function centre(t) {
    const lift = 0.5 * (1 - Math.cos(2 * Math.PI * t / 3.6));   /* zero at rest */
    for (let j = 0; j <= NV; j++) {
      const s = j / NV, p = curve.getPointAt(s), tg = curve.getTangentAt(s), ny = tg.z, nz = -tg.y;
      const hang = sm(S_LIP, S_LIP + 0.08, s) * sm(0.012, 0.07, p.y), roll = sm(S_FLOOR, 1, s);
      for (let i = 0; i <= NU; i++) {
        const u = i / NU, x = (u - 0.5) * SW, k = (j * (NU + 1) + i) * 3;
        /* the drop bellies and ripples across its width, its corners turn toward the room; flat where it lies */
        const off = hang * (0.011 * Math.sin(u * Math.PI * 3.1 + 0.7) + 0.018 * (u - 0.5) + 0.016 * Math.pow(Math.abs(2 * u - 1), 3));
        let y = p.y + ny * off, z = p.z + nz * off;
        /* the roll is a little tighter on one side, as a real roll lies */
        z += roll * (u - 0.5) * 0.035;
        y += 0.045 * lift * roll * roll * (0.75 + 0.25 * Math.sin(u * 5.3 + 1.1));
        C[k] = x; C[k + 1] = y; C[k + 2] = z;
      }
    }
  }
  const mkGrid = () => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array((NU + 1) * (NV + 1) * 3), 3)); const uv = []; for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) uv.push(i / NU, 1 - j / NV); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); return g; };
  const gF = mkGrid(), gB = mkGrid(), IF = [], IB = [];
  for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const k = j * (NU + 1) + i, a = k, b = k + NU + 1, c = k + 1, d = k + NU + 2; IF.push(a, c, b, c, d, b); IB.push(a, b, c, c, b, d); }
  gF.setIndex(IF); gB.setIndex(IB);
  /* the edge strip: both long sides and both ends, joining front to back */
  const ring = []; for (let j = 0; j <= NV; j++) ring.push([j, 0]); for (let i = 1; i <= NU; i++) ring.push([NV, i]); for (let j = NV - 1; j >= 0; j--) ring.push([j, NU]); for (let i = NU - 1; i >= 0; i--) ring.push([0, i]);
  const gE = new THREE.BufferGeometry(); gE.setAttribute('position', new THREE.BufferAttribute(new Float32Array(ring.length * 2 * 3), 3));
  { const I = []; for (let n = 0; n < ring.length - 1; n++) { const a = n * 2, b = a + 1, c = a + 2, d = a + 3; I.push(a, c, b, b, c, d); } gE.setIndex(I); }
  const NRM = new Float32Array(C.length);
  function build(t) {
    centre(t);
    const v = (j, i) => (j * (NU + 1) + i) * 3;
    for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) {
      const j0 = Math.max(0, j - 1), j1 = Math.min(NV, j + 1), i0 = Math.max(0, i - 1), i1 = Math.min(NU, i + 1);
      const du = [C[v(j, i1)] - C[v(j, i0)], C[v(j, i1) + 1] - C[v(j, i0) + 1], C[v(j, i1) + 2] - C[v(j, i0) + 2]];
      const dv = [C[v(j1, i)] - C[v(j0, i)], C[v(j1, i) + 1] - C[v(j0, i) + 1], C[v(j1, i) + 2] - C[v(j0, i) + 2]];
      let n = [du[1] * dv[2] - du[2] * dv[1], du[2] * dv[0] - du[0] * dv[2], du[0] * dv[1] - du[1] * dv[0]];
      const L = Math.hypot(n[0], n[1], n[2]) || 1; const k = v(j, i); NRM[k] = n[0] / L; NRM[k + 1] = n[1] / L; NRM[k + 2] = n[2] / L;
    }
    const pf = gF.attributes.position.array, pb = gB.attributes.position.array, pe = gE.attributes.position.array;
    for (let k = 0; k < C.length; k++) { pf[k] = C[k] + NRM[k] * TH / 2; pb[k] = C[k] - NRM[k] * TH / 2; }
    ring.forEach(([j, i], n) => { const k = v(j, i); for (let q = 0; q < 3; q++) { pe[n * 6 + q] = pf[k + q]; pe[n * 6 + 3 + q] = pb[k + q]; } });
    [gF, gB, gE].forEach((g) => { g.attributes.position.needsUpdate = true; g.computeVertexNormals(); });
  }
  build(0);
  /* the print: a page of heavy bars at enlargement, ink that has bled into the fibre at its edges, a little dropout where the paper's tooth took none */
  const TW = 1024, THt = Math.round(TW * SL / SW);
  const ink = (g, w, h, a) => {
    const r = CH.rng(41), bars = [];
    bars.push([96, 110, w * 0.58, 58]); bars.push([96, 196, w * 0.36, 30]);
    let y = 290, line = 0;
    while (y < h - 120) {
      const last = line % 8 === 7; let p = 96 + (line % 8 === 0 ? 46 : 0); const end = last ? 96 + (w - 192) * (0.3 + 0.35 * r()) : w - 96;
      while (p < end - 40) { const q = Math.min(end - p, 46 + r() * 190); bars.push([p, y, q, 34]); p += q + 30; }
      y += last ? 128 : 80; line++;
    }
    g.save(); g.filter = 'blur(5px)'; g.fillStyle = 'rgba(92,52,118,' + (0.28 * a) + ')'; bars.forEach((b) => { g.beginPath(); g.roundRect(b[0] - 4, b[1] - 4, b[2] + 8, b[3] + 8, 18); g.fill(); }); g.restore();
    g.fillStyle = 'rgba(58,28,86,' + a + ')'; bars.forEach((b) => { g.beginPath(); g.roundRect(b[0], b[1], b[2], b[3], b[3] * 0.42); g.fill(); });
    if (a > 0.5) { for (let n = 0; n < 9000; n++) { const b = bars[Math.floor(r() * bars.length)]; g.fillStyle = 'rgba(70,40,98,' + (0.18 + 0.3 * r()) + ')'; g.fillRect(b[0] + r() * b[2], b[1] + r() * b[3], 2 + r() * 10, 1 + r() * 2); }
      for (let n = 0; n < 5000; n++) { const b = bars[Math.floor(r() * bars.length)]; g.fillStyle = 'rgba(255,240,215,' + (0.25 + 0.4 * r()) + ')'; g.fillRect(b[0] + r() * b[2], b[1] + (r() > 0.5 ? r() * 4 : b[3] - r() * 4), 1 + r() * 3, 1 + r() * 2); } }
  };
  const paperBase = (g, w, h) => { const r = CH.rng(43); g.fillStyle = '#fbefd8'; g.fillRect(0, 0, w, h); for (let n = 0; n < 7000; n++) { g.fillStyle = r() > 0.5 ? 'rgba(255,255,255,0.35)' : 'rgba(150,96,60,0.07)'; g.fillRect(r() * w, r() * h, 2 + r() * 34, 1.2); } };
  const frontT = CH.canvasTex(THREE, TW, THt, (g, w, h) => { paperBase(g, w, h); ink(g, w, h, 1); });
  const backT = CH.canvasTex(THREE, TW, THt, (g, w, h) => { paperBase(g, w, h); ink(g, w, h, 0.07); });
  const toothT = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => { const r = CH.rng(47); g.fillStyle = '#808080'; g.fillRect(0, 0, w, h); for (let n = 0; n < 26000; n++) { g.fillStyle = 'rgba(' + (r() > 0.5 ? '255,255,255' : '0,0,0') + ',' + (0.06 + 0.1 * r()) + ')'; g.fillRect(r() * w, r() * h, 1 + r() * 9, 1 + r() * 1.5); } }, [2, 6]);
  toothT.colorSpace = THREE.NoColorSpace;
  const paperM = (map, nm) => { const m = new THREE.MeshPhysicalMaterial({ name: nm, map, bumpMap: toothT, bumpScale: 0.6, roughness: 0.86, sheen: 0.35, sheenColor: new THREE.Color(0xfff0dc), sheenRoughness: 0.6 }); m.userData.txSurface = false; return m; };
  const sheet = new THREE.Group(); sheet.name = 'enlarged-sheet';
  const sF = new THREE.Mesh(gF, paperM(frontT, 'paper-sheet-printed')), sB = new THREE.Mesh(gB, paperM(backT, 'paper-sheet-back')), sE = new THREE.Mesh(gE, paperM(null, 'paper-sheet-edge'));
  sE.material.color.set(0xeadcc0);
  [sF, sB, sE].forEach((m) => { m.castShadow = true; m.receiveShadow = true; m.userData.txBevel = false; sheet.add(m); });
  sheet.scale.setScalar(BIG); deskG.add(sheet);
  /* its contact on the boards: a soft violet occlusion just round the flat run and under the roll */
  { const cT = CH.canvasTex(THREE, 512, 512, (g, w, h) => { g.clearRect(0, 0, w, h); g.filter = 'blur(22px)'; g.fillStyle = 'rgba(40,14,60,0.55)'; g.fillRect(70, 60, w - 140, h - 140); g.fillStyle = 'rgba(40,14,60,0.5)'; g.fillRect(60, h - 150, w - 120, 90); });
    const cM = new THREE.MeshBasicMaterial({ map: cT, transparent: true, depthWrite: false }); cM.userData.txSurface = false;
    const cp = new THREE.Mesh(new THREE.PlaneGeometry(SW + 0.08, 0.56), cM); cp.rotation.x = -Math.PI / 2; cp.position.set(0, 0.0012, 0.86); cp.userData.noCast = true; cp.renderOrder = 1; sheet.add(cp); }
  TXT.add(R, deskG); TXT.contact(R, desk);
  /* the giant's top must stand at twice the student desk's, measured off the built model */
  deskG.updateMatrixWorld(true);
  { const bb = new THREE.Box3().setFromObject(desk); const top = bb.max.y; if (Math.abs(top - 2 * STUDENT_TOP) > 0.06) throw new Error('giant desk top at ' + top.toFixed(3) + ' m, not twice ' + STUDENT_TOP); }
  /* the sheet never passes through the desk's front face or the floor */
  { const fz = DD / 2 + 0.001; for (let k = 0; k < C.length; k += 3) { if (C[k + 1] < 0.0022) throw new Error('the sheet dips through the floor'); if (C[k + 1] < DH - 0.09 && C[k + 1] > 0.02 && C[k + 2] < fz && Math.abs(C[k]) < DW / 2) throw new Error('the sheet passes into the desk at z ' + C[k + 2].toFixed(3)); } }

  /* THE STUDENT DESK, at its true size, on the same floor line as the giant's front leg, cropped by the right edge */
  const small = K.make('student_desk', { seed: 4 }); small.position.set(1.2, 0, -1.05); small.rotation.y = 2.5; TXT.add(R, small); TXT.contact(R, small);
  /* its top must stand below the giant's book rack, so the gag reads at a glance */
  { small.updateMatrixWorld(true); const a = small.userData.laptopAt; if (!a || a[1] > (DH - 0.17) * BIG) throw new Error('student desk top not under the giant desk rack'); }
  /* on it, one ordinary letter page at its true size, the page the giant sheet is an enlargement of */
  { const a = small.userData.laptopAt;
    const pg = K.make('research_page', { layout: 'two', seed: 8, curl: 0.004 }); pg.rotation.set(-Math.PI / 2, 0, 0.25); pg.position.set(a[0] - 0.02, a[1] + 0.002, a[2] + 0.12); small.add(pg); }
