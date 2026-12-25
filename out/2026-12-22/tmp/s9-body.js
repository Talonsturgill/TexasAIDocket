const FOV = 40;
const CAM = [1.2, 1.5, 0];                   /* eye height, 2.15 m off the doors' own line, so the closed leaves fan out in depth */
const KEY = { az: 22, el: 42 };              /* from behind the camera's right shoulder and above: the door faces take it and every leaf lays a plum cast into its bay */
const Z0 = -7, PITCH = 3.6;                  /* the first partition, and the metres between partitions */
const XL = -1.7, XR = 1.7, CEIL = 2.9;       /* the corridor is 3.4 m wide under a 2.9 m ceiling */
const DX = -0.95;                            /* the doors' centre line: the frame runs from -1.6 to -0.3, the sidelight from there to the right wall */
const HEAD = 2.2;                            /* the top of a door frame */
const C_PLASTER = 0xf0b088, C_DADO = 0x6f4f9e, C_CEIL = 0x7a63b4, C_DOOR = 0x9a84da, C_FLOOR = '#a05a78';
const SEAT = { furn: 0.3, type: 0.34 };

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  const N = FIG.steps_before_clinic;
  if (!Number.isInteger(N) || N < 2) throw new Error('steps_before_clinic is not a count');
  const pills = Array.prototype.slice.call(document.querySelectorAll('.lab.step'));
  if (pills.length !== N) throw new Error('the slide carries ' + pills.length + ' step labels for ' + N + ' steps');

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "Still ahead", counter: "09 / 09", src: "c90 c114 c135 c115 c108", fit: { min: 46, max: 56, maxLines: 2 } });

  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.05, far: 300, fog: 0.002 });
  TXT.frame(R, { fov: FOV, from: CAM, look: [DX, 1.2, Z0] });

  const sweep = TXT.studio(R, Object.assign(CH.studioOpts(), { w: 90, d: 60, h: 18, radius: 3, y: -0.1, env: 0.42, hemi: 0.26 }));
  const spec = CH.rigSpec(W, 34, 4096); spec.key = Object.assign({}, spec.key, { i: spec.key.i * 0.68, radius: 5 });
  if (spec.ambient) spec.ambient = Object.assign({}, spec.ambient, { i: spec.ambient.i * 0.5 });
  if (spec.fill) spec.fill = Object.assign({}, spec.fill, { i: spec.fill.i * 0.6 });
  TXT.deckRig(R, spec, Object.assign(CH.rigOpts([0, 1, -8], { distance: 36, shadowFar: 100, normalBias: 0.004 }), { light: KEY }));
  CH.unacne(R, 0.004);
  R.scene.add(new THREE.HemisphereLight(0x9a86f2, 0xf6c8a6, 0.2));      /* a violet fill, so every cast leans plum */

  const zOf = (i) => Z0 - i * PITCH;
  const ZN = zOf(N - 1), ZB = ZN - 4.4;        /* the last partition, and the exam room's back wall */

  /* the first door's head sits low enough that the bulkhead over it holds the labels, and the floor before it holds the type */
  CH.aim(THREE, R, TXT, CAM, [DX, HEAD, Z0], 214, 348, FOV);
  const P = (p) => CH.project(THREE, R, p);

  const arch = new THREE.Group(); arch.name = 'corridor';
  const shell = new THREE.Group(); shell.name = 'corridor-shell';        /* the walls and ceiling: they take shadows and cast none, so the key reads as the corridor's own light */
  const lit = (m) => { m.castShadow = true; m.receiveShadow = true; return m; };
  const bx = (w, h, d, mat, x, y0, z, r) => lit(K.box(w, h, d, mat, x, y0, z, r == null ? 0.01 : r, arch));
  const sh = (w, h, d, mat, x, y0, z, r) => { const m = K.box(w, h, d, mat, x, y0, z, r == null ? 0.01 : r, shell); m.castShadow = false; m.receiveShadow = true; return m; };

  /* ---- THE FLOOR: one sheet of rosewood vinyl, wall to wall, from behind the camera to the exam room ---- */
  const TILE = 1.2;
  const vinylTex = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => {
    g.fillStyle = C_FLOOR; g.fillRect(0, 0, w, h);
    const r = CH.rng(909);
    for (let i = 0; i < 11000; i++) { const k = r(); g.fillStyle = k < 0.45 ? 'rgba(86,52,150,' + (0.10 + r() * 0.16) + ')' : (k < 0.8 ? 'rgba(255,214,200,0.34)' : 'rgba(240,140,110,' + (0.12 + r() * 0.16) + ')');
      g.fillRect(r() * w, r() * h, 1.5 + r() * 3.5, 1.5 + r() * 2.5); }
    for (let i = 0; i < 46; i++) { g.fillStyle = 'rgba(110,70,170,0.05)'; g.beginPath(); g.ellipse(r() * w, r() * h, 60 + r() * 170, 30 + r() * 90, r() * 3, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(70,40,120,0.5)'; g.fillRect(0, 0, w, 4); g.fillStyle = 'rgba(255,220,210,0.3)'; g.fillRect(0, 4, w, 2);   /* one welded seam a tile */
  }, [(XR - XL + 0.4) / TILE, (6 - ZB) / TILE]);
  const vinylM = new THREE.MeshStandardMaterial({ map: vinylTex, roughness: 0.62, metalness: 0, name: 'vinyl-floor' });
  vinylM.userData.txSurface = 'plastic';
  const slab = new THREE.Mesh(new THREE.BoxGeometry(XR - XL + 0.4, 0.1, 6 - ZB), vinylM);
  slab.position.set((XL + XR) / 2, -0.05, (6 + ZB) / 2); slab.receiveShadow = true; slab.castShadow = false; slab.name = 'vinyl-floor'; slab.userData.txGround = true; slab.userData.txBevel = false;
  R.scene.add(slab);

  /* ---- THE SHELL: both side walls in apricot plaster over a plum dado, the handrail, the ceiling, the room's back wall ---- */
  const plaster = new THREE.MeshStandardMaterial({ color: C_PLASTER, roughness: 0.9, name: 'plaster-wall' }); plaster.userData.txSurface = 'paint';
  const dado = new THREE.MeshStandardMaterial({ color: C_DADO, roughness: 0.8, name: 'dado-paint' }); dado.userData.txSurface = 'paint';
  const ceilM = new THREE.MeshStandardMaterial({ color: C_CEIL, roughness: 0.95, name: 'ceiling-paint' }); ceilM.userData.txSurface = 'paint';
  const base = new THREE.MeshStandardMaterial({ color: 0xf7ece2, roughness: 0.55, name: 'skirting-paint' }); base.userData.txSurface = 'paint';
  const oak = new THREE.MeshStandardMaterial({ color: 0xe0a868, roughness: 0.5, name: 'oak-rail' }); oak.userData.txSurface = 'wood';
  const steel = new THREE.MeshStandardMaterial({ color: 0xcfd2dc, roughness: 0.3, metalness: 0.9, name: 'brushed-steel' });
  const alu = new THREE.MeshStandardMaterial({ color: 0xf1ebf6, roughness: 0.4, metalness: 0.5, name: 'anodised-alu' }); alu.userData.txSurface = 'brushed';
  const LEN = 6 - ZB, ZM = (6 + ZB) / 2;
  [[XL, -1], [XR, 1]].forEach((s) => {
    sh(0.14, CEIL, LEN, plaster, s[0] + s[1] * 0.07, 0, ZM, 0.012);
    sh(0.012, 0.98, LEN, dado, s[0] - s[1] * 0.006, 0, ZM, 0.004);
    sh(0.02, 0.11, LEN, base, s[0] - s[1] * 0.016, 0, ZM, 0.006);
  });
  sh(XR - XL + 0.28, CEIL, 0.14, plaster, (XL + XR) / 2, 0, ZB - 0.07, 0.012);
  sh(XR - XL, 0.98, 0.012, dado, (XL + XR) / 2, 0, ZB + 0.006, 0.004);
  sh(XR - XL, 0.11, 0.02, base, (XL + XR) / 2, 0, ZB + 0.016, 0.006);
  sh(XR - XL + 0.28, 0.12, LEN, ceilM, (XL + XR) / 2, CEIL, ZM, 0.01);
  /* the handrail runs through on the right wall, bay by bay, on steel brackets */
  const runs = [[3, Z0 + 0.25]]; for (let i = 0; i < N - 1; i++) runs.push([zOf(i) - 0.25, zOf(i + 1) + 0.25]);
  runs.forEach((s) => {
    lit(K.bar([XR - 0.09, 0.98, s[0]], [XR - 0.09, 0.98, s[1]], 0.022, oak, 14, arch));
    const n = Math.max(2, Math.round((s[0] - s[1]) / 1.1));
    for (let k = 0; k < n; k++) { const z = s[0] - 0.15 - (s[0] - s[1] - 0.3) * k / (n - 1); lit(K.bar([XR, 0.92, z], [XR - 0.09, 0.96, z], 0.008, steel, 8, arch)); }
  });
  /* the ceiling light over the cart: a lit diffuser in an aluminium trim, and the lamp it stands for */
  const diffM = new THREE.MeshStandardMaterial({ color: 0x4a3020, emissive: 0xffe6c8, emissiveIntensity: 1.25, name: 'ceiling-diffuser-light' }); diffM.userData.txSurface = false;
  { const dz = Z0 + 1.0, dxc = -0.15;
    const df = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.02, 0.9), diffM); df.position.set(dxc, CEIL - 0.012, dz); df.userData.txBevel = false; R.scene.add(df);
    sh(0.7, 0.03, 0.04, alu, dxc, CEIL - 0.03, dz - 0.47, 0.006); sh(0.7, 0.03, 0.04, alu, dxc, CEIL - 0.03, dz + 0.47, 0.006);
    sh(0.04, 0.03, 0.98, alu, dxc - 0.33, CEIL - 0.03, dz, 0.006); sh(0.04, 0.03, 0.98, alu, dxc + 0.33, CEIL - 0.03, dz, 0.006);
    const dl = new THREE.PointLight(0xffe2c4, 2.2, 7, 2); dl.position.set(dxc, CEIL - 0.35, dz); R.scene.add(dl); }
  /* THE FLAG: out of frame above the ceiling, it keeps the key off the near right floor, so the type stands on shade the picture made */
  { const reach = (3.3) / Math.tan(KEY.el * Math.PI / 180), sx = reach * Math.sin(KEY.az * Math.PI / 180), sz = reach * Math.cos(KEY.az * Math.PI / 180);
    const fx0 = -0.3, fx1 = 2.2, fz0 = Z0 + 0.4, fz1 = 3;
    const flag = new THREE.Mesh(new THREE.BoxGeometry(fx1 - fx0, 0.04, fz1 - fz0), new THREE.MeshStandardMaterial({ color: C_CEIL, name: 'light-flag' }));
    flag.position.set((fx0 + fx1) / 2 + sx, 3.3, (fz0 + fz1) / 2 + sz); flag.castShadow = true; flag.receiveShadow = false; flag.userData.txBevel = false; flag.material.userData.txSurface = false; R.scene.add(flag); }

  /* ---- THE PARTITIONS: FIG.steps_before_clinic of them, wall to wall and floor to ceiling, each with one closed door ---- */
  const glassM = new THREE.MeshStandardMaterial({ color: 0xfff0e2, transparent: true, opacity: 0.07, roughness: 0.08, metalness: 0, depthWrite: false, name: 'sidelight-glass' });
  glassM.userData.txSurface = false;
  const kickM = new THREE.MeshStandardMaterial({ color: 0xd4d2e2, metalness: 0.8, roughness: 0.44, name: 'kick-plate-satin' }); kickM.userData.txSurface = false;
  const FR = DX + 0.65, FL = DX - 0.65;        /* the door frame's outer edges */
  const doors = [], glows = [], panes = [];
  const tOf = (i) => N > 1 ? i / (N - 1) : 1;
  const warm = (i) => new THREE.Color(0xff8a30).lerp(new THREE.Color(0xffb866), tOf(i));
  const lampOf = (i) => 0.2 + 0.8 * Math.pow(tOf(i), 1.2);        /* how lit the pane is: an ember at the first door, full at the last */
  for (let i = 0; i < N; i++) {
    const z = zOf(i), last = i === N - 1;
    const d = K.make('clinic_portal', { leaf: 'closed', glow: 1.0 + 0.6 * i, door: C_DOOR });
    d.position.set(DX, 0, z); TXT.add(R, d); TXT.contact(R, d); doors.push(d);
    const pm = d.userData.panel.material; pm.emissive = warm(i); pm.color = new THREE.Color(0x1a0d05); pm.roughness = 0.6; pm.emissiveIntensity = lampOf(i);
    d.updateMatrixWorld(true);
    /* the kick plate in satin steel with no relief pass, so it holds clean at this distance */
    d.userData.leaf.children.forEach((c) => { if (!c.isMesh) return; const s = new THREE.Box3().setFromObject(c).getSize(new THREE.Vector3()); if (Math.abs(s.y - 0.22) < 0.02 && s.x > 0.9) c.material = kickM; });
    const pw = new THREE.Vector3(); d.userData.panel.getWorldPosition(pw);
    if (lampOf(i) > 0.3) CH.lampGlow(THREE, R, [pw.x, pw.y, pw.z + 0.06], warm(i).getHex(), 1.3 * lampOf(i), 0).material.opacity = 0.5 * lampOf(i);
    /* the door closer on the leaf's head rail and its arm to the frame */
    bx(0.26, 0.06, 0.05, alu, DX - 0.28, 1.98, z + 0.07, 0.012);
    lit(K.bar([DX - 0.2, 2.04, z + 0.1], [DX + 0.12, 2.1, z + 0.085], 0.007, steel, 8, arch));
    /* the wall the door stands in: the jamb to the left wall, the bulkhead over door and glass, the glazed sidelight to the right wall */
    bx(FL - XL, HEAD, 0.12, plaster, (FL + XL) / 2, 0, z, 0.008);
    bx(XR - XL, CEIL - HEAD, 0.12, plaster, (XL + XR) / 2, HEAD, z, 0.008);
    bx(XR - FR, 0.14, 0.09, alu, (XR + FR) / 2, 0, z, 0.01);                          /* sill */
    bx(XR - FR, 0.06, 0.09, alu, (XR + FR) / 2, HEAD - 0.06, z, 0.01);                /* head rail */
    [FR + 0.03, (FR + XR) / 2, XR - 0.03].forEach((x) => bx(0.05, HEAD - 0.2, 0.08, alu, x, 0.14, z, 0.01));   /* mullions */
    const gp = new THREE.Mesh(new THREE.BoxGeometry(XR - FR - 0.06, HEAD - 0.2, 0.012), glassM);
    gp.position.set((XR + FR) / 2, 0.14 + (HEAD - 0.2) / 2, z); gp.castShadow = false; gp.receiveShadow = false; gp.userData.txBevel = false; gp.name = 'sidelight-glass'; gp.renderOrder = 2; R.scene.add(gp); panes.push(gp);
    /* the light under the door and the panel's own warm spill on the floor before it */
    const under = new THREE.Mesh(new THREE.BoxGeometry(1.06, 0.008, 0.03), new THREE.MeshStandardMaterial({ color: 0x402a10, emissive: warm(i), emissiveIntensity: 0.3 + 2.4 * lampOf(i), name: 'door-undercut-light' }));
    under.material.userData.txSurface = false; under.userData.txBevel = false; under.position.set(DX, 0.006, z + 0.05); R.scene.add(under);
    const spill = new THREE.PointLight(warm(i), 0.5 + 1.6 * lampOf(i), 3.4, 2); spill.position.set(DX + 0.15, 0.5, z + 0.7); R.scene.add(spill);
    /* the bay behind this door, lit from above: the corridor warms as it nears the room */
    const bay = new THREE.PointLight(last ? new THREE.Color(0xfff0e2) : warm(i), last ? 4.2 : 1.2 + 1.2 * i, last ? 10 : 6.5, 2);
    bay.position.set(last ? 0.6 : 0.2, 2.45, z - (last ? 2.0 : PITCH / 2)); R.scene.add(bay);
    glows.push({ pane: d.userData.panel, under, spill, bay });
  }
  TXT.add(R, shell); TXT.add(R, arch);
  let leaves = 0; R.scene.traverse((m) => { if (m.name === 'rm-leaf') leaves++; });
  if (leaves !== FIG.steps_before_clinic || doors.length !== FIG.steps_before_clinic || panes.length !== FIG.steps_before_clinic) throw new Error('drew ' + leaves + ' closed doors for ' + FIG.steps_before_clinic + ' steps');
  /* the count has to be readable: every vision panel must clear the door in front of it */
  for (let i = 1; i < N; i++) {
    const pw = new THREE.Vector3(); doors[i].userData.panel.getWorldPosition(pw);
    const paneL = P([pw.x - 0.1, pw.y, pw.z])[0], prevR = P([FR, pw.y, zOf(i - 1)])[0];
    if (paneL < prevR + 2) throw new Error('door ' + (i + 1) + ' hides its vision panel behind door ' + i + ' (' + Math.round(paneL) + ' against ' + Math.round(prevR) + ')');
  }

  /* ---- THE ROOM PAST THE LAST DOOR: the patient on the exam table, small, facing the corridor, seen through the last sidelight ---- */
  const table = K.make('exam_table'); const TX = 0.55, TZ = ZN - 2.3;
  table.position.set(TX, 0, TZ); TXT.add(R, table); TXT.contact(R, table);
  const pat = K.make('person', Object.assign({}, CH.PATIENT, { pose: 'sit_read', headPitch: 0.12 }));   /* he looks at the last door */
  pat.position.set(TX + 0.2, 0.81 - 0.45, TZ + 0.2); TXT.add(R, pat);
  { const q = P([pat.position.x, 1.2, pat.position.z]), l = P([FR + 0.1, 1.2, ZN])[0], r = P([XR - 0.1, 1.2, ZN])[0];
    if (q[0] < l || q[0] > r) throw new Error('the patient is not seen through the last sidelight (' + Math.round(q[0]) + ' outside ' + Math.round(l) + ' to ' + Math.round(r) + ')'); }

  /* ---- THE TOOL: the lit workstation cart, parked at the first door with nobody at it ---- */
  const screens = [0, 1, 2].map((k) => CH.canvasTex(THREE, 1280, 768, (c, w, h) => {
    /* a greeked record search: a list of patients, one row lit in the patient's rust, and a risk line falling. No word, letter or numeral. */
    c.fillStyle = '#fbf4ea'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#ead9c6'; c.fillRect(0, 0, w, 70); c.fillStyle = '#c9a98c'; c.fillRect(34, 24, 220, 22); c.fillStyle = '#d9c2aa'; c.fillRect(w - 300, 22, 260, 26);
    const shirts = ['#d98a5f', '#e7a977', '#c9755a', '#f0c08a', '#bf6f4c'];
    for (let r = 0; r < 5; r++) {
      const y = 104 + r * 126, on = r === (1 + k) % 5;
      c.fillStyle = on ? '#f6cdb8' : '#f3e7d8'; c.beginPath(); c.roundRect(30, y, 470, 104, 20); c.fill();
      if (on) { c.strokeStyle = '#b4664f'; c.lineWidth = 6; c.stroke(); }
      c.fillStyle = on ? '#b4664f' : shirts[r]; c.beginPath(); c.arc(86, y + 52, 30, 0, 7); c.fill();
      c.fillStyle = '#8f7a6a'; c.fillRect(140, y + 28, 250 + (r * 37 % 70), 16); c.fillStyle = '#c1ae9c'; c.fillRect(140, y + 60, 170 + (r * 53 % 110), 13);
    }
    c.fillStyle = '#f3e7d8'; c.beginPath(); c.roundRect(540, 104, 706, 630, 24); c.fill();
    c.strokeStyle = '#c1ae9c'; c.lineWidth = 4; c.beginPath(); c.moveTo(600, 150); c.lineTo(600, 670); c.lineTo(1200, 670); c.stroke();
    for (let j = 0; j < 3; j++) { c.strokeStyle = 'rgba(193,174,156,0.9)'; c.lineWidth = 5; c.beginPath(); for (let s = 0; s <= 6; s++) { const x = 620 + s * 94, y = 250 + j * 70 + Math.sin(s * 1.3 + j * 2) * 26; if (s) c.lineTo(x, y); else c.moveTo(x, y); } c.stroke(); }
    c.strokeStyle = '#b4664f'; c.lineWidth = 12; c.lineJoin = 'round'; c.beginPath(); const pts = [];
    for (let s = 0; s <= 6; s++) { const x = 620 + s * 94, y = 220 + s * 62 + Math.sin(s * 1.7) * 18; pts.push([x, y]); if (s) c.lineTo(x, y); else c.moveTo(x, y); } c.stroke();
    const q = pts[2 + k * 2]; c.fillStyle = '#b4664f'; c.beginPath(); c.arc(q[0], q[1], 22, 0, 7); c.fill(); c.fillStyle = '#fbf4ea'; c.beginPath(); c.arc(q[0], q[1], 9, 0, 7); c.fill();
  }));
  const cart = K.make('workstation_cart', { lit: true, screen: 'blank', yaw: 8, glow: 1.15 });
  const cp = [DX + 0.34, 0, Z0 + 2.0];
  const hd = new THREE.Vector3(DX - cp[0], 0, Z0 - cp[2]).normalize();
  cart.position.set(cp[0], 0, cp[2]); cart.rotation.y = Math.atan2(-hd.x, -hd.z) + 0.2;      /* its screen turned a little to the camera */
  TXT.add(R, cart); TXT.contact(R, cart);
  let screen = null; cart.traverse((m) => { if (m.userData && m.userData.screen) screen = m; });
  if (!screen) throw new Error('the cart has no screen to light');
  screen.material.map = screens[0]; screen.material.needsUpdate = true;
  const scrGlow = new THREE.PointLight(0xfff0dc, 0.5, 2.2, 2); { const s = cart.userData.screenAt(); scrGlow.position.set(s[0] + hd.x * -0.35, s[1] - 0.1, s[2] + hd.z * -0.35); } R.scene.add(scrGlow);

  TXT.weather(R, { grime: 0.03, height: 0.12, mottle: 0.02, skip: [sweep, slab].concat(panes) });

  /* ---- THE LABELS: one plain pill a door in two level rows on the first bulkhead, each on a leader to its own door head.
     A door's head shows from the edge of the door in front of it to its own frame's right edge. ---- */
  const vis = doors.map((d, i) => { const l = P([FL, HEAD, zOf(i)]), r = P([FR, HEAD, zOf(i)]); const from = i ? Math.max(l[0], P([FR, HEAD, zOf(i - 1)])[0]) : l[0]; return { l: l[0], r: r[0], from: from, y: (l[1] + r[1]) / 2 }; });
  const wOf = (el) => el.getBoundingClientRect().width, hOf = (el) => el.getBoundingClientRect().height;
  const half = Math.ceil(N / 2), rowOf = (i) => i < half ? 0 : 1;      /* the near doors' labels in the lower row, the far doors' above */
  const WIDE = [188, 282, 366, 366];
  pills.forEach((el, i) => { el.style.width = (WIDE[i] || 366) + 'px'; });
  const dropX = vis.map((v) => (Math.max(v.from, v.l) + v.r) / 2), left = [];
  /* lower row from the safe margin; upper row packed round the far doors' own heads */
  let x = 64; for (let i = 0; i < half; i++) { left[i] = x; x += wOf(pills[i]) + 12; }
  for (let i = half; i < N; i++) left[i] = i === half ? Math.round(vis[i].r - 8 - wOf(pills[i])) + 22 : left[i - 1] + wOf(pills[i - 1]) + 12;
  { const over = left[N - 1] + wOf(pills[N - 1]) - (CH.W - 64); if (over > 0) for (let i = half; i < N; i++) left[i] -= over; }
  const lowBottom = Math.round(vis[0].y - 12), lowH = Math.max.apply(null, pills.slice(0, half).map(hOf)), upBottom = lowBottom - lowH - 8;
  pills.forEach((el, i) => {
    const bottom = rowOf(i) === 0 ? lowBottom : upBottom, x0 = left[i], x1 = x0 + wOf(el);
    el.style.left = x0 + 'px'; el.style.top = Math.round(bottom - hOf(el)) + 'px';
    /* the leader leaves the pill's foot as near over the door head as the pill reaches, clear of the lower row */
    let lo = x0 + 20, hi = x1 - 20;
    if (rowOf(i) === 1) for (let j = 0; j < half; j++) { const a = left[j] - 12, b = left[j] + wOf(pills[j]) + 12; if (a < hi && b > lo) { if (dropX[i] > (a + b) / 2) lo = Math.max(lo, b); else hi = Math.min(hi, a); } }
    if (lo > hi) throw new Error('no clear drop from label ' + i + ' to its door');
    const tx = Math.min(vis[i].r - 6, Math.max(Math.max(vis[i].from, vis[i].l) + 6, Math.min(hi, Math.max(lo, dropX[i]))));
    const sx = Math.min(hi, Math.max(lo, tx)), k = (tx - vis[i].l) / (vis[i].r - vis[i].l);
    CH.leader(THREE, R, [Math.round(sx), bottom], [FL + (FR - FL) * k, HEAD, zOf(i)], 'door ' + (i + 1) + ' head');
  });
  if (document.querySelectorAll('#over polyline').length !== FIG.steps_before_clinic) throw new Error('leaders and steps disagree');

