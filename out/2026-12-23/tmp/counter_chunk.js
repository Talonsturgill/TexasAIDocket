  /* ---- THE TALLY COUNTER: a knurled chrome drum, a dial window with four blank drums, a plunger, a reset knob, a finger ring ---- */
  const counter = new THREE.Group(); counter.name = 'tally-counter';
  const cChrome = K.mat('chrome-counter-body', { color: 0xf4f6fa, metalness: 0.9, roughness: 0.3, envMapIntensity: 3.2 }, true);
  const cDark = K.mat('counter-bezel-plastic', { color: 0x1d2350, roughness: 0.45 });
  const prof = [[0, -0.011], [0.019, -0.011], [0.0228, -0.0098], [0.0242, -0.007], [0.0245, 0.0072], [0.0232, 0.0098], [0.02, 0.0112], [0.01, 0.0122], [0, 0.0124]].map(([a, b]) => new THREE.Vector2(a, b));
  const bodyG = new THREE.LatheGeometry(prof, 72); bodyG.rotateX(Math.PI / 2);
  const body = new THREE.Mesh(bodyG, cChrome); body.name = 'counter-body'; counter.add(body);
  /* knurling round the rim: fine raised ribs, skipped where the plunger neck and the ring neck leave the body */
  const knurlMat = K.mat('chrome-knurl-cast', { color: 0xd9dee6, metalness: 1, roughness: 0.38 }, true);
  for (let i = 0; i < 90; i++) {
    const a = i * Math.PI * 2 / 90; if (Math.abs(Math.sin(a)) > 0.985) continue;
    const rib = new THREE.Mesh(new THREE.BoxGeometry(0.0011, 0.0011, 0.0118), knurlMat);
    rib.position.set(Math.cos(a) * 0.0247, Math.sin(a) * 0.0247, 0); rib.rotation.z = a + Math.PI / 4; rib.userData.txBevel = false; counter.add(rib);
  }
  const faceRing = new THREE.Mesh(new THREE.TorusGeometry(0.0205, 0.0007, 8, 64), K.mat('chrome-counter-satin', { color: 0xc9cfd8, metalness: 1, roughness: 0.35 }, true)); faceRing.position.z = 0.0116; counter.add(faceRing);
  const bezel = TXT.roundedBox(0.03, 0.011, 0.004, 0.0015, cDark); bezel.position.set(0, 0.006, 0.0115); counter.add(bezel);
  const drumTex = CH.canvasTex(THREE, 128, 256, (g, w, h) => {
    g.fillStyle = '#fbf8f1'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 10; i++) { g.fillStyle = 'rgba(40,44,80,0.28)'; g.fillRect(0, i * h / 10, w, 2); g.fillStyle = 'rgba(40,44,80,0.12)'; g.fillRect(w * 0.3, i * h / 10 + h / 20 - 1, w * 0.4, 2); }
  });
  const drumMat = new THREE.MeshStandardMaterial({ map: drumTex, roughness: 0.35, emissive: 0xffffff, emissiveMap: drumTex, emissiveIntensity: 0.3 }); drumMat.userData.txSurface = false;
  const drums = [];
  for (let i = 0; i < 4; i++) {
    const d = new THREE.Mesh(new THREE.CylinderGeometry(0.0042, 0.0042, 0.0054, 32), drumMat);
    d.rotation.z = Math.PI / 2; d.userData.txBevel = false;
    const hold = new THREE.Group(); hold.position.set(-0.0093 + i * 0.0062, 0.006, 0.0094); hold.add(d); counter.add(hold); drums.push(hold);
  }
  const glassW = new THREE.Mesh(new THREE.PlaneGeometry(0.026, 0.0078), K.mat('counter-window-glass', { color: 0xffffff, roughness: 0.02, metalness: 0, transmission: 0.95, transparent: true, opacity: 0.22, clearcoat: 1 }, true));
  glassW.position.set(0, 0.006, 0.0138); counter.add(glassW);
  const plunger = new THREE.Group(); plunger.position.y = 0.0245; counter.add(plunger);
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.0034, 0.0034, 0.008, 20), cChrome); stem.position.y = 0.004; plunger.add(stem);
  const capProf = [[0, 0], [0.0068, 0], [0.0072, 0.001], [0.0072, 0.0045], [0.006, 0.0062], [0.003, 0.007], [0, 0.0071]].map(([a, b]) => new THREE.Vector2(a, b));
  const cap = new THREE.Mesh(new THREE.LatheGeometry(capProf, 40), cChrome); cap.position.y = 0.008; plunger.add(cap);
  const knob = new THREE.Mesh(new THREE.CylinderGeometry(0.0048, 0.0048, 0.006, 24), knurlMat);
  knob.rotation.z = Math.PI / 2; knob.position.set(0.0268, 0.009, 0); counter.add(knob);
  for (let i = 0; i < 18; i++) { const a = i * Math.PI * 2 / 18; const k = new THREE.Mesh(new THREE.BoxGeometry(0.006, 0.0008, 0.0008), cChrome); k.position.set(0.0268, 0.009 + Math.cos(a) * 0.0049, Math.sin(a) * 0.0049); k.rotation.x = a; counter.add(k); }
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.005, 0.008, 16), cChrome); neck.position.y = -0.0275; counter.add(neck);
  const fring = new THREE.Mesh(new THREE.TorusGeometry(0.0115, 0.0022, 14, 48), cChrome); fring.rotation.x = Math.PI / 2; fring.position.y = -0.0322; counter.add(fring);
