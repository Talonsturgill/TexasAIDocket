  /* THE COURIER CASE: a moulded teal hard case at true size (40 x 30 cm), its base a hollow shell with a rolled rim, two
     moulded flank ribs and a gasket lip, recessed draw latches thrown open, a fold down handle on bosses, a pressure valve,
     a full length piano hinge at the back, and a die cut violet foam insert with slide pockets, every pocket EMPTY.
     The lid carries a convoluted foam pad, lit from the side so its peaks cast. */
  const C = CASE;
  const shellM = new THREE.MeshPhysicalMaterial({ color: 0x0ea6bd, roughness: 0.42, clearcoat: 0.4, clearcoatRoughness: 0.4, name: 'polypropylene-courier-case' });
  shellM.userData.txSurface = 'plastic';
  const shellDk = shellM.clone(); shellDk.color.setHex(0x0a7fa6); shellDk.name = 'polypropylene-courier-recess';
  const foamM = new THREE.MeshStandardMaterial({ color: 0x5a44d6, roughness: 1, name: 'foam-insert' }); foamM.userData.txSurface = 'mineral';
  const foamDeep = new THREE.MeshStandardMaterial({ color: 0x3a2aa8, roughness: 1, name: 'foam-floor' }); foamDeep.userData.txSurface = 'mineral';
  const nylonM = new THREE.MeshStandardMaterial({ color: 0x2f2a78, roughness: 0.5, name: 'nylon-latch' }); nylonM.userData.txSurface = 'plastic';
  const rubberM = new THREE.MeshStandardMaterial({ color: 0x2e2768, roughness: 0.85, name: 'rubber-grip' }); rubberM.userData.txSurface = 'rubber';
  const steelM = new THREE.MeshStandardMaterial({ color: 0xd8dcf0, metalness: 0.9, roughness: 0.3, name: 'brushed-steel' });
  const courier = new THREE.Group(); courier.name = 'courier-case';
  const innerW = C.W - 2 * C.wall, innerD = C.D - 2 * C.wall;
  const ringOf = (w, d, r, t) => { const s = rr(w, d, r); s.holes.push(rr(w - 2 * t, d - 2 * t, Math.max(0.002, r - t), new THREE.Path())); return s; };
  courier.add(new THREE.Mesh(up(ringOf(C.W, C.D, C.R, C.wall), C.H, 0, 0.003), shellM));
  courier.add(new THREE.Mesh(up(rr(C.W, C.D, C.R), 0.01, 0, 0.003), shellM));                                   /* floor */
  [0.3, 0.55].forEach((f) => courier.add(new THREE.Mesh(up(ringOf(C.W + 0.008, C.D + 0.008, C.R + 0.004, 0.006), 0.007, C.H * f, 0.0025), shellM)));   /* flank ribs */
  courier.add(new THREE.Mesh(up(ringOf(C.W + 0.006, C.D + 0.006, C.R + 0.003, 0.012), 0.008, C.H - 0.008, 0.003), shellM));   /* rolled rim */
  courier.add(new THREE.Mesh(up(rr(innerW - 0.001, innerD - 0.001, C.R - C.wall), C.H - 0.04, 0.01), foamDeep));          /* lower foam */
  /* the die cut layer: COLS x ROWS pockets for 75 x 25 mm slides lying flat, each with a finger notch, crisp walls */
  const COLS = 4, ROWS = 7, CW = 0.079, CD = 0.028, FT = 0.024;
  const gx = (innerW - COLS * CW) / (COLS + 1), gz = (innerD - ROWS * CD) / (ROWS + 1);
  const cut = [];
  {
    const sh = rr(innerW - 0.001, innerD - 0.001, C.R - C.wall);
    for (let i = 0; i < COLS; i++) for (let j = 0; j < ROWS; j++) {
      const x0 = -innerW / 2 + gx + i * (CW + gx), y0 = -innerD / 2 + gz + j * (CD + gz), x1 = x0 + CW, y1 = y0 + CD, r = 0.0018, nr = 0.006, cxn = (x0 + x1) / 2;
      const p = new THREE.Path();
      p.moveTo(x0 + r, y0); p.lineTo(x1 - r, y0); p.quadraticCurveTo(x1, y0, x1, y0 + r); p.lineTo(x1, y1 - r); p.quadraticCurveTo(x1, y1, x1 - r, y1);
      p.lineTo(cxn + nr, y1); p.absarc(cxn, y1, nr, 0, Math.PI, false); p.lineTo(x0 + r, y1); p.quadraticCurveTo(x0, y1, x0, y1 - r); p.lineTo(x0, y0 + r); p.quadraticCurveTo(x0, y0, x0 + r, y0);
      sh.holes.push(p); cut.push([(x0 + x1) / 2, -(y0 + y1) / 2]);
    }
    const foamTop = new THREE.Mesh(up(sh, FT, C.H - FT - 0.006, 0.0012), foamM); foamTop.name = 'foam-cut-layer'; courier.add(foamTop);
  }
  if (cut.length !== COLS * ROWS) throw new Error('the foam has ' + cut.length + ' pockets');
  /* front: two recessed draw latches thrown open, a handle on two bosses, a pressure valve */
  const latches = [];
  [-0.125, 0.125].forEach((x) => {
    const pocket = TXT.roundedBox(0.056, 0.07, 0.006, 0.004, shellDk); pocket.position.set(x, C.H - 0.045, C.D / 2 + 0.001); courier.add(pocket);
    const p = new THREE.Group(); p.position.set(x, C.H - 0.075, C.D / 2 + 0.006); p.name = 'latch';
    const body = TXT.roundedBox(0.046, 0.06, 0.009, 0.004, nylonM); body.position.set(0, 0.03, 0.004); p.add(body);
    [-1, 1].forEach((s) => { const g = TXT.roundedBox(0.004, 0.05, 0.003, 0.0012, rubberM); g.position.set(s * 0.012, 0.03, 0.0095); p.add(g); });
    const hook = TXT.roundedBox(0.03, 0.007, 0.014, 0.003, steelM); hook.position.set(0, 0.062, 0.002); p.add(hook);
    p.rotation.x = 0.62; courier.add(p); latches.push(p);
  });
  const handleG = new THREE.Group(); handleG.position.set(0, C.H - 0.03, C.D / 2 + 0.012); handleG.name = 'handle';
  { const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(-0.058, 0, 0), new THREE.Vector3(-0.055, -0.026, 0.01), new THREE.Vector3(0, -0.036, 0.016), new THREE.Vector3(0.055, -0.026, 0.01), new THREE.Vector3(0.058, 0, 0)]);
    handleG.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.008, 16, false), rubberM));
    courier.add(handleG);
    [-0.058, 0.058].forEach((x) => { const m = TXT.roundedBox(0.022, 0.026, 0.02, 0.005, shellM); m.position.set(x, C.H - 0.03, C.D / 2 + 0.008); courier.add(m); }); }
  { const v = new THREE.Mesh(new THREE.CylinderGeometry(0.009, 0.01, 0.006, 28), nylonM); v.rotation.x = Math.PI / 2; v.position.set(0.17, C.H * 0.42, C.D / 2 + 0.004); courier.add(v);
    const vc = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.004, 20), steelM); vc.rotation.x = Math.PI / 2; vc.position.set(0.17, C.H * 0.42, C.D / 2 + 0.008); courier.add(vc); }
  /* the lid on a full length piano hinge, open past upright, a convoluted foam pad on its inside face */
  const lidPivot = new THREE.Group(); lidPivot.position.set(0, C.H, -C.D / 2); lidPivot.name = 'case-lid';
  { lidPivot.add(Object.assign(new THREE.Mesh(up(rr(C.W, C.D, C.R), C.LH, 0, 0.005), shellM), { position: new THREE.Vector3(0, 0, C.D / 2) }));
    const lr = new THREE.Mesh(up(ringOf(C.W + 0.006, C.D + 0.006, C.R + 0.003, 0.012), 0.008, 0, 0.003), shellM); lr.position.z = C.D / 2; lidPivot.add(lr);
    const lr2 = new THREE.Mesh(up(ringOf(C.W + 0.008, C.D + 0.008, C.R + 0.004, 0.006), 0.006, C.LH * 0.55, 0.0025), shellM); lr2.position.z = C.D / 2; lidPivot.add(lr2);
    const pw = C.W - 0.03, pd = C.D - 0.03, P = 0.042, pg = new THREE.PlaneGeometry(pw, pd, 200, 150);
    const pos = pg.attributes.position;
    for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), y = pos.getY(i);
      const edge = Math.min(1, Math.min(pw / 2 - Math.abs(x), pd / 2 - Math.abs(y)) / 0.008);
      const a = 0.5 + 0.5 * Math.cos(x * 2 * Math.PI / P), b = 0.5 + 0.5 * Math.cos(y * 2 * Math.PI / P), c = 0.5 + 0.5 * Math.cos((x + P / 2) * 2 * Math.PI / P) * Math.cos((y + P / 2) * 2 * Math.PI / P);
      pos.setZ(i, 0.003 + 0.011 * edge * Math.pow(a * b, 0.8) + 0.004 * edge * (c - 0.5)); }
    pg.computeVertexNormals(); pg.rotateX(Math.PI / 2);
    const pad = new THREE.Mesh(pg, foamM); pad.position.set(0, -0.001, C.D / 2); pad.userData.txBevel = false; pad.name = 'lid-foam'; lidPivot.add(pad);
    const hinge = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.006, C.W - 0.04, 20), steelM); hinge.rotation.z = Math.PI / 2; hinge.position.set(0, 0, -0.004); lidPivot.add(hinge);
    for (let k = 0; k < 9; k++) { const kw = (C.W - 0.04) / 9, kn = new THREE.Mesh(new THREE.CylinderGeometry(0.0075, 0.0075, kw - 0.003, 20), shellM); kn.rotation.z = Math.PI / 2;
      const kx = -(C.W - 0.04) / 2 + (k + 0.5) * kw; if (k % 2) { kn.position.set(kx, 0, -0.004); lidPivot.add(kn); } else { kn.position.set(kx, C.H, -C.D / 2 - 0.004); courier.add(kn); } }
  }
  lidPivot.rotation.x = -1.86; courier.add(lidPivot);
  /* the blank tag hanging from the handle on a loop of string: a card with thickness, an eyelet, no writing */
  const tagPivot = new THREE.Group(); tagPivot.position.set(-0.03, -0.034, 0.016); tagPivot.name = 'tag';
  { const tagM = new THREE.MeshStandardMaterial({ color: 0xf7f3ee, roughness: 0.85, name: 'card-stock-tag' }); tagM.userData.txSurface = 'paint';
    const s = new THREE.Shape(); const tw = 0.05, th = 0.085, ch = 0.012;
    s.moveTo(-tw / 2, 0); s.lineTo(tw / 2, 0); s.lineTo(tw / 2, th - ch); s.lineTo(tw / 2 - ch, th); s.lineTo(-tw / 2 + ch, th); s.lineTo(-tw / 2, th - ch); s.lineTo(-tw / 2, 0);
    const hole = new THREE.Path(); hole.absarc(0, th - 0.011, 0.0035, 0, Math.PI * 2, true); s.holes.push(hole);
    const tg = new THREE.ExtrudeGeometry(s, { depth: 0.0008, bevelEnabled: true, bevelThickness: 0.0003, bevelSize: 0.0003, bevelSegments: 2, curveSegments: 16 });
    tg.translate(0, -th - 0.03, 0);
    const tag = new THREE.Mesh(tg, tagM); tag.rotation.y = 0.25; tagPivot.add(tag);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.0055, 0.0018, 10, 28), new THREE.MeshStandardMaterial({ color: 0xb9a6f4, roughness: 0.6, name: 'card-eyelet' }));
    ring.position.set(0, -0.03 - 0.011, 0.0009); ring.rotation.y = 0.25; tagPivot.add(ring);
    const str = new THREE.CatmullRomCurve3([new THREE.Vector3(-0.004, 0.006, -0.006), new THREE.Vector3(0, -0.012, 0.002), new THREE.Vector3(0, -0.036, 0.0004)]);
    tagPivot.add(new THREE.Mesh(new THREE.TubeGeometry(str, 24, 0.0008, 8, false), new THREE.MeshStandardMaterial({ color: 0xf1ece6, roughness: 0.95, name: 'cotton-string' })));
  }
  handleG.add(tagPivot);
  courier.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  onBench(courier, CASE_AT[0], CASE_AT[1], CASE_RY);

  /* the cold pack that rides with the samples, on the counter beside the case: a pillowed gel pouch with a welded seam */
  const gelM = new THREE.MeshPhysicalMaterial({ color: 0x7fd2ff, roughness: 0.25, transmission: 0.3, thickness: 0.02, clearcoat: 1, clearcoatRoughness: 0.15, name: 'gel-pack-plastic' });
  gelM.userData.txSurface = 'plastic';
  const gel = new THREE.Group();
  { const g = new THREE.SphereGeometry(1, 48, 24), p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const sx = Math.sign(x) * Math.pow(Math.abs(x), 0.45), sz = Math.sign(z) * Math.pow(Math.abs(z), 0.45);
      p.setXYZ(i, sx * 0.075, y * 0.014 * (1 - 0.35 * Math.abs(sx * sz)), sz * 0.05); }
    g.computeVertexNormals(); const b = new THREE.Mesh(g, gelM); b.position.y = 0.012; b.rotation.z = 0.0; gel.add(b);
    const seam = TXT.roundedBox(0.162, 0.002, 0.112, 0.004, new THREE.MeshStandardMaterial({ color: 0xc7ecff, roughness: 0.4, name: 'gel-pack-seam' })); seam.position.y = 0.006; gel.add(seam);
    gel.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); }
  onBench(gel, 0.34, 0.08, -0.5);

