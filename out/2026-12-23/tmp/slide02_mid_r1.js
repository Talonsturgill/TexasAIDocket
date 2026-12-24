  /* glass casts no opaque shadow: a soft contact under each slide stands in for it */
  const glassNoShadow = (g) => g.traverse((m) => { if (m.isMesh && m.material && m.material.transmission) m.castShadow = false; });

  /* THE BASE SLIDE, the chassis glass_slide with its frosted end blank, smear drawn here so it can grow in the film */
  const base = K.make('glass_slide', { smear: false, frost: true, seed: 2 });
  const work = new THREE.Group(); work.name = 'work'; work.rotation.y = ROT; R.scene.add(work);
  glassNoShadow(base); work.add(base);

  /* THE SMEAR: painted at 2048 px over its own length, a ridge where the drop sat, a dense body, and a tongue that thins
   * and streaks into a feathered edge just behind the spreader */
  const SM_L = SX - X0 - 0.0006, SM_W = 0.021;
  const smearTex = CH.canvasTex(THREE, 2048, 1200, (g, w, h) => {
    g.clearRect(0, 0, w, h);
    const half = (u) => { /* half width as a share of h, a rounded tongue over the last quarter */
      const base = 0.47 - 0.03 * u; if (u < 0.72) return base; const q = (u - 0.72) / 0.28; return base * Math.sqrt(Math.max(0, 1 - q * q * 0.92)); };
    const dens = (u) => u < 0.05 ? 1 : u < 0.6 ? 0.82 - 0.2 * u : u < 0.86 ? 0.7 - 0.9 * (u - 0.6) : 0.46 - 1.2 * (u - 0.86);
    /* the wash under the cells, so the smear reads as colour at feed size */
    for (let pass = 0; pass < 2; pass++) {
      g.beginPath();
      for (let i = 0; i <= 200; i++) { const u = i / 200, n = (TX.simplex2 ? TX.simplex2(u * 14, 1 + pass) : 0) * 0.02; g.lineTo(u * w, h * (0.5 - half(u) - n)); }
      for (let i = 200; i >= 0; i--) { const u = i / 200, n = (TX.simplex2 ? TX.simplex2(u * 14, 5 + pass) : 0) * 0.02; g.lineTo(u * w, h * (0.5 + half(u) + n)); }
      g.closePath();
      const lg = g.createLinearGradient(0, 0, w, 0);
      if (pass === 0) { lg.addColorStop(0, 'rgba(120,40,170,0.92)'); lg.addColorStop(0.08, 'rgba(150,60,180,0.74)'); lg.addColorStop(0.55, 'rgba(196,92,176,0.6)'); lg.addColorStop(0.85, 'rgba(226,128,186,0.36)'); lg.addColorStop(1, 'rgba(236,150,196,0.06)'); }
      else { lg.addColorStop(0, 'rgba(250,200,230,0.0)'); lg.addColorStop(0.3, 'rgba(250,190,225,0.16)'); lg.addColorStop(1, 'rgba(250,200,230,0)'); }
      g.fillStyle = lg; g.fill();
    }
    /* the cells: violet nuclei, rose cytoplasm, pale red cells, densest at the head */
    for (let i = 0; i < 70000; i++) {
      const u = rnd(), v = (rnd() - 0.5) * 2; if (Math.abs(v) > half(u) * 2) continue;
      if (rnd() > dens(u)) continue;
      const x = u * w, y = h * (0.5 + v / 2 * 1), k = rnd(), a = 0.3 + 0.35 * rnd();
      g.fillStyle = k < 0.5 ? `rgba(92,34,150,${a})` : k < 0.82 ? `rgba(222,112,170,${a * 0.9})` : `rgba(246,178,176,${a * 0.8})`;
      g.beginPath(); g.arc(x, y, (k < 0.5 ? 1.4 : 1.8) + rnd() * 1.8, 0, 7); g.fill();
    }
    /* the feathered edge: streaks running with the push, thinning into the tongue */
    for (let i = 0; i < 900; i++) {
      const u = 0.62 + rnd() * 0.36, v = (rnd() - 0.5) * 2 * half(u) * 1.02, x = u * w, y = h * (0.5 + v), l = 20 + rnd() * 90;
      g.strokeStyle = rnd() < 0.6 ? 'rgba(104,40,160,0.32)' : 'rgba(220,110,170,0.34)'; g.lineWidth = 1 + rnd() * 2.2;
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + (rnd() - 0.5) * 6); g.stroke();
    }
    /* the ridge where the drop sat */
    g.fillStyle = 'rgba(84,26,140,0.85)';
    for (let i = 0; i < 260; i++) { const y = h * (0.5 + (rnd() - 0.5) * 0.92), x = rnd() * w * 0.022; g.beginPath(); g.arc(x, y, 2 + rnd() * 4, 0, 7); g.fill(); }
  });
  const smearMat = new THREE.MeshStandardMaterial({ name: 'stain-smear', map: smearTex, alphaHash: true, transparent: false, roughness: 0.55, metalness: 0, polygonOffset: true, polygonOffsetFactor: -2 });   /* hashed alpha draws in the opaque pass, so the smear shows through the spreader's glass */
  smearMat.userData.txSurface = false;
  const smGeo = new THREE.PlaneGeometry(SM_L, SM_W); smGeo.rotateX(-Math.PI / 2); smGeo.translate(SM_L / 2, 0, 0);
  const smear = new THREE.Mesh(smGeo, smearMat); smear.name = 'smear'; smear.position.set(X0, SLIDE_T + 0.00003, 0); smear.userData.txBevel = false; smear.renderOrder = 2;
  base.add(smear);

  /* SOFT CONTACT SHADOWS drawn at true size (the engine's contact mark is sized for metre objects and swallowed the whole
   * bench): a feathered navy violet patch under each thing, offset away from the front left key */
  const softTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.filter = 'blur(18px)'; g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(40, 40, w - 80, h - 80, 30); g.fill(); });
  const soft = (parent, w, d, x, y, z, a) => {
    const m = new THREE.MeshBasicMaterial({ name: 'contact-shade', map: softTex, color: 0x1b1460, transparent: true, opacity: a, depthWrite: false });
    m.userData.txSurface = false;
    const q = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m); q.rotation.x = -Math.PI / 2; q.position.set(x, y, z);
    q.userData.txBevel = false; q.castShadow = false; q.receiveShadow = false; q.renderOrder = 1; parent.add(q); return q;
  };
  soft(work, SLIDE_L * 1.04, SLIDE_W * 1.12, 0.0006, 0.00006, -0.0006, 0.32);

  /* THE SPREADER: a plain glass slide (no frost) on its short edge at the wedge angle, leaning back over the smear */
  const spreader = new THREE.Group(); spreader.name = 'spreader';
  const sp = K.make('glass_slide', { smear: false, frost: false, seed: 4 }); glassNoShadow(sp);
  sp.traverse((m) => { if (m.isMesh && m.material && m.material.transmission) { m.material = m.material.clone(); m.material.envMapIntensity = 0.3; } });
  sp.position.set(-SLIDE_L / 2, 0, 0); spreader.add(sp);
  /* THE EDGE LIGHT: polished glass edges carry the light along their length and glow cyan, the way a slide's edge reads */
  const edgeMat = new THREE.MeshStandardMaterial({ name: 'glass-edge', color: 0xc8f6ff, emissive: 0x5cd6ff, emissiveIntensity: 0.55, roughness: 0.08, metalness: 0 });
  edgeMat.userData.txSurface = false;
  const edges = (parent, cx0, withEnd) => {
    [-1, 1].forEach((sz) => { const e = new THREE.Mesh(new THREE.BoxGeometry(SLIDE_L - 0.0012, SLIDE_T * 0.9, 0.00022), edgeMat); e.position.set(cx0, SLIDE_T * 0.5, sz * (SLIDE_W / 2 - 0.00011)); e.userData.txBevel = false; e.castShadow = false; parent.add(e); });
    if (withEnd) { const e = new THREE.Mesh(new THREE.BoxGeometry(0.00022, SLIDE_T * 0.9, SLIDE_W - 0.0012), edgeMat); e.position.set(cx0 + SLIDE_L / 2 - 0.00011, SLIDE_T * 0.5, 0); e.userData.txBevel = false; e.castShadow = false; parent.add(e); }
  };
  edges(spreader, -SLIDE_L / 2, true); edges(base, 0, true);
  spreader.rotation.z = -WEDGE; spreader.position.set(SX + Math.sin(WEDGE) * SLIDE_T, SLIDE_T, 0);
  work.add(spreader);
  /* the bead of aspirate still wicked along the spreader's edge, in the acute angle behind it */
  const fluidMat = new THREE.MeshPhysicalMaterial({ name: 'aspirate-fluid', color: 0xc0569e, roughness: 0.12, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.05, transmission: 0.25, thickness: 0.0008, ior: 1.36 });
  fluidMat.userData.txSurface = false;
  const beadGeo = new THREE.CylinderGeometry(0.00042, 0.00042, 0.0172, 20, 1); beadGeo.rotateX(Math.PI / 2);
  const bead = new THREE.Mesh(beadGeo, fluidMat); bead.name = 'bead'; bead.userData.txBevel = false;
  bead.position.set(SX - 0.0005, SLIDE_T + 0.0003, 0); bead.scale.set(1, 0.7, 1); work.add(bead);

  /* TWO FINISHED SMEARS behind, the chassis model with its own smear, out of focus */
  [[-0.03, -0.034, 0.62, 5], [0.012, -0.046, 0.12, 6]].forEach(([x, z, ry, seed]) => {
    const s = K.make('glass_slide', { smear: true, frost: true, stain: 1.4, seed }); glassNoShadow(s);
    s.position.set(x, 0, z); s.rotation.y = ry; TXT.add(R, s); soft(s, SLIDE_L * 1.04, SLIDE_W * 1.12, 0.0006, 0.00006, -0.0006, 0.3);
  });

  /* THE SYRINGE: a 3 mL polypropylene barrel, ribbed plunger, rubber stopper, a blue fine-needle hub and a steel needle */
  const syr = new THREE.Group(); syr.name = 'syringe';
  const clear = new THREE.MeshPhysicalMaterial({ name: 'clear-polypropylene', color: 0xf4f8ff, roughness: 0.18, metalness: 0, transmission: 0.82, thickness: 0.001, ior: 1.49, clearcoat: 0.6 });
  const rodMat = new THREE.MeshStandardMaterial({ name: 'white-plastic', color: 0xf3f1ee, roughness: 0.45 });
  const rubber = new THREE.MeshStandardMaterial({ name: 'rubber-stopper', color: 0x3a3358, roughness: 0.6 });
  const hubMat = new THREE.MeshPhysicalMaterial({ name: 'blue-plastic-hub', color: 0x2e7fe8, roughness: 0.3, transmission: 0.35, thickness: 0.002, clearcoat: 0.5 });
  const steel = K.finish.chrome ? K.finish.chrome() : new THREE.MeshStandardMaterial({ name: 'needle-steel', color: 0xdfe3ea, metalness: 1, roughness: 0.18 });
  const RB = 0.0046, LB = 0.058;
  const barrel = TXT.lathe([[0, 0], [RB, 0], [RB, LB], [RB * 0.98, LB], [RB * 0.98, 0.0006], [0, 0.0006]].map(p => p), clear, { segments: 40 });
  barrel.rotation.z = Math.PI / 2; syr.add(barrel);   /* barrel along -x from its tip end at x=0 */
  const flange = TXT.roundedBox(0.0016, 0.022, 0.012, 0.0008, clear); flange.position.set(-LB, 0, 0); syr.add(flange);
  const stopper = new THREE.Mesh(new THREE.CylinderGeometry(RB * 0.96, RB * 0.96, 0.006, 32), rubber); stopper.rotation.z = Math.PI / 2; stopper.position.set(-0.028, 0, 0); syr.add(stopper);
  [0, Math.PI / 2].forEach((a) => { const rib = TXT.roundedBox(0.044, 0.0068, 0.0011, 0.0004, rodMat); rib.position.set(-0.052, 0, 0); rib.rotation.x = a; syr.add(rib); });
  const thumb = new THREE.Mesh(new THREE.CylinderGeometry(0.0062, 0.0062, 0.0014, 32), rodMat); thumb.rotation.z = Math.PI / 2; thumb.position.set(-0.075, 0, 0); syr.add(thumb);
  const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.0011, 0.0016, 0.006, 20), clear); tip.rotation.z = Math.PI / 2; tip.position.set(0.003, 0, 0); syr.add(tip);
  const hub = TXT.lathe([[0, 0], [0.0032, 0], [0.0034, 0.002], [0.0026, 0.004], [0.0016, 0.011], [0.0011, 0.0125], [0, 0.0125]], hubMat, { segments: 28 });
  hub.rotation.z = -Math.PI / 2; hub.position.set(0.004, 0, 0); syr.add(hub);
  const needle = new THREE.Mesh(new THREE.CylinderGeometry(0.0003, 0.0003, 0.025, 12), steel); needle.rotation.z = Math.PI / 2; needle.position.set(0.0165 + 0.0125, 0, 0); needle.userData.txBevel = false; syr.add(needle);
  /* a little aspirate left in the barrel tip, and one rose bead at the needle's bevel */
  const resid = new THREE.Mesh(new THREE.CylinderGeometry(RB * 0.9, RB * 0.9, 0.004, 24), fluidMat); resid.rotation.z = Math.PI / 2; resid.position.set(-0.0022, 0, 0); syr.add(resid);
  const drop = new THREE.Mesh(new THREE.SphereGeometry(0.0008, 24, 16), fluidMat); drop.name = 'needle-drop'; drop.position.set(0.0415, -0.0002, 0); syr.add(drop);
  syr.position.set(0.031, RB + 0.0008, 0.044); syr.rotation.y = 2.42; syr.rotation.x = 0.0;
  syr.traverse((m) => { if (m.isMesh) { m.castShadow = !(m.material && m.material.transmission > 0.5); m.receiveShadow = true; } });
  soft(syr, 0.082, RB * 2.6, -0.036, -(RB + 0.0008) + 0.00007, -0.0012, 0.5);
  R.scene.add(syr);

  /* THE FILM: the spreader pushes on, the bead travels with it, the smear grows to meet it, the needle bead swells */
  TXT.act(R, spreader, 'drive', { name: 'spreader-push', dir: [1, 0, 0], speed: PUSH, span: 1 });
  TXT.act(R, bead, 'fn', { name: 'bead-follow', fn: (t, o, rest) => { o.position.x = rest.position.x + PUSH * t; const k = 1 - 0.03 * t; o.scale.set(1, 0.7 * k, 1); } });
  TXT.act(R, smear, 'fn', { name: 'smear-grows', fn: (t, o) => { o.scale.x = (SM_L + PUSH * t) / SM_L; } });
  TXT.act(R, drop, 'pulse', { name: 'needle-bead', amp: 0.22, period: 2.4 });

