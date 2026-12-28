  const billTex = (base, ink, seed) => CH.canvasTex(THREE, 256, 128, (g, w, h) => {
    const r = CH.rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? 'rgba(255,255,255,0.10)' : 'rgba(90,40,30,0.07)'; g.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); }
    g.strokeStyle = ink; g.globalAlpha = 0.32; g.lineWidth = 3; g.strokeRect(9, 9, w - 18, h - 18); g.lineWidth = 1; g.strokeRect(15, 15, w - 30, h - 30);
    g.globalAlpha = 0.26; g.beginPath(); g.ellipse(w / 2, h / 2, 28, 38, 0, 0, 7); g.stroke();
    g.globalAlpha = 0.1; for (let i = 0; i < 50; i++) { g.beginPath(); g.moveTo(20 + r() * (w - 40), 18); g.lineTo(20 + r() * (w - 40), h - 18); g.stroke(); }
    g.globalAlpha = 1;
  });
  const billMats = [['#fbe39a', '#9a6a3a'], ['#ffc27a', '#b0603a'], ['#fff1d2', '#8a5a3a'], ['#f6d27e', '#a8603a']].map((p, k) => {
    const m = new THREE.MeshStandardMaterial({ name: 'paper-bill', map: billTex(p[0], p[1], 31 + k), roughness: 0.88, side: THREE.DoubleSide }); m.userData.txSurface = 'fabric'; return m; });
  /* a crumpled note: a subdivided sheet broken by tent creases (ridges and valleys), slumped at the ends, faceted so every
   * crease has a lit face and a shadowed face */
  const crumple = (len, wid, amp, droop, seed) => {
    const r = CH.rng(seed); const g0 = new THREE.PlaneGeometry(len, wid, 14, 6), p = g0.attributes.position;
    const cr = []; for (let k = 0; k < 6; k++) cr.push([(r() - 0.5) * len * 0.8, (r() - 0.5) * wid * 0.8, r() * Math.PI, (r() - 0.5) * 2 * amp]);
    let sum = 0;
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); let z = 0;
      cr.forEach((c) => { z += c[3] * Math.abs((x - c[0]) * Math.sin(c[2]) - (y - c[1]) * Math.cos(c[2])); });
      z -= droop * (2 * x / len) * (2 * x / len) * len * 0.12; z += (r() - 0.5) * 0.0012; p.setZ(i, z); sum += z; }
    for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) - sum / p.count);
    const g = g0.toNonIndexed(); g.computeVertexNormals(); return g;
  };
  /* the pile: a height field over the jar floor, seeded by the coins, so each note settles on what is under it and
   * never cuts the glass (every vertex held inside the inner wall) */
  const HN = 40, HS = 0.19, Hf = new Float32Array(HN * HN).fill(0.016);
  const cell = (x, z) => [Math.max(0, Math.min(HN - 1, Math.floor((x / HS + 0.5) * HN))), Math.max(0, Math.min(HN - 1, Math.floor((z / HS + 0.5) * HN)))];
  const hAt = (x, z) => { const c = cell(x, z); return Hf[c[1] * HN + c[0]]; };
  const stamp = (x, z, y, rad) => { const c = cell(x, z); for (let j = -rad; j <= rad; j++) for (let i = -rad; i <= rad; i++) { const a = c[0] + i, b = c[1] + j; if (a < 0 || b < 0 || a >= HN || b >= HN) continue; const k = b * HN + a; if (Hf[k] < y) Hf[k] = y; } };
  contents.children.forEach((c) => { const rr = c.geometry.parameters.radiusTop; for (let a = 0; a < 12; a++) for (let s = 0; s <= 2; s++) stamp(c.position.x + Math.cos(a / 2) * rr * s / 2, c.position.z + Math.sin(a / 2) * rr * s / 2, c.position.y + 0.0016, 0); });
  const INNER = 0.0845, v3 = new THREE.Vector3();
  const vertsOf = (m) => { m.updateMatrixWorld(true); const p = m.geometry.attributes.position, o = []; for (let i = 0; i < p.count; i += 3) { v3.fromBufferAttribute(p, i).applyMatrix4(m.matrixWorld); o.push([v3.x, v3.y, v3.z]); } return o; };
  const settle = (m) => {
    for (let it = 0; it < 6; it++) { m.position.y = 0; const vs = vertsOf(m); let mr = 0; vs.forEach((q) => { mr = Math.max(mr, Math.hypot(q[0], q[2])); });
      if (mr <= INNER) break; const d = Math.hypot(m.position.x, m.position.z) || 1, k = mr - INNER + 0.0015;
      if (d < 0.002) { m.scale.multiplyScalar(0.92); continue; } m.position.x -= m.position.x / d * k; m.position.z -= m.position.z / d * k; }
    m.position.y = 0; let lift = -1; vertsOf(m).forEach((q) => { lift = Math.max(lift, hAt(q[0], q[2]) - q[1]); });
    m.position.y = lift + 0.0012;
    vertsOf(m).forEach((q) => stamp(q[0], q[2], q[1], 1));
    let mr = 0; vertsOf(m).forEach((q) => { mr = Math.max(mr, Math.hypot(q[0], q[2])); });
    if (mr > INNER + 0.0005) throw new Error('a note cuts the jar wall: r ' + mr.toFixed(4));
  };
  const bills = [];
  for (let i = 0; i < 46; i++) {
    const len = 0.085 + rnd2() * 0.03, wid = 0.042 + rnd2() * 0.014;
    const b = new THREE.Mesh(crumple(len, wid, 0.32 + rnd2() * 0.25, 0.4 + rnd2() * 0.6, 600 + i), billMats[i % billMats.length]);
    b.rotation.order = 'YXZ';
    const a = rnd2() * Math.PI * 2, wall = rnd2() < 0.55, rr = wall ? 0.07 : Math.sqrt(rnd2()) * 0.045;
    b.position.set(Math.cos(a) * rr, 0, Math.sin(a) * rr);
    if (wall) { b.rotation.set((rnd2() < 0.5 ? -1 : 1) * (0.35 + rnd2() * 0.5), -a - Math.PI / 2, (rnd2() - 0.5) * 0.7); }
    else b.rotation.set(-Math.PI / 2 + (rnd2() - 0.5) * 1.0, rnd2() * 6.28, (rnd2() - 0.5) * 0.6);
    settle(b);
    b.castShadow = true; b.receiveShadow = true; contents.add(b); bills.push(b);
  }
  const pileTop = Math.max(...bills.map((b) => b.position.y));
  /* the note going in: a lengthwise folded, gently creased bill standing half in the open mouth */
  const goIn = new THREE.Mesh(crumple(0.1, 0.034, 0.1, 0.1, 77), billMats[0]); goIn.name = 'bill-going-in';
  goIn.rotation.set(0, 0.45, Math.PI / 2 - 0.16); goIn.position.set(0.012, 0.288, 0.004); goIn.castShadow = true; goIn.receiveShadow = true; R.scene.add(goIn);

  /* ---- THE WHISTLE: a turned red pea whistle lying on the bright counter right of the jar, its cord tied round the neck
   * under the rolled lip and run down the glass to it ---- */
  const cordMat = new THREE.MeshStandardMaterial({ name: 'braided-cord', color: 0xf3e6d2, roughness: 0.75 }); cordMat.userData.txSurface = 'fabric';
  const red = new THREE.MeshPhysicalMaterial({ name: 'red-plastic-whistle', color: 0xe8203a, roughness: 0.26, clearcoat: 0.8, clearcoatRoughness: 0.12 }); red.userData.txSurface = 'plastic';
  const whistle = new THREE.Group(); whistle.name = 'rescue-whistle';
  const barrel = TXT.lathe([[0.0005, -0.008], [0.0098, -0.008], [0.0112, -0.0072], [0.0117, -0.0055], [0.0117, 0.0055], [0.0112, 0.0072], [0.0098, 0.008], [0.0005, 0.008]], red, { segments: 64 });
  barrel.rotation.x = Math.PI / 2; whistle.add(barrel);
  [-0.0048, 0.0048].forEach((z) => { const gr = new THREE.Mesh(new THREE.TorusGeometry(0.0118, 0.0006, 8, 64), red); gr.position.z = z; whistle.add(gr); });
  const mouth = TXT.roundedBox(0.028, 0.0102, 0.0128, 0.0038, red); mouth.position.set(0.0145, 0.0066, 0); whistle.add(mouth);
  const slot = TXT.roundedBox(0.0075, 0.0028, 0.0108, 0.001, new THREE.MeshStandardMaterial({ name: 'whistle-slot', color: 0x3a1030, roughness: 0.8 })); slot.position.set(0.0035, 0.0112, 0); slot.rotation.z = -0.25; whistle.add(slot);
  const lug = TXT.roundedBox(0.008, 0.006, 0.005, 0.0018, red); lug.position.set(-0.0125, 0.0055, 0); whistle.add(lug);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.0055, 0.0013, 12, 36), chrome); ring.position.set(-0.0185, 0.0072, 0); ring.rotation.y = 0.5; whistle.add(ring);
  whistle.scale.setScalar(1.35);
  const wAt = onY(720, 1112, 0.016);
  whistle.position.set(wAt.x, 0, wAt.z); whistle.rotation.order = 'YXZ'; whistle.rotation.set(0, -0.55, -0.36);
  whistle.updateMatrixWorld(true); const wbb = new THREE.Box3().setFromObject(whistle); whistle.position.y = -wbb.min.y;
  whistle.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); R.scene.add(whistle);
  whistle.updateMatrixWorld(true); const ringW = ring.getWorldPosition(new THREE.Vector3());
  /* the loop round the neck (outer radius about 0.0858 at y 0.268), tied at the front right, the tail down the glass */
  const NECK = 0.0878, A0 = 0.62, rad = (r, y, a) => [Math.cos(a) * r, y, Math.sin(a) * r];
  const loop = []; for (let k = 0; k <= 64; k++) { const a = A0 + k / 64 * Math.PI * 2, d = Math.cos(a - A0); loop.push(rad(NECK, 0.268 - 0.003 * Math.max(0, d) ** 6, a)); }
  const loopMesh = TXT.tube(loop, 0.0019, cordMat, { segments: 200, radial: 10 }); loopMesh.castShadow = true; R.scene.add(loopMesh);
  const knotAt = rad(NECK + 0.002, 0.264, A0);
  [[0, 0, 0, 0.0034], [0.002, -0.003, 0.001, 0.0028], [-0.0015, -0.0035, 0.002, 0.0026]].forEach((k) => { const s = new THREE.Mesh(new THREE.SphereGeometry(k[3], 16, 12), cordMat); s.position.set(knotAt[0] + k[0], knotAt[1] + k[1], knotAt[2] + k[2]); s.castShadow = true; R.scene.add(s); });
  const toRing = Math.atan2(ringW.z, ringW.x);
  const tail = [knotAt, rad(0.095, 0.252, A0 - 0.03), rad(0.1015, 0.232, A0 - 0.06), rad(0.1015, 0.16, A0 - 0.1), rad(0.1015, 0.07, A0 - 0.14), rad(0.1035, 0.018, A0 - 0.16), rad(0.112, 0.0021, A0 - 0.18),
    [(Math.cos(A0 - 0.2) * 0.13 + ringW.x) / 2, 0.0021, (Math.sin(A0 - 0.2) * 0.13 + ringW.z) / 2 + 0.012], [ringW.x - 0.006, Math.max(0.0021, ringW.y - 0.004), ringW.z + 0.002], [ringW.x, ringW.y, ringW.z]];
  const tailMesh = TXT.tube(tail, 0.0018, cordMat, { segments: 160, radial: 10 }); tailMesh.castShadow = true; R.scene.add(tailMesh);
  if (!(toRing > -Math.PI && pileTop > 0.06)) throw new Error('jar contents did not settle');
