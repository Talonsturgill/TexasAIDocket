  /* glass casts no opaque shadow: a soft contact under each slide stands in for it */
  const glassNoShadow = (g) => g.traverse((m) => { if (m.isMesh && m.material && m.material.transmission) m.castShadow = false; });

  /* THE BASE SLIDE, the chassis glass_slide with its frosted end blank, smear drawn here at macro resolution */
  const base = K.make('glass_slide', { smear: false, frost: true, seed: 2 });
  const work = new THREE.Group(); work.name = 'work'; work.rotation.y = ROT; R.scene.add(work);
  glassNoShadow(base); work.add(base);

  /* THE FROSTED END: ground glass, a matte grain at true scale (no mark, no text) */
  const grain = (bump) => (g, w, h) => {
    g.fillStyle = bump ? '#808080' : '#dfe6f2'; g.fillRect(0, 0, w, h);
    const r3 = CH.rng(bump ? 31 : 32);
    for (let i = 0; i < 60000; i++) {
      const x = r3() * w, y = r3() * h, k = r3();
      g.fillStyle = bump ? (k < 0.5 ? 'rgba(255,255,255,0.5)' : 'rgba(0,0,0,0.5)') : (k < 0.5 ? 'rgba(255,255,255,0.55)' : 'rgba(120,140,190,0.22)');
      g.fillRect(x, y, 1 + (r3() < 0.2 ? 1 : 0), 1);
    }
    for (let i = 0; i < 40; i++) {   /* a soft mottle where the grinding grit sat */
      const x = r3() * w, y = r3() * h, rr = 20 + r3() * 60, gr = g.createRadialGradient(x, y, 0, x, y, rr);
      gr.addColorStop(0, bump ? 'rgba(255,255,255,0.12)' : 'rgba(150,165,210,0.10)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2);
    }
  };
  const frostCol = CH.canvasTex(THREE, 512, 512, grain(false), [2, 2.5]);
  const frostBump = CH.canvasTex(THREE, 512, 512, grain(true), [2, 2.5]); frostBump.colorSpace = THREE.NoColorSpace;
  const frostMat = new THREE.MeshStandardMaterial({ name: 'ground-glass-frost', map: frostCol, bumpMap: frostBump, bumpScale: 0.00002, roughness: 0.97, metalness: 0 });
  frostMat.userData.txSurface = false;
  let frosted = 0;
  base.traverse((m) => { if (m.isMesh && m.geometry && m.geometry.parameters && m.geometry.parameters.width === 0.02) { m.material = frostMat; frosted++; } });
  if (frosted !== 1) throw new Error('expected one frosted end on the base slide, found ' + frosted);

  /* THE SMEAR: painted at 2048 px over its own length, a ridge where the drop sat, a dense body, and a tongue that thins
   * and streaks into a feathered edge whose rim stands a little proud and catches the key */
  const SM_L = SX - X0 - 0.0006, SM_W = 0.021;
  const half = (u) => { const b0 = 0.47 - 0.03 * u; if (u < 0.72) return b0; const q = (u - 0.72) / 0.28; return b0 * Math.sqrt(Math.max(0, 1 - q * q * 0.92)); };
  const dens = (u) => u < 0.05 ? 1 : u < 0.6 ? 0.82 - 0.2 * u : u < 0.86 ? 0.7 - 0.9 * (u - 0.6) : 0.46 - 1.2 * (u - 0.86);
  const nz = (u, k) => (TX.simplex2 ? TX.simplex2(u * 14, k) : 0) * 0.02;
  const outline = (g, w, h, k, grow) => {
    g.beginPath();
    for (let i = 0; i <= 200; i++) { const u = i / 200; g.lineTo(u * w, h * (0.5 - half(u) * grow - nz(u, 1 + k))); }
    for (let i = 200; i >= 0; i--) { const u = i / 200; g.lineTo(u * w, h * (0.5 + half(u) * grow + nz(u, 5 + k))); }
    g.closePath();
  };
  const smearTex = CH.canvasTex(THREE, 2048, 1200, (g, w, h) => {
    const rs = CH.rng(4402);
    g.clearRect(0, 0, w, h);
    for (let pass = 0; pass < 2; pass++) {
      outline(g, w, h, pass, 1);
      const lg = g.createLinearGradient(0, 0, w, 0);
      if (pass === 0) { lg.addColorStop(0, 'rgba(91,42,140,0.95)'); lg.addColorStop(0.1, 'rgba(112,50,160,0.8)'); lg.addColorStop(0.5, 'rgba(168,80,168,0.62)'); lg.addColorStop(0.85, 'rgba(214,120,176,0.4)'); lg.addColorStop(1, 'rgba(232,150,190,0.1)'); }
      else { lg.addColorStop(0, 'rgba(250,200,230,0.0)'); lg.addColorStop(0.3, 'rgba(250,190,225,0.12)'); lg.addColorStop(1, 'rgba(250,200,230,0)'); }
      g.fillStyle = lg; g.fill();
    }
    for (let i = 0; i < 70000; i++) {   /* violet nuclei, rose cytoplasm, pale red cells, densest at the head */
      const u = rs(), v = (rs() - 0.5) * 2; if (Math.abs(v) > half(u) * 2) continue;
      if (rs() > dens(u)) continue;
      const x = u * w, y = h * (0.5 + v / 2), k = rs(), a = 0.3 + 0.35 * rs();
      g.fillStyle = k < 0.55 ? `rgba(84,36,140,${a})` : k < 0.84 ? `rgba(214,110,168,${a * 0.9})` : `rgba(246,178,176,${a * 0.8})`;
      g.beginPath(); g.arc(x, y, (k < 0.55 ? 1.4 : 1.8) + rs() * 1.8, 0, 7); g.fill();
    }
    for (let i = 0; i < 900; i++) {   /* the feathered edge: streaks running with the push */
      const u = 0.62 + rs() * 0.36, v = (rs() - 0.5) * 2 * half(u) * 1.02, x = u * w, y = h * (0.5 + v), l = 20 + rs() * 90;
      g.strokeStyle = rs() < 0.6 ? 'rgba(98,40,154,0.32)' : 'rgba(214,108,168,0.34)'; g.lineWidth = 1 + rs() * 2.2;
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + (rs() - 0.5) * 6); g.stroke();
    }
    /* the rim: cells pile up along the feathered edge, a denser violet line just inside the outline */
    g.save(); outline(g, w, h, 0, 1); g.clip();
    g.lineWidth = 10; g.strokeStyle = 'rgba(96,38,150,0.5)'; g.filter = 'blur(3px)'; outline(g, w, h, 0, 0.995); g.stroke();
    g.lineWidth = 3; g.strokeStyle = 'rgba(255,220,240,0.35)'; g.filter = 'blur(1px)'; outline(g, w, h, 0, 0.985); g.stroke();
    g.restore(); g.filter = 'none';
    g.fillStyle = 'rgba(80,28,136,0.88)';   /* the ridge where the drop sat */
    for (let i = 0; i < 260; i++) { const y = h * (0.5 + (rs() - 0.5) * 0.92), x = rs() * w * 0.022; g.beginPath(); g.arc(x, y, 2 + rs() * 4, 0, 7); g.fill(); }
  });
  /* the smear's relief: a dried film a few microns proud, its rim and the head ridge higher still */
  const smearBump = CH.canvasTex(THREE, 1024, 600, (g, w, h) => {
    const rb = CH.rng(4403);
    g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
    outline(g, w, h, 0, 1); g.fillStyle = '#5a5a5a'; g.fill();
    g.save(); outline(g, w, h, 0, 1); g.clip();
    g.filter = 'blur(4px)'; g.lineWidth = 12; g.strokeStyle = '#d8d8d8'; outline(g, w, h, 0, 0.99); g.stroke(); g.filter = 'none';
    for (let i = 0; i < 26000; i++) { const x = rb() * w, y = rb() * h; g.fillStyle = rb() < 0.5 ? 'rgba(255,255,255,0.35)' : 'rgba(0,0,0,0.3)'; g.beginPath(); g.arc(x, y, 0.8 + rb() * 1.2, 0, 7); g.fill(); }
    const hg = g.createLinearGradient(0, 0, w * 0.05, 0); hg.addColorStop(0, 'rgba(255,255,255,0.9)'); hg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = hg; g.fillRect(0, 0, w * 0.05, h);
    g.restore();
  });
  smearBump.colorSpace = THREE.NoColorSpace;
  const smearMat = new THREE.MeshStandardMaterial({ name: 'stain-smear', map: smearTex, bumpMap: smearBump, bumpScale: 0.00003, alphaHash: true, transparent: false, roughness: 0.5, metalness: 0, polygonOffset: true, polygonOffsetFactor: -2 });
  smearMat.userData.txSurface = false;
  const smGeo = new THREE.PlaneGeometry(SM_L, SM_W); smGeo.rotateX(-Math.PI / 2); smGeo.translate(SM_L / 2, 0, 0);
  const smear = new THREE.Mesh(smGeo, smearMat); smear.name = 'smear'; smear.position.set(X0, SLIDE_T + 0.00003, 0); smear.userData.txBevel = false; smear.renderOrder = 2;
  base.add(smear);

  /* SOFT CONTACT SHADOWS drawn at true size (the engine's contact mark is sized for metre objects and swallows a 6 cm
   * bench): a feathered navy violet patch under each thing, offset away from the front left key */
  const softTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.filter = 'blur(18px)'; g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(40, 40, w - 80, h - 80, 30); g.fill(); });
  const soft = (parent, w, d, x, y, z, a) => {
    const m = new THREE.MeshBasicMaterial({ name: 'contact-shade', map: softTex, color: 0x1b1460, transparent: true, opacity: a, depthWrite: false });
    m.userData.txSurface = false;
    const q = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m); q.rotation.x = -Math.PI / 2; q.position.set(x, y, z);
    q.userData.txBevel = false; q.castShadow = false; q.receiveShadow = false; q.renderOrder = 1; parent.add(q); return q;
  };
  soft(work, SLIDE_L * 1.04, SLIDE_W * 1.12, 0.0006, 0.00006, -0.0006, 0.32);

  /* THE GLASS EDGE: soda lime glass shows its thickness as a soft green side and a narrow polished chamfer, no glow */
  const sideMat = new THREE.MeshPhysicalMaterial({ name: 'glass-side', color: 0x8fd8bd, roughness: 0.14, metalness: 0, transmission: 0.45, thickness: 0.002, ior: 1.52, attenuationColor: new THREE.Color(0x58b894), attenuationDistance: 0.004, emissive: 0x1f6f58, emissiveIntensity: 0.1, clearcoat: 1, clearcoatRoughness: 0.05 });
  const bevelMat = new THREE.MeshPhysicalMaterial({ name: 'glass-chamfer', color: 0xcdeee2, roughness: 0.05, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03, transmission: 0.35, thickness: 0.0005, ior: 1.52 });
  [sideMat, bevelMat].forEach((m) => { m.userData.txSurface = false; });
  [-1, 1].forEach((sz) => {
    const e = new THREE.Mesh(new THREE.BoxGeometry(SLIDE_L - 0.0012, SLIDE_T * 0.94, 0.00026), sideMat); e.position.set(0, SLIDE_T * 0.47, sz * (SLIDE_W / 2 - 0.00013));
    const c = new THREE.Mesh(new THREE.BoxGeometry(SLIDE_L - 0.0014, 0.00006, 0.00034), bevelMat); c.rotation.x = sz * Math.PI / 4; c.position.set(0, SLIDE_T - 0.00008, sz * (SLIDE_W / 2 - 0.00016));
    [e, c].forEach((m) => { m.userData.txBevel = false; m.castShadow = false; base.add(m); });
  });
  { const e = new THREE.Mesh(new THREE.BoxGeometry(0.00026, SLIDE_T * 0.94, SLIDE_W - 0.0012), sideMat); e.position.set(SLIDE_L / 2 - 0.00013, SLIDE_T * 0.47, 0); e.userData.txBevel = false; e.castShadow = false; base.add(e); }

  /* THE ONE SPECULAR: the studio's key reflected as a soft streak on the clear glass past the smear */
  const glintTex = CH.canvasTex(THREE, 512, 256, (g, w, h) => { g.clearRect(0, 0, w, h); const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,255,255,0.95)'); gr.addColorStop(0.25, 'rgba(235,250,255,0.45)'); gr.addColorStop(1, 'rgba(235,250,255,0)'); g.save(); g.translate(w / 2, h / 2); g.scale(1, 0.32); g.translate(-w / 2, -h / 2); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.restore(); });
  const glintMat = new THREE.MeshBasicMaterial({ name: 'glass-glint', map: glintTex, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
  glintMat.userData.txSurface = false;
  const glint = new THREE.Mesh(new THREE.PlaneGeometry(0.03, 0.016), glintMat); glint.name = 'glint';
  glint.rotation.set(-Math.PI / 2, 0, 0.5); glint.position.set(0.027, SLIDE_T + 0.00012, -0.002); glint.userData.txBevel = false; glint.renderOrder = 3; base.add(glint);

  /* THE DROP: one glossy bead of aspirate on the clear glass, a lens with a concave meniscus foot where it wets the slide */
  const fluidMat = new THREE.MeshPhysicalMaterial({ name: 'aspirate-fluid', color: 0xc0569e, roughness: 0.06, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03, transmission: 0.4, thickness: 0.0008, ior: 1.36, attenuationColor: new THREE.Color(0x9a2f86), attenuationDistance: 0.0012 });
  fluidMat.userData.txSurface = false;
  const DROP_X = 0.0275, DROP_Z = 0.0035;
  const dropOnGlass = TXT.lathe([[0.00165, 0], [0.00152, 0.00003], [0.00138, 0.0001], [0.00124, 0.00024], [0.00104, 0.0004], [0.0008, 0.00052], [0.0005, 0.0006], [0.00022, 0.00064], [0, 0.00065]], fluidMat, { segments: 48 });
  dropOnGlass.name = 'drop-on-glass'; dropOnGlass.userData.txBevel = false; dropOnGlass.castShadow = false;
  dropOnGlass.position.set(DROP_X, SLIDE_T, DROP_Z); base.add(dropOnGlass);
  soft(base, 0.0042, 0.0042, DROP_X + 0.0005, SLIDE_T + 0.00002, DROP_Z - 0.0003, 0.28);

  /* THE GLOVED FINGERTIPS: index and middle finger in nitrile, steadying the frosted end, the hand out of frame left */
  const gloveTex = (bump) => (g, w, h) => {
    g.fillStyle = bump ? '#808080' : '#4048c6'; g.fillRect(0, 0, w, h);
    const rg = CH.rng(bump ? 51 : 52);
    for (let i = 0; i < 30000; i++) { const x = rg() * w, y = rg() * h; g.fillStyle = bump ? (rg() < 0.5 ? 'rgba(255,255,255,0.28)' : 'rgba(0,0,0,0.28)') : (rg() < 0.5 ? 'rgba(120,140,255,0.10)' : 'rgba(30,30,120,0.10)'); g.fillRect(x, y, 2, 2); }
    g.lineCap = 'round';   /* creases where the glove folds over the last knuckle (v toward the hand) */
    for (let i = 0; i < 9; i++) {
      const y = h * (0.1 + 0.25 * rg()), x0 = rg() * w * 0.2, x1 = w * (0.6 + rg() * 0.4);
      g.strokeStyle = bump ? 'rgba(0,0,0,0.7)' : 'rgba(26,28,110,0.35)'; g.lineWidth = bump ? 5 : 3;
      g.beginPath(); g.moveTo(x0, y); g.quadraticCurveTo((x0 + x1) / 2, y + (rg() - 0.5) * 30, x1, y + (rg() - 0.5) * 20); g.stroke();
      if (bump) { g.strokeStyle = 'rgba(255,255,255,0.5)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x0, y + 5); g.quadraticCurveTo((x0 + x1) / 2, y + 5, x1, y + 5); g.stroke(); }
    }
  };
  const gCol = CH.canvasTex(THREE, 512, 512, gloveTex(false)), gBump = CH.canvasTex(THREE, 512, 512, gloveTex(true)); gBump.colorSpace = THREE.NoColorSpace;
  const gloveMat = new THREE.MeshPhysicalMaterial({ name: 'nitrile-glove', map: gCol, bumpMap: gBump, bumpScale: 0.00003, roughness: 0.44, metalness: 0, sheen: 0.7, sheenColor: new THREE.Color(0xa8b6ff), sheenRoughness: 0.45, clearcoat: 0.3, clearcoatRoughness: 0.35 });
  gloveMat.userData.txSurface = false;
  const fingertip = (r, len, thick, flat) => {
    const geo = new THREE.CapsuleGeometry(r, len, 16, 48);
    const p = geo.attributes.position, tot = len + 2 * r;
    for (let i = 0; i < p.count; i++) {
      let x = p.getX(i), y = p.getY(i), z = p.getZ(i) * thick;
      const ty = (y + tot / 2) / tot;                       /* 0 at the hand, 1 at the tip */
      x *= 1 - 0.08 * Math.max(0, ty - 0.55);               /* the last phalanx narrows */
      if (z > 0 && ty > 0.8) z = Math.min(z, r * thick * 0.9);   /* the nail plate flattens the back of the tip */
      const lim = -r * thick * flat;
      if (z < lim) { z = lim + (z - lim) * 0.15; x *= 1.05; }   /* the pad squashes on the glass and spreads a little */
      p.setXYZ(i, x, y, z);
    }
    geo.computeVertexNormals(); geo.rotateZ(-Math.PI / 2); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, gloveMat); m.castShadow = true; m.receiveShadow = true; m.userData.txBevel = false;
    return { mesh: m, reach: tot / 2 };
  };
  const seatOn = (grp, mesh, surfaceY) => {   /* drop a finger until its lowest point sits on the surface it presses */
    grp.updateMatrix(); mesh.updateMatrix(); const M = grp.matrix.clone().multiply(mesh.matrix), p = mesh.geometry.attributes.position, v = new THREE.Vector3();
    let lo = Infinity; for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(M); lo = Math.min(lo, v.y); }
    grp.position.y += surfaceY - lo;
  };
  const hand = new THREE.Group(); hand.name = 'gloved-fingertips'; work.add(hand);
  [[0.0078, 0.07, -0.0215, 0.0025, -0.5, -0.2, SLIDE_T + 0.00012], [0.0081, 0.075, -0.0165, -0.0175, -0.42, -0.17, 0]].forEach(([r, len, tx, tz, yaw, pitch, sy]) => {
    const f = fingertip(r, len, 0.8, 0.6), grp = new THREE.Group();
    grp.add(f.mesh); grp.rotation.set(0, yaw, pitch, 'YZX');
    const dir = new THREE.Vector3(1, 0, 0).applyEuler(grp.rotation);
    grp.position.set(tx - dir.x * (f.reach - r * 0.9), 0, tz - dir.z * (f.reach - r * 0.9));
    seatOn(grp, f.mesh, sy); hand.add(grp);
    soft(hand, r * 2.6, r * 2.2, tx - 0.002, sy + 0.00005, tz - 0.0015, 0.42);
  });

  /* TWO FINISHED SMEARS behind, the chassis model with its own smear, out of focus */
  [[-0.03, -0.034, 0.62, 5], [0.012, -0.046, 0.12, 6]].forEach(([x, z, ry, seed]) => {
    const s = K.make('glass_slide', { smear: true, frost: true, stain: 1.4, seed }); glassNoShadow(s);
    s.position.set(x, 0, z); s.rotation.y = ry; TXT.add(R, s); soft(s, SLIDE_L * 1.04, SLIDE_W * 1.12, 0.0006, 0.00006, -0.0006, 0.3);
  });

  /* THE SYRINGE: a 3 mL polypropylene barrel, ribbed plunger, rubber stopper, a translucent blue fine-needle hub with the
   * steel cannula seen through it, and a needle ground to a bevel, laid down with its tip over the drop it just set */
  const syr = new THREE.Group(); syr.name = 'syringe';
  const clear = new THREE.MeshPhysicalMaterial({ name: 'clear-polypropylene', color: 0xf4f8ff, roughness: 0.18, metalness: 0, transmission: 0.82, thickness: 0.001, ior: 1.49, clearcoat: 0.6 });
  const rodMat = new THREE.MeshStandardMaterial({ name: 'white-plastic', color: 0xf3f1ee, roughness: 0.45 });
  const rubber = new THREE.MeshStandardMaterial({ name: 'rubber-stopper', color: 0x3a3358, roughness: 0.6 });
  const hubMat = new THREE.MeshPhysicalMaterial({ name: 'blue-plastic-hub', color: 0x6aa8ff, roughness: 0.16, transmission: 0.72, thickness: 0.003, ior: 1.49, attenuationColor: new THREE.Color(0x2a6fe0), attenuationDistance: 0.003, clearcoat: 0.8, clearcoatRoughness: 0.1 });
  const steel = K.finish.chrome ? K.finish.chrome() : new THREE.MeshStandardMaterial({ name: 'needle-steel', color: 0xdfe3ea, metalness: 1, roughness: 0.18 });
  const RB = 0.0046, LB = 0.058, NR = 0.00032, NL = 0.025;
  const barrel = TXT.lathe([[0, 0], [RB, 0], [RB, LB], [RB * 0.98, LB], [RB * 0.98, 0.0006], [0, 0.0006]], clear, { segments: 40 });
  barrel.rotation.z = Math.PI / 2; syr.add(barrel);
  const flange = TXT.roundedBox(0.0016, 0.012, 0.022, 0.0008, clear); flange.position.set(-LB, 0, 0); syr.add(flange);
  const stopper = new THREE.Mesh(new THREE.CylinderGeometry(RB * 0.96, RB * 0.96, 0.006, 32), rubber); stopper.rotation.z = Math.PI / 2; stopper.position.set(-0.028, 0, 0); syr.add(stopper);
  [0, Math.PI / 2].forEach((a) => { const rib = TXT.roundedBox(0.044, 0.0068, 0.0011, 0.0004, rodMat); rib.position.set(-0.052, 0, 0); rib.rotation.x = a; syr.add(rib); });
  const thumb = new THREE.Mesh(new THREE.CylinderGeometry(0.0062, 0.0062, 0.0014, 32), rodMat); thumb.rotation.z = Math.PI / 2; thumb.position.set(-0.075, 0, 0); syr.add(thumb);
  const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.0011, 0.0016, 0.006, 20), clear); tip.rotation.z = Math.PI / 2; tip.position.set(0.003, 0, 0); syr.add(tip);
  const hub = TXT.lathe([[0, 0], [0.0032, 0], [0.0034, 0.002], [0.0026, 0.004], [0.0016, 0.011], [0.0011, 0.0125], [0, 0.0125]], hubMat, { segments: 40 });
  hub.rotation.z = -Math.PI / 2; hub.position.set(0.004, 0, 0); syr.add(hub);
  [0, Math.PI].forEach((a) => { const w = TXT.roundedBox(0.0016, 0.0012, 0.0026, 0.0004, hubMat); w.position.set(0.0052, Math.cos(a) * 0.0035, 0); syr.add(w); });   /* the luer lugs */
  /* the needle: a cylinder whose far end is ground to a 15 degree bevel (the cut slants across the cannula) */
  const nGeo = new THREE.CylinderGeometry(NR, NR, NL, 28, 1, false), np = nGeo.attributes.position;
  for (let i = 0; i < np.count; i++) { const y = np.getY(i); if (y < -NL / 2 + 1e-6) np.setY(i, -NL / 2 + (np.getX(i) + NR) * 2.4); }
  nGeo.computeVertexNormals();
  const needle = new THREE.Mesh(nGeo, steel); needle.rotation.z = Math.PI / 2; needle.position.set(0.0165 + NL / 2, 0, 0); needle.userData.txBevel = false; syr.add(needle);
  const cannula = new THREE.Mesh(new THREE.CylinderGeometry(NR * 1.05, NR * 1.05, 0.011, 16), steel); cannula.rotation.z = Math.PI / 2; cannula.position.set(0.011, 0, 0); cannula.userData.txBevel = false; syr.add(cannula);
  const resid = new THREE.Mesh(new THREE.CylinderGeometry(RB * 0.9, RB * 0.9, 0.004, 24), fluidMat); resid.rotation.z = Math.PI / 2; resid.position.set(-0.0022, 0, 0); syr.add(resid);
  const NTIP = 0.0165 + NL;
  const drop = new THREE.Mesh(new THREE.SphereGeometry(0.00042, 24, 16), fluidMat); drop.name = 'needle-drop'; drop.position.set(NTIP - 0.0003, -0.00035, 0); syr.add(drop);
  /* lay it so the needle tip sits just above and short of the drop on the glass */
  const SYR_RY = 2.5;
  syr.rotation.y = SYR_RY;
  work.updateMatrixWorld(true);
  const dropW = base.localToWorld(new THREE.Vector3(DROP_X, SLIDE_T, DROP_Z));
  const tdir = new THREE.Vector3(Math.cos(SYR_RY), 0, -Math.sin(SYR_RY));
  syr.position.set(dropW.x - tdir.x * (NTIP + 0.0021), RB + 0.0008, dropW.z - tdir.z * (NTIP + 0.0021));
  syr.traverse((m) => { if (m.isMesh) { m.castShadow = !(m.material && m.material.transmission > 0.5); m.receiveShadow = true; } });
  soft(syr, 0.082, RB * 2.6, -0.036, -(RB + 0.0008) + 0.00007, -0.0012, 0.5);
  R.scene.add(syr);

  /* THE FILM: the key's glint travels the glass and flickers, the bead on the glass trembles, the needle's bead swells */
  TXT.act(R, glint, 'fn', { name: 'glint-travels', fn: (t, o, rest) => { o.position.x = rest.position.x - 0.014 * Math.sin(Math.PI * 2 * t / 9.5); o.material.opacity = 0.55 * (0.55 + 0.45 * Math.cos(Math.PI * 2 * t / 3.1)); } });
  TXT.act(R, dropOnGlass, 'fn', { name: 'bead-trembles', fn: (t, o) => { const k = Math.sin(Math.PI * 2 * t / 1.7); o.scale.set(1 + 0.04 * k, 1 - 0.12 * k, 1 + 0.04 * k); } });
  TXT.act(R, drop, 'pulse', { name: 'needle-bead', amp: 0.3, period: 2.4 });

