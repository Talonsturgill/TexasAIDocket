
  /* ---- THE FAR SHORE: the empty form tower of the cover, tiny, right of the pile above the type ---- */
  { const rc = new THREE.Raycaster(); R.camera.updateMatrixWorld(true);
    const hzY = CH.project(THREE, R, wp(3000, 0, 0))[1];
    rc.setFromCamera(new THREE.Vector2(842 / CH.W * 2 - 1, 1 - (hzY + 4) / CH.H * 2), R.camera);
    const zt = 96, t = (zt - rc.ray.origin.z) / rc.ray.direction.z, xt = rc.ray.origin.x + rc.ray.direction.x * t;
    const tw = K.make('form_tower', { h: 24, w: 6, pour: 5 / 24, seed: 3 }); tw.position.set(xt, CH.sandY(xt, zt) - 0.2, zt); tw.rotation.y = FACE + 0.6; R.scene.add(tw); }

  const rubber = new THREE.MeshStandardMaterial({ name: 'rubber-tyre-fender', color: 0x3a3c52, roughness: 0.9 });
  rubber.userData.txSurface = 'rubber';
  const chainM = new THREE.MeshStandardMaterial({ name: 'galv-steel-chain', color: 0x8c8f9c, roughness: 0.5, metalness: 0.8 });
  const darkSteel = new THREE.MeshStandardMaterial({ name: 'cast-steel-turntable', color: 0x4b5170, roughness: 0.5, metalness: 0.6 });
  const houseMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-crane-house', color: 0xf1e4cf, map: rustTex, roughness: 0.55, metalness: 0.2 });
  const boomRed = new THREE.MeshStandardMaterial({ name: 'steel-paint-boom-red', color: 0xc63f2c, roughness: 0.55, metalness: 0.25 });
  const glass = new THREE.MeshPhysicalMaterial({ name: 'glass-cab-window', color: 0x2c3f78, roughness: 0.06, metalness: 0.5, clearcoat: 1, emissive: 0xff9a70, emissiveIntensity: 0.12 });
  glass.userData.txSurface = 'glass';
  const timber = new THREE.MeshStandardMaterial({ name: 'wood-timber-dunnage', color: 0xb98a5a, roughness: 0.85 });

  /* ---- THE BARGE: its near corner in the lower left, hull running away left (local -x) and back (local -z) ---- */
  const barge = new THREE.Group(); barge.name = 'crane-barge';
  const BL = 32, BB = 13, BH = 2.7, DRAFT = 0.9, DY = BH - DRAFT;
  let craneHouse = null, boomFootLocal = null, apexL = [], houseTop = null;
  { const hull = TXT.roundedBox(BL, BH, BB, 0.32, hullMat); K.uvBox(hull.geometry, 1); hull.position.set(-BL / 2, BH / 2 - DRAFT, -BB / 2); barge.add(hull);
    const deck = TXT.roundedBox(BL - 0.3, 0.08, BB - 0.3, 0.03, deckMat); K.uvBox(deck.geometry, 1); deck.position.set(-BL / 2, DY + 0.02, -BB / 2); barge.add(deck);
    /* a low deck curb along both visible edges */
    const cF = TXT.roundedBox(BL - 0.2, 0.18, 0.16, 0.05, strakeMat); cF.position.set(-BL / 2, DY + 0.1, -0.12); barge.add(cF);
    const cE = TXT.roundedBox(0.16, 0.18, BB - 0.2, 0.05, strakeMat); cE.position.set(-0.12, DY + 0.1, -BB / 2); barge.add(cE);
    /* chamfered rubbing strakes, and a half round fender bar lower down */
    const sF = TXT.roundedBox(BL + 0.36, 0.34, 0.4, 0.15, strakeMat); K.uvBox(sF.geometry, 1); sF.position.set(-BL / 2, DY - 0.22, 0.08); barge.add(sF);
    const sE = TXT.roundedBox(0.4, 0.34, BB + 0.36, 0.15, strakeMat); K.uvBox(sE.geometry, 1); sE.position.set(0.08, DY - 0.22, -BB / 2); barge.add(sE);
    const fbF = TXT.roundedBox(BL, 0.2, 0.24, 0.09, strakeMat); fbF.position.set(-BL / 2, 0.62, 0.05); barge.add(fbF);
    const fbE = TXT.roundedBox(0.24, 0.2, BB, 0.09, strakeMat); fbE.position.set(0.05, 0.62, -BB / 2); barge.add(fbE);
    const boot = TXT.roundedBox(BL + 0.06, 0.46, BB + 0.06, 0.2, new THREE.MeshStandardMaterial({ name: 'antifouling-paint-boot-top', color: 0xa8323a, roughness: 0.6 })); boot.position.set(-BL / 2, 0.02, -BB / 2); barge.add(boot);
    /* tyre fenders hung flat against the hull on two short chains each */
    const tyre = (x, z, ry) => { const g = new THREE.Group();
      const t0 = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.17, 18, 40), rubber); t0.scale.z = 0.8; g.add(t0);
      for (let k = 0; k < 28; k++) { const a = k / 28 * Math.PI * 2; const lug = TXT.roundedBox(0.06, 0.07, 0.3, 0.02, rubber); lug.position.set(Math.cos(a) * 0.58, Math.sin(a) * 0.58, 0); lug.rotation.z = a; g.add(lug); }
      [-0.22, 0.22].forEach((o) => K.bar([o, 0.5, 0], [o * 1.3, 1.05, -0.12], 0.018, chainM, 6, g));
      g.position.set(x, DY - 1.2, z); g.rotation.y = ry; g.rotation.x = 0.06; barge.add(g); return g; };
    [-1.8, -5.2, -8.6, -12, -15.4, -18.8].forEach((x) => tyre(x, 0.42, 0));
    [-2.2, -5.6, -9.0].forEach((z) => tyre(0.42, z, Math.PI / 2));
    /* double bitts near the corner on doubler plates, a manila bight around them and the mooring line over the side */
    const bitts = (x, z, ry) => { const b = new THREE.Group(); const plate = TXT.roundedBox(1.5, 0.05, 0.7, 0.02, deckMat); plate.position.y = 0.025; b.add(plate);
      [-0.42, 0.42].forEach((o) => { K.cyl(0.17, 0.19, 0.62, forged, o, 0.05, 0, 24, b); K.cyl(0.25, 0.25, 0.06, forged, o, 0.67, 0, 24, b);
        const turn = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.05, 10, 28), manila); turn.rotation.x = Math.PI / 2; turn.position.set(o, 0.32, 0); b.add(turn); });
      K.bar([-0.42, 0.36, 0.2], [0.42, 0.28, -0.2], 0.05, manila, 8, b); K.bar([-0.42, 0.28, -0.2], [0.42, 0.36, 0.2], 0.05, manila, 8, b);
      b.position.set(x, DY + 0.06, z); b.rotation.y = ry; barge.add(b); return b; };
    bitts(-2.0, -1.1, 0); bitts(-1.1, -4.6, Math.PI / 2);
    K.cable([-2.42, DY + 0.4, -0.95], [-6.5, 0.05, 5.5], 0.6, 0.05, manila, barge);
    /* a coil of rope, a hatch and dunnage on the deck */
    for (let k = 0; k < 4; k++) { const c = new THREE.Mesh(new THREE.TorusGeometry(0.5 - k * 0.02, 0.05, 10, 36), manila); c.rotation.x = Math.PI / 2; c.position.set(-4.6, DY + 0.1 + k * 0.09, -2.6); barge.add(c); }
    const hatch = TXT.roundedBox(1.6, 0.22, 1.6, 0.06, deckMat); hatch.position.set(-5.4, DY + 0.13, -5.6); barge.add(hatch);
    for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; K.cyl(0.04, 0.04, 0.05, forged, -5.4 + Math.cos(a) * 0.66, DY + 0.24, -5.6 + Math.sin(a) * 0.66, 8, barge); }
    [-0.4, 0.4].forEach((o) => { const d = TXT.roundedBox(2.4, 0.2, 0.24, 0.03, timber); d.position.set(-3.2, DY + 0.12, -7.4 + o); barge.add(d); });
    /* the red nav lamp on its stanchion at the corner */
    const railM = new THREE.MeshStandardMaterial({ name: 'steel-paint-handrail', color: 0xf2e9dc, roughness: 0.45, metalness: 0.3 });
    const lens = new THREE.Mesh(new THREE.SphereGeometry(0.15, 20, 14), new THREE.MeshStandardMaterial({ name: 'red-nav-lamp-glass', color: 0xff3a2a, emissive: 0xff1a10, emissiveIntensity: 1.8, roughness: 0.2 }));
    lens.material.userData.txSurface = false; lens.position.set(-0.55, DY + 1.55, -0.55); barge.add(lens); barge.userData.lamp = lens;
    K.cyl(0.05, 0.05, 1.45, railM, -0.55, DY, -0.55, 10, barge);

    /* ---- THE CRANE HOUSE on the deck: turntable, house, cab, counterweight, A-frame, boom foot lugs ---- */
    const H = new THREE.Group(); H.name = 'crane-house';
    K.cyl(2.0, 2.15, 0.5, darkSteel, 0, 0, 0, 48, H);
    for (let k = 0; k < 24; k++) { const a = k / 24 * Math.PI * 2; K.cyl(0.05, 0.05, 0.08, forged, Math.cos(a) * 1.95, 0.5, Math.sin(a) * 1.95, 8, H); }
    K.cyl(1.8, 1.8, 0.3, forged, 0, 0.5, 0, 48, H);
    const body = TXT.roundedBox(5.4, 2.7, 3.2, 0.16, houseMat); K.uvBox(body.geometry, 1); body.position.set(-0.7, 0.8 + 1.35, 0); H.add(body);
    const roof = TXT.roundedBox(5.6, 0.12, 3.4, 0.05, houseMat); roof.position.set(-0.7, 3.56, 0); H.add(roof);
    for (let k = 0; k < 9; k++) { const l = TXT.roundedBox(1.6, 0.06, 0.08, 0.02, darkSteel); l.position.set(-1.9, 1.5 + k * 0.17, 1.62); l.rotation.x = -0.5; H.add(l); }
    const door = TXT.roundedBox(0.9, 1.9, 0.05, 0.03, houseMat); door.position.set(0.5, 1.85, 1.62); H.add(door);
    K.cyl(0.03, 0.03, 0.2, forged, 0.85, 1.75, 1.67, 8, H).rotation.x = Math.PI / 2;
    const cab = TXT.roundedBox(1.7, 2.3, 1.3, 0.14, houseMat); cab.position.set(1.75, 0.8 + 1.25, 2.3); H.add(cab);
    const wF = TXT.roundedBox(0.04, 1.2, 1.0, 0.02, glass); wF.position.set(2.61, 2.55, 2.3); H.add(wF);
    const wS = TXT.roundedBox(1.25, 1.2, 0.04, 0.02, glass); wS.position.set(1.75, 2.55, 2.96); H.add(wS);
    const visor = TXT.roundedBox(0.4, 0.06, 1.4, 0.02, darkSteel); visor.position.set(2.75, 3.25, 2.3); H.add(visor);
    const cw = TXT.roundedBox(1.3, 1.7, 3.4, 0.14, boomRed); cw.position.set(-4.0, 0.8 + 0.85, 0); H.add(cw);
    for (let k = 0; k < 3; k++) { const s = TXT.roundedBox(1.34, 0.04, 3.44, 0.015, darkSteel); s.position.set(-4.0, 1.2 + k * 0.45, 0); H.add(s); }
    K.cyl(0.13, 0.13, 1.3, darkSteel, -2.6, 3.6, -0.9, 16, H); K.cyl(0.2, 0.2, 0.06, darkSteel, -2.6, 4.92, -0.9, 16, H);
    /* roof rail */
    for (let k = 0; k < 5; k++) K.cyl(0.03, 0.03, 0.9, railM, -3.0 + k * 1.2, 3.62, 1.55, 8, H);
    K.bar([-3.0, 4.48, 1.55], [1.8, 4.48, 1.55], 0.028, railM, 8, H);
    /* the A-frame gantry */
    const apex = (s) => [-0.9, 6.3, s * 1.15];
    [1, -1].forEach((s) => { K.bar([1.2, 3.62, s * 1.4], apex(s), 0.12, boomRed, 12, H); K.bar([-3.0, 3.62, s * 1.4], apex(s), 0.12, boomRed, 12, H); });
    K.bar(apex(1), apex(-1), 0.1, boomRed, 12, H);
    const sheave = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.16, 28), darkSteel); sheave.rotation.x = Math.PI / 2; sheave.position.set(-0.9, 6.3, 0); H.add(sheave);
    /* the hoist drum, seen through the open front, and the boom foot lugs with their pin */
    const drum = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 1.6, 28), darkSteel); drum.rotation.x = Math.PI / 2; drum.position.set(1.7, 2.3, 0); H.add(drum);
    [0.95, -0.95].forEach((z) => { const lug = TXT.roundedBox(1.1, 1.1, 0.14, 0.05, boomRed); lug.position.set(2.75, 1.45, z); H.add(lug); });
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 2.3, 20), forged); pin.rotation.x = Math.PI / 2; pin.position.set(3.0, 1.55, 0); H.add(pin);
    H.position.set(-9.5, DY + 0.06, -6.6);
    barge.add(H); craneHouse = H;
    boomFootLocal = [3.0, 1.55, 0]; apexL = [apex(1), apex(-1)]; houseTop = [2.1, 3.0, 0];
    barge.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }
  { const c = onWater(CORNER_SX, CORNER_SY); barge.position.set(c[0], 0, c[2]); barge.rotation.y = FACE - PHI; }
  R.scene.add(barge);
  barge.updateMatrixWorld(true);
  /* turn the house so its boom points at the pile */
  const T = wp(PILE_D, PILE_R, TIP_Y);
  { const inv = barge.matrixWorld.clone().invert(); const tl = new THREE.Vector3(...T).applyMatrix4(inv);
    craneHouse.rotation.y = Math.atan2(-(tl.z - craneHouse.position.z), tl.x - craneHouse.position.x); barge.updateMatrixWorld(true); }
  const toWorld = (p) => craneHouse.localToWorld(new THREE.Vector3(...p)).toArray();

  /* ---- THE BOOM: a red lattice pinned to the house's foot lugs, up to its tip above the pile ---- */
  const F0 = toWorld(boomFootLocal);
  const boom = new THREE.Group(); boom.name = 'crane-boom';
  { const A = new THREE.Vector3(...F0), B = new THREE.Vector3(...T), ax = B.clone().sub(A), len = ax.length(); ax.normalize();
    const u = new THREE.Vector3(0, 1, 0).cross(ax).normalize(), v = ax.clone().cross(u).normalize();
    const corner = (s, i, j) => { const f = Math.min(1, s / 0.1), tipT = 1 - 0.55 * Math.max(0, (s - 0.8) / 0.2);
      const au = (0.85 * (1 - f) + 0.72 * f) * tipT, av = (0.06 * (1 - f) + 0.72 * f) * tipT;
      return A.clone().addScaledVector(ax, s * len).addScaledVector(u, i * au).addScaledVector(v, j * av).toArray(); };
    const C4 = [[1, 1], [-1, 1], [-1, -1], [1, -1]];
    C4.forEach(([i, j]) => K.bar(corner(0, i, j), corner(1, i, j), 0.1, boomRed, 10, boom));
    const n = Math.round(len / 1.2);
    for (let k = 0; k < n; k++) { const s0 = k / n, s1 = (k + 1) / n;
      for (let f = 0; f < 4; f++) { const p = C4[f], q = C4[(f + 1) % 4]; K.bar(corner(k % 2 ? s1 : s0, p[0], p[1]), corner(k % 2 ? s0 : s1, q[0], q[1]), 0.03, boomRed, 6, boom); }
      if (k % 3 === 0) for (let f = 0; f < 4; f++) { const p = C4[f], q = C4[(f + 1) % 4]; K.bar(corner(s0, p[0], p[1]), corner(s0, q[0], q[1]), 0.028, boomRed, 6, boom); } }
    /* foot plates where the chords meet the pin */
    [1, -1].forEach((i) => { const fp = TXT.roundedBox(0.7, 0.5, 0.1, 0.04, boomRed); fp.position.copy(A).addScaledVector(u, i * 0.85).addScaledVector(ax, 0.25); fp.lookAt(fp.position.clone().add(u)); boom.add(fp); });
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.24, 32), boomRed); sh.position.copy(B); sh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), u); boom.add(sh);
    /* pendants from the A-frame to the tip, and the hoist line from the drum up the boom */
    apexL.forEach((p) => K.bar(toWorld(p), B.clone().addScaledVector(ax, -0.6).toArray(), 0.03, rope, 8, boom));
    K.bar(toWorld([1.7, 2.75, 0]), B.clone().addScaledVector(v, -0.3).toArray(), 0.025, rope, 8, boom);
    boom.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }
  R.scene.add(boom);
