  /* the steel insert: a dark painted liner (the throat), a flange with a rolled lip round the mouth, a door hinged at
     the foot on a knuckle hinge, swung open, its paint chipped at the edges */
  const doorPaint = (kind) => (g, w, h) => { const r = CH.rng(kind === 'map' ? 71 : 72);
    g.fillStyle = kind === 'map' ? '#2a7690' : kind === 'rough' ? '#6e6e6e' : '#808080'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 9000; i++) { g.fillStyle = kind === 'map' ? (r() < 0.5 ? 'rgba(20,60,90,0.12)' : 'rgba(120,190,200,0.10)') : (r() < 0.5 ? 'rgba(0,0,0,0.12)' : 'rgba(255,255,255,0.12)'); g.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); }
    /* chips: bare steel with a rust halo, mostly near the edges where hands and letters knock it */
    for (let i = 0; i < 70; i++) { const edge = r() < 0.8; let x = r() * w, y = r() * h;
      if (edge) { const e = Math.floor(r() * 4); if (e === 0) y = r() * h * 0.06; else if (e === 1) y = h - r() * h * 0.06; else if (e === 2) x = r() * w * 0.05; else x = w - r() * w * 0.05; }
      const q = 2 + r() * (edge ? 9 : 4);
      g.fillStyle = kind === 'map' ? 'rgba(160,84,50,0.55)' : kind === 'rough' ? '#b0b0b0' : 'rgba(0,0,0,0.6)'; g.beginPath(); g.ellipse(x, y, q * 1.5, q, r() * 3, 0, 7); g.fill();
      g.fillStyle = kind === 'map' ? '#a9adb3' : kind === 'rough' ? '#505050' : 'rgba(0,0,0,0.8)'; g.beginPath(); g.ellipse(x, y, q * 0.9, q * 0.6, r() * 3, 0, 7); g.fill(); } };
  const steel = new THREE.MeshStandardMaterial({ name: 'painted-steel-mailbox', map: tex(512, 512, doorPaint('map')), roughnessMap: dtex(512, 512, doorPaint('rough')), bumpMap: dtex(512, 512, doorPaint('bump')), bumpScale: 1.2, roughness: 1.0, metalness: 0.35 });
  steel.userData.txSurface = false;
  const steelPlain = new THREE.MeshStandardMaterial({ name: 'painted-steel-flange', color: 0x2a7690, roughness: 0.45, metalness: 0.35 });
  const liner = new THREE.MeshStandardMaterial({ name: 'painted-steel-liner', color: 0x1a1f4a, roughness: 0.75, metalness: 0.15, envMapIntensity: 0.12 });
  liner.userData.txSurface = false;
  { const L = 0.34, t = 0.006;
    const add = (w, h, d, x, y, z, m) => { const b = TXT.roundedBox(w, h, d, 0.002, m); b.position.set(x, y, z); hero.add(b); return b; };
    add(MW - 0.004, t, L, 0, MB + t / 2, ZF - L / 2, liner); add(MW - 0.004, t, L, 0, MT - t / 2, ZF - L / 2, liner);
    add(t, MT - MB, L, -MW / 2 + t / 2, (MB + MT) / 2, ZF - L / 2, liner); add(t, MT - MB, L, MW / 2 - t / 2, (MB + MT) / 2, ZF - L / 2, liner);
    add(MW, MT - MB, t, 0, (MB + MT) / 2, ZF - L, liner);
    const fl = 0.018;
    add(MW + 2 * fl, fl, 0.008, 0, MT + fl / 2 - 0.004, ZF + 0.004, steelPlain);
    add(fl, MT - MB + fl, 0.008, -MW / 2 - fl / 2 + 0.004, (MB + MT) / 2 + fl / 2, ZF + 0.004, steelPlain);
    add(fl, MT - MB + fl, 0.008, MW / 2 + fl / 2 - 0.004, (MB + MT) / 2 + fl / 2, ZF + 0.004, steelPlain);
    /* the rolled lip over the mouth: a tube along the flange's top edge */
    const lip = new THREE.Mesh(new THREE.CylinderGeometry(0.0075, 0.0075, MW + 2 * fl, 28), steelPlain); lip.rotation.z = Math.PI / 2; lip.position.set(0, MT + fl - 0.006, ZF + 0.011); hero.add(lip); }
  const door = new THREE.Group(); door.name = 'mailbox-door'; door.position.set(0, MB + 0.002, ZF + 0.014); hero.add(door);
  const DW = MW + 0.03, DH = MT - MB + 0.014, DT = 0.007;
  { const plate = TXT.roundedBox(DW, DH, DT, 0.0025, steel); K.uvBox(plate.geometry, 0.4); plate.position.set(0, DH / 2, -DT / 2); door.add(plate);
    /* the free edge rolls over into a round lip */
    const lip = new THREE.Mesh(new THREE.CylinderGeometry(0.0065, 0.0065, DW, 28), steelPlain); lip.rotation.z = Math.PI / 2; lip.position.set(0, DH - 0.002, -DT / 2 + 0.002); door.add(lip);
    /* a pressed rib round the door's field */
    for (const s of [-1, 1]) { const rb = TXT.roundedBox(0.006, DH - 0.05, 0.004, 0.0018, steelPlain); rb.position.set(s * (DW / 2 - 0.022), DH / 2, 0.001); door.add(rb); }
    const knob = new THREE.Mesh(new THREE.SphereGeometry(0.008, 24, 16), new THREE.MeshStandardMaterial({ name: 'chrome-knob', color: 0xe8ecf2, roughness: 0.15, metalness: 1 }));
    knob.position.set(0, DH - 0.03, 0.006); door.add(knob); }
  /* the knuckle hinge along the door's foot: five knuckles on a pin, alternating door and frame leaves */
  { const KN = 5, kl = DW * 0.8 / KN, hm = new THREE.MeshStandardMaterial({ name: 'cast-steel-hinge', color: 0x3c5f78, roughness: 0.38, metalness: 0.7 });
    for (let k = 0; k < KN; k++) { const kn = new THREE.Mesh(new THREE.CylinderGeometry(0.0062, 0.0062, kl - 0.0015, 22), hm); kn.rotation.z = Math.PI / 2;
      kn.position.set(-DW * 0.4 + kl * (k + 0.5), MB + 0.002, ZF + 0.014); hero.add(kn); }
    const leaf = TXT.roundedBox(DW * 0.8, 0.02, 0.003, 0.001, hm); leaf.position.set(0, MB - 0.008, ZF + 0.0115); hero.add(leaf); }
  const DOOR_OPEN = 90 * Math.PI / 180;
  door.rotation.x = DOOR_OPEN;
