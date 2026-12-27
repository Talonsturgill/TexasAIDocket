const COLS = 5;                 /* a row of the calendar is five years */
const T = 0.30, J = 0.024;      /* a 30 cm Saltillo tile, a wide sanded joint */
const PITCH = T + J;
const TILE_H = 0.021, GROUT_Y = 0.009;   /* the tile stands 12 mm proud of its grout */
const SUN = { az: 232, el: 29 };          /* late sun from the far left, over the garden wall */
const CAM = { az: 17, el: 38, D: 4.6, fov: 34 };
const AT = [606, 935];                     /* where the field centre lands on the page */
const WALL_Z = -3.3, WALL_H = 1.55;        /* a lime plaster garden wall beyond the far floor */
const rad = (d) => d * Math.PI / 180;

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  const keys = Object.keys(FIG).sort().join(',');
  if (keys !== 'abate_years,deal_years,grant_only_years') throw new Error('FIG must carry exactly deal_years, abate_years, grant_only_years: ' + keys);
  const YEARS = FIG.deal_years, ABATE = FIG.abate_years, GRANT = FIG.grant_only_years;
  if (![YEARS, ABATE, GRANT].every(Number.isInteger) || ABATE < 1 || GRANT < 1) throw new Error('bad year counts');
  if (ABATE + GRANT !== YEARS) throw new Error('abated years plus grant years differ from the deal: ' + ABATE + ' + ' + GRANT + ' vs ' + YEARS);
  const ROWS = Math.ceil(YEARS / COLS);

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "What SpaceX gets", counter: "05 / 09", src: "c4 c70 c15", fit: { min: 80, max: 100, maxLines: 2 } });
  const R = CH.stage(TXT, gl, W, { fov: CAM.fov, near: 0.1, far: 6000, fog: 0 });
  TXT.sky(R, W);
  const room = TXT.interior(R, { w: 18, d: 18, h: 3.4, floor: 'concrete', window: null, ceiling: false, wall: 0xe2b48a });
  const rng = CH.rng(20261205);
  const FW = COLS * PITCH + J, FD = ROWS * PITCH + J;
  const cellX = (c) => (c - (COLS - 1) / 2) * PITCH, cellZ = (r) => (r - (ROWS - 1) / 2) * PITCH;

  /* ---- THE GROUT BED: sanded grout under the whole patio ---- */
  const groutTex = (bump) => CH.canvasTex(THREE, 1024, 1024, (g, w, h) => {
    const r = CH.rng(bump ? 41 : 42); g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let n = 0; n < 90000; n++) { const s = 0.6 + r() * 2.2, k = r(); g.fillStyle = bump ? (k < .5 ? 'rgba(0,0,0,.35)' : 'rgba(255,255,255,.35)') : (k < .4 ? 'rgba(150,96,60,.22)' : k < .8 ? 'rgba(255,240,214,.25)' : 'rgba(110,70,44,.3)'); g.fillRect(r() * w, r() * h, s, s); }
  }, [16 / 0.4, 16 / 0.4]);
  const groutMat = new THREE.MeshStandardMaterial({ name: 'sanded-grout', color: 0xe6bf92, map: groutTex(false), bumpMap: groutTex(true), bumpScale: 1.5, roughness: 0.95 });
  groutMat.bumpMap.colorSpace = THREE.NoColorSpace; groutMat.userData.txSurface = false;
  const bedGeo = new THREE.PlaneGeometry(16, 16, 1, 1); bedGeo.rotateX(-Math.PI / 2);
  const bed = new THREE.Mesh(bedGeo, groutMat); bed.position.y = GROUT_Y; bed.receiveShadow = true; bed.userData.txBevel = false; bed.name = 'grout-bed'; room.add(bed);

  /* ---- THE OLD PATIO: unglazed Saltillo, every tile its own fired shade, running off every edge ---- */
  const mottle = (bump) => CH.canvasTex(THREE, 512, 512, (g, w, h) => {
    const r = CH.rng(bump ? 71 : 72); g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let n = 0; n < 26; n++) { const x = r() * w, y = r() * h, q = 30 + r() * 120, gr = g.createRadialGradient(x, y, 0, x, y, q);
      gr.addColorStop(0, bump ? 'rgba(0,0,0,.1)' : (r() < .35 ? 'rgba(90,40,20,.28)' : 'rgba(255,214,170,.22)')); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
    for (let n = 0; n < 30000; n++) { const k = r(); g.fillStyle = bump ? (k < .5 ? 'rgba(0,0,0,.3)' : 'rgba(255,255,255,.3)') : (k < .5 ? 'rgba(120,60,30,.14)' : 'rgba(255,236,210,.14)'); g.fillRect(r() * w, r() * h, 1.4, 1.4); }
    for (let n = 0; n < 50; n++) { g.fillStyle = bump ? 'rgba(0,0,0,.7)' : 'rgba(80,40,20,.4)'; g.beginPath(); g.arc(r() * w, r() * h, 0.8 + r() * 2.2, 0, 7); g.fill(); }
  });
  const oldMat = new THREE.MeshStandardMaterial({ name: 'saltillo-terracotta-unglazed', color: 0xffffff, map: mottle(false), bumpMap: mottle(true), bumpScale: 1.2, roughness: 0.86 });
  oldMat.bumpMap.colorSpace = THREE.NoColorSpace;
  const oldGeo = TXT.roundedBox(T - 0.003, TILE_H - 0.004, T - 0.003, 0.006, oldMat, { segments: 3 }).geometry;
  const fieldCell = (c, r) => c >= 0 && c < COLS && r >= 0 && r < ROWS;
  const stripCell = (c, r) => c === COLS && r >= 0;      /* the fresh mortar lane beside the new tiles */
  const cells = [];
  for (let r = -12; r <= 12; r++) for (let c = -12; c <= 16; c++) {
    if (fieldCell(c, r) || stripCell(c, r)) continue;
    if (cellZ(r) - T / 2 < WALL_Z + 0.22) continue;
    cells.push([c, r]);
  }
  const old = new THREE.InstancedMesh(oldGeo, oldMat, cells.length); old.name = 'old-saltillo-patio';
  { const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), base = new THREE.Color(0xd06a34), col = new THREE.Color();
    cells.forEach(([c, r], k) => {
      e.set((rng() - 0.5) * 0.012, (rng() - 0.5) * 0.04, (rng() - 0.5) * 0.012); q.setFromEuler(e);
      m.compose(new THREE.Vector3(cellX(c) + (rng() - 0.5) * 0.008, GROUT_Y - 0.004 + (TILE_H - 0.004) / 2 + (rng() - 0.5) * 0.002, cellZ(r) + (rng() - 0.5) * 0.008), q, new THREE.Vector3(1 + (rng() - 0.5) * 0.02, 1, 1 + (rng() - 0.5) * 0.02));
      old.setMatrixAt(k, m);
      col.copy(base).offsetHSL((rng() - 0.5) * 0.035, (rng() - 0.5) * 0.16, (rng() - 0.5) * 0.12); old.setColorAt(k, col);
    }); }
  old.castShadow = old.receiveShadow = true; old.userData.txBevel = false; room.add(old);

  /* ---- THE CRACKLE: one shared glaze bump, each tile reads its own corner of it ---- */
  const crackle = CH.canvasTex(THREE, 2048, 2048, (g, w, h) => {
    const r = CH.rng(77); g.fillStyle = '#8a8a8a'; g.fillRect(0, 0, w, h);
    for (let n = 0; n < 1400; n++) { let x = r() * w, y = r() * h, a = r() * 6.3; g.strokeStyle = 'rgba(40,40,40,' + (0.25 + r() * 0.4) + ')'; g.lineWidth = 0.8 + r() * 1.2; g.beginPath(); g.moveTo(x, y);
      const segs = 3 + Math.floor(r() * 6); for (let s = 0; s < segs; s++) { a += (r() - 0.5) * 1.3; const l = 12 + r() * 40; x += Math.cos(a) * l; y += Math.sin(a) * l; g.lineTo(x, y); } g.stroke(); }
    for (let n = 0; n < 900; n++) { g.fillStyle = 'rgba(20,20,20,.7)'; g.beginPath(); g.arc(r() * w, r() * h, 0.8 + r() * 1.6, 0, 7); g.fill(); }
    for (let n = 0; n < 60; n++) { const x = r() * w, y = r() * h, q = 40 + r() * 160, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, r() < .5 ? 'rgba(255,255,255,.12)' : 'rgba(0,0,0,.12)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
  });
  crackle.colorSpace = THREE.NoColorSpace;
  const glazeMat = new THREE.MeshPhysicalMaterial({ name: 'ceramic-glaze', color: 0xffffff, vertexColors: true, roughness: 0.14, clearcoat: 1, clearcoatRoughness: 0.03, bumpMap: crackle, bumpScale: 0.25, envMapIntensity: 1.25 });
  glazeMat.userData.txSurface = false;
  const clayMat = new THREE.MeshStandardMaterial({ name: 'terracotta-clay', color: 0xffffff, vertexColors: true, roughness: 0.88 });

  const COBALT = new THREE.Color(0x1d3bb0), TURQ = new THREE.Color(0x14b8b4), BREAK = new THREE.Color(0xb8642e), CLAY = new THREE.Color(0xd8743c);
  const glazeOf = (i) => (i < ABATE ? 'cobalt' : 'turquoise');

  function makeTile(i) {
    const g = new THREE.Group(); g.name = 'tile-year-' + (i + 1);
    const warp = [0, 1, 2, 3].map(() => (rng() - 0.5) * 0.0026);    /* a hand made tile never sits flat at its corners */
    const body = TXT.roundedBox(T - 0.002, TILE_H - 0.004, T - 0.002, 0.005, clayMat, { segments: 3 });
    const tint = CLAY.clone().offsetHSL((rng() - 0.5) * 0.03, (rng() - 0.5) * 0.1, (rng() - 0.5) * 0.08), cc = [];
    for (let k = 0; k < body.geometry.attributes.position.count; k++) cc.push(tint.r, tint.g, tint.b);
    body.geometry.setAttribute('color', new THREE.Float32BufferAttribute(cc, 3));
    body.position.y = (TILE_H - 0.004) / 2; body.castShadow = body.receiveShadow = true; g.add(body);
    /* the glaze: a pillow that rolls over the edges and breaks thin to brown there */
    const N = 44, gw = T - 0.004, geo = new THREE.PlaneGeometry(gw, gw, N, N); geo.rotateX(-Math.PI / 2);
    const P = geo.attributes.position, UV = geo.attributes.uv, C = [];
    const base = (glazeOf(i) === 'cobalt' ? COBALT : TURQ).clone().offsetHSL((rng() - 0.5) * 0.03, (rng() - 0.5) * 0.1, (rng() - 0.5) * 0.09);
    const deep = base.clone().multiplyScalar(0.62), c = new THREE.Color(), ou = rng(), ov = rng();
    const bumps = [0, 1, 2].map(() => [(rng() - 0.5) * 1.2, (rng() - 0.5) * 1.2, 0.3 + rng() * 0.4, (rng() - 0.5) * 0.0011]);
    for (let k = 0; k < P.count; k++) {
      const x = P.getX(k), z = P.getZ(k), u = x / (gw / 2), v = z / (gw / 2);
      const e = 1 - Math.pow(Math.pow(Math.abs(u), 7) + Math.pow(Math.abs(v), 7), 1 / 7);
      const ee = Math.max(0, e);
      const roll = Math.max(0, Math.min(1, ee / 0.2)), dome = 0.0038 * Math.pow(Math.sin(Math.PI / 2 * roll), 0.8) + 0.0016 * ee;
      const bil = ((1 - u) * (1 - v) * warp[0] + (1 + u) * (1 - v) * warp[1] + (1 + u) * (1 + v) * warp[2] + (1 - u) * (1 + v) * warp[3]) / 4;
      let y = TILE_H - 0.0035 + dome + bil * roll; bumps.forEach((b) => { y += b[3] * Math.exp(-((u - b[0]) ** 2 + (v - b[1]) ** 2) / (b[2] * b[2])) * roll; });
      P.setY(k, y);
      const thin = 1 - Math.min(1, ee / 0.1), pool = Math.max(0, Math.sin(Math.PI * Math.min(1, ee / 0.42))) * 0.35 + (Math.sin(u * 5.1 + ou * 9) * Math.sin(v * 4.3 + ov * 7)) * 0.08;
      c.copy(base).lerp(deep, Math.max(0, pool)).lerp(BREAK, thin * 0.85); C.push(c.r, c.g, c.b);
      UV.setXY(k, (UV.getX(k) * 0.24 + ou * 0.76), (UV.getY(k) * 0.24 + ov * 0.76));
    }
    geo.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); geo.computeVertexNormals();
    const glaze = new THREE.Mesh(geo, glazeMat); glaze.castShadow = glaze.receiveShadow = true; glaze.userData.txBevel = false; g.add(glaze);
    g.userData.glaze = glazeOf(i);
    return g;
  }

  const tiles = [];
  for (let i = 0; i < YEARS; i++) {
    const r = Math.floor(i / COLS), c0 = i % COLS, t = makeTile(i);
    t.position.set(cellX(c0) + (rng() - 0.5) * 0.006, GROUT_Y - 0.004, cellZ(r) + (rng() - 0.5) * 0.006);
    t.rotation.y = (rng() - 0.5) * 0.03; t.userData.year = i; room.add(t); tiles.push(t);
  }
  const counted = { cobalt: tiles.filter((t) => t.userData.glaze === 'cobalt').length, turquoise: tiles.filter((t) => t.userData.glaze === 'turquoise').length };
  if (counted.cobalt !== ABATE || counted.turquoise !== GRANT || tiles.length !== YEARS) throw new Error('tiles drawn disagree with FIG: ' + JSON.stringify(counted));

  /* ---- THE FRESH MORTAR LANE, combed with the trowel's notches, running past the field toward the camera ---- */
  const MW = T + 0.004, MZ0 = cellZ(0) - T / 2, MZ1 = 4.2, ML = MZ1 - MZ0, MX = cellX(COLS);
  const mg = new THREE.PlaneGeometry(MW, ML, 220, 900); mg.rotateX(-Math.PI / 2);
  { const P = mg.attributes.position;
    for (let k = 0; k < P.count; k++) { const x = P.getX(k), z = P.getZ(k), ph = (((x + 0.3 + 0.012 * Math.sin(z * 5.2) + 0.005 * Math.sin(z * 13 + 1)) / 0.012) % 1 + 1) % 1, tri = 1 - Math.abs(ph * 2 - 1);
      const ex = Math.min(1, (MW / 2 - Math.abs(x) - 0.012 * (Math.sin(z * 23) * .5 + .5)) / 0.02), ez = Math.min(1, (ML / 2 - Math.abs(z)) / 0.03);
      const swirl = Math.sin(z * 9 + x * 3) * 0.0012; P.setY(k, 0.004 + Math.max(0, Math.min(ex, ez)) * (0.006 + 0.0065 * tri + swirl)); } }
  mg.computeVertexNormals();
  const mortarMat = new THREE.MeshPhysicalMaterial({ name: 'wet-mortar-thinset', color: 0xb9a08a, roughness: 0.5, clearcoat: 0.25, clearcoatRoughness: 0.5 });
  mortarMat.userData.txSurface = false;
  const mortar = new THREE.Mesh(mg, mortarMat); mortar.position.set(MX, 0, MZ0 + ML / 2); mortar.receiveShadow = mortar.castShadow = true; mortar.userData.txBevel = false; mortar.name = 'fresh-mortar-lane'; room.add(mortar);

  /* ---- THE TROWEL: a notched steel blade, an aluminium mount, a wooden handle, resting on the lane ---- */
  const trowel = new THREE.Group(); trowel.name = 'notched-trowel';
  { const L = 0.28, B = 0.115, nt = 0.006, S = new THREE.Shape(); S.moveTo(-L / 2, -B / 2);
    for (let x = -L / 2; x < L / 2 - 1e-6; x += nt * 2) { S.lineTo(x, -B / 2); S.lineTo(x + nt, -B / 2 + nt); S.lineTo(x + nt * 2, -B / 2); }
    S.lineTo(L / 2, B / 2);
    for (let x = L / 2; x > -L / 2 + 1e-6; x -= nt * 2) { S.lineTo(x, B / 2); S.lineTo(x - nt, B / 2 - nt); S.lineTo(x - nt * 2, B / 2); }
    S.closePath();
    { const pts = S.getPoints(), clean = pts.filter((q, k) => k === 0 || q.distanceTo(pts[k - 1]) > 1e-6); if (clean.length > 1 && clean[0].distanceTo(clean[clean.length - 1]) < 1e-6) clean.pop(); S.curves = []; S.setFromPoints(clean); S.closePath(); }
    const bg = new THREE.ExtrudeGeometry(S, { depth: 0.0022, bevelEnabled: true, bevelThickness: 0.0004, bevelSize: 0.0004, bevelSegments: 1 }); bg.rotateX(-Math.PI / 2);
    const steel = new THREE.MeshStandardMaterial({ name: 'brushed-steel-blade', color: 0x5d6b82, metalness: 0.9, roughness: 0.5 });
    const blade = new THREE.Mesh(bg, steel); trowel.add(blade);
    const smear = new THREE.Mesh(new THREE.CircleGeometry(0.05, 28), mortarMat); smear.rotation.x = -Math.PI / 2; smear.scale.set(1.6, 0.8, 1); smear.position.set(0.06, 0.0028, 0.01); trowel.add(smear);
    const alu = new THREE.MeshStandardMaterial({ name: 'cast-aluminium-mount', color: 0xb8bcc4, metalness: 0.85, roughness: 0.42 });
    const rib = TXT.roundedBox(0.2, 0.006, 0.012, 0.002, alu); rib.position.y = 0.005; trowel.add(rib);
    [-0.07, 0.07].forEach((x) => { const post = TXT.roundedBox(0.014, 0.034, 0.012, 0.003, alu); post.position.set(x, 0.02, 0); trowel.add(post); });
    const wood = new THREE.MeshStandardMaterial({ name: 'oiled-wood-handle', color: 0xa8541f, roughness: 0.5 });
    const hp = [[0, -0.068], [0.011, -0.066], [0.016, -0.05], [0.0175, 0], [0.016, 0.05], [0.012, 0.066], [0, 0.069]].map((p) => new THREE.Vector2(p[0], p[1]));
    const handle = new THREE.Mesh(new THREE.LatheGeometry(hp, 40), wood); handle.rotation.z = Math.PI / 2; handle.position.y = 0.05; trowel.add(handle);
  }
  trowel.position.set(MX + 0.01, 0.017, cellZ(ROWS) + 0.05); trowel.rotation.set(0, Math.PI / 2 - 0.35, 0.03); room.add(trowel);
  trowel.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });

  /* ---- THE GARDEN WALL: lime plaster on a plinth, a tile coping; it and its shade hold the type ---- */
  const wallMat = new THREE.MeshStandardMaterial({ name: 'lime-plaster-wall', color: 0xf0a888, roughness: 0.92 });
  const plinthMat = new THREE.MeshStandardMaterial({ name: 'lime-plaster-plinth', color: 0xc9785a, roughness: 0.9 });
  const wall = new THREE.Group(); wall.name = 'garden-wall';
  const ww = TXT.roundedBox(16, WALL_H, 0.32, 0.03, wallMat, { segments: 3 }); ww.position.set(0, WALL_H / 2, 0); wall.add(ww);
  const pl = TXT.roundedBox(16, 0.2, 0.37, 0.025, plinthMat, { segments: 3 }); pl.position.set(0, 0.1, 0.01); wall.add(pl);
  const cop = TXT.roundedBox(16, 0.05, 0.42, 0.015, oldMat, { segments: 2 }); cop.position.set(0, WALL_H + 0.025, 0); wall.add(cop);
  wall.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  wall.position.set(0, 0, WALL_Z); room.add(wall);

  /* ---- THE LIGHT: one cast, the sun's ---- */
  TXT.deckRig(R, CH.rigSpec(W, 11, 4096), Object.assign(CH.rigOpts([0.6, 0, -0.8], { distance: 30, shadowFar: 70 }), { light: SUN }));
  CH.unacne(R, 0.006);
  { const ds = []; R.scene.traverse((l) => { if (l.isLight && l.castShadow) ds.push(l); }); ds.sort((a, b) => b.intensity - a.intensity); ds.slice(1).forEach((l) => { l.castShadow = false; });
    console.log('casting lights', ds.map((l) => l.type + ':' + l.intensity.toFixed(2)).join(' ')); }

  /* ---- THE CAMERA: low raked three quarter, perspective, field centre pinned at AT ---- */
  const caz = rad(CAM.az), cel = rad(CAM.el);
  const from = [CAM.D * Math.sin(caz) * Math.cos(cel), CAM.D * Math.sin(cel), CAM.D * Math.cos(caz) * Math.cos(cel)];
  CH.aim(THREE, R, TXT, from, [0, 0.02, 0], AT[0], AT[1], CAM.fov);
  const Pj = (p) => CH.project(THREE, R, p);

  /* ---- THE LABELS: beside the first tile of each run ---- */
  const place = (id, t) => { const el = document.getElementById(id), b = el.getBoundingClientRect(), p = Pj([t.position.x - T / 2 - 0.02, TILE_H, t.position.z]);
    el.style.left = Math.round(Math.max(72, p[0] - 16 - b.width)) + 'px'; el.style.top = Math.round(p[1] - b.height / 2) + 'px'; return el.getBoundingClientRect(); };
  const la = place('lab-abate', tiles[0]), lg = place('lab-grant', tiles[ABATE]);
  const ys = tiles.map((t) => Pj([t.position.x, TILE_H, t.position.z])[1]), wb = Pj([0, 0, WALL_Z + 0.2]);
  const dekB = document.getElementById('dek').getBoundingClientRect();
  console.log('field y', Math.min(...ys).toFixed(0), Math.max(...ys).toFixed(0), 'wall base y', wb[1].toFixed(0), 'dek bottom', dekB.bottom.toFixed(0), 'labels', JSON.stringify([la.left, la.top, la.right, lg.left, lg.top, lg.right].map(Math.round)));
