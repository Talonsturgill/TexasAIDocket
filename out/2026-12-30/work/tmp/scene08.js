  /* ---- THE FIREBOX, seen from far back across the floor at a raking three quarter (a long lens, near axonometric),
   *      so the whole coil sits in frame: the tube wall is the plane x = XW, the tubes run along z from Z0 (near, frame right)
   *      to Z1 (far, frame left). Brick behind the coil, ceramic fibre above it where the type sits. ---- */
  const XW = 3.0, ZE = -12.9, HC = 16;
  const RT = 0.062, XT = XW - 0.28, PITCH = 0.2, Y0 = 1.9, Z0 = 0.0, Z1 = -12.0, YB = 8.25;   /* tube radius, centres off the wall, pitch, lowest tube, run ends, top of the brick */
  const FOV = 28, FROM = [-21, 3.6, 12.4], LOOK = [XT, 7.0, -5.6];
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.5, far: 200, fog: 0 });
  TXT.frame(R, { fov: FOV, from: FROM, look: LOOK });
  const room = TXT.interior(R, { w: XW * 2, d: -ZE * 2, h: HC, ceiling: true, window: null, floor: 'concrete', wall: 0xf0dcbc, light: 0.4 });
  room.clear();

  /* ---- REFRACTORY BRICK: pale firebrick, tan mortar, soot toward the top ---- */
  const brickPaint = (bump, seed, soot) => (g, w, h) => {
    const r = CH.rng(seed), rows = 16, cols = 4, bh = h / rows, bw = w / cols;
    g.fillStyle = bump ? '#5a5a5a' : '#c9a98a'; g.fillRect(0, 0, w, h);
    for (let j = 0; j < rows; j++) for (let i = -1; i < cols; i++) {
      const x = (i + (j % 2 ? 0.5 : 0)) * bw, y = j * bh, m = bw * 0.035;
      const v = r();
      if (bump) { g.fillStyle = 'rgb(' + (190 + v * 40 | 0) + ',' + (190 + v * 40 | 0) + ',' + (190 + v * 40 | 0) + ')'; }
      else { const l = 0.88 + 0.12 * v; g.fillStyle = 'rgb(' + (250 * l | 0) + ',' + (232 * l | 0) + ',' + (204 * l | 0) + ')'; }
      g.beginPath(); g.roundRect(x + m, y + m, bw - 2 * m, bh - 2 * m, m * 1.4); g.fill();
      for (let q = 0; q < 60; q++) { g.fillStyle = bump ? 'rgba(0,0,0,.25)' : 'rgba(170,120,90,.18)'; g.fillRect(x + m + r() * (bw - 2 * m), y + m + r() * (bh - 2 * m), 2 + r() * 3, 1.5 + r() * 2); }
      if (!bump && r() < 0.2) { g.fillStyle = 'rgba(214,150,96,.24)'; g.fillRect(x + m, y + m, bw - 2 * m, bh - 2 * m); }
    }
    if (!bump && soot) { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(90,60,70,' + soot + ')'); gr.addColorStop(1, 'rgba(90,60,70,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h * 0.6); }
  };
  const BW = 4 * 0.23, BH = 16 * 0.076;
  const brickMat = (name, wdt, hgt, seed, soot) => {
    const map = CH.canvasTex(THREE, 512, 512, brickPaint(false, seed, soot), [wdt / BW, hgt / BH]);
    const bump = CH.canvasTex(THREE, 512, 512, brickPaint(true, seed, 0), [wdt / BW, hgt / BH]); bump.colorSpace = THREE.NoColorSpace;
    const m = new THREE.MeshStandardMaterial({ name, color: 0xe2c6a8, map, bumpMap: bump, bumpScale: 2.2, roughness: 0.9 });
    m.userData.txSurface = 'concrete'; return m;
  };
  /* CERAMIC FIBRE MODULES: soft folded blanket blocks, 0.3 m square, laid in parquet */
  const fibrePaint = (bump, seed) => (g, w, h) => {
    const r = CH.rng(seed), n = 4, s = w / n;
    g.fillStyle = bump ? '#707070' : '#d8c4a8'; g.fillRect(0, 0, w, h);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const x = i * s, y = j * s, v = r(), horiz = (i + j) % 2 === 0;
      const gr = horiz ? g.createLinearGradient(x, y, x, y + s) : g.createLinearGradient(x, y, x + s, y);
      if (bump) { gr.addColorStop(0, '#8a8a8a'); gr.addColorStop(0.5, '#c4c4c4'); gr.addColorStop(1, '#8a8a8a'); }
      else { const l = 0.94 + 0.06 * v; const c = (a) => 'rgb(' + (246 * l * a | 0) + ',' + (232 * l * a | 0) + ',' + (206 * l * a | 0) + ')'; gr.addColorStop(0, c(0.95)); gr.addColorStop(0.5, c(1)); gr.addColorStop(1, c(0.95)); }
      g.fillStyle = gr; g.beginPath(); g.roundRect(x + 2, y + 2, s - 4, s - 4, 10); g.fill();
      g.strokeStyle = bump ? 'rgba(0,0,0,.10)' : 'rgba(150,110,80,.05)'; g.lineWidth = 2;
      for (let f = 1; f < 8; f++) { g.beginPath(); if (horiz) { g.moveTo(x + 6, y + f * s / 8); g.lineTo(x + s - 6, y + f * s / 8); } else { g.moveTo(x + f * s / 8, y + 6); g.lineTo(x + f * s / 8, y + s - 6); } g.stroke(); }
    }
    for (let q = 0; q < 5000; q++) { g.fillStyle = bump ? (r() < 0.5 ? 'rgba(0,0,0,.12)' : 'rgba(255,255,255,.12)') : 'rgba(160,110,80,.05)'; g.fillRect(r() * w, r() * h, 1.5, 1.5); }
  };
  const fibreMat = (name, wdt, hgt, seed) => {
    const M = 1.2, map = CH.canvasTex(THREE, 512, 512, fibrePaint(false, seed), [wdt / M, hgt / M]);
    const bump = CH.canvasTex(THREE, 512, 512, fibrePaint(true, seed), [wdt / M, hgt / M]); bump.colorSpace = THREE.NoColorSpace;
    const m = new THREE.MeshStandardMaterial({ name, color: 0xf2e4d0, map, bumpMap: bump, bumpScale: 1.6, roughness: 0.97 }); m.userData.txSurface = 'fabric'; return m;
  };
  const wallMesh = (w, h, mat, pos, rotY, rotX) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); m.position.set(pos[0], pos[1], pos[2]); m.rotation.set(rotX || 0, rotY || 0, 0, 'YXZ'); m.receiveShadow = true; m.userData.txBevel = false; room.add(m); return m; };
  const ZN = 16, LEN = ZN - ZE;
  { const cw = brickMat('firebrick-coil-wall', LEN, YB, 11, 0.18); cw.color.set(0xc49a86); wallMesh(LEN, YB, cw, [XW, YB / 2, ZE + LEN / 2], -Math.PI / 2); }
  wallMesh(LEN, HC - YB, fibreMat('ceramic-fibre-upper-wall', LEN, HC - YB, 23), [XW, (HC + YB) / 2, ZE + LEN / 2], -Math.PI / 2);
  const EW = 16;
  { const em = brickMat('firebrick-end-wall', EW, YB, 37, 0.18); em.color.set(0xc49a86); wallMesh(EW, YB, em, [XW - EW / 2, YB / 2, ZE], 0); }
  wallMesh(EW, HC - YB, fibreMat('ceramic-fibre-end-wall', EW, HC - YB, 41), [XW - EW / 2, (HC + YB) / 2, ZE], 0);
  { const fm = brickMat('refractory-floor-tile', 40, LEN, 53, 0); fm.color.set(0xeec6a0); wallMesh(40, LEN, fm, [XW - 20, 0.005, ZE + LEN / 2], 0, -Math.PI / 2); }
  /* a cast refractory corbel where the brick meets the fibre lining, running the length of the wall */
  const corbelMat = new THREE.MeshStandardMaterial({ name: 'cast-refractory-corbel', color: 0xe8cdb0, roughness: 0.85 }); corbelMat.userData.txSurface = 'concrete';
  { const c = TXT.roundedBox(0.26, 0.2, LEN, 0.05, corbelMat); c.position.set(XW - 0.13, YB, ZE + LEN / 2); TXT.add(R, c); }

  /* ---- THE COIL: NT tubes, one per day, day 1 at the top, the last days at the bottom nearest the fire ---- */
  const scalePaint = (bump) => (g, w, h) => {
    const r = CH.rng(71);
    g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 1400; i++) { const x = r() * w, y = r() * h, s = 3 + r() * 16;
      g.fillStyle = bump ? (r() < 0.5 ? 'rgba(0,0,0,.35)' : 'rgba(255,255,255,.35)') : (r() < 0.55 ? 'rgba(90,30,30,.16)' : 'rgba(255,200,160,.10)');
      g.beginPath(); g.ellipse(x, y, s, s * (0.4 + r() * 0.5), r() * 3, 0, 7); g.fill(); }
    for (let i = 0; i < 8000; i++) { g.fillStyle = bump ? 'rgba(0,0,0,.25)' : 'rgba(70,25,25,.12)'; g.fillRect(r() * w, r() * h, 1.5, 1.5); }
  };
  const scaleMap = CH.canvasTex(THREE, 1024, 256, scalePaint(false), [1, 18]);
  const scaleBump = CH.canvasTex(THREE, 1024, 256, scalePaint(true), [1, 18]); scaleBump.colorSpace = THREE.NoColorSpace;
  const tubeMat = new THREE.MeshPhysicalMaterial({ name: 'cast-steel-heater-tube-oxide', color: 0xb8462e, map: scaleMap, bumpMap: scaleBump, bumpScale: 1.1, roughness: 0.4, metalness: 0.55, clearcoat: 0.2, clearcoatRoughness: 0.45 });
  const bendMat = new THREE.MeshPhysicalMaterial({ name: 'cast-steel-return-bend', color: 0xf0b080, emissive: 0xff6a1c, emissiveIntensity: 0.32, map: scaleMap, bumpMap: scaleBump, bumpScale: 0.9, roughness: 0.32, metalness: 0.65 });
  const weldMat = new THREE.MeshPhysicalMaterial({ name: 'brushed-steel-weld-bead', color: 0xe6b490, roughness: 0.3, metalness: 0.8 });

  const coil = new THREE.Group(); coil.name = 'heater-coil'; TXT.add(R, coil);
  const L = Z0 - Z1, yOf = (k) => Y0 + (NT - 1 - k) * PITCH;
  const tubes = [], crusts = [];
  const tubeGeo = new THREE.CylinderGeometry(RT, RT, L, 40, 1, true); tubeGeo.rotateX(Math.PI / 2);
  /* the coke crust: cracked plates of coke, a cell pattern around and along the tube, each plate its own thickness, heavier on top */
  const crustGeo = (k) => {
    const grow = (k - C0 + 1) / (NT - C0), rnd = CH.rng(300 + k);
    const sg = new THREE.CylinderGeometry(1, 1, L - 0.06, 72, 720, true); sg.rotateX(Math.PI / 2);
    const P = sg.attributes.position, col = new Float32Array(P.count * 3);
    const nU = 7, cu = 2 * Math.PI / nU, cv = 0.085;
    const hsh = (i, j, q) => { let h = (i * 374761393 + j * 668265263 + q * 2147483647 + k * 1442695041) >>> 0; h = Math.imul(h ^ (h >>> 13), 1274126177) >>> 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
    for (let n = 0; n < P.count; n++) {
      const x = P.getX(n), y = P.getY(n), z = P.getZ(n), a = Math.atan2(y, x), u = (a + Math.PI) / cu, v = z / cv;
      const iu = Math.floor(u), iv = Math.floor(v);
      let d1 = 9, d2 = 9, hc = 0, sc = 0;
      for (let di = -1; di <= 1; di++) for (let dj = -1; dj <= 1; dj++) {
        const ci = iu + di, cj = iv + dj, wi = ((ci % nU) + nU) % nU;
        const px = ci + 0.15 + 0.7 * hsh(wi, cj, 1), py = cj + 0.15 + 0.7 * hsh(wi, cj, 2);
        const du = (u - px) * cu * RT * 1.3, dv = (v - py) * cv, d = Math.sqrt(du * du + dv * dv);
        if (d < d1) { d2 = d1; d1 = d; hc = hsh(wi, cj, 3); sc = hsh(wi, cj, 4); } else if (d < d2) d2 = d;
      }
      const edge = Math.min(1, (d2 - d1) / 0.014), crack = 1 - edge * edge * (3 - 2 * edge);
      const top = 0.5 + 0.5 * Math.max(0, Math.sin(a)), dome = Math.min(1, (d2 - d1) / 0.05);
      const th = (0.010 + 0.016 * grow) * top * (0.55 + 0.45 * hc) * (0.75 + 0.25 * dome) * (1 - 0.8 * crack);
      const rr = RT + 0.004 + th + 0.0015 * Math.sin(z * 61 + a * 9 + k);
      P.setXYZ(n, x * rr, y * rr, z);
      const l = (0.10 + 0.07 * sc + 0.05 * dome) * (1 - 0.65 * crack);
      col[n * 3] = l * 1.05; col[n * 3 + 1] = l * 0.86; col[n * 3 + 2] = l * 1.18;
    }
    sg.setAttribute('color', new THREE.BufferAttribute(col, 3)); sg.computeVertexNormals(); return sg;
  };
  const crustMat = new THREE.MeshPhysicalMaterial({ name: 'petroleum-coke-crust', color: 0xffffff, vertexColors: true, roughness: 0.3, metalness: 0.15, clearcoat: 0.6, clearcoatRoughness: 0.25 });
  crustMat.userData.txSurface = 'concrete';
  for (let k = 0; k < NT; k++) {
    const t = new THREE.Mesh(tubeGeo, tubeMat); t.position.set(XT, yOf(k), (Z0 + Z1) / 2); t.name = 'tube-day-' + (k + 1); t.userData.txBevel = false;
    coil.add(t); tubes.push(t);
    if (k >= C0) { const s = new THREE.Mesh(crustGeo(k), crustMat); s.position.copy(t.position); s.name = 'coke-crust-day-' + (k + 1); s.userData.txBevel = false; coil.add(s); crusts.push(s); }
  }
  /* girth welds every 2 m along each tube, a proud bead */
  { const wg = new THREE.TorusGeometry(RT + 0.002, 0.009, 10, 40), wz = []; for (let z = Z0 - 1.0; z > Z1 + 0.5; z -= 2.0) wz.push(z);
    const W8 = new THREE.InstancedMesh(wg, weldMat, NT * wz.length), M4 = new THREE.Matrix4(); let i = 0;
    for (let k = 0; k < NT; k++) wz.forEach((z) => { M4.makeTranslation(XT, yOf(k), z); W8.setMatrixAt(i++, M4); });
    W8.userData.txBevel = false; coil.add(W8); }
  /* U bends, hot cast returns: tube k to k+1 at the far end when k is even, at the near end when k is odd */
  const bends = [];
  for (let k = 0; k < NT - 1; k++) {
    const far = k % 2 === 0, hold = new THREE.Group();
    const m = new THREE.Mesh(new THREE.TorusGeometry(PITCH / 2, RT * 1.08, 20, 40, Math.PI), bendMat); m.rotation.z = -Math.PI / 2; m.userData.txBevel = false; hold.add(m);
    [k, k + 1].forEach((kk) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(RT * 1.22, RT * 1.22, 0.06, 32), weldMat); c.rotation.x = Math.PI / 2; c.position.set(XT, yOf(kk), far ? Z1 : Z0); coil.add(c); });
    hold.position.set(XT, yOf(k + 1) + PITCH / 2, far ? Z1 : Z0); hold.rotation.y = far ? Math.PI / 2 : -Math.PI / 2; hold.name = 'return-bend-' + (k + 1);
    coil.add(hold); bends.push(hold);
  }
  /* tube guides: a cast alloy ladder every 2.4 m, a hooked arm under each tube, its brackets bolted into the brick */
  const guideMat = new THREE.MeshStandardMaterial({ name: 'cast-alloy-tube-guide', color: 0x8a6e66, roughness: 0.55, metalness: 0.7 });
  const armGeo = TXT.roundedBox(0.3, 0.03, 0.07, 0.012, guideMat).geometry, armList = [];
  const boltGeo = new THREE.CylinderGeometry(0.022, 0.022, 0.04, 12); boltGeo.rotateZ(Math.PI / 2);
  for (let z = Z0 - 1.2; z > Z1 + 0.6; z -= 2.4) {
    const hgt = yOf(0) - Y0 + 0.7, bar = TXT.roundedBox(0.06, hgt, 0.11, 0.02, guideMat); bar.position.set(XW - 0.05, (Y0 + yOf(0)) / 2, z); coil.add(bar);
    [Y0 - 0.25, yOf(0) + 0.25].forEach((y) => { const pl = TXT.roundedBox(0.04, 0.22, 0.3, 0.015, guideMat); pl.position.set(XW - 0.02, y, z); coil.add(pl);
      [-0.1, 0.1].forEach((dz) => { const b = new THREE.Mesh(boltGeo, weldMat); b.position.set(XW - 0.05, y, z + dz); coil.add(b); }); });
    for (let k = 0; k < NT; k++) armList.push([XW - 0.17, yOf(k) - RT - 0.018, z]);
  }
  { const arms = new THREE.InstancedMesh(armGeo, guideMat, armList.length), M4 = new THREE.Matrix4();
    armList.forEach((p, i) => { M4.makeTranslation(p[0], p[1], p[2]); arms.setMatrixAt(i, M4); }); coil.add(arms); }
  coil.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });

  /* ---- THE COUNT, checked ---- */
  if (tubes.length !== NT) throw new Error('drew ' + tubes.length + ' tubes for a ' + NT + ' day cycle');
  if (crusts.length !== NT - C0 || crusts[0].name !== 'coke-crust-day-' + FIG.cycle_lo) throw new Error('coke crust on ' + crusts.length + ' tubes, from ' + (crusts[0] && crusts[0].name) + '; the figures say from day ' + FIG.cycle_lo);
  if (tubes[C0 - 1].name !== 'tube-day-' + (FIG.cycle_lo - 1) || crusts.some((c) => c.name === tubes[C0 - 1].name.replace('tube', 'coke-crust'))) throw new Error('the tube above the crust must be clean');
  if (bends.length !== NT - 1) throw new Error('bends ' + bends.length);

  /* ---- THE BURNERS: refractory burner tiles in the floor below the coil, each with a blue root and shaped tongues of flame ---- */
  const tileMat = new THREE.MeshStandardMaterial({ name: 'cast-refractory-burner-tile', color: 0xf0c49a, roughness: 0.82 }); tileMat.userData.txSurface = 'concrete';
  const throatMat = new THREE.MeshStandardMaterial({ name: 'burner-throat-glow', color: 0x803018, emissive: 0xff6a20, emissiveIntensity: 1.4, roughness: 0.6 }); throatMat.userData.txSurface = false;
  const tipMat = new THREE.MeshStandardMaterial({ name: 'cast-steel-burner-tip', color: 0x9a7a6a, roughness: 0.4, metalness: 0.8 });
  const flameLobe = (h, rad, color, op, seed) => {
    const pts = []; for (let i = 0; i <= 28; i++) { const t = i / 28; pts.push(new THREE.Vector2(rad * Math.sin(Math.PI * Math.pow(t, 0.42)) * Math.pow(1 - t, 0.7) * (1 + 0.12 * Math.sin(t * 9 + seed)), h * t)); }
    const mat = new THREE.ShaderMaterial({ name: 'burner-flame', transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
      uniforms: { uCol: { value: new THREE.Color(color) }, uOp: { value: op }, uH: { value: h }, uT: { value: 0 }, uS: { value: seed } },
      vertexShader: 'varying vec3 vN; varying vec3 vV; varying float vF; varying float vA; uniform float uH; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); vF = position.y / uH; vA = atan(position.z, position.x); gl_Position = projectionMatrix * mv; }',
      fragmentShader: 'uniform vec3 uCol; uniform float uOp, uT, uS; varying vec3 vN; varying vec3 vV; varying float vF; varying float vA; void main(){ float fr = pow(abs(dot(normalize(vN), vV)), 1.4); float band = 0.7 + 0.3 * sin(vF * 15.0 - uT * 11.0 + sin(vA * 3.0 + uS) * 2.0); float a = uOp * fr * band * (1.0 - smoothstep(0.45, 1.0, vF)) * smoothstep(0.0, 0.05, vF); gl_FragColor = vec4(uCol * a, a); }' });
    const m = new THREE.Mesh(new THREE.LatheGeometry(pts, 40), mat);
    m.material.userData.txSurface = false; m.userData.txBevel = false; m.castShadow = false; m.receiveShadow = false; m.userData.noCast = true; return m;
  };
  const flames = [], fires = [];
  const BX = 1.75, BZ = []; for (let z = Z0 - 1.0; z > Z1; z -= 2.0) BZ.push(z);
  BZ.forEach((z, i) => {
    const tile = TXT.roundedBox(0.78, 0.12, 0.78, 0.04, tileMat); tile.position.set(BX, 0.04, z); tile.castShadow = false; tile.receiveShadow = true; R.scene.add(tile);
    const q = TXT.lathe([[0.12, 0.1], [0.14, 0.1], [0.2, 0.13], [0.3, 0.13], [0.33, 0.1]], tileMat, { segments: 56 }); q.position.set(BX, 0, z); q.receiveShadow = true; R.scene.add(q);
    const th = new THREE.Mesh(new THREE.CircleGeometry(0.13, 40), throatMat); th.rotation.x = -Math.PI / 2; th.position.set(BX, 0.105, z); th.userData.txBevel = false; R.scene.add(th);
    const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.06, 24), tipMat); tip.position.set(BX, 0.12, z); R.scene.add(tip);
    const f = new THREE.Group(); f.position.set(BX, 0.12, z); f.name = 'flame-' + i;
    const hh = 1.15 + 0.15 * Math.sin(i * 2.1);
    f.add(flameLobe(0.32, 0.17, 0x2a9cff, 0.95, i + 9));   /* the blue root of a gas flame */
    [[-0.16, 0.06], [0.0, 0.0], [0.15, -0.05]].forEach(([lean, off], j) => {
      const tg = new THREE.Group(); tg.position.set(0.06 * Math.sign(lean), 0.02, off); tg.rotation.set(0.12 * (j - 1), 0, lean - 0.1);
      const s = j === 1 ? 1 : 0.72 + 0.1 * Math.sin(i + j);
      tg.add(flameLobe(hh * s, 0.24, 0xff4a14, 0.85, i + j)); tg.add(flameLobe(hh * s * 0.72, 0.16, 0xff8a26, 0.8, i + j + 3)); tg.add(flameLobe(hh * s * 0.4, 0.09, 0xffcc66, 0.75, i + j + 6));
      f.add(tg);
    });
    R.scene.add(f); flames.push(f);
    const pl = new THREE.PointLight(0xff8a3c, 2.2, 7, 1.6); pl.position.set(BX, 0.9, z); pl.name = 'firelight-' + i; R.scene.add(pl); fires.push(pl);
  });
  /* the fire's shadow light, low in the burner row and thrown up the coil wall, so every tube and guide casts on the brick */
  const sp = new THREE.SpotLight(0xffa458, 34, 24, 1.25, 0.85, 1.2); sp.position.set(0.2, 0.5, -6); sp.target.position.set(XW, 4.6, -6);
  sp.castShadow = true; sp.shadow.mapSize.set(2048, 2048); sp.shadow.bias = -0.0004; sp.shadow.normalBias = 0.012; sp.shadow.camera.near = 0.5; sp.shadow.camera.far = 24;
  R.scene.add(sp); R.scene.add(sp.target);
  /* the cool key: turquoise light from the high left, the deck's second colour, on the tube tops and the lining above the coil */
  const cool = new THREE.DirectionalLight(0x9cf2e4, 1.3); cool.position.set(-14, 20, 9); cool.target.position.set(XW, 6, -6);
  cool.castShadow = true; cool.shadow.mapSize.set(2048, 2048); const sc = cool.shadow.camera; sc.left = -11; sc.right = 11; sc.top = 11; sc.bottom = -11; sc.near = 1; sc.far = 60; cool.shadow.bias = -0.0005; cool.shadow.normalBias = 0.02;
  R.scene.add(cool); R.scene.add(cool.target);
  const hemi = new THREE.HemisphereLight(0x3fb8b4, 0xd06a40, 0.5); R.scene.add(hemi);
  /* an environment in the frame's colours: cobalt overhead, turquoise at the horizon, firelight below */
  { const env = new THREE.Scene(); const dome = new THREE.Mesh(new THREE.SphereGeometry(30, 48, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false,
      vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
      fragmentShader: 'varying vec3 vP; void main(){ float y = vP.y; vec3 hi = vec3(0.14,0.42,0.86), mid = vec3(0.30,0.82,0.76), lo = vec3(1.0,0.56,0.28); vec3 c = y > 0.0 ? mix(mid, hi, smoothstep(0.05,0.8,y)) : mix(mid, lo, smoothstep(0.0,-0.35,y)); gl_FragColor = vec4(c*1.25, 1.0); }' }));
    env.add(dome); const pm = new THREE.PMREMGenerator(R.renderer); R.scene.environment = pm.fromScene(env, 0.02).texture; pm.dispose(); R.scene.environmentIntensity = 0.42; }
  R.scene.background = new THREE.Color(0x2f8fa0);

  /* ---- THE SCORE LAMPS, the same as frame 7, in a cast enamel housing set into the lining above the near end of the coil ---- */
  const LW = 1.7, lampFix = new THREE.Group(); lampFix.name = 'score-lamp-fixture';
  const lamps = K.make('score_lamps', { right: FIG.score_right, of: FIG.score_of, w: LW });
  const LS = LW / FIG.score_of, LH = LS * 1.15;
  const enamel = new THREE.MeshPhysicalMaterial({ name: 'cast-iron-enamel-housing', color: 0x1f9e90, roughness: 0.36, metalness: 0.2, clearcoat: 0.6, clearcoatRoughness: 0.3 }); enamel.userData.txSurface = 'paint';
  { const hz = TXT.roundedBox(LW + 0.34, LH + 0.3, 0.16, 0.06, enamel); hz.position.set(0, LH / 2, 0.02); lampFix.add(hz);
    const lip = TXT.roundedBox(LW + 0.5, LH + 0.46, 0.06, 0.03, corbelMat); lip.position.set(0, LH / 2, -0.03); lampFix.add(lip);
    [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(([sx, sy]) => { const b = new THREE.Mesh(new THREE.SphereGeometry(0.035, 16, 10), weldMat); b.scale.z = 0.5; b.position.set(sx * (LW / 2 + 0.1), LH / 2 + sy * (LH / 2 + 0.08), 0.1); lampFix.add(b); }); }
  lamps.position.set(0, 0, 0.1); lampFix.add(lamps);
  lampFix.rotation.y = -Math.PI / 2; lampFix.position.set(XW - 0.02, 9.0, -1.5); TXT.add(R, lampFix);
  const lit = [], dark = []; lamps.traverse((m) => { if (m.name === 'lamp-lit') lit.push(m); if (m.name === 'lamp-dark') dark.push(m); });
  if (lit.length !== FIG.score_right || lit.length + dark.length !== FIG.score_of) throw new Error('lamps ' + lit.length + ' lit of ' + (lit.length + dark.length));
  lampFix.updateMatrixWorld(true);
  const glows = lit.map((m) => { const p = new THREE.Vector3().setFromMatrixPosition(m.matrixWorld); return CH.lampGlow(THREE, R, [p.x - 0.08, p.y, p.z], 0xfff0c8, 0.6, 0); });

  /* ---- CAMERA CHECKS: every tube in frame at both ends, apart enough to count, below the type, the lamps clear of it ---- */
  const hk = document.getElementById('hook').getBoundingClientRect(), dk = document.getElementById('dek').getBoundingClientRect();
  const typeBottom = (x) => (x < dk.right + 12 ? dk.bottom : hk.bottom);
  [Z0, Z1].forEach((zz) => {
    const pr = tubes.map((t, k) => CH.project(THREE, R, [XT - RT, yOf(k), zz]));
    for (let k = 1; k < NT; k++) { const d = pr[k][1] - pr[k - 1][1]; if (d < 13) throw new Error('tubes ' + k + ' and ' + (k + 1) + ' only ' + d.toFixed(1) + ' px apart at z ' + zz); }
    pr.forEach((q, k) => { if (q[0] < 30 || q[0] > 1050 || q[1] > 1200) throw new Error('tube ' + (k + 1) + ' leaves the frame at z ' + zz + ': ' + q.map(Math.round)); if (q[1] - 12 < typeBottom(q[0]) + 10) throw new Error('tube ' + (k + 1) + ' at ' + q.map(Math.round) + ' runs under the type'); });
  });
  { const corners = [[XW - 0.1, 9.0 - 0.25, -1.5 + LW / 2 + 0.3], [XW - 0.1, 9.0 + LH + 0.25, -1.5 - LW / 2 - 0.3]].map((p) => CH.project(THREE, R, p));
    const x0 = Math.min(corners[0][0], corners[1][0]), x1 = Math.max(corners[0][0], corners[1][0]), y0 = Math.min(corners[0][1], corners[1][1]), y1 = Math.max(corners[0][1], corners[1][1]);
    [hk, dk].forEach((b) => { if (x0 < b.right + 10 && x1 > b.left - 10 && y0 < b.bottom + 10 && y1 > b.top - 10) throw new Error('the lamp housing ' + [x0, y0, x1, y1].map(Math.round) + ' runs under the type ' + [b.left, b.top, b.right, b.bottom].map(Math.round)); });
    if (x1 > 1030 || y0 < 150) throw new Error('the lamp housing leaves its place: ' + [x0, y0, x1, y1].map(Math.round)); }

  /* ---- THE FILM: the flames lick and the firelight with them; the hot returns breathe; the lit lamps stay lit ---- */
  flames.forEach((f, i) => TXT.act(R, f, 'fn', { name: 'flame-' + i, fn: (t, obj, rest) => {
    const w = 2 * Math.PI * t, s = 0.14 * (Math.sin(w * 1.7 + i) - Math.sin(i)) + 0.08 * (Math.sin(w * 3.1 + i * 2.3) - Math.sin(i * 2.3));
    obj.scale.set(rest.scale.x * (1 - 0.35 * s), rest.scale.y * (1 + s), rest.scale.z * (1 - 0.35 * s)); obj.rotation.z = rest.rotation.z + 0.06 * (Math.sin(w * 0.9 + i) - Math.sin(i));
    obj.traverse((m) => { if (m.material && m.material.uniforms) m.material.uniforms.uT.value = t; });
  } }));
  fires.forEach((l, i) => TXT.act(R, l, 'fn', { name: 'firelight-' + i, fn: (t, obj) => { const w = 2 * Math.PI * t; obj.intensity = 2.2 * (1 + 0.2 * (Math.sin(w * 1.7 + i) - Math.sin(i))); } }));
  TXT.act(R, sp, 'fn', { name: 'fire-shadow-light', fn: (t, obj) => { obj.intensity = 34 * (1 + 0.12 * Math.sin(2 * Math.PI * t * 1.3)); } });
  glows.forEach((g, i) => TXT.act(R, g, 'pulse', { name: 'lamp-glow-' + i, amp: 0.12, period: 2.4 }));

