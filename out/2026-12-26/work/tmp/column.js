  /* ---- THE COLUMN: the pour stands proud as a wide cap, oiled plywood forms hung on it to two thirds of the height,
   * the top third bare round rusty bars. The whole height is what was presented; the cast cap is what is required. ---- */
  const rnd = CH.rng(2612);
  const LEDGE = 0.8, CW = TW + 2 * LEDGE;          /* the cast cap is wider than the form above it, so its painted top reads */
  const FH = Math.round(H * 2 / 3 * 10) / 10;      /* forms hung to two thirds of the height (illustrative, from H) */
  /* board formed concrete: 0.3 m boards with their grain, joints and tone shifts, tie cone holes on a 0.6 m grid */
  const conPaint = (bump) => (g, w, h) => { const r = CH.rng(611), s = w / 2.4;
    g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let b = 0; b < 8; b++) { const y0 = b * 0.3 * s, bh = 0.3 * s, k = r();
      g.fillStyle = bump ? `rgba(${k < 0.5 ? '0,0,0' : '255,255,255'},${0.04 + 0.08 * r()})` : `rgba(${k < 0.5 ? '170,122,84' : '255,250,236'},${0.07 + 0.12 * r()})`; g.fillRect(0, y0, w, bh);
      for (let l = 0; l < 30; l++) { const yy = y0 + r() * bh; g.strokeStyle = bump ? `rgba(0,0,0,${0.04 + 0.1 * r()})` : `rgba(140,100,68,${0.03 + 0.07 * r()})`; g.lineWidth = 0.6 + r() * 1.6; g.beginPath(); g.moveTo(0, yy); g.bezierCurveTo(w * .3, yy + (r() - .5) * 8, w * .7, yy + (r() - .5) * 8, w, yy); g.stroke(); }
      g.fillStyle = bump ? 'rgba(255,255,255,.8)' : 'rgba(255,248,232,.4)'; g.fillRect(0, y0 - 2, w, 3); g.fillStyle = bump ? 'rgba(0,0,0,.55)' : 'rgba(112,78,52,.32)'; g.fillRect(0, y0 + 1, w, 3);
      for (let e = 0; e < 3; e++) { const x = r() * w; g.fillStyle = bump ? 'rgba(0,0,0,.4)' : 'rgba(112,78,52,.22)'; g.fillRect(x, y0, 2, bh); } }
    for (let i = 0; i < 40; i++) { const x = r() * w, y = r() * h, q = 80 + r() * 220, gr = g.createRadialGradient(x, y, 0, x, y, q);
      gr.addColorStop(0, bump ? 'rgba(0,0,0,.04)' : (r() < .5 ? 'rgba(255,246,228,.16)' : 'rgba(180,130,92,.08)')); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
    for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) { const x = (a + 0.5) * 0.6 * s, y = (b + 0.5) * 0.6 * s, rr = 0.03 * s;
      const gr = g.createRadialGradient(x, y, rr * 0.2, x, y, rr * 1.4); gr.addColorStop(0, bump ? 'rgba(0,0,0,1)' : 'rgba(84,60,46,.85)'); gr.addColorStop(0.6, bump ? 'rgba(0,0,0,.5)' : 'rgba(120,90,70,.4)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
      g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr * 1.4, 0, 7); g.fill(); }
    for (let k = 0; k < 160; k++) { const z = 0.6 + Math.pow(r(), 5) * 4; g.fillStyle = bump ? 'rgba(0,0,0,.7)' : 'rgba(120,90,70,.3)'; g.beginPath(); g.ellipse(r() * w, r() * h, z, z * (.6 + r() * .5), r() * 3, 0, 7); g.fill(); }
    for (let n = 0; n < 22000; n++) { g.fillStyle = r() < .5 ? (bump ? 'rgba(0,0,0,.14)' : 'rgba(150,120,96,.08)') : 'rgba(255,255,255,.1)'; g.fillRect(r() * w, r() * h, 1.3, 1.3); } };
  const con = new THREE.MeshStandardMaterial({ name: 'cast-concrete-board-formed', color: 0xdcc39e, roughness: 0.86, bumpScale: 2.0,
    map: CH.canvasTex(THREE, 1024, 1024, conPaint(false), [1 / 2.4, 1 / 2.4]), bumpMap: CH.dataTex(THREE, 1024, 1024, conPaint(true), [1 / 2.4, 1 / 2.4]) });
  con.userData.txSurface = 'concrete';
  const wetCon = new THREE.MeshStandardMaterial({ name: 'cast-concrete-wet-lip', color: 0x9a7556, roughness: 0.22, map: con.map, bumpMap: con.bumpMap, bumpScale: 1.2 });
  wetCon.userData.txSurface = 'concrete';
  const ply = [CH.plywood({ seed: 9, tint: 0xf2cf9c }), CH.plywood({ seed: 21, tint: 0xe9c08a }), CH.plywood({ seed: 33, tint: 0xf6d8a8 })];
  ply.forEach((m) => { m.roughness = 0.42; m.userData.txSurface = 'wood'; });
  const waler = new THREE.MeshStandardMaterial({ name: 'black-steel-waler', color: 0x23242e, roughness: 0.42, metalness: 0.55 });
  const tieMat = new THREE.MeshStandardMaterial({ name: 'galv-steel-snap-tie', color: 0xc8ccd2, roughness: 0.35, metalness: 0.8 });
  const coneMat = new THREE.MeshStandardMaterial({ name: 'plastic-tie-cone', color: 0x3b3f52, roughness: 0.5 }); coneMat.userData.txSurface = 'plastic';
  const rb = new THREE.MeshStandardMaterial({ name: 'rusty-rebar-round', color: 0x7a361a, roughness: 0.42, metalness: 0.6 });
  const tower = new THREE.Group(); tower.name = 'form-tower';
  const add = (m, x, y, z) => { m.position.set(x, y, z); tower.add(m); return m; };
  const box = (w, h, d, r, mat, x, y, z) => { const m = TXT.roundedBox(w, h, d, r, mat); K.uvBox(m.geometry, 1); return add(m, x, y, z); };
  /* the cast cap, a little below grade so the sand runs up to it */
  const capTh = 0.16;
  box(CW, PH - capTh + 0.6, CW, 0.08, con, 0, (PH - capTh + 0.6) / 2 - 0.6, 0);
  box(CW + 0.016, 0.42, CW + 0.016, 0.07, wetCon, 0, PH - capTh - 0.21, 0);
  /* the yellow top of the pour: what is required. Warm light pulls a plain yellow green, so it carries its own warm glow. */
  const capMat = new THREE.MeshStandardMaterial({ name: 'pile-cap-paint', color: 0xffcc00, roughness: 0.55, emissive: 0xffb000, emissiveIntensity: 0.32 });
  capMat.userData.txSurface = 'paint';
  const cap = box(CW + 0.03, capTh, CW + 0.03, 0.05, capMat, 0, PH - capTh / 2, 0); cap.name = 'pour-cap';
  /* the forms: four faces hung on the cap in lifts of oiled plywood sheets, black double walers, snap ties and cones */
  const off = TW / 2 + 0.03, nL = Math.round((FH - PH) / 2.4), lh = (FH - PH) / nL, nS = 5, sw = (TW + 0.06) / nS;
  for (let f = 0; f < 4; f++) {
    const face = new THREE.Group();
    for (let l = 0; l < nL; l++) { const y0 = PH + l * lh;
      for (let c = 0; c < nS; c++) { const sh = TXT.roundedBox(sw - 0.035, lh - 0.035, 0.05, 0.012, ply[Math.floor(rnd() * 3)]); sh.position.set(-(TW + 0.06) / 2 + sw * (c + 0.5), y0 + lh / 2, 0); face.add(sh); }
      [0.42, lh - 0.5].forEach((dy) => { [-0.075, 0.075].forEach((gy) => { const wa = TXT.roundedBox(TW + 0.9, 0.11, 0.13, 0.02, waler); wa.position.set(f % 2 ? 0.18 : -0.18, y0 + dy + gy, 0.1); face.add(wa); });
        for (let s = 0; s < 5; s++) { const x = -TW / 2 + 0.6 + s * (TW - 1.2) / 4;
          const wd = TXT.roundedBox(0.07, 0.3, 0.025, 0.008, tieMat); wd.position.set(x, y0 + dy, 0.185); face.add(wd);
          const cn = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.05, 0.08, 12), coneMat); cn.rotation.x = Math.PI / 2; cn.position.set(x, y0 + dy, 0.24); face.add(cn);
          const tt = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.16, 6), tieMat); tt.rotation.x = Math.PI / 2; tt.position.set(x, y0 + dy, 0.3); face.add(tt); } }); }
    const lip = TXT.roundedBox(TW + 0.16, 0.09, 0.14, 0.02, ply[2]); lip.position.set(0, FH + 0.03, 0.02); face.add(lip);
    const a = f * Math.PI / 2; face.rotation.y = a; face.position.set(Math.sin(a) * off, 0, Math.cos(a) * off); tower.add(face);
  }
  /* round rusty bars rising out of the pour to the full height, bare above the forms */
  const half = TW / 2 - 0.22, nb = Math.round(TW / 0.75), list = [];
  for (let i = 0; i < nb; i++) { const t = -half + 2 * half * i / nb; [[t, -half], [-t, half], [-half, -t], [half, t]].forEach((q) => list.push([q[0] + (rnd() - 0.5) * 0.04, q[1] + (rnd() - 0.5) * 0.04])); }
  const hv = H - PH + 0.2, vg = new THREE.CylinderGeometry(0.075, 0.075, hv, 12), vim = new THREE.InstancedMesh(vg, rb, list.length), M = new THREE.Matrix4();
  list.forEach((q, i) => { const drop = i % 5 === 0 ? 0 : rnd() * 0.55, sy = (hv - drop) / hv; M.makeScale(1, sy, 1).setPosition(q[0], PH - 0.1 + (hv - drop) / 2, q[1]); vim.setMatrixAt(i, M); }); tower.add(vim);
  const TS = 0.75, y1 = FH + 0.4, ties = Math.floor((H - 0.6 - y1) / TS) + 1, tg = new THREE.CylinderGeometry(0.05, 0.05, 2 * half + 0.16, 8), tim = new THREE.InstancedMesh(tg, rb, ties * 4), qn = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1), eu = new THREE.Euler();
  for (let k = 0; k < ties; k++) { const y = y1 + k * TS + (rnd() - 0.5) * 0.05;
    [[0, -half - 0.09, 0], [0, half + 0.09, 0], [-half - 0.09, 0, 1], [half + 0.09, 0, 1]].forEach((q, j) => { eu.set(q[2] ? Math.PI / 2 : 0, 0, q[2] ? 0 : Math.PI / 2); qn.setFromEuler(eu); M.compose(new THREE.Vector3(q[0], y, q[1]), qn, one); tim.setMatrixAt(k * 4 + j, M); }); }
  tower.add(tim);
  /* a strip of pink survey flagging tied to a top bar, the one thing the Gulf wind moves on the tower */
  const flagMat = new THREE.MeshStandardMaterial({ name: 'survey-flagging-tape', color: 0xff4f8b, roughness: 0.5, side: THREE.DoubleSide }); flagMat.userData.txSurface = false;
  const fg = new THREE.PlaneGeometry(0.09, 1.3, 1, 8); fg.translate(0, -0.65, 0);
  const flag = add(new THREE.Mesh(fg, flagMat), half, H - 0.5, half + 0.12); flag.rotation.set(0.15, 0.5, 0.35);
  tower.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  tower.position.set(TX, CH.sandY(TX, TZ), TZ); tower.rotation.y = ROT; R.scene.add(tower);
  /* the measured check: what was drawn equals the figures */
  { tower.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(vim), cb = new THREE.Box3().setFromObject(cap);
    const drawnH = bb.max.y - tower.position.y; if (Math.abs(drawnH - (H + 0.1)) > 0.05) throw new Error('cage height ' + drawnH + ' vs ' + H);
    const capTop = cb.max.y - tower.position.y; if (Math.abs(capTop / H - FIG.pour_ratio) > 0.002) throw new Error('pour ratio drawn ' + (capTop / H) + ' vs ' + FIG.pour_ratio); }
  drift(TX, TZ, CW / 2 + 0.12, 0.5, 4.2, 7, ROT);
  TXT.contact(R, tower);

