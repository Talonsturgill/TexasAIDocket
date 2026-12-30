  /* ---- THE SUN, fixed here so each page knows whether a window's beam lies across its back ---- */
  const SUN = { az: 172, el: 15 };
  const BEAM = new THREE.Vector3(); { const a = SUN.az * Math.PI / 180, e = SUN.el * Math.PI / 180; BEAM.set(-Math.sin(a) * Math.cos(e), -Math.sin(e), -Math.cos(a) * Math.cos(e)).normalize(); }
  const WINX = [-3.3, 0.0, 3.3], WINW = 2.0, SILL = 7.4, SPRING = 10.6;   /* clerestory: the low sun crosses the hall above head height and never lands on the floor in frame */
  const inBeam = (x, y, z) => { const L = (z - (ENDZ - 0.3)) / BEAM.z; let best = 0;
    WINX.forEach((wx) => { const bx = wx + BEAM.x * L, y0 = SILL + BEAM.y * L, y1 = SPRING + WINW / 2 + BEAM.y * L;
      const dx = Math.max(0, Math.abs(x - bx) - WINW / 2), dy = Math.max(0, y0 - y, y - y1); best = Math.max(best, Math.exp(-(dx * dx + dy * dy) / 0.18)); });
    return best; };

  /* ---- THE INK: every page's face painted here, three kinds. Bars only, never letters.
   *  none: a two column page whose lines have tumbled, tilted and slid, some fallen to the foot, the ink blotched
   *  some: the top half still in order, the lower half sliding
   *  lit:  one clean column, headings, even lines, a described figure as an indented block: the page a reader can follow ---- */
  const inkCache = {};
  const inkTex = (kind, seed, emis) => { const key = kind + seed + (emis ? 'e' : ''); if (inkCache[key]) return inkCache[key];
    return (inkCache[key] = CH.canvasTex(THREE, 768, 994, (g, w, h) => { const r = CH.rng(seed * 97 + (kind === 'none' ? 1 : kind === 'some' ? 2 : 3));
      g.fillStyle = emis ? '#ffffff' : kind === 'none' ? '#ead3cc' : kind === 'some' ? '#fbf0dd' : '#f4fffb'; g.fillRect(0, 0, w, h);
      if (emis) { const v = g.createRadialGradient(w / 2, h * 0.45, w * 0.1, w / 2, h * 0.5, w * 0.8); v.addColorStop(0, 'rgba(255,255,255,0)'); v.addColorStop(1, 'rgba(150,190,180,0.35)'); g.fillStyle = v; g.fillRect(0, 0, w, h); }
      else for (let i = 0; i < 1400; i++) { g.fillStyle = r() > 0.5 ? 'rgba(255,255,255,0.3)' : 'rgba(140,90,70,0.07)'; g.fillRect(r() * w, r() * h, 1 + r() * 22, 1.1); }
      if (kind === 'none' && !emis) for (let i = 0; i < 7; i++) { const x = r() * w, y = r() * h, rad = 40 + r() * 160, gr = g.createRadialGradient(x, y, 2, x, y, rad); gr.addColorStop(0, 'rgba(110,56,96,0.16)'); gr.addColorStop(1, 'rgba(110,56,96,0)'); g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2); }
      const ink = emis ? '#000000' : kind === 'lit' ? '#173a5e' : '#3b1d4f', head = emis ? '#000000' : kind === 'lit' ? '#0f2c4c' : '#2a1240';
      const words = (x, y, bw, bh, a) => { let p = x; const e = x + bw; while (p < e - 6) { const q = Math.min(e - p, 16 + r() * 66); g.globalAlpha = a == null ? 1 : a; g.beginPath(); g.roundRect(p, y, q, bh, bh / 2.4); g.fill(); p += q + 10; } g.globalAlpha = 1; };
      const bar = (x, y, bw, bh) => { g.beginPath(); g.roundRect(x, y, bw, bh, bh / 2); g.fill(); };
      if (kind === 'lit') {
        g.fillStyle = head; bar(0.12 * w, 0.08 * h, 0.58 * w, 0.04 * h);
        g.fillStyle = ink; for (let y = 0.16; y < 0.4; y += 0.034) words(0.12 * w, y * h, (y > 0.37 ? 0.5 : 0.76) * w, 0.016 * h);
        g.fillStyle = head; bar(0.12 * w, 0.43 * h, 0.4 * w, 0.03 * h);
        g.fillStyle = ink; for (let y = 0.5; y < 0.64; y += 0.034) words(0.12 * w, y * h, 0.76 * w, 0.016 * h);
        /* the figure, given as a described block: a rule and indented lines, no picture */
        g.fillRect(0.12 * w, 0.67 * h, 0.008 * w, 0.13 * h); for (let y = 0.68; y < 0.79; y += 0.034) words(0.16 * w, y * h, 0.66 * w, 0.016 * h);
        for (let y = 0.84; y < 0.94; y += 0.034) words(0.12 * w, y * h, (y > 0.9 ? 0.44 : 0.76) * w, 0.016 * h);
        return; }
      const lines = [];
      for (let c = 0; c < 2; c++) for (let y = 0.17, n = 0; y < 0.94; y += 0.0262, n++) lines.push([0.09 + c * 0.44, y, 0.38 * (n % 7 === 6 ? 0.5 + 0.3 * r() : 0.93 + 0.07 * r())]);
      g.save(); g.fillStyle = head; if (kind === 'none') { g.translate(0.5 * w, 0.09 * h); g.rotate((r() - 0.5) * 0.5); g.translate(-0.5 * w + (r() - 0.5) * 120, -0.09 * h + 30 * r()); } bar(0.1 * w, 0.07 * h, 0.8 * w, 0.036 * h); g.restore();
      g.fillStyle = ink;
      lines.forEach(([x, y, bw]) => {
        let tumble = kind === 'none' ? 1 : (y > 0.55 ? (y - 0.55) / 0.4 : 0);
        let X = x * w, Y = y * h, ang = 0;
        if (tumble > 0) {
          const fall = kind === 'none' && r() < 0.16;
          if (fall) { Y = (0.86 + 0.1 * r()) * h; X = (0.05 + 0.6 * r()) * w; ang = (r() - 0.5) * 1.4; }
          else { ang = (r() - 0.5) * 0.5 * tumble; X += (r() - 0.5) * 0.14 * w * tumble; Y += (r() - 0.3) * 0.03 * h * tumble; }
        }
        g.save(); g.translate(X + bw * w / 2, Y); g.rotate(ang); g.translate(-bw * w / 2, 0); words(0, 0, bw * w, 0.0125 * h, kind === 'none' ? 0.55 + 0.45 * r() : 1); g.restore();
      });
    }));
  };

  /* ---- THE PEGS: a turned oak clothes peg, two jaws and a steel spring, instanced ---- */
  const pegWood = new THREE.MeshStandardMaterial({ name: 'peg-wood', color: 0xd8a56a, roughness: 0.7 });
  const pegSteel = new THREE.MeshStandardMaterial({ name: 'galv-steel-spring', color: 0xd6dbe6, metalness: 0.85, roughness: 0.35 });
  const jawA = TXT.roundedBox(0.012, 0.078, 0.0085, 0.003, pegWood); jawA.position.set(0, -0.022, 0.0052);
  const jawB = TXT.roundedBox(0.012, 0.078, 0.0085, 0.003, pegWood); jawB.position.set(0, -0.022, -0.0052);
  const pegGeo = K.merge([jawA, jawB], pegWood).geometry;
  const springGeo = new THREE.TorusGeometry(0.0085, 0.0016, 8, 20); springGeo.rotateY(Math.PI / 2);
  const NPEG = pages.length * 2;
  const pegs = new THREE.InstancedMesh(pegGeo, pegWood, NPEG), springs = new THREE.InstancedMesh(springGeo, pegSteel, NPEG);
  pegs.castShadow = springs.castShadow = true; pegs.receiveShadow = true; pegs.name = 'pegs'; springs.name = 'peg-springs';

  /* ---- A LIT PAGE: one sheet of matte stock with real thickness. Its two faces glow from within (the ink stays dark
   * against the light), its cut edge is the unlit accent, and the same light spills out round it from behind. It hangs
   * from two pegs, so the top edge dips between them, the outer corners droop and the foot bows toward the lens. ---- */
  const glowCard = (() => CH.canvasTex(THREE, 256, 320, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.filter = 'blur(13px)'; g.fillStyle = '#fff';
    g.fillRect(w * 0.5 - w / 1.7 / 2, h * 0.5 - h / 1.5 / 2, w / 1.7, h / 1.5); g.filter = 'none'; }))();
  glowCard.colorSpace = THREE.NoColorSpace;
  const fibre = CH.canvasTex(THREE, 512, 512, (g, w, h) => { const r = CH.rng(61); g.fillStyle = '#808080'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 5000; i++) { g.fillStyle = r() > 0.5 ? 'rgba(255,255,255,0.12)' : 'rgba(0,0,0,0.12)'; g.save(); g.translate(r() * w, r() * h); g.rotate(r() * 6.28); g.fillRect(0, 0, 3 + r() * 14, 1); g.restore(); } });
  fibre.colorSpace = THREE.NoColorSpace;
  const litSheet = (w, h, seed, curl, near) => {
    const g = new THREE.Group(), th = 0.0024, nx = 26, ny = 34, PEGU = 0.34;
    const def = (x, y) => { const u = x / w, v = 1 - y / h, out = Math.max(0, (Math.abs(u) - PEGU) / (0.5 - PEGU)), top = Math.pow(1 - v, 1.6);
      const dy = -0.010 * Math.max(0, 1 - (u / PEGU) * (u / PEGU)) * top - 0.016 * out * out * top;
      const dz = curl * v * v * (0.45 + 1.5 * Math.abs(u)) + 0.010 * Math.sin(Math.PI * v) * (1 - 1.6 * Math.abs(u)) + 0.012 * out * out * top + 0.003 * Math.sin(u * 9 + v * 4);
      return [0, dy, dz]; };
    const mk = (zoff) => { const geo = new THREE.PlaneGeometry(w, h, nx, ny); geo.translate(0, h / 2, 0); const P = geo.attributes.position;
      for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), d = def(x, y); P.setXYZ(i, x + d[0], y + d[1], d[2] + zoff); } geo.computeVertexNormals(); return geo; };
    const faceMat = new THREE.MeshPhysicalMaterial({ name: 'matte-paper-stock', map: inkTex('lit', seed), bumpMap: fibre, bumpScale: 0.35, roughness: 0.92, sheen: 0.4, sheenColor: new THREE.Color(0xdffcf4), sheenRoughness: 0.8,
      emissive: new THREE.Color(0xa8f7e4), emissiveMap: inkTex('lit', seed, true), emissiveIntensity: near ? 0.62 : 0.95 });
    faceMat.userData.txSurface = false;
    const face = new THREE.Mesh(mk(th / 2), faceMat); face.name = 'page-face'; face.userData.txBevel = false; g.add(face);
    const backMat = new THREE.MeshPhysicalMaterial({ name: 'matte-paper-stock-back', color: 0xeefcf6, bumpMap: fibre, bumpScale: 0.35, roughness: 0.92, side: THREE.BackSide, emissive: new THREE.Color(0x7fe9d2), emissiveIntensity: 0.4 });
    backMat.userData.txSurface = false;
    const back = new THREE.Mesh(mk(-th / 2), backMat); back.name = 'page-back'; back.userData.txBevel = false; g.add(back);
    /* the cut edge: a ribbon round the perimeter between the two faces, in the unlit accent */
    const per = []; for (let k = 0; k <= nx; k++) per.push([-w / 2 + w * k / nx, 0]); for (let k = 1; k <= ny; k++) per.push([w / 2, h * k / ny]);
    for (let k = 1; k <= nx; k++) per.push([w / 2 - w * k / nx, h]); for (let k = 1; k < ny; k++) per.push([-w / 2, h - h * k / ny]); per.push(per[0]);
    const V = [], I = []; per.forEach(([x, y], n) => { const d = def(x, y); V.push(x + d[0], y + d[1], d[2] + th / 2 + 0.0004, x + d[0], y + d[1], d[2] - th / 2 - 0.0004); if (n) { const a = (n - 1) * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } });
    const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.Float32BufferAttribute(V, 3)); eg.setIndex(I);
    const edgeMat = CH.accentMat().clone(); edgeMat.side = THREE.DoubleSide; edgeMat.name = 'accent-paper-edge'; edgeMat.userData.txSurface = false;
    const edge = new THREE.Mesh(eg, edgeMat); edge.name = 'accent-edge'; edge.userData.txBevel = false; edge.userData.noCast = true; edge.castShadow = false; g.add(edge);
    /* the light the sheet gives off, spilling round it from behind: brightest at the paper's edge, gone a hand's width out */
    const gm = new THREE.MeshBasicMaterial({ name: 'accent-page-light', color: CH.ACCENT, alphaMap: glowCard, transparent: true, opacity: near ? 0.95 : 1, toneMapped: false, depthWrite: false, fog: false });
    gm.userData.txSurface = false;
    const glow = new THREE.Mesh(new THREE.PlaneGeometry(w * 1.7, h * 1.5), gm); glow.position.set(0, h / 2 - 0.006, -0.03); glow.name = 'page-light'; glow.userData.noCast = true; glow.castShadow = false; glow.userData.txBevel = false; g.add(glow);
    face.castShadow = back.castShadow = true; face.receiveShadow = back.receiveShadow = true;
    return { g, face };
  };

  /* ---- THE HUNDRED PAGES ---- */
  const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), Vs = new THREE.Vector3(1, 1, 1), col = new THREE.Color();
  const pivots = [], litFaces = [];
  let pi = 0;
  pages.forEach((p, n) => {
    const r = CH.rng(9000 + n * 13);
    const yl = lineY(p.k, p.x), tilt = Math.atan(lineSlope(p.k, p.x));
    let pg, face;
    if (p.state === 'all') {
      ({ g: pg, face } = litSheet(PWD, PH, 31 + n, p === nearLit ? 0.05 : 0.02, p === nearLit)); litFaces.push(face);
      if (p !== nearLit) { const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: CH.glowTex(THREE), color: CH.ACCENT, transparent: true, opacity: 0.5, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
        halo.scale.set(PWD * 3.2, PH * 2.6, 1); halo.position.set(0, PH / 2, -0.06); halo.name = 'page-glow'; halo.userData.txSurface = false; pg.add(halo); }
    } else {
      pg = K.make('research_page', { layout: p.state === 'none' ? 'scramble' : 'half', seed: 11 + (n % 4), scale: PS, curl: 0.012 + (p.state === 'none' ? 0.05 : 0.03) * r(), sag: 0.004 * r() });
      face = pg.getObjectByName('page-face');
      const back = inBeam(p.x, yl - PH / 2, LZ[p.k]);      /* the sun behind the page shows through it */
      face.material.map = inkTex(p.state, n % 4); face.material.emissiveMap = face.material.map;
      if (p.state === 'none') { face.material.color.set(0x8f5f92); face.material.emissive = new THREE.Color(0xff8a5c); face.material.emissiveIntensity = 0.03 + 0.22 * back; }
      else { face.material.color.set(0xfff6ea); face.material.emissive = new THREE.Color(0xffb27a); face.material.emissiveIntensity = 0.22 + 0.5 * back; }
      face.material.name = 'paper-page'; face.material.needsUpdate = true;
    }
    pg.position.set(0, -PH - 0.012, 0);
    const twist = p.state === 'none' ? (r() - 0.5) * 0.5 : (r() - 0.5) * 0.22, roll = p.state === 'none' ? (r() - 0.5) * 0.14 : 0;
    const pv = new THREE.Group(); pv.name = 'page-' + p.state + '-' + n; pv.position.set(p.x, yl, LZ[p.k]); pv.rotation.set(0, p === nearLit ? -0.12 : twist, tilt + roll); pv.add(pg); R.scene.add(pv);
    pivots.push({ pv, p });
    [-1, 1].forEach((s) => { const px = s * PWD * 0.34; const lp = new THREE.Vector3(px, -0.012, 0.001); pv.updateMatrixWorld(true); lp.applyMatrix4(pv.matrixWorld);
      Q.setFromEuler(new THREE.Euler(0, pv.rotation.y, tilt + (r() - 0.5) * 0.12)); M4.compose(lp, Q, Vs);
      pegs.setMatrixAt(pi, M4); col.setHSL(0.07 + 0.03 * r(), 0.4 + 0.2 * r(), 0.42 + 0.16 * r()); pegs.setColorAt(pi, col);
      const sp = lp.clone(); sp.y += 0.004; M4.compose(sp, Q, Vs); springs.setMatrixAt(pi, M4); pi++; });
  });
  if (pi !== NPEG) throw new Error('pegs ' + pi + ' for ' + pages.length + ' pages');
  R.scene.add(pegs, springs);
  /* the near page's light reaches the cord, its pegs and the stone floor behind and below it */
  { const pl = new THREE.PointLight(CH.ACCENT, 7, 6, 2); pl.position.set(nearC[0], nearC[1] - 0.1, nearC[2] - 0.12); pl.name = 'page-light-spill'; R.scene.add(pl); }
