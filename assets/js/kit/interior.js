/* kit/interior.js, see assets/js/txkit.js for the conventions.
 *
 * The rooms decisions are made in: a commissioners court dais, the lectern the public speaks
 * from, the rows it sits in, the office the paperwork lives in, and the server row the paperwork
 * is about, the laboratory bench (fly_vial, vial_tray, microcentrifuge_tube, microcentrifuge_rack,
 * petri_dish), the clinical cart (workstation_cart), and
 * the deposition room (pro_camcorder, bound_transcript), and the patient record (patient_wristband,
 * index_card_drawer, card_catalog), and paper by the ream (wrapped_ream, ream_pile).
 * Interior frames stand in a room built by TXT.interior; these models furnish it.
 * Every model: metres, y up, base on y = 0, FRONT faces +z (a dais faces its audience, a chair
 * faces the way its sitter looks, a rack shows its server fronts).
 */
export function install(K, THREE, TXT) {
  const TAU = Math.PI * 2;

  /* ---- local materials and textures (cached here, keyed by our own strings) ---------------- */
  const MATS = new Map();
  function mat(key0, params, physical) {
    const key = K.matKey(key0, params, physical);
    if (MATS.has(key)) return MATS.get(key);
    const P = Object.assign({ roughness: 0.8, metalness: 0 }, params || {});
    const m = physical ? new THREE.MeshPhysicalMaterial(P) : new THREE.MeshStandardMaterial(P);
    MATS.set(key, m);
    return m;
  }
  const TEX = new Map();
  function ltex(key, paint, opts, size, linear) {
    const k = key + '|' + JSON.stringify(opts || {});
    if (TEX.has(k)) return TEX.get(k);
    const W = (size && size[0]) || 512, H = (size && size[1]) || W;
    const c = document.createElement('canvas'); c.width = W; c.height = H;
    paint(c.getContext('2d'), W, H, K.rng(31 + key.length * 7 + (opts && opts.seed ? opts.seed * 101 : 0)), opts || {});
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
    if (!linear) t.colorSpace = THREE.SRGBColorSpace;
    TEX.set(k, t);
    return t;
  }
  const css = (hex) => '#' + new THREE.Color(hex).getHexString();
  function shadeCss(hex, k) {
    const c = new THREE.Color(hex);
    return 'rgb(' + [c.r, c.g, c.b].map((v) => Math.max(0, Math.min(255, Math.round(v * 255 * k)))).join(',') + ')';
  }

  // Straight grained veneer: grain runs along U. Tileable both ways.
  function paintVeneer(x, W, H, r, o) {
    const base = o.color || '#6b4426';
    x.fillStyle = base; x.fillRect(0, 0, W, H);
    // soft figure bands
    for (let i = 0; i < 18; i++) {
      const y0 = r() * H, h = 10 + r() * 60;
      x.fillStyle = r() < 0.5 ? 'rgba(30,14,4,' + (0.04 + r() * 0.08) + ')' : 'rgba(255,215,160,' + (0.03 + r() * 0.06) + ')';
      for (const off of [-H, 0, H]) x.fillRect(0, y0 + off, W, h);
    }
    for (let i = 0; i < 170; i++) {
      const y0 = r() * H, a = 1.5 + r() * 9, f = 1 + Math.floor(r() * 3), ph = r() * TAU;
      x.strokeStyle = r() < 0.65 ? 'rgba(35,16,4,' + (0.06 + r() * 0.16) + ')' : 'rgba(255,225,180,' + (0.03 + r() * 0.07) + ')';
      x.lineWidth = 0.6 + r() * 2.4;
      for (const off of [-H, 0, H]) {
        x.beginPath();
        for (let px = 0; px <= W; px += 8) {
          const y = y0 + off + a * Math.sin(px / W * TAU * f + ph) + a * 0.35 * Math.sin(px / W * TAU * (f + 2) + ph * 1.7);
          if (px) x.lineTo(px, y); else x.moveTo(px, y);
        }
        x.stroke();
      }
    }
    for (let i = 0; i < 2600; i++) { x.fillStyle = 'rgba(25,12,3,' + (0.08 + r() * 0.16) + ')'; x.fillRect(r() * W, r() * H, 2 + r() * 7, 1); }
  }
  // Upholstery weave, near white so the material colour carries the hue.
  function paintWeave(x, W, H, r) {
    x.fillStyle = '#e6e6e6'; x.fillRect(0, 0, W, H);
    for (let y = 0; y < H; y += 4) for (let xx = 0; xx < W; xx += 4) {
      const k = ((xx / 4 + y / 4) % 2 ? 0.9 : 1.0) * (0.9 + r() * 0.12);
      const v = Math.round(225 * k); x.fillStyle = 'rgb(' + v + ',' + v + ',' + v + ')'; x.fillRect(xx, y, 4, 4);
    }
  }
  // Chair mesh (alpha): a woven grid, open cells.
  function paintMesh(x, W, H) {
    x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.fillStyle = '#fff';
    const p = 8;
    for (let y = 0; y < H; y += p) x.fillRect(0, y, W, 3);
    for (let xx = 0; xx < W; xx += p) x.fillRect(xx, 0, 3, H);
  }
  // Paper edges: many fine sheet lines along U.
  function paintSheets(x, W, H, r) {
    x.fillStyle = '#f2f0ea'; x.fillRect(0, 0, W, H);
    for (let y = 0; y < H; y += 2) { x.fillStyle = 'rgba(0,0,0,' + (0.03 + r() * 0.12) + ')'; x.fillRect(0, y, W, 1); }
  }
  // A printed page: margins, a heading bar, paragraphs of grey text lines. No legible words.
  function paintPage(x, W, H, r, o) {
    x.fillStyle = o.paper || '#f4f2ec'; x.fillRect(0, 0, W, H);
    const m = W * 0.12;
    let y = H * 0.09;
    x.fillStyle = 'rgba(30,30,35,0.8)'; x.fillRect(m, y, W * (0.35 + r() * 0.25), H * 0.018); y += H * 0.05;
    while (y < H * 0.9) {
      const lines = 3 + Math.floor(r() * 6);
      for (let i = 0; i < lines && y < H * 0.9; i++) {
        const len = i === lines - 1 ? 0.3 + r() * 0.4 : 0.92 + r() * 0.08;
        x.fillStyle = 'rgba(40,40,45,' + (0.45 + r() * 0.15) + ')';
        x.fillRect(m, y, (W - 2 * m) * len, H * 0.0075); y += H * 0.019;
      }
      y += H * 0.02;
    }
    x.fillStyle = 'rgba(40,40,45,0.5)'; x.fillRect(W / 2 - 8, H * 0.95, 16, H * 0.007);
  }
  // A screen: a generic app, no words and no numerals. kind: doc | sheet | chart | dash
  function paintScreen(x, W, H, r, o) {
    const kind = o.kind || 'doc', dark = !!o.dark;
    const bg = dark ? '#1d2127' : '#f3f4f6', panel = dark ? '#262b33' : '#ffffff', ink = dark ? 'rgba(220,225,232,' : 'rgba(40,46,56,';
    x.fillStyle = bg; x.fillRect(0, 0, W, H);
    x.fillStyle = dark ? '#14171b' : '#e3e6ea'; x.fillRect(0, 0, W, H * 0.06);                 // title bar
    ['#ec6a5e', '#f4bf4f', '#61c554'].forEach((c, i) => { x.fillStyle = c; x.beginPath(); x.arc(W * 0.02 + i * W * 0.022, H * 0.03, H * 0.011, 0, TAU); x.fill(); });
    x.fillStyle = dark ? '#1a1e23' : '#eceef1'; x.fillRect(0, H * 0.06, W * 0.18, H);           // sidebar
    for (let i = 0; i < 9; i++) { x.fillStyle = ink + (i === 2 ? 0.8 : 0.35) + ')'; x.fillRect(W * 0.02, H * (0.11 + i * 0.055), W * (0.08 + r() * 0.07), H * 0.012); }
    x.fillStyle = '#3b6fd8'; x.fillRect(0, H * (0.1 + 2 * 0.055) - H * 0.012, W * 0.004, H * 0.035);
    const X0 = W * 0.21, X1 = W * 0.97;
    if (kind === 'doc') {
      x.fillStyle = panel; x.fillRect(X0 + W * 0.08, H * 0.1, X1 - X0 - W * 0.16, H * 0.95);
      let y = H * 0.16; x.fillStyle = ink + '0.85)'; x.fillRect(X0 + W * 0.13, y, W * 0.3, H * 0.022); y += H * 0.06;
      while (y < H * 0.95) { const n = 3 + Math.floor(r() * 4);
        for (let i = 0; i < n; i++) { x.fillStyle = ink + '0.4)'; x.fillRect(X0 + W * 0.13, y, (X1 - X0 - W * 0.26) * (i === n - 1 ? 0.5 : 0.97), H * 0.011); y += H * 0.028; }
        y += H * 0.03; }
    } else if (kind === 'sheet') {
      x.fillStyle = panel; x.fillRect(X0, H * 0.1, X1 - X0, H * 0.86);
      const cw = (X1 - X0) / 9, rh = H * 0.04;
      for (let j = 0; j < 21; j++) for (let i = 0; i < 9; i++) {
        const yy = H * 0.1 + j * rh, xx = X0 + i * cw;
        if (j === 0 || i === 0) { x.fillStyle = dark ? '#303640' : '#e8ebef'; x.fillRect(xx, yy, cw, rh); }
        else if (r() < 0.7) { x.fillStyle = ink + '0.35)'; x.fillRect(xx + cw * (i > 2 ? 0.35 : 0.08), yy + rh * 0.38, cw * (i > 2 ? 0.55 : 0.7) * (0.6 + r() * 0.4), rh * 0.26); }
      }
      x.strokeStyle = dark ? 'rgba(255,255,255,0.08)' : 'rgba(0,0,0,0.1)'; x.lineWidth = 1;
      for (let j = 0; j <= 21; j++) { x.beginPath(); x.moveTo(X0, H * 0.1 + j * rh); x.lineTo(X1, H * 0.1 + j * rh); x.stroke(); }
      for (let i = 0; i <= 9; i++) { x.beginPath(); x.moveTo(X0 + i * cw, H * 0.1); x.lineTo(X0 + i * cw, H * 0.94); x.stroke(); }
      x.strokeStyle = '#2f7d4f'; x.lineWidth = 3; x.strokeRect(X0 + cw * 3, H * 0.1 + rh * 5, cw, rh);
    } else {
      // chart / dash: cards, a line chart, a bar chart
      const card = (cx, cy, cw, ch) => { x.fillStyle = panel; x.fillRect(cx, cy, cw, ch); };
      const cw = (X1 - X0 - W * 0.03) / 4;
      for (let i = 0; i < 4; i++) { card(X0 + i * (cw + W * 0.01), H * 0.1, cw, H * 0.14);
        x.fillStyle = ink + '0.35)'; x.fillRect(X0 + i * (cw + W * 0.01) + W * 0.012, H * 0.13, cw * 0.4, H * 0.012);
        x.fillStyle = ink + '0.85)'; x.fillRect(X0 + i * (cw + W * 0.01) + W * 0.012, H * 0.17, cw * (0.3 + r() * 0.3), H * 0.035); }
      card(X0, H * 0.27, (X1 - X0) * 0.62, H * 0.68);
      const gx0 = X0 + W * 0.02, gx1 = X0 + (X1 - X0) * 0.62 - W * 0.02, gy0 = H * 0.33, gy1 = H * 0.9;
      x.strokeStyle = dark ? 'rgba(255,255,255,0.07)' : 'rgba(0,0,0,0.07)'; x.lineWidth = 1;
      for (let j = 0; j < 6; j++) { const yy = gy0 + (gy1 - gy0) * j / 5; x.beginPath(); x.moveTo(gx0, yy); x.lineTo(gx1, yy); x.stroke(); }
      const series = (col, off) => { x.strokeStyle = col; x.lineWidth = 3; x.beginPath(); let v = 0.5 + off;
        for (let i = 0; i <= 40; i++) { v = Math.max(0.08, Math.min(0.95, v + (r() - 0.45) * 0.08)); const xx = gx0 + (gx1 - gx0) * i / 40, yy = gy1 - (gy1 - gy0) * v; if (i) x.lineTo(xx, yy); else x.moveTo(xx, yy); } x.stroke(); };
      series('#3b82f6', 0); series('#e0a33f', -0.25);
      const bx0 = X0 + (X1 - X0) * 0.64; card(bx0, H * 0.27, X1 - bx0, H * 0.68);
      for (let i = 0; i < 7; i++) { const bh = H * (0.1 + r() * 0.4); x.fillStyle = i === 3 ? '#e0a33f' : '#3b82f6';
        x.fillRect(bx0 + W * 0.02 + i * (X1 - bx0 - W * 0.04) / 7, H * 0.9 - bh, (X1 - bx0 - W * 0.04) / 7 * 0.6, bh); }
    }
  }

  const M = {
    veneer: (col) => uvm(mat('veneer' + col, { color: 0xffffff, roughness: 0.58, map: ltex('veneer', paintVeneer, { color: css(col) }) }), 1.2),
    fabric: (col) => uvm(mat('fabric' + col, { color: col, roughness: 0.95, map: ltex('weave', paintWeave, {}, [256, 256]) }), 0.3),
    leather: (col) => mat('leather' + col, { color: col, roughness: 0.46, clearcoat: 0.25, clearcoatRoughness: 0.5 }, true),
    plastic: (col) => mat('plastic' + col, { color: col != null ? col : 0x1b1c1e, roughness: 0.55 }),
    chrome: () => mat('chrome', { color: 0xd9dde0, metalness: 1, roughness: 0.14 }),
    alu: (col) => mat('alu' + col, { color: col != null ? col : 0xbfc2c5, metalness: 0.9, roughness: 0.32 }),
    steel: (col) => mat('steel' + col, { color: col, metalness: 0.35, roughness: 0.48 }),
    brass: () => mat('brass', { color: 0xc9a25a, metalness: 1, roughness: 0.28 }),
    bronze: () => mat('bronze', { color: 0x8a6436, metalness: 1, roughness: 0.38 }),
    black: () => mat('blackmatte', { color: 0x141416, roughness: 0.6 }),
    rubber: () => mat('rubber', { color: 0x1a1a1b, roughness: 0.85 }),
  };
  function uvm(m, metres) { m.userData.uvm = metres; return m; }

  /* ---- geometry helpers ------------------------------------------------------------------ */
  function rbox(w, h, d, r, material, x, y0, z, parent, seg) {
    const m = TXT.roundedBox(w, h, d, r, material, { segments: seg || 2 });
    if (material.userData.uvm) K.uvBox(m.geometry, material.userData.uvm);
    m.position.set(x || 0, (y0 || 0) + h / 2, z || 0);
    if (parent) parent.add(m);
    return m;
  }
  function box(w, h, d, material, x, y0, z, parent) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), material);
    if (material.userData && material.userData.uvm) K.uvBox(m.geometry, material.userData.uvm);
    m.position.set(x || 0, (y0 || 0) + h / 2, z || 0);
    if (parent) parent.add(m);
    return m;
  }
  function cyl(rt, rb, h, material, x, y0, z, seg, parent) { return K.cyl(rt, rb, h, material, x, y0, z, seg || 20, parent); }
  function deform(geo, fn) {
    const p = geo.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); fn(v); p.setXYZ(i, v.x, v.y, v.z); }
    p.needsUpdate = true; smoothNormals(geo); return geo;
  }
  // Weld by position and average face normals: smooth shading across a deformed rounded box.
  function smoothNormals(geo) {
    const p = geo.attributes.position, idx = geo.index;
    const key = (i) => Math.round(p.getX(i) * 1e4) + ',' + Math.round(p.getY(i) * 1e4) + ',' + Math.round(p.getZ(i) * 1e4);
    const acc = new Map(), keys = new Array(p.count);
    for (let i = 0; i < p.count; i++) { keys[i] = key(i); if (!acc.has(keys[i])) acc.set(keys[i], new THREE.Vector3()); }
    const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), n = new THREE.Vector3();
    const tri = idx ? idx.count / 3 : p.count / 3;
    for (let t = 0; t < tri; t++) {
      const i0 = idx ? idx.getX(t * 3) : t * 3, i1 = idx ? idx.getX(t * 3 + 1) : t * 3 + 1, i2 = idx ? idx.getX(t * 3 + 2) : t * 3 + 2;
      a.fromBufferAttribute(p, i0); b.fromBufferAttribute(p, i1); c.fromBufferAttribute(p, i2);
      n.subVectors(c, b).cross(a.clone().sub(b));
      acc.get(keys[i0]).add(n); acc.get(keys[i1]).add(n); acc.get(keys[i2]).add(n);
    }
    const nor = new Float32Array(p.count * 3);
    for (let i = 0; i < p.count; i++) { const v = acc.get(keys[i]).clone().normalize(); nor[i * 3] = v.x; nor[i * 3 + 1] = v.y; nor[i * 3 + 2] = v.z; }
    geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
    return geo;
  }
  function tube(pts, r, material, seg, radial, parent) {
    const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(p[0], p[1], p[2]))),
      seg || 32, r, radial || 8, false), material);
    if (parent) parent.add(m);
    return m;
  }
  function lathe(profile, material, seg, parent) {
    const m = new THREE.Mesh(new THREE.LatheGeometry(profile.map((p) => new THREE.Vector2(p[0], p[1])), seg || 48), material);
    if (parent) parent.add(m);
    return m;
  }
  /* Merge a built group into one mesh per material (world transforms relative to the group). */
  function bake(group) {
    group.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(group.matrixWorld).invert();
    const by = new Map();
    group.traverse((m) => {
      if (!m.isMesh) return;
      const g = (m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone());
      g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, m.matrixWorld));
      if (!by.has(m.material)) by.set(m.material, []);
      by.get(m.material).push(g);
    });
    const out = [];
    for (const [material, gs] of by) {
      let n = 0; gs.forEach((g) => { n += g.attributes.position.count; });
      const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2);
      let o = 0;
      gs.forEach((g) => {
        pos.set(g.attributes.position.array, o * 3);
        if (!g.attributes.normal) g.computeVertexNormals();
        nor.set(g.attributes.normal.array, o * 3);
        if (g.attributes.uv) uv.set(g.attributes.uv.array, o * 2);
        o += g.attributes.position.count; g.dispose();
      });
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
      geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
      out.push({ geo, material });
    }
    return out;
  }
  // Instance a baked part list at matrices.
  function instanceBaked(parts, matrices, parent) {
    parts.forEach(({ geo, material }) => {
      const im = new THREE.InstancedMesh(geo, material, matrices.length);
      matrices.forEach((M4, i) => im.setMatrixAt(i, M4));
      im.instanceMatrix.needsUpdate = true;
      parent.add(im);
    });
  }
  const mat4 = (x, y, z, ry, s) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z),
    new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry || 0, 0)), new THREE.Vector3(s || 1, s || 1, s || 1));
  // Recentre a group's contents so the footprint centre is the origin and the base is y = 0.
  function centre(g) {
    const bb = new THREE.Box3().setFromObject(g), c = new THREE.Vector3(); bb.getCenter(c);
    const inner = new THREE.Group(); while (g.children.length) inner.add(g.children[0]);
    inner.position.set(-c.x, -bb.min.y, -c.z); g.add(inner); return g;
  }

  /* ---- shared parts ---------------------------------------------------------------------- */
  // Gooseneck microphone. Base at origin, the head leans toward -z (the talker).
  function gooseneck(parent, x, y, z, ry, o) {
    o = o || {};
    const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry || 0;
    const blk = M.black(), h = o.h || 0.34;
    if (o.base !== false) {
      lathe([[0, 0], [0.045, 0], [0.047, 0.006], [0.042, 0.018], [0.03, 0.024], [0.012, 0.026], [0, 0.026]], blk, 32, g);
      cyl(0.008, 0.008, 0.004, mat('micbtn', { color: 0x2a2a2c, roughness: 0.4 }), 0.0, 0.024, 0.026, 16, g).rotation.x = 0;
      const led = cyl(0.004, 0.004, 0.003, mat('redled', { color: 0x220000, emissive: 0xff2a1a, emissiveIntensity: 2.2 }), 0.02, 0.022, 0.022, 10, g);
      led.rotation.x = -0.4;
    }
    const pts = [[0, 0.02, 0], [0, h * 0.45, 0.004], [0, h * 0.8, -0.02], [0, h * 0.95, -0.07], [0, h, -0.13]];
    const neck = tube(pts, 0.0048, mat('gooseneck', { color: 0x1e1e20, roughness: 0.35, metalness: 0.5 }), 48, 10, g);
    neck.name = 'neck';
    // head along the last tangent
    const head = new THREE.Group(); head.position.set(0, h, -0.13);
    const dir = new THREE.Vector3(0, h - h * 0.95, -0.13 + 0.07).normalize();
    head.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir);
    cyl(0.0085, 0.0075, 0.07, mat('michead', { color: 0x2b2c2e, metalness: 0.6, roughness: 0.35 }), 0, -0.02, 0, 20, head);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.0088, 0.0018, 8, 24), mat('micring', { color: 0x300000, emissive: 0xff2616, emissiveIntensity: 1.6 }));
    ring.rotation.x = Math.PI / 2; ring.position.y = 0.047; head.add(ring);
    const foam = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), mat('micfoam', { color: 0x1a1a1b, roughness: 1 }));
    foam.scale.set(0.016, 0.03, 0.016); foam.position.y = 0.072; head.add(foam);
    g.add(head);
    parent.add(g);
    return g;
  }

  /* The chair: task (fabric), mesh, or executive (leather, high back). Front faces +z. */
  function makeChair(o, r) {
    const g = new THREE.Group();
    const style = o.style || 'task';
    const exec = style === 'exec';
    const cover = exec ? M.leather(o.color != null ? o.color : 0x2a1f19) : M.fabric(o.color != null ? o.color : 0x2d3440);
    const shell = M.plastic(0x19191b);
    const baseMat = exec ? M.alu(0xc7c9cc) : M.plastic(0x1c1c1e);
    // five star base
    for (let k = 0; k < 5; k++) {
      const piv = new THREE.Group(); piv.rotation.y = k * TAU / 5 + TAU / 20;
      const leg = TXT.roundedBox(0.29, 0.034, 0.048, 0.012, baseMat, { segments: 2 });
      deform(leg.geometry, (v) => { const t = (v.x + 0.145) / 0.29; v.z *= 1 - 0.35 * t; v.y *= 1 - 0.3 * t; v.y -= 0.03 * t; });
      leg.position.set(0.165, 0.098, 0); piv.add(leg);
      rbox(0.036, 0.03, 0.03, 0.008, M.plastic(0x1c1c1e), 0.305, 0.045, 0, piv);
      for (const s of [-1, 1]) {
        const wh = cyl(0.025, 0.025, 0.012, M.rubber(), 0.315, 0, s * 0.013, 20, piv);
        wh.rotation.x = Math.PI / 2; wh.position.y = 0.025;
      }
      g.add(piv);
    }
    lathe([[0, 0.07], [0.052, 0.07], [0.056, 0.09], [0.05, 0.125], [0.034, 0.13], [0, 0.13]], baseMat, 32, g);
    // gas lift: telescoping shroud, chrome piston
    lathe([[0, 0.13], [0.034, 0.13], [0.034, 0.2], [0.031, 0.205], [0.031, 0.27], [0.028, 0.275], [0.028, 0.32], [0, 0.32]], M.plastic(0x202022), 32, g);
    cyl(0.014, 0.014, 0.08, M.chrome(), 0, 0.32, 0, 20, g);
    // mechanism, knob, lever
    rbox(0.2, 0.045, 0.22, 0.01, M.plastic(0x222224), 0, 0.37, 0, g);
    const knob = cyl(0.028, 0.028, 0.04, M.plastic(0x222224), 0, 0.375, 0.13, 24, g); knob.rotation.x = Math.PI / 2; knob.position.y = 0.39;
    const lever = K.bar([0.1, 0.39, 0.05], [0.2, 0.385, 0.08], 0.005, M.plastic(0x222224), 8, g);
    rbox(0.03, 0.018, 0.02, 0.006, M.plastic(0x222224), 0.205, 0.376, 0.082, g);
    void lever;
    // seat shell and cushion (waterfall front, slight dish)
    rbox(0.48, 0.022, 0.45, 0.01, shell, 0, 0.408, 0.01, g);
    const sw = exec ? 0.54 : 0.5, sd = exec ? 0.5 : 0.48;
    const seat = TXT.roundedBox(sw, 0.085, sd, 0.036, cover, { segments: 4 });
    deform(seat.geometry, (v) => {
      if (v.z > 0.08) v.y -= (v.z - 0.08) * (v.z - 0.08) * 1.3;
      if (v.y > 0) v.y -= 0.014 * Math.max(0, 1 - (v.x / (sw / 2)) ** 2) * Math.max(0, 1 - (v.z / (sd / 2)) ** 2);
    });
    if (cover.map) K.uvBox(seat.geometry, 0.3);
    seat.position.set(0, 0.43 + 0.0425, 0.02); g.add(seat);
    // backrest
    const backY = 0.53, tilt = -0.12;
    const back = new THREE.Group(); back.position.set(0, backY, -0.25); back.rotation.x = tilt; g.add(back);
    if (style === 'mesh') {
      const bw = 0.48, bh = 0.6;
      const bend = (v) => { v.z += 0.55 * v.x * v.x + 0.028 * Math.exp(-(((v.y - 0.17) / 0.1) ** 2)); };
      const outline = [];
      for (let i = 0; i <= 40; i++) {
        const a = i / 40 * TAU, rx = bw / 2, ry = bh / 2;
        const cx = Math.cos(a), cy = Math.sin(a);
        const px = Math.sign(cx) * Math.pow(Math.abs(cx), 0.45) * rx, py = Math.sign(cy) * Math.pow(Math.abs(cy), 0.45) * ry + bh / 2;
        const v = new THREE.Vector3(px, py, 0); bend(v); outline.push([v.x, v.y, v.z]);
      }
      tube(outline, 0.014, M.plastic(0x19191b), 120, 10, back);
      const pg = new THREE.PlaneGeometry(bw - 0.02, bh - 0.02, 16, 16); pg.translate(0, bh / 2, 0);
      const mt = ltex('chairmesh', paintMesh, {}, [128, 128], true); const mt2 = mt; mt2.repeat.set(24, 30);
      deform(pg, bend);
      const panel = new THREE.Mesh(pg, mat('meshback', { color: 0x1d1e20, roughness: 0.7, alphaMap: mt2, alphaTest: 0.5, side: THREE.DoubleSide }));
      back.add(panel);
      // lumbar pad
      const lum = TXT.roundedBox(0.34, 0.07, 0.025, 0.012, M.plastic(0x222224), { segments: 2 });
      deform(lum.geometry, (v) => { v.z += 0.55 * v.x * v.x; }); lum.position.set(0, 0.17, 0.035); back.add(lum);
    } else {
      const pieces = exec ? [[0.52, 0.8, 0.1, 0.0]] : [[0.46, 0.5, 0.075, 0.0]];
      pieces.forEach(([w, h, d, y0]) => {
        const pc = TXT.roundedBox(w, h, d, exec ? 0.05 : 0.032, cover, { segments: exec ? 6 : 4 });
        deform(pc.geometry, (v) => {
          v.z += 0.5 * v.x * v.x;
          v.z += 0.02 * Math.exp(-(((v.y + (exec ? 0.18 : 0.08)) / 0.1) ** 2));
          if (exec) {
            // narrower shoulders toward the top, channel stitching as soft grooves
            const t = (v.y + h / 2) / h; v.x *= 1 - 0.14 * t * t;
            if (v.z > 0.01) { const ph = (v.y + h / 2) / (h / 5); const gv = Math.abs(ph - Math.round(ph)); v.z -= 0.012 * Math.exp(-((gv / 0.08) ** 2)) * (Math.abs(v.x) < w / 2 - 0.05 ? 1 : 0); }
          }
        });
        if (cover.map) K.uvBox(pc.geometry, 0.3);
        pc.position.set(0, y0 + h / 2, 0); back.add(pc);
      });
      const shellBack = TXT.roundedBox(exec ? 0.5 : 0.44, exec ? 0.78 : 0.48, 0.03, 0.012, shell, { segments: 2 });
      deform(shellBack.geometry, (v) => { v.z += 0.5 * v.x * v.x; });
      shellBack.position.set(0, (exec ? 0.39 : 0.25), -0.05); back.add(shellBack);
    }
    // spine from the mechanism to the back
    rbox(0.07, 0.024, 0.2, 0.008, M.plastic(0x1c1c1e), 0, 0.382, -0.17, g);
    const spine = rbox(0.07, 0.3, 0.024, 0.008, M.plastic(0x1c1c1e), 0, 0.37, -0.29, g); spine.rotation.x = tilt;
    // arms
    if (o.arms !== false) {
      for (const s of [-1, 1]) {
        const ax = s * (sw / 2 + 0.035);
        rbox(0.06, 0.02, 0.06, 0.006, baseMat, s * (sw / 2 - 0.0), 0.388, -0.02, g);
        rbox(0.028, 0.23, 0.05, 0.01, baseMat, ax, 0.39, -0.02, g);
        rbox(0.075, 0.032, 0.27, 0.014, exec ? M.leather(0x1e1814) : M.plastic(0x202022), ax, 0.62, 0.0, g, 3);
      }
    }
    return g;
  }

  /* ================================================================================== DAIS */
  K.define('hearing_dais', {
    size: [10.5, 1.6, 4],
    options: { seats: 5, curve: 7, wood: 0x6b4426, carpet: 0x3b3f47, chairs: true, mics: true, plates: true, steps: true },
    note: 'Commissioners court or council dais: a raised millwork bench, concave toward the audience (curve = front radius in metres, 0 = straight), raised panel modesty front with pilasters, a transaction ledge with blank brass nameplates, gooseneck microphones and high back leather chairs on a carpeted riser. seats 3 to 9.',
    make(o, r) {
      const n = Math.max(3, Math.min(9, Math.round(o.seats || 5)));
      const Rf = o.curve == null ? 7 : o.curve, curved = Rf > 0.5;
      const pitch = 1.5, half = n * pitch / 2;
      const wood = M.veneer(o.wood != null ? o.wood : 0x6b4426), darkWood = M.veneer(new THREE.Color(o.wood != null ? o.wood : 0x6b4426).multiplyScalar(0.55).getHex());
      const carpet = mat('carpet' + (o.carpet || 0x3b3f47), { color: o.carpet != null ? o.carpet : 0x3b3f47, roughness: 1, map: ltex('weave', paintWeave, {}, [256, 256]) });
      const g = new THREE.Group();
      const H = 1.1, riser = 0.3, ledgeD = 0.36;
      // arc position s along the front, depth rr behind it
      const P = (s, rr) => {
        if (!curved) return { x: s, z: -rr, rot: 0 };
        const a = s / Rf; return { x: (Rf + rr) * Math.sin(a), z: Rf - (Rf + rr) * Math.cos(a), rot: -a };
      };
      // an extruded band between depths r0 and r1, arc range s0..s1, from y0 to y0 + h
      function band(s0, s1, r0, r1, y0, h, material) {
        const pts = [], N = curved ? 64 : 1;
        for (let i = 0; i <= N; i++) { const p = P(s0 + (s1 - s0) * i / N, r0); pts.push(new THREE.Vector2(p.x, -p.z)); }
        for (let i = N; i >= 0; i--) { const p = P(s0 + (s1 - s0) * i / N, r1); pts.push(new THREE.Vector2(p.x, -p.z)); }
        const geo = new THREE.ExtrudeGeometry(new THREE.Shape(pts), { depth: h, bevelEnabled: true, bevelThickness: 0.006, bevelSize: 0.006, bevelSegments: 2, curveSegments: 4 });
        geo.rotateX(-Math.PI / 2); geo.translate(0, y0, 0);
        geo.computeVertexNormals();
        K.uvBox(geo, 1.2);
        const m = new THREE.Mesh(geo, material); g.add(m); return m;
      }
      // riser platform and its carpet
      band(-half - 0.12, half + 0.12, 0.2, 2.9, 0, riser - 0.012, darkWood);
      band(-half - 0.1, half + 0.1, 0.22, 2.88, riser - 0.012, 0.01, carpet);
      // the front: one faceted millwork section per seat
      for (let i = 0; i < n; i++) {
        const sC = -half + pitch * (i + 0.5);
        const A = P(sC - pitch / 2, 0), B = P(sC + pitch / 2, 0);
        const chord = Math.hypot(B.x - A.x, B.z - A.z);
        const f = new THREE.Group(); f.position.set((A.x + B.x) / 2, 0, (A.z + B.z) / 2); f.rotation.y = P(sC, 0).rot; g.add(f);
        box(chord + 0.01, 0.09, 0.3, mat('toe', { color: 0x151312, roughness: 0.8 }), 0, 0, -0.2, f);           // recessed toe kick
        box(chord + 0.01, H - 0.09, 0.05, wood, 0, 0.09, -0.025, f);                                             // carcass face
        box(chord, 0.035, 0.05, wood, 0, 0.09, 0.012, f);                                                        // base rail
        rbox(chord, 0.045, 0.03, 0.01, wood, 0, H - 0.1, 0.012, f);                                              // top rail
        const pw = chord / 2 - 0.16;
        for (const sx of [-1, 1]) {
          const cx = sx * chord / 4;
          [[0.2, 0.17], [0.44, 0.52]].forEach(([y0, ph]) => {
            const panel = rbox(pw, ph, 0.024, 0.01, wood, cx, y0, 0.004, f);
            deform(panel.geometry, (v) => { if (v.z > 0) { const ex = Math.min(1, (pw / 2 - Math.abs(v.x)) / 0.05), ey = Math.min(1, (ph / 2 - Math.abs(v.y)) / 0.05); v.z -= 0.009 * (1 - Math.min(ex, ey)); } });
            K.uvBox(panel.geometry, 1.2);
            // bolection molding
            const mw = 0.022;
            box(pw + 2 * mw, mw, 0.02, wood, cx, y0 - mw, 0.01, f); box(pw + 2 * mw, mw, 0.02, wood, cx, y0 + ph, 0.01, f);
            box(mw, ph, 0.02, wood, cx - pw / 2 - mw / 2, y0, 0.01, f); box(mw, ph, 0.02, wood, cx + pw / 2 + mw / 2, y0, 0.01, f);
          });
        }
        // pilaster at this facet's left joint (and the right end)
        const pil = (x) => { rbox(0.1, H - 0.1, 0.05, 0.012, wood, x, 0.09, 0.02, f, 2); rbox(0.13, 0.05, 0.07, 0.01, wood, x, 0.09, 0.02, f); };
        pil(-chord / 2); if (i === n - 1) pil(chord / 2);
        // end returns close the carcass
        if (i === 0 || i === n - 1) box(0.05, H, ledgeD, wood, (i === 0 ? -1 : 1) * (chord / 2 + 0.02), 0, -ledgeD / 2, f);
        // knee space side panel behind (under the work surface)
        box(0.03, 1.0 - riser, 0.55, darkWood, chord / 2 - 0.02, riser, -0.7, f);
      }
      // transaction ledge and the work surface behind it (continuous, follow the curve)
      band(-half - 0.04, half + 0.04, -0.07, ledgeD - 0.02, H, 0.045, wood);
      band(-half, half, ledgeD - 0.04, 0.95, 0.99, 0.035, wood);
      if (o.steps !== false) {
        for (let k = 0; k < 2; k++) band(-half - 0.12 - 0.3 * (k + 1), -half - 0.12 - 0.3 * k + 0.001, 0.6, 1.8, 0, riser * (2 - k) / 3, darkWood);
      }
      // per seat furniture
      for (let i = 0; i < n; i++) {
        const sC = -half + pitch * (i + 0.5);
        if (o.plates !== false) {
          const p = P(sC + (r() - 0.5) * 0.1, 0.05);
          const plate = new THREE.Group(); plate.position.set(p.x, H + 0.045, p.z); plate.rotation.y = p.rot; g.add(plate);
          const prof = [[-0.035, 0], [0.035, 0], [0.0, 0.075]];
          const blk = new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape(prof.map((q) => new THREE.Vector2(q[0], q[1]))), { depth: 0.3, bevelEnabled: true, bevelThickness: 0.003, bevelSize: 0.003, bevelSegments: 2 }), darkWood);
          blk.geometry.rotateY(Math.PI / 2); blk.geometry.translate(-0.15, 0, 0); K.uvBox(blk.geometry, 1.2); plate.add(blk);
          const face = TXT.roundedBox(0.27, 0.062, 0.003, 0.0012, mat('plateBrass', { color: 0xc8a45e, metalness: 1, roughness: 0.22 }), { segments: 1 });
          face.position.set(0, 0.036, 0.018); face.rotation.x = -Math.atan2(0.035, 0.075); plate.add(face);
        }
        const pm = P(sC + 0.25, 0.46);
        if (o.mics !== false) gooseneck(g, pm.x, 1.025, pm.z, pm.rot, { h: 0.36 });
        // paper and a water glass on the work surface
        const pp = P(sC - 0.2, 0.62);
        const paper = box(0.216, 0.004, 0.279, mat('paperTop', { color: 0xffffff, roughness: 0.9, map: ltex('page', paintPage, {}, [256, 330]) }), pp.x, 1.025, pp.z, g);
        paper.rotation.y = pp.rot + (r() - 0.5) * 0.3;
        if (r() < 0.7) {
          const gp = P(sC + 0.5, 0.55);
          lathe([[0, 0], [0.032, 0], [0.036, 0.12], [0.034, 0.12], [0.03, 0.004], [0, 0.004]], mat('glassCup', { color: 0xdfe8ea, transparent: true, opacity: 0.35, roughness: 0.05, metalness: 0.1 }), 32, g).position.set(gp.x, 1.025, gp.z);
        }
        if (o.chairs !== false) {
          const pc = P(sC + (r() - 0.5) * 0.2, 1.1 + r() * 0.15);
          const ch = makeChair({ style: 'exec', color: 0x2a1e17 }, r);
          ch.position.set(pc.x, riser, pc.z); ch.rotation.y = pc.rot + (r() - 0.5) * 0.25; g.add(ch);
        }
      }
      return centre(g);
    },
  });

  /* ================================================================================ PODIUM */
  K.define('podium', {
    size: [0.66, 1.52, 0.56],
    options: { wood: 0x6b4426, seal: true, mic: true },
    note: 'Speaker lectern: a raked veneer body wider at the top, sloped reading desk with a book stop, raised front panel with an optional blank round seal, plinth, and a gooseneck microphone. The speaker stands at -z.',
    make(o, r) {
      const g = new THREE.Group();
      const wood = M.veneer(o.wood != null ? o.wood : 0x6b4426);
      const W = 0.6;
      // side profile in (z, y): audience face raked forward, reading desk falling toward the speaker at -z
      const prof = [[-0.2, 0.08], [0.2, 0.08], [0.26, 1.2], [0.2, 1.205], [-0.24, 1.085], [-0.245, 1.07], [-0.2, 0.2]];
      const geo = new THREE.ExtrudeGeometry(new THREE.Shape(prof.map((p) => new THREE.Vector2(p[0], p[1]))),
        { depth: W, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.008, bevelSegments: 2 });
      geo.rotateY(-Math.PI / 2); geo.translate(W / 2, 0, 0); geo.computeVertexNormals(); K.uvBox(geo, 1.2);
      g.add(new THREE.Mesh(geo, wood));
      const rake = Math.atan2(0.06, 1.12);
      const front = new THREE.Group(); front.position.set(0, 0.08, 0.2 + 0.006); front.rotation.x = rake; g.add(front);
      const pw = W - 0.14, ph = 0.74;
      rbox(pw, ph, 0.02, 0.008, wood, 0, 0.14, 0.004, front);
      const mw = 0.022;
      box(pw + 2 * mw, mw, 0.018, wood, 0, 0.14 - mw, 0.006, front); box(pw + 2 * mw, mw, 0.018, wood, 0, 0.14 + ph, 0.006, front);
      box(mw, ph, 0.018, wood, -pw / 2 - mw / 2, 0.14, 0.006, front); box(mw, ph, 0.018, wood, pw / 2 + mw / 2, 0.14, 0.006, front);
      if (o.seal !== false) { const s = sealDisc({ d: 0.3, finish: 'gold' }); s.position.set(0, 0.55, 0.016); front.add(s); }
      // crown moulding under the desk edge and the plinth
      rbox(W + 0.03, 0.035, 0.05, 0.01, wood, 0, 1.13, 0.245, g);
      rbox(0.7, 0.08, 0.52, 0.01, M.veneer(new THREE.Color(o.wood != null ? o.wood : 0x6b4426).multiplyScalar(0.5).getHex()), 0, 0, 0.0, g);
      const deskAng = Math.atan2(0.12, 0.5);
      rbox(W + 0.02, 0.03, 0.025, 0.008, wood, 0, 1.075, -0.245, g);
      const note = box(0.216, 0.002, 0.279, mat('paperTop', { color: 0xffffff, roughness: 0.9, map: ltex('page', paintPage, {}, [256, 330]) }), 0, 0, 0, null);
      note.position.set(0.02, 1.142, -0.02); note.rotation.x = -deskAng; note.rotation.y = 0.04; g.add(note);
      if (o.mic !== false) {
        const mg = gooseneck(g, 0, 0, 0, 0, { h: 0.34, base: false });
        mg.position.set(0.0, 1.2, 0.215); mg.rotation.x = -0.2;
        rbox(0.05, 0.02, 0.04, 0.006, M.black(), 0, 1.19, 0.215, g);
      }
      return g;
    },
  });

  // a round plaque: rope rim, raised ring, blank field; faces +z, centre at origin
  function sealDisc(o) {
    const d = o.d || 0.9, R = d / 2, g = new THREE.Group();
    const metal = o.finish === 'wood' ? M.veneer(0x5c3a20) : o.finish === 'gold'
      ? mat('sealGold', { color: 0xd4af62, metalness: 1, roughness: 0.3 }) : M.bronze();
    const field = o.finish === 'wood' ? M.veneer(0x70482a) : o.finish === 'gold'
      ? mat('sealGoldField', { color: 0xc7a257, metalness: 1, roughness: 0.55 }) : mat('bronzeField', { color: 0x7a5732, metalness: 1, roughness: 0.62 });
    const t = Math.max(0.012, d * 0.035);
    // body: lathe profile in (radius, height along +z)
    const prof = [[0, t * 0.55], [R * 0.62, t * 0.55], [R * 0.64, t * 0.8], [R * 0.66, t * 0.8], [R * 0.68, t * 0.55], [R * 0.84, t * 0.55],
                  [R * 0.86, t * 0.95], [R * 0.9, t * 0.95], [R * 0.92, t * 0.6], [R * 0.99, t * 0.5], [R, t * 0.2], [R, 0], [0, 0]];
    const body = lathe(prof.map((p) => [p[0], p[1]]), metal, 96, null);
    body.rotation.x = Math.PI / 2; g.add(body);   // lathe y -> +z
    const inner = new THREE.Mesh(new THREE.CircleGeometry(R * 0.62, 64), field); inner.position.z = t * 0.551; g.add(inner);
    const band = new THREE.Mesh(new THREE.RingGeometry(R * 0.68, R * 0.84, 96), field); band.position.z = t * 0.551; g.add(band);
    // rope moulding on the rim
    const rope = new THREE.TorusGeometry(R * 0.955, t * 0.28, 10, 360);
    deform(rope, (v) => { const a = Math.atan2(v.y, v.x); const rr = Math.hypot(v.x, v.y); const tw = Math.sin(a * 90 + Math.atan2(v.z, rr - R * 0.955) * 1) * t * 0.06;
      const k = (rr + tw) / rr; v.x *= k; v.y *= k; });
    const ropeM = new THREE.Mesh(rope, metal); ropeM.position.z = t * 0.62; g.add(ropeM);
    // a ring of small stars in the legend band
    if (o.stars !== false) {
      const star = []; for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + Math.PI / 2, rr = i % 2 ? 0.4 : 1; star.push(new THREE.Vector2(Math.cos(a) * rr, Math.sin(a) * rr)); }
      const sg = new THREE.ExtrudeGeometry(new THREE.Shape(star), { depth: 0.25, bevelEnabled: false });
      const sm = R * 0.035, list = [];
      const ns = 24;
      for (let i = 0; i < ns; i++) { const a = i / ns * TAU; const m4 = new THREE.Matrix4().compose(new THREE.Vector3(Math.cos(a) * R * 0.76, Math.sin(a) * R * 0.76, t * 0.55),
        new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, a - Math.PI / 2)), new THREE.Vector3(sm, sm, sm * 0.5)); list.push(m4); }
      const im = new THREE.InstancedMesh(sg, metal, ns); list.forEach((m4, i) => im.setMatrixAt(i, m4)); g.add(im);
    }
    return g;
  }

  K.define('seal_plaque', {
    size: [0.9, 0.9, 0.04],
    options: { d: 0.9, finish: 'bronze', stars: true, backer: false },
    note: 'A round seal plaque for a wall: rope moulded rim, raised rings, a ring of small stars in the legend band and a BLANK centre field. finish bronze | gold | wood. Faces +z, lowest point at y = 0; raise it to hang it (position.y = centre height - d / 2). backer adds a square walnut board behind.',
    make(o) {
      const d = o.d || 0.9, g = new THREE.Group();
      const s = sealDisc({ d, finish: o.finish || 'bronze', stars: o.stars });
      s.position.set(0, d / 2 + (o.backer ? 0.08 : 0), o.backer ? 0.025 : 0); g.add(s);
      if (o.backer) rbox(d + 0.16, d + 0.16, 0.025, 0.008, M.veneer(0x4a2e1a), 0, 0, 0.0, g);
      return g;
    },
  });

  /* ====================================================================== PUBLIC SEATING */
  function stackChair(color, frameMat) {
    const g = new THREE.Group();
    const fab = M.fabric(color);
    const legs = [[-0.21, 0.2], [0.21, 0.2], [-0.2, -0.2], [0.2, -0.2]];
    legs.forEach(([x, z]) => { K.bar([x, 0.012, z * 1.12], [x * 0.96, 0.44, z], 0.011, frameMat, 7, g); cyl(0.013, 0.013, 0.012, M.rubber(), x, 0, z * 1.12, 10, g); });
    K.bar([-0.2, 0.44, 0.2], [0.2, 0.44, 0.2], 0.011, frameMat, 7, g); K.bar([-0.2, 0.44, -0.2], [0.2, 0.44, -0.2], 0.011, frameMat, 7, g);
    K.bar([-0.2, 0.44, 0.2], [-0.2, 0.44, -0.2], 0.011, frameMat, 7, g); K.bar([0.2, 0.44, 0.2], [0.2, 0.44, -0.2], 0.011, frameMat, 7, g);
    // back uprights, curved back
    for (const s of [-1, 1]) K.bar([s * 0.2, 0.44, -0.2], [s * 0.19, 0.88, -0.27], 0.011, frameMat, 7, g);
    const seat = TXT.roundedBox(0.46, 0.06, 0.45, 0.025, fab, { segments: 3 });
    deform(seat.geometry, (v) => { if (v.z > 0.1) v.y -= (v.z - 0.1) ** 2 * 1.2; }); K.uvBox(seat.geometry, 0.3);
    seat.position.set(0, 0.48, 0.005); g.add(seat);
    const back = TXT.roundedBox(0.44, 0.3, 0.05, 0.022, fab, { segments: 3 });
    deform(back.geometry, (v) => { v.z += 0.45 * v.x * v.x; }); K.uvBox(back.geometry, 0.3);
    back.position.set(0, 0.72, -0.25); back.rotation.x = -0.14; g.add(back);
    return g;
  }
  function pew(len, wood) {
    const g = new THREE.Group();
    for (const s of [-1, 1]) {
      const prof = [[-0.3, 0], [0.26, 0], [0.26, 0.44], [0.2, 0.46], [-0.18, 0.46], [-0.26, 0.92], [-0.3, 0.95], [-0.33, 0.92]];
      const e = new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape(prof.map((p) => new THREE.Vector2(p[0], p[1]))), { depth: 0.05, bevelEnabled: true, bevelThickness: 0.006, bevelSize: 0.006, bevelSegments: 2 }), wood);
      e.geometry.rotateY(-Math.PI / 2); e.geometry.computeVertexNormals(); K.uvBox(e.geometry, 1.2);
      e.position.set(s * len / 2 + (s > 0 ? 0.05 : 0), 0, 0); g.add(e);
    }
    rbox(len, 0.04, 0.44, 0.012, wood, 0, 0.42, 0.02, g);
    const back = rbox(len, 0.42, 0.03, 0.01, wood, 0, 0.48, -0.24, g); back.rotation.x = -0.18;
    rbox(len, 0.05, 0.08, 0.012, wood, 0, 0.88, -0.32, g);
    box(len, 0.12, 0.02, wood, 0, 0.28, 0.2, g);
    return g;
  }
  K.define('public_seating', {
    size: [5.6, 0.95, 2.9],
    options: { rows: 3, perRow: 8, aisle: true, type: 'chairs', color: 0x3a4658, frame: 'chrome', wood: 0x6b4426 },
    note: 'Rows of public seating facing +z (toward the dais): padded stacking chairs on chrome or black tube frames, or wooden pews (type: pews). A centre aisle splits each row. Instanced; a few chairs sit slightly askew.',
    make(o, r) {
      const rows = Math.max(1, o.rows || 3), per = Math.max(1, o.perRow || 8), aisle = o.aisle !== false;
      const g = new THREE.Group(), pitch = 0.56, rowP = 0.95;
      // with an aisle, the chairs split into two blocks either side of it, the extra one of an odd row on the right
      const xs = [];
      if (aisle) {
        const nl = Math.floor(per / 2), nr = per - nl;
        for (let i = 0; i < nl; i++) xs.push(-0.45 - (nl - 1 - i) * pitch - pitch / 2);
        for (let i = 0; i < nr; i++) xs.push(0.45 + i * pitch + pitch / 2);
      } else for (let i = 0; i < per; i++) xs.push((i - (per - 1) / 2) * pitch);
      if (o.type === 'pews') {
        const wood = M.veneer(o.wood != null ? o.wood : 0x6b4426);
        const lenSide = (per / (aisle ? 2 : 1)) * pitch;
        for (let j = 0; j < rows; j++) {
          const z = (j - (rows - 1) / 2) * -rowP;
          if (aisle) for (const s of [-1, 1]) { const p = pew(lenSide, wood); p.position.set(s * (lenSide / 2 + 0.45), 0, z); g.add(p); }
          else { const p = pew(lenSide, wood); p.position.set(0, 0, z); g.add(p); }
        }
        return g;
      }
      const frame = o.frame === 'black' ? M.plastic(0x1c1c1e) : M.chrome();
      const proto = stackChair(o.color != null ? o.color : 0x3a4658, frame);
      const parts = bake(proto), list = [];
      for (let j = 0; j < rows; j++) for (let i = 0; i < per; i++) {
        const z = (j - (rows - 1) / 2) * -rowP;
        const askew = r() < 0.2;
        list.push(mat4(xs[i] + (r() - 0.5) * 0.03 + (askew ? (r() - 0.5) * 0.08 : 0), 0, z + (r() - 0.5) * 0.03 + (askew ? r() * 0.1 : 0),
          (r() - 0.5) * 0.04 + (askew ? (r() - 0.5) * 0.3 : 0)));
      }
      instanceBaked(parts, list, g);
      return g;
    },
  });

  /* ===================================================================== OFFICE FURNITURE */
  K.define('office_chair', {
    size: [0.66, 1.0, 0.66],
    options: { style: 'task', color: 0x2d3440, arms: true },
    note: 'Swivel office chair facing +z: five star base on twin wheel casters, telescoping gas lift, tilt mechanism with knob and lever, waterfall seat, curved backrest with lumbar, T arms. style task (fabric) | mesh | exec (high back leather on polished aluminium).',
    make(o, r) { return makeChair(o, r); },
  });

  function pull(parent, x, y, z, w, material) {
    K.bar([x - w / 2, y, z + 0.028], [x + w / 2, y, z + 0.028], 0.005, material, 12, parent).rotation.z = Math.PI / 2;
    for (const s of [-1, 1]) K.bar([x + s * w / 2, y, z], [x + s * w / 2, y, z + 0.03], 0.0045, material, 10, parent);
  }
  K.define('desk', {
    size: [1.52, 0.76, 0.76],
    options: { w: 1.52, d: 0.76, h: 0.76, pedestal: 'right', wood: 0x5e3b22, pulls: 'brushed' },
    note: 'Office desk (60 x 30 in): bevelled veneer top, drawer pedestal (left | right | both | none) with a pencil drawer and a file drawer, bar pulls, recessed toe kick, a panel leg and a modesty panel, and a cable grommet. Drawers face +z, so the sitter is at +z facing -z.',
    make(o, r) {
      const W = o.w || 1.52, D = o.d || 0.76, Hh = o.h || 0.76;
      const g = new THREE.Group();
      const wood = M.veneer(o.wood != null ? o.wood : 0x5e3b22), metal = o.pulls === 'black' ? M.black() : M.alu(0xa9acaf);
      rbox(W, 0.032, D, 0.008, wood, 0, Hh - 0.032, 0, g, 3);
      const side = o.pedestal || 'right';
      const peds = side === 'both' ? [-1, 1] : side === 'left' ? [-1] : side === 'right' ? [1] : [];
      const pw = 0.42, top = Hh - 0.032;
      for (const s of [-1, 1]) {
        const x = s * (W / 2 - (peds.includes(s) ? pw / 2 : 0.018) - 0.01);
        if (peds.includes(s)) {
          box(pw, top - 0.07, D - 0.04, wood, x, 0.07, 0, g);
          box(pw - 0.04, 0.07, D - 0.1, mat('toe', { color: 0x151312, roughness: 0.8 }), x, 0, 0, g);
          // drawers face the sitter at -z
          const fz = -(D - 0.04) / 2;
          const hs = [0.16, 0.13, top - 0.07 - 0.3 - 0.012];
          let y = top - 0.006;
          const ajar = Math.floor(r() * 4);
          hs.forEach((hh, k) => {
            y -= hh; const out = ajar === k ? 0.04 : 0;
            rbox(pw - 0.012, hh - 0.006, 0.02, 0.004, wood, x, y + 0.003, fz - 0.01 - out, g);
            pull(g, x, y + hh - Math.min(0.05, hh / 2), fz - 0.02 - out, 0.13, metal);
          });
          y -= 0; // done
        } else {
          box(0.036, top, D - 0.04, wood, x, 0, 0, g);
        }
      }
      // modesty panel toward +z, and centre pencil drawer
      box(W - 0.06, top - 0.3, 0.02, wood, 0, 0.3, D / 2 - 0.06, g);
      const cw = W - (peds.length === 2 ? 2 * pw : peds.length ? pw + 0.05 : 0.08) - 0.04;
      const cx = peds.length === 1 ? -peds[0] * (pw - 0.05) / 2 : 0;
      rbox(cw, 0.07, 0.02, 0.004, wood, cx, top - 0.078, -(D - 0.04) / 2 - 0.01, g);
      pull(g, cx, top - 0.043, -(D - 0.04) / 2 - 0.02, 0.2, metal);
      // grommet
      const gr = new THREE.Mesh(new THREE.TorusGeometry(0.03, 0.005, 8, 32), M.black()); gr.rotation.x = Math.PI / 2;
      gr.position.set(W * 0.3, Hh + 0.001, D / 2 - 0.1); g.add(gr);
      const hole = new THREE.Mesh(new THREE.CircleGeometry(0.03, 32), mat('holeDark', { color: 0x050505, roughness: 1 })); hole.rotation.x = -Math.PI / 2;
      hole.position.set(W * 0.3, Hh + 0.0008, D / 2 - 0.1); g.add(hole);
      g.rotation.y = Math.PI; const out = new THREE.Group(); out.add(g);
      return out;
    },
  });

  K.define('conference_table', {
    size: [4.8, 1.0, 2.8],
    options: { seats: 8, shape: 'boat', wood: 0x5e3b22, chairs: true, chairStyle: 'task', chairColor: 0x262b33 },
    note: 'Boardroom table (shape boat | rect) with a bevelled veneer top, two panel bases on plinths, a flush power and data box, and office chairs pulled up around it (seats 4 to 14, ends seated at 8 and up), each a little askew.',
    make(o, r) {
      const seats = Math.max(4, Math.min(14, o.seats || 8));
      const ends = seats >= 8 ? 2 : 0, perSide = Math.ceil((seats - ends) / 2);
      const L = Math.max(2.2, perSide * 0.8 + 0.8), Wd = 1.2;
      const g = new THREE.Group();
      const wood = M.veneer(o.wood != null ? o.wood : 0x5e3b22), top = 0.74;
      const pts = [];
      if (o.shape === 'rect') {
        const rr = 0.08, hx = L / 2, hz = Wd / 2;
        const corners = [[hx - rr, hz - rr, 0], [-hx + rr, hz - rr, Math.PI / 2], [-hx + rr, -hz + rr, Math.PI], [hx - rr, -hz + rr, 1.5 * Math.PI]];
        corners.forEach(([cx, cz, a0]) => { for (let i = 0; i <= 8; i++) { const a = a0 + i / 8 * Math.PI / 2; pts.push(new THREE.Vector2(cx + Math.cos(a) * rr, cz + Math.sin(a) * rr)); } });
      } else {
        const N = 96;
        for (let i = 0; i < N; i++) {
          const a = i / N * TAU, c = Math.cos(a), s = Math.sin(a);
          // superellipse lengthwise, bulged in the middle (boat)
          const x = Math.sign(c) * Math.pow(Math.abs(c), 0.28) * L / 2;
          const w = Wd / 2 * (1 - 0.2 * (x / (L / 2)) ** 2);
          pts.push(new THREE.Vector2(x, Math.sign(s) * Math.pow(Math.abs(s), 0.9) * w));
        }
      }
      const geo = new THREE.ExtrudeGeometry(new THREE.Shape(pts), { depth: 0.035, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.008, bevelSegments: 3, curveSegments: 6 });
      geo.rotateX(-Math.PI / 2); geo.translate(0, top - 0.043, 0); geo.computeVertexNormals(); K.uvBox(geo, 1.2);
      g.add(new THREE.Mesh(geo, wood));
      // apron under the top edge (dark)
      for (const s of [-1, 1]) {
        const bx = s * L * 0.28;
        rbox(0.1, top - 0.1, 0.72, 0.01, wood, bx, 0.06, 0, g);
        rbox(0.2, 0.06, 0.82, 0.01, mat('toe', { color: 0x151312, roughness: 0.8 }), bx, 0, 0, g);
        box(0.3, 0.04, 0.8, wood, bx, top - 0.083, 0, g);
      }
      box(L * 0.56, 0.12, 0.03, wood, 0, top - 0.2, 0, g);
      // power and data box
      rbox(0.34, 0.006, 0.13, 0.003, M.alu(0x8e9296), 0, top, 0, g);
      box(0.3, 0.001, 0.004, M.black(), 0, top + 0.006, 0.0, g);
      if (o.chairs !== false) {
        const style = o.chairStyle || 'task', col = o.chairColor != null ? o.chairColor : 0x262b33;
        const place = (x, z, ry) => { const c = makeChair({ style, color: col }, r); const out = 0.05 + r() * 0.2;
          c.position.set(x + Math.sin(ry) * -out, 0, z + Math.cos(ry) * -out); c.rotation.y = ry + (r() - 0.5) * 0.35; g.add(c); };
        for (let i = 0; i < perSide; i++) {
          const x = (i - (perSide - 1) / 2) * 0.8;
          const hz = o.shape === 'rect' ? Wd / 2 : Wd / 2 * (1 - 0.2 * (x / (L / 2)) ** 2);
          place(x, hz + 0.3, Math.PI);
          if (i < seats - ends - perSide) place(x, -hz - 0.3, 0);
        }
        if (ends) { place(L / 2 + 0.3, 0, -Math.PI / 2); place(-L / 2 - 0.3, 0, Math.PI / 2); }
      }
      return g;
    },
  });

  /* ============================================================================ DEVICES */
  function screenMat(kind, dark, seed) {
    const t = ltex('screen', paintScreen, { kind, dark, seed }, [1024, 640]);
    return mat('screen|' + kind + dark + seed, { color: 0x0a0a0a, roughness: 0.18, metalness: 0.1, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.95 });
  }
  K.define('laptop', {
    size: [0.31, 0.23, 0.26],
    options: { open: 110, finish: 'silver', screen: 'doc', dark: false },
    note: '14 in aluminium laptop at true size: unibody base, recessed keyboard with every key, glass trackpad, hinge, thin lid with a lit display (screen doc | sheet | chart | dash | off; no legible text) and a camera dot. open is the lid angle in degrees.',
    make(o, r) {
      const g = new THREE.Group();
      const shell = o.finish === 'space' ? M.alu(0x5a5d62) : M.alu(0xc4c7ca);
      const Wb = 0.312, Db = 0.221, Tb = 0.0125;
      rbox(Wb, Tb, Db, 0.004, shell, 0, 0, 0, g, 3);
      // keyboard well and keys
      box(0.272, 0.0008, 0.112, M.black(), 0, Tb - 0.0006, -0.035, g);
      const kg = TXT.roundedBox(1, 1, 1, 0.18, null, { segments: 1 });
      const keyMat = mat('keycap', { color: 0x18191b, roughness: 0.5 });
      const mats = [];
      const pitch = 0.0191, kw = 0.0158;
      const rowsDef = [[14, 0.5], [14, 1], [14, 1], [13, 1], [12, 1], [0, 1]];
      let zRow = -0.035 - 0.112 / 2 + 0.008;
      rowsDef.forEach(([count, hk], ri) => {
        const kh = kw * hk;
        const zc = zRow + kh / 2;
        if (ri === 5) {
          // bottom row: modifiers, space, arrows
          const widths = [1, 1, 1, 1.25, 5, 1.25, 1, 1, 1];
          let x = -0.272 / 2 + 0.004;
          widths.forEach((w) => { const ww = pitch * w - (pitch - kw); mats.push(new THREE.Matrix4().compose(new THREE.Vector3(x + ww / 2, Tb + 0.0006, zc), new THREE.Quaternion(), new THREE.Vector3(ww, 0.0016, kh))); x += pitch * w; });
        } else {
          const extra = (0.268 - count * pitch) / 2;
          for (let k = 0; k < count; k++) {
            let ww = kw, x = -0.268 / 2 + k * pitch + kw / 2;
            if (ri >= 2 && (k === 0 || k === count - 1)) { ww = kw + extra * 2; x += k === 0 ? 0 : extra * 2; }
            else if (ri >= 2) x += extra * 2;
            mats.push(new THREE.Matrix4().compose(new THREE.Vector3(x, Tb + 0.0006, zc), new THREE.Quaternion(), new THREE.Vector3(ww, 0.0016, kh)));
          }
        }
        zRow += kh + (pitch - kw);
      });
      const im = new THREE.InstancedMesh(kg, keyMat, mats.length); mats.forEach((m4, i) => im.setMatrixAt(i, m4)); g.add(im);
      // trackpad and front notch
      rbox(0.13, 0.0006, 0.08, 0.008, mat('trackpad', { color: 0xb7babd, metalness: 0.6, roughness: 0.25 }), 0, Tb - 0.0001, 0.058, g, 2).material = o.finish === 'space' ? mat('trackpadS', { color: 0x55585c, metalness: 0.6, roughness: 0.25 }) : mat('trackpad', { color: 0xb7babd, metalness: 0.6, roughness: 0.25 });
      // hinge barrel
      const hinge = cyl(0.0055, 0.0055, 0.24, mat('hinge', { color: 0x2a2b2d, metalness: 0.5, roughness: 0.4 }), 0, 0, 0, 24, null);
      hinge.rotation.z = Math.PI / 2; hinge.position.set(0, Tb, -Db / 2 + 0.006); g.add(hinge);
      // lid, pivoting on the back edge
      const lid = new THREE.Group(); lid.position.set(0, Tb, -Db / 2 + 0.006);
      const ang = ((o.open != null ? o.open : 110) - 90) * Math.PI / 180;
      lid.rotation.x = -ang; g.add(lid);
      const Hl = 0.215;
      rbox(Wb, Hl, 0.0055, 0.004, shell, 0, 0.002, -0.0035, lid, 3);
      box(Wb - 0.004, Hl - 0.004, 0.0008, mat('bezel', { color: 0x0b0b0c, roughness: 0.15 }), 0, 0.004, 0.0, lid);
      if (o.screen !== 'off') {
        const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.296, 0.185), screenMat(o.screen || 'doc', !!o.dark, o.seed || 1));
        scr.position.set(0, 0.004 + 0.012 + 0.185 / 2, 0.0006); lid.add(scr);
      }
      cyl(0.0012, 0.0012, 0.0004, mat('cam', { color: 0x050507, roughness: 0.1 }), 0, 0, 0, 12, null).position.set(0, 0.211, 0.0008);
      const cam = new THREE.Mesh(new THREE.CircleGeometry(0.0013, 16), mat('cam', { color: 0x050507, roughness: 0.1 })); cam.position.set(0, 0.2105, 0.0006); lid.add(cam);
      // rubber feet
      [[-0.13, -0.09], [0.13, -0.09], [-0.13, 0.09], [0.13, 0.09]].forEach(([x, z]) => cyl(0.006, 0.006, 0.001, M.rubber(), x, -0.0008, z, 12, g));
      return centre(g);
    },
  });

  K.define('monitor', {
    size: [0.62, 0.52, 0.2],
    options: { inches: 27, screen: 'chart', dark: true, finish: 'black' },
    note: 'Desktop monitor (27 in default) on a stand: thin bezel front with a lit display (screen chart | dash | doc | sheet | off; no legible text), a bulged rear housing with vents, a slim neck and a flat base. Faces +z.',
    make(o) {
      const g = new THREE.Group();
      const diag = (o.inches || 27) * 0.0254, sw = diag * 16 / Math.hypot(16, 9), sh = diag * 9 / Math.hypot(16, 9);
      const body = o.finish === 'silver' ? M.alu(0xbfc2c5) : M.plastic(0x1a1b1d);
      const y0 = 0.1;
      const head = new THREE.Group(); head.position.set(0, y0 + (sh + 0.03) / 2, 0); head.rotation.x = -0.06; g.add(head);
      rbox(sw + 0.012, sh + 0.03, 0.012, 0.004, body, 0, -(sh + 0.03) / 2, 0, head, 2);
      box(sw + 0.004, sh + 0.004, 0.0006, mat('bezel', { color: 0x0b0b0c, roughness: 0.15 }), 0, -(sh + 0.03) / 2 + 0.024, 0.0062, head);
      if (o.screen !== 'off') {
        const scr = new THREE.Mesh(new THREE.PlaneGeometry(sw, sh), screenMat(o.screen || 'chart', o.dark !== false, 3));
        scr.position.set(0, -(sh + 0.03) / 2 + 0.026 + sh / 2, 0.0066); head.add(scr);
      }
      const led = new THREE.Mesh(new THREE.CircleGeometry(0.0015, 12), mat('pwrled', { color: 0x001100, emissive: 0xffffff, emissiveIntensity: 1.2 }));
      led.position.set(sw / 2 - 0.02, -(sh + 0.03) / 2 + 0.008, 0.0065); head.add(led);
      const rear = TXT.roundedBox(sw * 0.7, sh * 0.72, 0.045, 0.02, body, { segments: 3 });
      rear.position.set(0, -0.01, -0.028); head.add(rear);
      // THE STAND IS ONE PIECE FROM THE BASE TO THE HOUSING (2026-10-02). The neck used to start
      // 65 mm above the foot block and stand 11 mm behind the rear housing, tilted away from it, so
      // carousel no. 40's frame 3 printed a monitor floating with no neck above a black slab. It now
      // rises from the foot block, upright, its face buried in the housing's back, and a hinge
      // barrel crosses where the two meet, as a real stand's tilt hinge does.
      const hy = y0 + (sh + 0.03) / 2 - 0.01, rearBack = -0.028 - 0.0225;      // the housing's centre height and back face
      const nTop = hy + 0.02, nz = rearBack - 0.009 + 0.006;                    // 6 mm into the housing
      const neck = rbox(0.06, nTop - 0.012, 0.018, 0.006, body, 0, 0.012, nz, g, 2);
      const hinge = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.011, 0.075, 18), body);
      hinge.rotation.z = Math.PI / 2; hinge.position.set(0, hy, nz - 0.002); hinge.castShadow = true; g.add(hinge);
      const base = TXT.roundedBox(0.25, 0.012, 0.19, 0.03, body, { segments: 3 });
      base.position.set(0, 0.006, -0.04); g.add(base);
      rbox(0.07, 0.03, 0.05, 0.008, body, 0, 0.006, nz, g);
      return centre(g);
    },
  });

  /* ======================================================================= CLINICAL CART */
  /* `workstation_cart`, LIFTED 2026-10-10 by the weekly machine pass from carousel no. 47's chassis
   * (assets/js/deck/2026-10-09-chart.js), where it carried all nine frames, AT THE JUDGES' NAMED FIX.
   * Every judge named the monitor back in every round: "a flat monitor back with no leak", "a
   * primitive vented monitor back", "a flat monitor back with a stamped grille", "the monitor back a
   * flat plate, the battery a block". Their fix, in their words: "a bevelled housing with VESA mount,
   * vents and cable run, its rim leaking light", "a moulded rear with a cool rim", "seams and scuffing
   * on the battery and surface". So the rear is now a moulded cover, a pillow that tapers from the
   * front shell to a raised electronics bay, with a parting line round the shell, recessed louvre
   * vents either side of the bay, a VESA plate on four screws carried by a tilt bracket and riser, a
   * cable from a strain relief down the arm and clipped down the post, and, when the screen is lit, a
   * soft cool leak round the housing's edge that falls off over a few centimetres. The battery has a
   * parting line, a grip recess, a latch and a blank label, and coat and surface carry scuffs.
   * The options are the chassis's own, so a deck written against it builds unchanged. */
  function paintCoat(x, W, H, r, o) {
    // powder coat or moulded ABS in `base`, with the scuffs a cart picks up against door frames:
    // lighter rubbing, short dark scratches, a few nicks
    x.fillStyle = o.base || '#dcded9'; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 700; i++) {
      const v = r() < 0.5 ? '120,122,118' : '255,255,255';
      x.fillStyle = 'rgba(' + v + ',' + (0.015 + r() * 0.025).toFixed(3) + ')'; x.fillRect(r() * W, r() * H, 4 + r() * 40, 2 + r() * 8);
    }
    x.lineWidth = 1.2;
    for (let k = 0; k < 70; k++) {
      const px = r() * W, py = r() * H, a = (r() - 0.5) * 0.6, l = 8 + r() * 40;
      x.strokeStyle = 'rgba(90,92,88,' + ((0.12 + r() * 0.2) * (o.soft || 1)).toFixed(3) + ')';
      x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke();
    }
    for (let n = 0; n < 12; n++) { x.fillStyle = 'rgba(60,60,58,' + (0.12 + r() * 0.18).toFixed(2) + ')'; x.beginPath(); x.arc(r() * W, r() * H, 0.6 + r() * 1.2, 0, TAU); x.fill(); }
  }
  function rrPath(x, X, Y, w, h, rad) {
    x.beginPath(); x.moveTo(X + rad, Y); x.arcTo(X + w, Y, X + w, Y + h, rad); x.arcTo(X + w, Y + h, X, Y + h, rad);
    x.arcTo(X, Y + h, X, Y, rad); x.arcTo(X, Y, X + w, Y, rad); x.closePath();
  }
  function paintAnswer(x, W, H, r, o) {
    // a question in a bubble, an answer of grey bars with citation chips, a sources list. No word,
    // letter or numeral is legible, because a deck never shows a real product's UI
    x.fillStyle = '#f2f5f7'; x.fillRect(0, 0, W, H);
    x.fillStyle = '#e3e8ec'; x.fillRect(0, 0, W, 54); x.fillStyle = '#c9d1d8'; x.fillRect(0, 54, W, 3);
    x.fillStyle = '#e9edf0'; x.fillRect(0, 57, 210, H - 57); x.fillStyle = '#d4dbe0'; x.fillRect(210, 57, 3, H - 57);
    for (let s = 0; s < 9; s++) { x.fillStyle = s === 2 ? '#b9c4cc' : '#d0d7dc'; x.fillRect(22, 92 + s * 58, 160 - (s * 17 % 60), 16); }
    if (!o.blank) {
      x.fillStyle = '#d9e2e8'; rrPath(x, 640, 86, 580, 70, 18); x.fill();
      x.fillStyle = '#8a96a0'; x.fillRect(668, 108, 470, 11); x.fillRect(668, 128, 300, 11);
      let y = 192;
      [5, 4, 5, 3].forEach((n, pi) => {
        for (let l = 0; l < n; l++) {
          const w = l === n - 1 ? 380 + r() * 300 : 860 + r() * 120;
          x.fillStyle = '#5b6670'; x.fillRect(250, y, w, 12);
          if (l === n - 1) { x.fillStyle = '#3d6f9e'; rrPath(x, 262 + w, y - 4, 30, 20, 6); x.fill(); if (pi % 2 === 0) { rrPath(x, 298 + w, y - 4, 30, 20, 6); x.fill(); } }
          y += 26;
        }
        y += 22;
      });
      x.fillStyle = '#c9d1d8'; x.fillRect(250, y, 980, 2); y += 22;
      for (let k = 0; k < 4; k++) {
        x.fillStyle = '#3d6f9e'; rrPath(x, 250, y - 3, 30, 20, 6); x.fill();
        x.fillStyle = '#6b7680'; x.fillRect(296, y, 520 + r() * 300, 11); x.fillStyle = '#a3adb5'; x.fillRect(296, y + 18, 360 + r() * 200, 9); y += 44;
      }
    }
    const gr = x.createRadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 820); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(20,30,40,0.18)');
    x.fillStyle = gr; x.fillRect(0, 0, W, H);
  }
  function paintLeak(x, W, H, r, o) {
    // THE LEAK: white where the housing's edge is, falling to nothing `o.spread` of the card out.
    // The middle is hidden by the housing, so only the falloff round its edge is ever seen.
    x.clearRect(0, 0, W, H);
    const px = o.spread * W, rad = o.rad * W;
    x.filter = 'blur(' + Math.round(px * 0.42) + 'px)';
    x.fillStyle = '#ffffff'; rrPath(x, px, px, W - 2 * px, H - 2 * px, rad); x.fill();
    x.filter = 'none';
  }
  // A rounded rect extruded with a deep bevel: a moulded pillow, its outline `bs` wider at mid depth
  // than at its back face, centred on z = 0. UVs in metres over `tile`, so a scuff is a scuff's size.
  function pillow(w, h, rad, depth, bt, bs, tile) {
    const s = new THREE.Shape(), X = -w / 2, Y = -h / 2;
    s.moveTo(X + rad, Y); s.lineTo(X + w - rad, Y); s.quadraticCurveTo(X + w, Y, X + w, Y + rad);
    s.lineTo(X + w, Y + h - rad); s.quadraticCurveTo(X + w, Y + h, X + w - rad, Y + h);
    s.lineTo(X + rad, Y + h); s.quadraticCurveTo(X, Y + h, X, Y + h - rad); s.lineTo(X, Y + rad); s.quadraticCurveTo(X, Y, X + rad, Y);
    const geo = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: true, bevelThickness: bt, bevelSize: bs, bevelSegments: 10, curveSegments: 10 });
    geo.translate(0, 0, -depth / 2);
    smoothNormals(geo);      // a moulding is smooth: per face normals printed the bevel as stepped bands
    const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / tile, uv.getY(i) / tile);
    return geo;
  }
  K.define('workstation_cart', {
    size: [0.66, 1.6, 0.7],
    options: { yaw: 0, height: 1.0, lit: true, screen: 'answer', trayOut: 0.1, badge: 'idle', glow: 1, seed: 1 },
    note: 'Rolling clinical workstation, illustrative and unmarked: a five caster cast aluminium star base, an oval mast with a battery pack (parting line, grip, latch, blank label, level strip), a grey work surface (height m, default 1.0) with a front push bar, a keyboard tray (trayOut m), a badge reader (badge idle | ok), a holstered scanner and a wipes canister, and a 24 in monitor on a swivel arm with a moulded rear: tapered cover, raised bay, louvre vents, VESA plate on a tilt bracket, a cable run down the arm and post, and a cool leak round the housing when lit. yaw is the monitor swivel in degrees, 0 with the screen facing the push handle on +z, 180 facing -z. screen answer | blank | off, glow scales the screen and leak; no legible text. userData.monitor is the monitor group, userData.screenAt() its world centre.',
    make(o) {
      const g = new THREE.Group(), H = +o.height || 1.0, glow = o.glow == null ? 1 : +o.glow;
      const coat = uvm(mat('cart-coat', { color: 0xffffff, map: ltex('cart-coat', paintCoat, { base: '#dcded9' }), roughness: 0.46, metalness: 0.12 }), 0.5);
      const abs = uvm(mat('cart-abs', { color: 0xffffff, map: ltex('cart-abs', paintCoat, { base: '#7c8084' }), roughness: 0.6, metalness: 0.02 }), 0.5);
      const housingMap = ltex('cart-hous', paintCoat, { base: '#c4c8cc', soft: 0.45 });
      const housing = uvm(mat('cart-hous', { color: 0xffffff, map: housingMap, roughness: 0.4, metalness: 0.04 }), 0.5);
      const absDark = mat('cart-absd', { color: 0x2a2c2f, roughness: 0.55, metalness: 0.02 });
      const seam = mat('cart-seam', { color: 0x15171a, roughness: 0.75 });
      const alu = M.alu(0xb9bdc1), castAlu = mat('cart-cast', { color: 0x9a9ea2, roughness: 0.5, metalness: 0.7 });
      const rubber = M.rubber(), chrome = M.chrome();
      const keyM = mat('cart-key', { color: 0x2e3033, roughness: 0.62, metalness: 0.02 });
      const bezel = mat('cart-bez', { color: 0x0b0c0d, roughness: 0.18, metalness: 0.1 });
      const cableM = mat('cart-cable', { color: 0x141516, roughness: 0.55 });
      const lamp = (c, i) => mat('cart-lamp' + c + i, { color: 0x111111, emissive: c, emissiveIntensity: i });

      /* the base: a five spoke star on twin wheel casters */
      K.cyl(0.07, 0.08, 0.06, castAlu, 0, 0.075, 0, 28, g);
      for (let i = 0; i < 5; i++) {
        const a = i / 5 * TAU + 0.31, ex = Math.cos(a) * 0.29, ez = Math.sin(a) * 0.29;
        K.bar([0, 0.1, 0], [ex, 0.085, ez], 0.022, castAlu, 10, g).scale.set(1.3, 1, 0.75);
        K.cyl(0.018, 0.018, 0.022, castAlu, ex, 0.07, ez, 16, g);
        const fork = K.box(0.034, 0.05, 0.06, absDark, ex, 0.035, ez, 0.006, g); fork.rotation.y = -a;
        for (const sd of [-1, 1]) {
          const w = new THREE.Mesh(new THREE.CylinderGeometry(0.048, 0.048, 0.02, 24), rubber);
          w.rotation.z = Math.PI / 2; w.rotation.y = -a + Math.PI / 2;
          w.position.set(ex + Math.cos(a + Math.PI / 2) * sd * 0.024, 0.048, ez + Math.sin(a + Math.PI / 2) * sd * 0.024); g.add(w);
          const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.022, 16), castAlu); hub.rotation.copy(w.rotation); hub.position.copy(w.position); g.add(hub);
        }
        if (i % 2 === 0) K.box(0.03, 0.008, 0.035, mat('cart-lock', { color: 0x3a3c3e, roughness: 0.5 }), ex, 0.094, ez, 0.003, g);
      }
      /* the mast: the gas spring sleeve and the oval column */
      K.cyl(0.055, 0.058, 0.44, coat, 0, 0.1, 0, 32, g).scale.z = 0.72;
      K.cyl(0.044, 0.044, H - 0.56, alu, 0, 0.52, 0, 32, g).scale.z = 0.7;
      /* the battery pack on the back of the mast: a parting line between pack and lid, a grip recess
       * on its top, a release latch, a blank rating label and the five segment level strip */
      rbox(0.26, 0.32, 0.11, 0.014, coat, 0, 0.18, -0.105, g);
      rbox(0.263, 0.003, 0.113, 0.002, seam, 0, 0.33, -0.105, g);
      rbox(0.12, 0.012, 0.03, 0.005, seam, 0, 0.494, -0.105, g);
      rbox(0.05, 0.02, 0.008, 0.003, absDark, 0, 0.26, -0.163, g);
      box(0.11, 0.06, 0.001, mat('cart-label', { color: 0xbfc3c4, roughness: 0.7 }), 0.0, 0.355, -0.1606, g);
      box(0.2, 0.012, 0.004, mat('cart-strip', { color: 0x111111, roughness: 0.4 }), 0, 0.44, -0.162, g);
      for (let b = 0; b < 5; b++) box(0.032, 0.008, 0.003, lamp(b < 4 ? 0x7dff9a : 0x222222, b < 4 ? 1.6 : 0.1), -0.075 + b * 0.0375, 0.442, -0.1635, g);
      /* the power cord wound on two hooks behind the mast */
      K.box(0.02, 0.05, 0.03, absDark, -0.06, 0.62, -0.05, 0.004, g); K.box(0.02, 0.05, 0.03, absDark, 0.06, 0.62, -0.05, 0.004, g);
      for (let cw = 0; cw < 4; cw++) K.cable([-0.07, 0.66 - cw * 0.006, -0.065], [0.07, 0.66 - cw * 0.006, -0.065], 0.07 + cw * 0.012, 0.0045, absDark, g);
      /* the head: a drawer and keyboard tray under the work surface */
      rbox(0.44, 0.07, 0.36, 0.01, coat, 0, H - 0.1, 0.02, g);
      box(0.4, 0.008, 0.004, absDark, 0, H - 0.07, 0.202, g);
      const trayZ = 0.05 + (+o.trayOut || 0);
      rbox(0.56, 0.016, 0.3, 0.006, abs, 0, H - 0.145, trayZ, g);
      K.box(0.44, 0.018, 0.14, absDark, 0, H - 0.129, trayZ + 0.02, 0.006, g);
      const list = [];
      for (let row = 0; row < 5; row++) for (let c2 = 0; c2 < 15; c2++) list.push([-0.2 + c2 * 0.0285 + (row % 2) * 0.006, H - 0.107, trayZ + 0.07 - row * 0.024, 0, 1]);
      K.instances(new THREE.BoxGeometry(0.0155, 0.007, 0.0155), keyM, list, g).castShadow = true;
      const mouse = new THREE.Mesh(new THREE.SphereGeometry(0.03, 20, 12), absDark); mouse.scale.set(0.95, 0.42, 1.6); mouse.position.set(0.245, H - 0.122, trayZ + 0.02); g.add(mouse);
      /* the work surface, a grey tray with a lip and a parting line, and the push bar along its front */
      rbox(0.6, 0.032, 0.46, 0.012, abs, 0, H - 0.032, 0, g);
      rbox(0.602, 0.002, 0.462, 0.001, seam, 0, H - 0.02, 0, g);
      rbox(0.6, 0.014, 0.012, 0.005, abs, 0, H, -0.224, g); rbox(0.012, 0.014, 0.44, 0.005, abs, -0.294, H, 0, g); rbox(0.012, 0.014, 0.44, 0.005, abs, 0.294, H, 0, g);
      K.bar([-0.27, H - 0.012, 0.29], [0.27, H - 0.012, 0.29], 0.0125, chrome, 18, g);
      K.bar([-0.25, H - 0.012, 0.29], [-0.25, H - 0.012, 0.225], 0.009, chrome, 12, g); K.bar([0.25, H - 0.012, 0.29], [0.25, H - 0.012, 0.225], 0.009, chrome, 12, g);
      /* the badge reader, its LED, the holstered scanner and the wipes */
      K.box(0.07, 0.024, 0.11, absDark, 0.22, H, 0.15, 0.008, g);
      box(0.008, 0.003, 0.008, lamp(o.badge === 'ok' ? 0x4dff7a : 0xffa63d, 2.2), 0.24, H + 0.024, 0.19, g);
      const scanM = mat('cart-scan', { color: 0x3a3d40, roughness: 0.5 });
      K.box(0.05, 0.12, 0.08, absDark, 0.33, H - 0.17, 0.02, 0.006, g);
      K.box(0.034, 0.14, 0.04, scanM, 0.335, H - 0.1, 0.02, 0.008, g);
      K.box(0.05, 0.05, 0.1, scanM, 0.335, H + 0.03, 0.04, 0.01, g);
      K.cyl(0.04, 0.04, 0.17, mat('cart-wipe', { color: 0xe8ebec, roughness: 0.4 }), -0.335, H - 0.2, 0.0, 24, g);
      K.cyl(0.042, 0.042, 0.025, mat('cart-lid', { color: 0x7a8a9a, roughness: 0.4 }), -0.335, H - 0.03, 0.0, 24, g);
      rbox(0.03, 0.17, 0.09, 0.004, coat, -0.31, H - 0.2, 0, g);

      /* THE MONITOR. The post, a knuckle that swivels (yaw), a short arm, a riser to the tilt hinge */
      K.cyl(0.022, 0.022, 0.26, alu, 0, H, -0.16, 20, g);
      const head = new THREE.Group(); head.position.set(0, H + 0.26, -0.16); head.rotation.y = (+o.yaw || 0) * Math.PI / 180; g.add(head);
      head.add(new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.05, 20), alu));
      rbox(0.04, 0.03, 0.07, 0.008, alu, 0, -0.015, 0.035, head);
      rbox(0.045, 0.165, 0.026, 0.01, alu, 0, -0.015, 0.06, head);
      const hinge = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.014, 0.07, 18), alu); hinge.rotation.z = Math.PI / 2; hinge.position.set(0, 0.15, 0.064); head.add(hinge);
      const sw = 0.531, sh = 0.299, hw = sw + 0.024, hh = sh + 0.04;
      const mon = new THREE.Group(); mon.position.set(0, 0.17, 0.13); mon.rotation.x = -0.07; head.add(mon);
      /* the front shell, with a parting line round its edge where the rear cover meets it */
      const shell = TXT.roundedBox(hw, hh, 0.022, 0.006, housing); K.uvBox(shell.geometry, 0.5); mon.add(shell);
      const part = TXT.roundedBox(hw + 0.0012, hh + 0.0012, 0.0016, 0.006, seam); part.position.z = -0.004; mon.add(part);
      /* the moulded rear: a cover tapering from the shell to a raised electronics bay */
      // its widest outline, at mid depth, is the shell's own and sits on the shell's back face, so no
      // flat ring of shell shows round it: the back reads as one moulding from the edge to the bay
      const cbs = 0.045, cover = new THREE.Mesh(pillow(hw - 2 * cbs - 0.003, hh - 2 * cbs - 0.003, 0.03, 0.002, 0.024, cbs, 0.5), housing);
      cover.position.z = -0.017; mon.add(cover);      // its front cap 8 mm inside the shell, never through the screen
      const bay = new THREE.Mesh(pillow(0.2, 0.15, 0.025, 0.004, 0.012, 0.014, 0.5), housing); bay.position.z = -0.041; mon.add(bay);
      /* recessed louvre vents either side of the bay, each blade angled to catch the light */
      for (const sx of [-1, 1]) {
        const rec = TXT.roundedBox(0.07, 0.13, 0.002, 0.008, seam); rec.position.set(sx * 0.165, 0.0, -0.0428); mon.add(rec);
        for (let v = 0; v < 11; v++) {
          const blade = TXT.roundedBox(0.062, 0.0045, 0.003, 0.0012, housing); K.uvBox(blade.geometry, 0.5); blade.rotation.x = 0.5;
          blade.position.set(sx * 0.165, -0.055 + v * 0.011, -0.0442); mon.add(blade);
        }
      }
      /* the VESA plate on four screws, and the tilt bracket back to the riser */
      const vesa = TXT.roundedBox(0.1, 0.1, 0.008, 0.006, alu); vesa.position.z = -0.058; mon.add(vesa);
      for (const p of [[-1, -1], [-1, 1], [1, -1], [1, 1]]) {
        const sc = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.0045, 0.004, 12), chrome); sc.rotation.x = Math.PI / 2; sc.position.set(p[0] * 0.04, p[1] * 0.04, -0.0625); mon.add(sc);
      }
      const brk = TXT.roundedBox(0.05, 0.07, 0.012, 0.004, alu); brk.position.set(0, -0.01, -0.065); mon.add(brk);
      /* the bezel and the screen, which lights only itself and takes no light: an unlit material, so a
       * lamp in front of it can never print a specular hotspot on the page (no. 47's probe did) */
      const bz = new THREE.Mesh(new THREE.PlaneGeometry(sw + 0.006, sh + 0.006), bezel); bz.position.set(0, 0.004, 0.0115); mon.add(bz);
      const lit = o.lit !== false && o.screen !== 'off';
      if (o.screen !== 'off') {
        const scrM = new THREE.MeshBasicMaterial({ map: ltex('cart-answer', paintAnswer, { blank: o.screen === 'blank', seed: o.seed || 5 }, [1280, 768]), toneMapped: true, fog: false });
        scrM.color.setScalar(o.lit === false ? 0.04 : glow);
        const scr = new THREE.Mesh(new THREE.PlaneGeometry(sw, sh), scrM); scr.position.set(0, 0.006, 0.0118); scr.castShadow = false;
        scr.userData.txWear = false; scr.userData.screen = true; mon.add(scr);
      }
      /* THE LEAK: the screen's cool light round the housing's edge, a card behind the shell whose
       * middle the housing hides and whose edge falls off over `spread`. Seen from behind, it rims
       * the moulded back; from the front, a halo round the bezel. */
      if (lit) {
        const spread = 0.045, cw = hw + 2 * spread, ch = hh + 2 * spread, tw = 512, th = Math.round(512 * ch / cw);
        const leakT = ltex('cart-leak', paintLeak, { spread: spread / cw, rad: 0.008 / cw }, [tw, th], false);
        leakT.wrapS = leakT.wrapT = THREE.ClampToEdgeWrapping;
        const lm = new THREE.MeshBasicMaterial({ map: leakT, color: new THREE.Color(0xdfeaf2).multiplyScalar(0.85 * glow), transparent: true,
          blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false });
        const leak = new THREE.Mesh(new THREE.PlaneGeometry(cw, ch), lm); leak.position.set(0, 0, -0.006);
        leak.castShadow = false; leak.receiveShadow = false; leak.userData.txWear = false; leak.renderOrder = 2; mon.add(leak);
      }
      const led = new THREE.Mesh(new THREE.CircleGeometry(0.0018, 12), lamp(0xffffff, 1.4)); led.position.set(sw / 2 - 0.02, -sh / 2 - 0.008, 0.0118); mon.add(led);
      /* the cable run: a strain relief at the bay's foot, down behind the arm into the knuckle, then
       * down the post in two clips to the surface */
      const relief = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.008, 0.022, 12), absDark); relief.position.set(0.03, -0.072, -0.046); mon.add(relief);
      tube([[0.03, 0.095, 0.083], [0.034, 0.05, 0.09], [0.032, 0.0, 0.083], [0.026, -0.022, 0.045], [0.026, -0.024, 0.0]], 0.0055, cableM, 40, 8, head);
      tube([[0.026, H + 0.236, -0.16], [0.03, H + 0.16, -0.158], [0.03, H + 0.08, -0.158], [0.032, H + 0.02, -0.15]], 0.0055, cableM, 32, 8, g);
      for (const cy of [H + 0.08, H + 0.18]) rbox(0.016, 0.014, 0.05, 0.004, absDark, 0.024, cy, -0.16, g);
      g.userData.screenAt = () => { const p = new THREE.Vector3(); mon.getWorldPosition(p); return [p.x, p.y, p.z]; };
      g.userData.monitor = mon;
      return g;
    },
  });

  /* ========================================================================== PAPERWORK */
  function paperStack(parent, x, y, z, h, rot, r, cover) {
    const w = 0.216, d = 0.279;
    const side = ltex('sheets', paintSheets, {}, [64, 256]).clone(); side.needsUpdate = true; side.repeat.set(1, Math.max(1, h / 0.01));
    const sideM = mat('paperSide' + Math.round(h * 1000), { color: 0xffffff, roughness: 0.95, map: side });
    const topM = cover != null ? mat('cover' + cover, { color: cover, roughness: 0.8 }) : mat('paperTop', { color: 0xffffff, roughness: 0.9, map: ltex('page', paintPage, {}, [256, 330]) });
    // several sub stacks, never perfectly aligned
    let yy = y; const parts = Math.max(1, Math.round(h / 0.012));
    for (let k = 0; k < parts; k++) {
      const hh = h / parts, last = k === parts - 1;
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, hh, d), [sideM, sideM, last ? topM : sideM, sideM, sideM, sideM]);
      m.position.set(x + (r() - 0.5) * 0.008, yy + hh / 2, z + (r() - 0.5) * 0.008); m.rotation.y = rot + (r() - 0.5) * 0.05;
      parent.add(m); yy += hh;
    }
    return yy;
  }
  function binder(parent, x, y, z, rot, col, thick) {
    const b = new THREE.Group(); b.position.set(x, y, z); b.rotation.y = rot; parent.add(b);
    const c = mat('binder' + col, { color: col, roughness: 0.45 });
    const t = thick || 0.05, w = 0.29, d = 0.3;
    rbox(w, 0.003, d, 0.0012, c, 0.004, 0, 0, b, 1);
    rbox(w, 0.003, d, 0.0012, c, 0.004, t - 0.003, 0, b, 1);
    rbox(0.006, t, d, 0.0025, c, -w / 2 + 0.003, 0, 0, b, 1);
    // pages inside
    const pages = new THREE.Mesh(new THREE.BoxGeometry(w - 0.03, t - 0.012, 0.28), mat('paperSideB', { color: 0xf0eee8, roughness: 0.95, map: ltex('sheets', paintSheets, {}, [64, 256]) }));
    pages.position.set(0.004, t / 2, 0); b.add(pages);
    // clear spine pocket
    box(0.001, t * 0.7, 0.18, mat('spineLabel', { color: 0xf5f3ee, roughness: 0.6 }), -w / 2 - 0.0005, t * 0.15, 0.02, b);
    return y + t;
  }
  function clipped(parent, x, y, z, rot, r) {
    const top = paperStack(parent, x, y, z, 0.012, rot, r, 0xe8e4d8);
    const clip = new THREE.Group(); clip.position.set(x, top, z); clip.rotation.y = rot; parent.add(clip);
    // binder clip on the top edge (-z edge of the page)
    const prof = [[-0.012, 0], [0.012, 0], [0.004, 0.018], [-0.004, 0.018]];
    const body = new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape(prof.map((p) => new THREE.Vector2(p[0], p[1]))), { depth: 0.05, bevelEnabled: true, bevelThickness: 0.001, bevelSize: 0.001, bevelSegments: 1 }),
      mat('clipBlack', { color: 0x121213, roughness: 0.3, metalness: 0.4 }));
    body.geometry.rotateY(Math.PI / 2); body.geometry.rotateX(Math.PI / 2); body.geometry.translate(-0.025, -0.006, 0);
    body.position.set(0, -0.006, -0.279 / 2 + 0.006); clip.add(body);
    for (const s of [-1, 1]) {
      tube([[s * 0.02, 0.006, -0.279 / 2], [s * 0.02, 0.012, -0.279 / 2 + 0.03], [0, 0.013, -0.279 / 2 + 0.045], [-s * 0.02, 0.012, -0.279 / 2 + 0.03], [-s * 0.02, 0.006, -0.279 / 2]].map((p) => [p[0] * 0.9, p[1] + (s > 0 ? 0.001 : 0), p[2]]),
        0.0011, M.chrome(), 32, 6, clip);
    }
    return top + 0.012;
  }
  K.define('document_stack', {
    size: [0.75, 0.2, 0.45],
    options: { count: 5 },
    note: 'Paperwork on a surface: ragged paper stacks with printed top pages (grey text lines, nothing legible), 3 ring binders stacked with blank spine pockets, and a report with a black binder clip. count = number of piles (1 to 8); seed varies the mix, colours and angles.',
    make(o, r) {
      const n = Math.max(1, Math.min(8, o.count || 5));
      const g = new THREE.Group();
      const cols = [0x1f2a44, 0x16181b, 0xe9e7e1, 0x6b1f23, 0x2d4a3a, 0x3a3f48];
      for (let i = 0; i < n; i++) {
        const x = (i % 4 - 1.5) * 0.24 + (r() - 0.5) * 0.04, z = (Math.floor(i / 4) - 0.5 * (n > 4 ? 1 : 0)) * 0.34 + (r() - 0.5) * 0.04;
        const kind = i === 0 ? 'binders' : i === 1 ? 'report' : ['paper', 'paper', 'binders', 'report'][Math.floor(r() * 4)];
        const rot = (r() - 0.5) * 0.5;
        if (kind === 'paper') { let y = paperStack(g, x, 0, z, 0.02 + r() * 0.07, rot, r); if (r() < 0.5) clipped(g, x + 0.01, y, z, rot + (r() - 0.5) * 0.3, r); }
        else if (kind === 'binders') { let y = 0; const k = 1 + Math.floor(r() * 3); for (let j = 0; j < k; j++) y = binder(g, x + (r() - 0.5) * 0.02, y, z, rot + (r() - 0.5) * 0.2, cols[Math.floor(r() * cols.length)], [0.035, 0.05, 0.065][Math.floor(r() * 3)]); }
        else { let y = paperStack(g, x, 0, z, 0.01 + r() * 0.02, rot, r); clipped(g, x, y, z, rot + (r() - 0.5) * 0.2, r); }
      }
      return centre(g);
    },
  });

  K.define('filing_cabinet', {
    size: [0.38, 1.33, 0.67],
    options: { drawers: 4, color: 0xc9c1ad, lateral: false },
    note: 'Vertical steel filing cabinet (letter, 4 drawers default, 2 to 5): baked enamel body, drawer fronts with recessed pull handles and label holders, a lock cylinder, a recessed kick base. lateral: true makes a 36 in wide lateral file. One drawer may sit ajar by seed.',
    make(o, r) {
      const n = Math.max(2, Math.min(5, o.drawers || 4));
      const W = o.lateral ? 0.91 : 0.38, D = o.lateral ? 0.47 : 0.67, dh = o.lateral ? 0.36 : 0.31, H = 0.05 + n * dh + 0.03;
      const g = new THREE.Group();
      const paint = mat('cabinet' + (o.color || 0xc9c1ad), { color: o.color != null ? o.color : 0xc9c1ad, roughness: 0.42, metalness: 0.25 });
      const dark = mat('toe', { color: 0x151312, roughness: 0.8 });
      box(W - 0.02, 0.05, D - 0.04, dark, 0, 0, -0.01, g);
      rbox(W, H - 0.05, D, 0.006, paint, 0, 0.05, 0, g, 2);
      rbox(W + 0.006, 0.012, D + 0.006, 0.005, paint, 0, H - 0.012, 0.0, g, 2);
      const ajar = r() < 0.5 ? Math.floor(r() * n) : -1;
      const chrome = M.chrome();
      for (let k = 0; k < n; k++) {
        const y = 0.06 + k * dh, out = k === ajar ? 0.05 + r() * 0.08 : 0;
        const fr = rbox(W - 0.012, dh - 0.008, 0.022, 0.005, paint, 0, y, D / 2 + 0.003 + out, g, 2); void fr;
        if (out) box(W - 0.05, dh - 0.03, out, mat('drawerIn', { color: 0x3d3b37, roughness: 0.7 }), 0, y + 0.02, D / 2 - out / 2, g);
        // recessed pull: dark cavity with a chrome lip
        const py = y + dh * 0.62, pz = D / 2 + 0.016 + out;
        box(0.13, 0.03, 0.004, mat('pullCavity', { color: 0x1c1b19, roughness: 0.6 }), 0, py - 0.015, pz, g);
        rbox(0.15, 0.012, 0.022, 0.004, chrome, 0, py + 0.012, pz + 0.004, g, 2);
        // label holder with a card
        rbox(0.085, 0.036, 0.004, 0.0015, chrome, 0, py + 0.045, pz, g, 1);
        box(0.075, 0.026, 0.001, mat('labelCard', { color: 0xf1ede2, roughness: 0.9 }), 0, py + 0.05, pz + 0.0025, g);
      }
      const lock = cyl(0.011, 0.011, 0.012, chrome, 0, 0, 0, 20, null); lock.rotation.x = Math.PI / 2;
      lock.position.set(W / 2 - 0.04, H - 0.04, D / 2 + 0.008); g.add(lock);
      return g;
    },
  });

  /* ============================================================================== FLAGS */
  function star5(x, cx, cy, R) {
    x.beginPath();
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? R * 0.382 : R; x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); }
    x.closePath(); x.fill();
  }
  function paintUS(x, W, H) {
    for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#f4f1ea' : '#b22234'; x.fillRect(0, i * H / 13, W, H / 13 + 1); }
    const cw = W * 0.4, ch = H * 7 / 13; x.fillStyle = '#3c3b6e'; x.fillRect(0, 0, cw, ch);
    x.fillStyle = '#f4f1ea';
    for (let j = 0; j < 9; j++) { const cnt = j % 2 ? 5 : 6; for (let i = 0; i < cnt; i++) {
      const cx = cw / 12 * (2 * i + 1 + (j % 2)), cy = ch / 10 * (j + 1); star5(x, cx, cy, ch * 0.0616 * 1.0); } }
    weaveOver(x, W, H);
  }
  function paintTX(x, W, H) {
    x.fillStyle = '#f4f1ea'; x.fillRect(0, 0, W, H / 2);
    x.fillStyle = '#bf0d3e'; x.fillRect(0, H / 2, W, H / 2);
    x.fillStyle = '#002868'; x.fillRect(0, 0, W / 3, H);
    x.fillStyle = '#f4f1ea'; star5(x, W / 6, H / 2, (W / 3) * 0.375);
    weaveOver(x, W, H);
  }
  function weaveOver(x, W, H) {
    x.fillStyle = 'rgba(0,0,0,0.035)'; for (let y = 0; y < H; y += 3) x.fillRect(0, y, W, 1);
    for (let xx = 0; xx < W; xx += 3) x.fillRect(xx, 0, 1, H);
    // hem stitches on the free edges
    x.strokeStyle = 'rgba(0,0,0,0.25)'; x.setLineDash([6, 5]); x.lineWidth = 2;
    x.strokeRect(6, 6, W - 12, H - 12); x.setLineDash([]);
  }
  function paintFringe(x, W, H, r) {
    x.clearRect(0, 0, W, H);
    for (let i = 0; i < W; i += 3) { const len = H * (0.85 + r() * 0.15); const v = 0.75 + r() * 0.35;
      x.fillStyle = 'rgba(' + Math.round(222 * v) + ',' + Math.round(178 * v) + ',' + Math.round(86 * v) + ',1)'; x.fillRect(i, 0, 2, len); }
    x.fillStyle = 'rgb(200,160,70)'; x.fillRect(0, 0, W, H * 0.12);
  }
  // one indoor flag on a floor stand; the flag drapes toward +x, then is turned by `turn`
  function flagOnStand(kind, r, turn) {
    const g = new THREE.Group();
    const poleH = 2.44, Hf = 1.22, Lf = 1.83, top = poleH - 0.06;
    const brass = M.brass();
    const pole = mat('oakPole', { color: 0xffffff, roughness: 0.35, map: ltex('veneer', paintVeneer, { color: '#7a5431' }) });
    // stand: weighted bell base, three short feet
    lathe([[0, 0.015], [0.2, 0.015], [0.205, 0.03], [0.17, 0.05], [0.08, 0.1], [0.04, 0.17], [0.035, 0.24], [0.05, 0.25], [0.028, 0.27], [0, 0.27]], brass, 64, g);
    for (let k = 0; k < 3; k++) { const a = k * TAU / 3; cyl(0.03, 0.03, 0.015, M.rubber(), Math.cos(a) * 0.16, 0, Math.sin(a) * 0.16, 16, g); }
    const pg = new THREE.CylinderGeometry(0.0165, 0.0165, poleH - 0.26, 24); K.uvBox(pg, 1.2);
    const pm = new THREE.Mesh(pg, pole); pm.position.y = 0.26 + (poleH - 0.26) / 2; g.add(pm);
    cyl(0.021, 0.021, 0.04, brass, 0, 1.2, 0, 24, g);     // joint ferrule
    // finial: ferrule and a flat spear head
    lathe([[0, poleH], [0.022, poleH], [0.024, poleH + 0.02], [0.016, poleH + 0.05], [0.02, poleH + 0.07], [0.012, poleH + 0.09], [0, poleH + 0.09]], brass, 32, g);
    const sp = [[0, 0], [0.045, 0.07], [0.012, 0.2], [0, 0.23], [-0.012, 0.2], [-0.045, 0.07]];
    const spear = new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape(sp.map((p) => new THREE.Vector2(p[0], p[1]))), { depth: 0.006, bevelEnabled: true, bevelThickness: 0.004, bevelSize: 0.004, bevelSegments: 2 }), brass);
    spear.position.set(0, poleH + 0.085, -0.003); spear.rotation.y = turn + Math.PI / 2; g.add(spear);
    // the cloth: arc length preserved, droops from the pole, pleats that run down the fall
    const NS = 44, NT = 30, fringe = 0.07;
    const th0 = 1.3 + (r() - 0.5) * 0.15, k = 2.2 + r() * 0.8, ph = r() * TAU;
    function point(s, t) {
      // s along the fly (0 at the pole), t down the hoist (0 at the top); both may exceed 1 for fringe
      const steps = 24; let x = 0.019, y = top - t * Hf, z = 0;
      const thT = th0 * (1 - 0.35 * t);
      for (let i = 0; i < steps; i++) {
        const u = (i + 0.5) / steps * s, th = thT * Math.pow(Math.max(0, 1 - u), 1.6) + 0.05;
        x += Math.sin(th) * Lf * s / steps; y -= Math.cos(th) * Lf * s / steps;
      }
      // folds take up length: the fall is foreshortened and the pleats deepen toward the fly
      x = 0.019 + (x - 0.019) * 0.72; y = top - t * Hf - ((top - t * Hf) - y) * 0.42;
      const amp = 0.11 * Math.pow(Math.min(s, 1.05), 0.7);
      z = amp * Math.sin(TAU * k * t + ph + s * 1.2) + 0.03 * Math.sin(TAU * 1.3 * t + ph * 0.7) * s;
      x += amp * 0.35 * Math.cos(TAU * k * t + ph);
      // gather toward the pole low on the hoist
      return new THREE.Vector3(x * (1 - 0.15 * t * (1 - s)), y, z);
    }
    function sheet(s0, s1, t0, t1, ns, nt, material, uvf) {
      const pos = [], uv = [], idx = [];
      for (let j = 0; j <= nt; j++) for (let i = 0; i <= ns; i++) {
        const s = s0 + (s1 - s0) * i / ns, t = t0 + (t1 - t0) * j / nt, p = point(s, t);
        pos.push(p.x, p.y, p.z); const q = uvf(i / ns, j / nt); uv.push(q[0], q[1]);
      }
      for (let j = 0; j < nt; j++) for (let i = 0; i < ns; i++) {
        const a = j * (ns + 1) + i, b = a + 1, c = a + ns + 1, d = c + 1; idx.push(a, c, b, b, c, d);
      }
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
      geo.setIndex(idx); geo.computeVertexNormals();
      return new THREE.Mesh(geo, material);
    }
    const cloth = new THREE.Group(); cloth.rotation.y = turn; g.add(cloth);
    const flagTex = ltex(kind === 'us' ? 'flagUS' : 'flagTX', kind === 'us' ? paintUS : paintTX, {}, [1024, 683]);
    const fm = mat('flag' + kind, { color: 0xffffff, roughness: 0.62, map: flagTex, side: THREE.DoubleSide, sheen: 0.6, sheenRoughness: 0.5, sheenColor: 0xffffff }, true);
    cloth.add(sheet(0, 1, 0, 1, NS, NT, fm, (u, v) => [u, 1 - v]));
    const fr = ltex('fringe', paintFringe, {}, [512, 64]);
    const frM = mat('fringe', { color: 0xffffff, roughness: 0.5, metalness: 0.3, map: fr, alphaTest: 0.45, side: THREE.DoubleSide });
    const frRep = fr; void frRep;
    cloth.add(sheet(1, 1 + fringe / Lf, 0, 1, 2, NT, frM, (u, v) => [v * 12, 1 - u]));     // fly edge
    cloth.add(sheet(0, 1 + fringe / Lf, 1, 1 + fringe / Hf, NS, 2, frM, (u, v) => [u * 18, 1 - v]));   // bottom edge
    // pole sleeve
    const sl = new THREE.Mesh(new THREE.CylinderGeometry(0.024, 0.024, Hf, 24, 1, true), mat('sleeve' + kind, { color: kind === 'us' ? 0xf0ede6 : 0x0c2c66, roughness: 0.7 }));
    sl.position.y = top - Hf / 2; g.add(sl);
    // cord and tassels from the finial
    const cordM = mat('cord', { color: 0xd4ac5a, metalness: 0.4, roughness: 0.5 });
    const ca = turn + Math.PI + 0.5;
    const cx = Math.cos(ca) * 0.03, cz = -Math.sin(ca) * 0.03;
    for (const [dx, len] of [[0.0, 0.55], [0.03, 0.65]]) {
      tube([[0, top + 0.02, 0], [cx * 2 + dx, top - 0.1, cz * 2], [cx * 3 + dx, top - len * 0.6, cz * 3], [cx * 3 + dx * 1.2, top - len, cz * 3]], 0.004, cordM, 32, 6, g);
      const ts = lathe([[0, 0], [0.012, 0.005], [0.02, 0.03], [0.024, 0.09], [0.028, 0.12], [0, 0.12]], mat('tassel', { color: 0xd8b060, roughness: 0.7, metalness: 0.2 }), 24, null);
      ts.rotation.x = Math.PI; ts.position.set(cx * 3 + dx * 1.2, top - len + 0.005, cz * 3); g.add(ts);
      lathe([[0, 0], [0.012, 0.0], [0.016, 0.02], [0.01, 0.035], [0, 0.035]], brass, 20, g).position.set(cx * 3 + dx * 1.2, top - len - 0.02, cz * 3);
    }
    return g;
  }
  K.define('flags_pair', {
    size: [2.2, 2.55, 1.2],
    options: { spacing: 1.0, order: 'us-left' },
    note: 'The United States and Texas flags on indoor floor stands: oak poles with brass spear finials and bell bases, 4 x 6 ft cloth draped as real geometry (arc length preserved, pleats along the fall), gold fringe on the free edges, gold cords and tassels. Facing the audience (+z) the US flag stands on the viewer\'s left, which is its own right, as flag code places it.',
    make(o, r) {
      const g = new THREE.Group(), sp = o.spacing || 1.0;
      const us = flagOnStand('us', r, -0.35 - Math.PI * 0.08); us.position.x = -sp / 2; g.add(us);
      const tx = flagOnStand('tx', r, -0.5 - Math.PI * 0.05); tx.position.x = sp / 2; g.add(tx);
      if (o.order === 'us-right') { us.position.x = sp / 2; tx.position.x = -sp / 2; }
      return g;
    },
  });

  /* ========================================================================== SERVER ROW */
  // One rack's face: a painted atlas of servers plus an LED emissive layer.
  function rackLayout(r) {
    const units = [];
    let u = 42;
    const take = (n, type) => { if (u - n < 0) return; units.push({ top: u, n, type }); u -= n; };
    take(1, 'patch'); take(1, 'switch'); take(1, 'switch'); take(1, 'blank');
    while (u > 2) {
      const p = r();
      if (p < 0.34) take(2, 'server2'); else if (p < 0.62) take(1, 'server1'); else if (p < 0.72) take(4, 'storage');
      else if (p < 0.8) take(1, 'blank'); else if (p < 0.86) take(2, 'blank'); else take(2, 'gpu');
    }
    while (u > 0) take(1, 'blank');
    return units;
  }
  function paintRack(x, W, H, r, o) {
    const layout = o.layout, Upx = H / 42, emissive = o.emissive;
    x.fillStyle = emissive ? '#000' : '#101113'; x.fillRect(0, 0, W, H);
    const led = (cx, cy, col, rr) => { if (!emissive) { x.fillStyle = '#2a2d31'; x.fillRect(cx - rr, cy - rr, rr * 2, rr * 2); return; }
      const g = x.createRadialGradient(cx, cy, 0, cx, cy, rr * 2.5); g.addColorStop(0, col); g.addColorStop(0.4, col); g.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = g; x.fillRect(cx - rr * 3, cy - rr * 3, rr * 6, rr * 6); };
    const green = '#4dff7a', blue = '#58a8ff', amber = '#ffb13b', white = '#e8f2ff';
    layout.forEach(({ top, n, type }) => {
      const y0 = (42 - top) * Upx + 1, h = n * Upx - 2;
      if (!emissive) {
        const face = type === 'blank' ? '#15171a' : type === 'gpu' ? '#23262b' : type === 'storage' ? '#2b2e33' : type === 'switch' ? '#1c1f24' : type === 'patch' ? '#17191c' : '#2f3238';
        x.fillStyle = face; x.fillRect(4, y0, W - 8, h);
        x.fillStyle = 'rgba(255,255,255,0.06)'; x.fillRect(4, y0, W - 8, 1.5);
        x.fillStyle = 'rgba(0,0,0,0.5)'; x.fillRect(4, y0 + h - 1.5, W - 8, 1.5);
        // ears
        x.fillStyle = '#3a3d42'; x.fillRect(0, y0, 10, h); x.fillRect(W - 10, y0, 10, h);
      }
      if (type === 'blank') {
        if (!emissive) { x.fillStyle = 'rgba(0,0,0,0.5)'; for (let i = 20; i < W - 20; i += 7) for (let j = y0 + 4; j < y0 + h - 4; j += 6) x.fillRect(i, j, 3, 2); }
      } else if (type === 'server1') {
        const bays = 8, bw = (W * 0.62) / bays;
        for (let i = 0; i < bays; i++) { const bx = 16 + i * bw;
          if (!emissive) { x.fillStyle = '#1a1c20'; x.fillRect(bx, y0 + 3, bw - 3, h - 6); x.fillStyle = '#4a4e55'; x.fillRect(bx + 2, y0 + 5, bw - 7, 3); }
          led(bx + bw - 7, y0 + h - 6, r() < 0.8 ? green : blue, 1.4); }
        if (!emissive) { x.fillStyle = 'rgba(0,0,0,0.55)'; for (let i = W * 0.7; i < W - 22; i += 5) x.fillRect(i, y0 + 4, 2.5, h - 8); }
        led(W - 18, y0 + h / 2, blue, 2);
      } else if (type === 'server2') {
        const bays = 24, bw = (W * 0.86) / bays;
        for (let i = 0; i < bays; i++) { const bx = 18 + i * bw;
          if (!emissive) { x.fillStyle = '#16181b'; x.fillRect(bx, y0 + 4, bw - 2, h - 8); x.fillStyle = '#50545b'; x.fillRect(bx + 1, y0 + 6, bw - 4, 2.5); x.fillStyle = '#2c2f34'; x.fillRect(bx + 1, y0 + h * 0.5, bw - 4, h * 0.3); }
          const on = r(); led(bx + bw / 2 - 1, y0 + h - 8, on < 0.85 ? green : on < 0.95 ? blue : amber, 1.3); }
        led(W - 16, y0 + 8, blue, 2); led(W - 16, y0 + 16, green, 1.5);
      } else if (type === 'storage') {
        for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) {
          const bx = 16 + i * (W - 32) / 4, by = y0 + 3 + j * (h - 6) / 3, bw = (W - 32) / 4 - 4, bh = (h - 6) / 3 - 3;
          if (!emissive) { x.fillStyle = '#1b1d21'; x.fillRect(bx, by, bw, bh); x.fillStyle = 'rgba(0,0,0,0.5)'; for (let k = bx + 6; k < bx + bw - 20; k += 5) x.fillRect(k, by + 3, 2, bh - 6); x.fillStyle = '#5a5e65'; x.fillRect(bx + bw - 16, by + 3, 10, bh - 6); }
          led(bx + bw - 10, by + bh - 5, r() < 0.9 ? blue : amber, 1.4);
        }
      } else if (type === 'gpu') {
        if (!emissive) { x.fillStyle = 'rgba(0,0,0,0.6)'; for (let i = 16; i < W - 16; i += 6) for (let j = y0 + 4; j < y0 + h - 4; j += 6) { x.beginPath(); x.arc(i, j, 2, 0, TAU); x.fill(); }
          x.fillStyle = '#6c7078'; x.fillRect(W / 2 - 30, y0 + h / 2 - 3, 60, 6); }
        led(W - 20, y0 + 6, green, 1.8); led(28, y0 + 6, white, 1.4);
      } else if (type === 'switch' || type === 'patch') {
        const ports = 24;
        for (let row = 0; row < 2; row++) for (let i = 0; i < ports; i++) {
          const bx = 22 + i * (W * 0.72) / ports + Math.floor(i / 6) * 3, by = y0 + 3 + row * (h - 6) / 2;
          if (!emissive) { x.fillStyle = '#050506'; x.fillRect(bx, by + 1, (W * 0.72) / ports - 3, (h - 6) / 2 - 2); }
          if (type === 'switch' && r() < 0.75) led(bx + 2, by + 2, r() < 0.8 ? green : amber, 0.9);
        }
        if (type === 'switch') for (let i = 0; i < 4; i++) { if (!emissive) { x.fillStyle = '#6f737a'; x.fillRect(W * 0.8 + i * 12, y0 + 5, 9, h - 10); } led(W * 0.8 + i * 12 + 4, y0 + 3, green, 0.9); }
      }
    });
  }
  K.define('server_row', {
    size: [4.2, 2.5, 2.4],
    options: { racks: 6, doors: false, containment: true, tray: true, floor: true },
    note: 'A data hall row: 42U racks (0.6 x 2.0 x 1.2 m) with servers, storage shelves, GPU nodes and top of rack switches painted per rack (status LEDs glow), mounting rails, blanking panels and patch cords; overhead ladder tray with a yellow fibre raceway; hot aisle containment panels above the rear; perforated cold aisle floor tiles in front. doors: true adds perforated front doors. Fronts face +z.',
    make(o, r) {
      const n = Math.max(1, Math.min(12, o.racks || 6));
      const g = new THREE.Group(), RW = 0.6, RH = 2.0, RD = 1.2;
      const blackPC = mat('rackBlack', { color: 0x151618, roughness: 0.5, metalness: 0.35 });
      const rail = mat('rackRail', { color: 0x2a2c30, roughness: 0.45, metalness: 0.6 });
      const variants = Math.min(n, 4), faces = [];
      for (let v = 0; v < variants; v++) {
        const rr = K.rng((o.seed || 1) * 31 + v * 7), layout = rackLayout(rr);
        const map = ltex('rackface', (x, W, H) => paintRack(x, W, H, K.rng(v + 3), { layout }), { v, s: o.seed || 1 }, [384, 1536]);
        const em = ltex('rackled', (x, W, H) => paintRack(x, W, H, K.rng(v + 3), { layout, emissive: true }), { v, s: o.seed || 1 }, [384, 1536]);
        faces.push({ layout, m: mat('rackface' + v + '|' + (o.seed || 1), { color: 0xffffff, roughness: 0.45, metalness: 0.4, map, emissive: 0xffffff, emissiveMap: em, emissiveIntensity: 2.4 }) });
      }
      const x0 = -(n - 1) * RW / 2;
      for (let i = 0; i < n; i++) {
        const x = x0 + i * RW, f = faces[i % variants];
        const rk = new THREE.Group(); rk.position.x = x; g.add(rk);
        // frame: sides, top, plinth, corner posts
        box(0.015, RH - 0.1, RD, blackPC, -RW / 2 + 0.0075, 0.1, 0, rk); if (i === n - 1) box(0.015, RH - 0.1, RD, blackPC, RW / 2 - 0.0075, 0.1, 0, rk);
        rbox(RW, 0.04, RD, 0.006, blackPC, 0, RH - 0.04, 0, rk, 1);
        box(RW - 0.02, 0.1, RD - 0.04, blackPC, 0, 0, 0, rk);
        for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(0.03, RH - 0.14, 0.03, blackPC, sx * (RW / 2 - 0.03), 0.1, sz * (RD / 2 - 0.03), rk);
        // 19 in rails and the face
        const fz = RD / 2 - 0.07;
        for (const sx of [-1, 1]) box(0.04, 1.87, 0.02, rail, sx * 0.243, 0.1, fz, rk);
        const face = new THREE.Mesh(new THREE.PlaneGeometry(0.482, 1.87), f.m); face.position.set(0, 0.1 + 1.87 / 2, fz + 0.012); rk.add(face);
        // handles on servers: small pulls either side
        const handles = [];
        f.layout.forEach(({ top, n: un, type }) => {
          if (type === 'blank' || type === 'patch') return;
          const yc = 0.1 + (top - un / 2) * 0.04445;
          for (const sx of [-1, 1]) handles.push(new THREE.Matrix4().makeTranslation(sx * 0.225, yc, fz + 0.025));
        });
        const hg = new THREE.BoxGeometry(0.012, 0.028, 0.022);
        const him = new THREE.InstancedMesh(hg, mat('handle', { color: 0x9da1a6, metalness: 0.8, roughness: 0.35 }), handles.length);
        handles.forEach((m4, k) => him.setMatrixAt(k, m4)); rk.add(him);
        // patch cords off the switches to the left rail
        const cordCols = [0x2b6fd6, 0xe0c341, 0x9aa0a6, 0x2b6fd6, 0xd94a3a];
        for (let k = 0; k < 6; k++) {
          const y = 0.1 + (41 - (k % 2)) * 0.04445 + 0.02, xs = -0.15 + k * 0.035;
          tube([[xs, y, fz + 0.02], [xs - 0.02, y - 0.03, fz + 0.08], [-0.2, y - 0.06 - k * 0.01, fz + 0.07], [-0.24, y - 0.1 - k * 0.012, fz + 0.03]], 0.0028,
            mat('cord' + k, { color: cordCols[k % cordCols.length], roughness: 0.5 }), 16, 5, rk);
        }
        // rear: cable bundles and vertical PDUs (the hot aisle side)
        for (const sx of [-1, 1]) {
          box(0.05, 1.7, 0.05, mat('pdu', { color: 0x202225, roughness: 0.5 }), sx * 0.22, 0.2, -RD / 2 + 0.08, rk);
          tube([[sx * 0.15, RH - 0.05, -RD / 2 + 0.1], [sx * 0.16, 1.2, -RD / 2 + 0.06], [sx * 0.14, 0.4, -RD / 2 + 0.1]], 0.025, mat('bundle', { color: 0x2f4f8a, roughness: 0.55 }), 24, 10, rk);
        }
        if (o.doors) {
          const perf = ltex('perfdoor', (x, W, H) => { x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); x.fillStyle = '#000';
            for (let j = 0; j < H; j += 8) for (let k = (j / 8) % 2 ? 4 : 0; k < W; k += 8) { x.beginPath(); x.arc(k, j, 2.8, 0, TAU); x.fill(); } }, {}, [128, 128], true);
          const pp = perf; pp.repeat.set(20, 60);
          const door = new THREE.Mesh(new THREE.PlaneGeometry(RW - 0.06, RH - 0.2), mat('door', { color: 0x151618, metalness: 0.5, roughness: 0.4, alphaMap: pp, alphaTest: 0.5, side: THREE.DoubleSide }));
          door.position.set(0, 0.1 + (RH - 0.2) / 2, RD / 2 + 0.005); rk.add(door);
          box(0.02, RH - 0.2, 0.02, blackPC, RW / 2 - 0.04, 0.1, RD / 2 + 0.01, rk);
        }
      }
      const L = n * RW;
      if (o.tray !== false) {
        // ladder tray over the fronts, yellow raceway over the rears
        const ty = RH + 0.35;
        for (const sz of [-0.2, 0.2]) box(L + 0.3, 0.06, 0.01, blackPC, 0, ty, RD / 2 - 0.3 + sz, g);
        const rungs = []; for (let k = 0; k <= Math.floor((L + 0.3) / 0.3); k++) rungs.push(new THREE.Matrix4().makeTranslation(-L / 2 - 0.15 + k * 0.3, ty + 0.02, RD / 2 - 0.3));
        const rim = new THREE.InstancedMesh(new THREE.BoxGeometry(0.02, 0.012, 0.4), blackPC, rungs.length); rungs.forEach((m4, k) => rim.setMatrixAt(k, m4)); g.add(rim);
        for (let k = 0; k < 5; k++) tube([[-L / 2 - 0.15, ty + 0.045, RD / 2 - 0.42 + k * 0.05], [L / 2 + 0.15, ty + 0.045, RD / 2 - 0.42 + k * 0.05]], 0.012 + k % 2 * 0.004, mat('trayCable' + (k % 3), { color: [0x2b6fd6, 0x7c8087, 0x303236][k % 3], roughness: 0.6 }), 4, 8, g);
        const yel = mat('fiberDuct', { color: 0xe8b81c, roughness: 0.45 });
        rbox(L + 0.3, 0.1, 0.3, 0.01, yel, 0, ty - 0.05, -0.1, g, 2);
        for (let k = 0; k < n; k += 2) { const x = x0 + k * RW; tube([[x, ty - 0.03, -0.1], [x, ty - 0.2, -0.15], [x, RH + 0.02, -0.25]], 0.035, yel, 12, 12, g); }
        for (let k = 0; k <= Math.ceil(n / 2); k++) { const x = -L / 2 + k * (L / Math.ceil(n / 2)); K.bar([x, ty, RD / 2 - 0.3], [x, RH + 1.0, RD / 2 - 0.3], 0.008, rail, 8, g); K.bar([x, ty - 0.05, -0.1], [x, RH + 1.0, -0.1], 0.008, rail, 8, g); }
      }
      if (o.containment !== false) {
        const poly = mat('polycarb', { color: 0xdfe6ea, transparent: true, opacity: 0.22, roughness: 0.15, metalness: 0.0, side: THREE.DoubleSide });
        const pn = new THREE.Mesh(new THREE.PlaneGeometry(L, 0.9), poly); pn.position.set(0, RH + 0.45, -RD / 2 + 0.01); g.add(pn);
        for (let k = 0; k <= n; k++) box(0.03, 0.9, 0.03, mat('contFrame', { color: 0x8d9196, metalness: 0.6, roughness: 0.4 }), -L / 2 + k * RW, RH, -RD / 2 + 0.01, g);
        box(L, 0.03, 0.03, mat('contFrame', { color: 0x8d9196, metalness: 0.6, roughness: 0.4 }), 0, RH + 0.9, -RD / 2 + 0.01, g);
      }
      if (o.floor !== false) {
        const tileM = mat('floorTile', { color: 0xb9bcbf, roughness: 0.6, metalness: 0.2 });
        const perfM = mat('floorPerf', { color: 0xffffff, roughness: 0.5, metalness: 0.3, map: ltex('perftile', (x, W, H) => {
          x.fillStyle = '#b4b7ba'; x.fillRect(0, 0, W, H); x.fillStyle = '#2a2c2e';
          for (let j = 14; j < H - 10; j += 9) for (let k = 14; k < W - 10; k += 9) x.fillRect(k, j, 5, 5);
          x.strokeStyle = '#6e7174'; x.lineWidth = 4; x.strokeRect(2, 2, W - 4, H - 4); }, {}, [256, 256]) });
        const cols = Math.ceil(L / 0.6) + 1;
        for (let k = 0; k < cols; k++) for (let j = 0; j < 2; j++) {
          const perfd = j === 0 && k % 2 === 0;
          const t = box(0.598, 0.012, 0.598, perfd ? perfM : tileM, -cols * 0.3 + 0.3 + k * 0.6, 0, RD / 2 + 0.3 + j * 0.6, g);
        }
      }
      return centre(g);
    },
  });

  /* ===================================================================== SCHOOL FURNITURE */
  /* THE STUDENT COMBO DESK, lifted from the 2026-09-30 chassis (carousel no. 38) AT THE JUDGE'S
   * NAMED FIX. The chassis built a desk and a chair out of straight bars that met nowhere, and the
   * round 1 craft judge said so: "The hero is meant to be a 'one piece combo chair desk' and
   * renders as a separate desk and chair ... Model the true combo desk, with the seat joined to the
   * desk frame by one bent tube". Its back posts also stood as free sticks in front of the back.
   *
   * So each side frame here is ONE continuous bent tube with radiused bends, the way the desks are
   * made. On the writing side it runs from inside the back, down the back post and the rear leg,
   * forward along the floor, up the front post, back under the top, down the spine and back under
   * the seat to the rear leg: the seat and the top on one tube. The open side is the same tube
   * without the spine, so a student can get in. The back posts run up behind the moulded back and
   * into it. Seat and back are moulded shells (extruded profiles), not slabs.
   *
   * The student faces -z: the seat is on +z and the top on -z. userData.laptopAt is where a laptop's
   * base centre sits on the top and userData.seatAt the seat's top surface, both in the model's
   * own frame after centring. detail 'low' is the SAME tubes at a coarser tessellation, which is
   * what student_desk_rows instances, so a field of desks and the hero beside it are one model. */
  function bentPath(pts, bend) {
    // a polyline with every interior corner rounded by a quadratic bend of up to `bend` metres
    const P = pts.map((p) => new THREE.Vector3(p[0], p[1], p[2])), out = [];
    let prev = P[0];
    for (let i = 1; i < P.length - 1; i++) {
      const a = P[i - 1], b = P[i], c = P[i + 1];
      const lin = b.distanceTo(a), lout = c.distanceTo(b), k = Math.min(bend, lin * 0.45, lout * 0.45);
      const p0 = b.clone().add(a.clone().sub(b).normalize().multiplyScalar(k));
      const p1 = b.clone().add(c.clone().sub(b).normalize().multiplyScalar(k));
      out.push(['line', prev, p0]); out.push(['bend', p0, b, p1]); prev = p1;
    }
    out.push(['line', prev, P[P.length - 1]]);
    return out;
  }
  function bentTube(pts, r, bend, material, parent, low) {
    // straight runs as open cylinders and each bend as its own short tube, so a straight run costs
    // two rings and a bend costs as many as its curvature needs. Ends get a cap.
    const radial = low ? 5 : 12, geos = [];
    bentPath(pts, bend).forEach((s) => {
      if (s[0] === 'line') {
        const len = s[1].distanceTo(s[2]); if (len < 1e-4) return;
        const g = new THREE.CylinderGeometry(r, r, len, radial, 1, true);
        g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), s[2].clone().sub(s[1]).normalize()));
        g.translate((s[1].x + s[2].x) / 2, (s[1].y + s[2].y) / 2, (s[1].z + s[2].z) / 2);
        geos.push(g);
      } else {
        geos.push(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(s[1], s[2], s[3]), low ? 2 : 8, r, radial, false));
      }
    });
    if (!low) [pts[0], pts[pts.length - 1]].forEach((p) => {
      const g = new THREE.SphereGeometry(r, radial, 6); g.translate(p[0], p[1], p[2]); geos.push(g);
    });
    const meshes = geos.map((g) => new THREE.Mesh(g, material));
    const m = K.merge(meshes, material); geos.forEach((g) => g.dispose());
    if (parent) parent.add(m);
    return m;
  }
  // A moulded shell from a closed profile, extruded `w` metres and centred on the extrusion axis.
  function shellProfile(profile, w, material, low) {
    const shape = new THREE.Shape(profile.map((p) => new THREE.Vector2(p[0], p[1])));
    const geo = new THREE.ExtrudeGeometry(shape, { depth: w, steps: 1, curveSegments: low ? 3 : 12,
      bevelEnabled: !low, bevelThickness: 0.004, bevelSize: 0.004, bevelSegments: 2 });
    geo.translate(0, 0, -w / 2); geo.computeVertexNormals();
    if (!low) smoothSides(geo);
    return new THREE.Mesh(geo, material);
  }
  /* An extrusion's normals come out one per face, so a curved shell shades in stripes. Weld the
   * SIDE faces (the extrusion's second group) by position and average them, and leave the two
   * caps flat, which a whole-geometry weld would bend into a smear. */
  function smoothSides(geo) {
    const side = (geo.groups || []).find((gr) => gr.materialIndex === 1);
    if (!side) return geo;
    const p = geo.attributes.position, nr = geo.attributes.normal, acc = new Map(), keyAt = [];
    const key = (i) => Math.round(p.getX(i) * 1e4) + ',' + Math.round(p.getY(i) * 1e4) + ',' + Math.round(p.getZ(i) * 1e4);
    for (let i = side.start; i < side.start + side.count; i++) {
      const k = key(i); keyAt[i] = k;
      if (!acc.has(k)) acc.set(k, new THREE.Vector3());
      acc.get(k).x += nr.getX(i); acc.get(k).y += nr.getY(i); acc.get(k).z += nr.getZ(i);
    }
    for (let i = side.start; i < side.start + side.count; i++) {
      const v = acc.get(keyAt[i]).clone().normalize(); nr.setXYZ(i, v.x, v.y, v.z);
    }
    nr.needsUpdate = true;
    return geo;
  }
  function deskMats(o) {
    return {
      top: mat('sd-top', { color: o.top != null ? o.top : 0xc4ab88, roughness: 0.5 }),
      edge: mat('sd-edge', { color: 0x1d1f22, roughness: 0.55 }),
      tube: mat('sd-tube', { color: o.tube != null ? o.tube : 0x25282c, roughness: 0.36, metalness: 0.6 }),
      shell: mat('sd-shell', { color: o.shell != null ? o.shell : 0x464a50, roughness: 0.6, clearcoat: 0.15, clearcoatRoughness: 0.6 }, true),
      wire: mat('sd-wire', { color: 0x2e3135, roughness: 0.45, metalness: 0.65 }),
      glide: mat('sd-glide', { color: 0x9a9a92, roughness: 0.7 }),
    };
  }
  function buildStudentDesk(o) {
    const low = o.detail === 'low', s = o.hand === 'left' ? -1 : 1, D = deskMats(o), g = new THREE.Group();
    const R = 0.011, BEND = low ? 0.05 : 0.045, xw = 0.19 * s, xo = -0.19 * s, TOPY = 0.745, TOPZ = -0.2;
    /* the top: putty laminate with a dark T-mould edge standing proud, and a pencil groove */
    if (low) box(0.615, 0.03, 0.465, D.top, 0.04 * s, TOPY - 0.015, TOPZ, g);
    else {
      rbox(0.6, 0.022, 0.45, 0.008, D.top, 0.04 * s, TOPY - 0.011, TOPZ, g);
      rbox(0.615, 0.03, 0.465, 0.01, D.edge, 0.04 * s, TOPY - 0.022, TOPZ, g);
      box(0.5, 0.0015, 0.012, mat('sd-groove', { color: 0x6f5f4a, roughness: 0.7 }), 0.04 * s, TOPY + 0.0105, TOPZ - 0.185, g);
    }
    /* the seat: a dished pan with a waterfall front, as a side profile (world z, y) extruded across x */
    // the upper surface, front to back, then the lower one back to front: a 16 mm moulding whose
    // front rolls down 18 mm (the waterfall) and whose rear lifts toward the open space under the back
    const upper = [[0.0, 0.438], [0.012, 0.451], [0.035, 0.457], [0.08, 0.457], [0.16, 0.451], [0.25, 0.448], [0.32, 0.452], [0.37, 0.462]];
    const lower = [[0.366, 0.446], [0.32, 0.436], [0.25, 0.432], [0.16, 0.435], [0.08, 0.441], [0.04, 0.441], [0.022, 0.434], [0.014, 0.424]];
    const seatP = upper.concat(lower);
    const seat = shellProfile(seatP.map((p) => [p[0], p[1]]), 0.4, D.shell, low);
    seat.geometry.rotateY(-Math.PI / 2); g.add(seat);          // shape x -> world z, extrusion -> world x
    /* the back: a shell curved in plan to wrap the sitter, raked back, on the rear posts */
    const BW = 0.4, BH = 0.25, RAKE = 0.14, BY = 0.6, BZ = 0.385, T = 0.02, wrap = 0.04;
    const arc = [], n = low ? 4 : 12;
    for (let i = 0; i <= n; i++) { const x = -BW / 2 + BW * i / n; arc.push([x, -(-wrap * (x / (BW / 2)) ** 2)]); }
    const backP = arc.concat(arc.slice().reverse().map((p) => [p[0], p[1] - T]));   // shape y is -world z
    const back = shellProfile(backP, BH, D.shell, low);
    back.geometry.translate(0, 0, BH / 2); back.geometry.rotateX(-Math.PI / 2);         // extrusion -> world y from 0 to BH
    back.rotation.x = RAKE; back.position.set(0, BY, BZ); g.add(back);
    // a point in the back's own frame (x, up the back t, forward f) in the desk's frame
    const onBack = (x, t, f) => [x, BY + t * Math.cos(RAKE) - f * Math.sin(RAKE), BZ + t * Math.sin(RAKE) + f * Math.cos(RAKE)];
    // the post runs up BEHIND the back, its centreline just inside the shell's rear face
    const pf = (x) => { const shellMid = wrap * (x / (BW / 2)) ** 2 * -1; return shellMid + T / 2 + R * 0.4; };
    const post = (x) => {
      const f = pf(x);
      return { top: onBack(x, BH - 0.04, f), under: onBack(x, -(BY - 0.46) / Math.cos(RAKE), f) };
    };
    const FOOT = 0.03, RUNZ0 = 0.37, RUNZ1 = -0.37, FRONTZ = -0.35, RAILY = 0.722, SEATY = 0.426;
    /* the writing side: ONE tube carrying the back, the seat and the top */
    const pw = post(xw);
    bentTube([pw.top, pw.under, [xw, SEATY, 0.345], [xw, FOOT, RUNZ0], [xw, FOOT, RUNZ1], [xw, RAILY, FRONTZ],
      [xw, RAILY, -0.02], [xw, SEATY, 0.07], [xw, SEATY, 0.33]], R, BEND, D.tube, g, low);
    /* the open side: the same tube without the spine */
    const po = post(xo);
    bentTube([po.top, po.under, [xo, SEATY, 0.345], [xo, FOOT, RUNZ0], [xo, FOOT, RUNZ1], [xo, RAILY, FRONTZ], [xo, RAILY, -0.2]], R, BEND, D.tube, g, low);
    /* the seat's own U under the pan, from the open side's rear leg round the front to the spine */
    bentTube([[xo, SEATY, 0.33], [xo, SEATY, 0.05], [xw, SEATY, 0.05]], R * 0.9, 0.04, D.tube, g, low);
    /* cross rails under the top and behind the seat, which a real frame welds in */
    bentTube([[xo, RAILY, FRONTZ], [xw, RAILY, FRONTZ]], R * 0.9, 0.04, D.tube, g, low);
    bentTube([[xo, SEATY, 0.3], [xw, SEATY, 0.3]], R * 0.9, 0.04, D.tube, g, low);
    if (!low) {
      /* the book rack: a wire tray under the seat, hung from the seat rails */
      for (let i = 0; i < 7; i++) K.bar([-0.17, 0.16, 0.08 + i * 0.038], [0.17, 0.16, 0.08 + i * 0.038], 0.003, D.wire, 5, g);
      for (const x of [-0.17, 0.17]) { K.bar([x, 0.16, 0.08], [x, 0.16, 0.31], 0.004, D.wire, 5, g); K.bar([x, 0.16, 0.08], [x, SEATY + 0.01, 0.08], 0.004, D.wire, 5, g); K.bar([x, 0.16, 0.31], [x, SEATY + 0.01, 0.31], 0.004, D.wire, 5, g); }
      /* glides at the four ends of the runners */
      for (const x of [xw, xo]) for (const z of [RUNZ0 - 0.02, RUNZ1 + 0.02]) K.cyl(0.017, 0.019, 0.02, D.glide, x, 0, z, 12, g);
    }
    g.userData.laptopAt = [0.04 * s, TOPY + 0.011, TOPZ];
    g.userData.seatAt = [0, 0.455, 0.2];
    // centre the footprint HERE and move the published points with it, so K.make finds nothing to shift
    const bb = new THREE.Box3().setFromObject(g), cx = (bb.min.x + bb.max.x) / 2, cz = (bb.min.z + bb.max.z) / 2;
    g.children.forEach((c) => { c.position.x -= cx; c.position.z -= cz; });
    ['laptopAt', 'seatAt'].forEach((k) => { g.userData[k] = [+(g.userData[k][0] - cx).toFixed(4), g.userData[k][1], +(g.userData[k][2] - cz).toFixed(4)]; });
    return g;
  }
  K.define('student_desk', {
    size: [0.62, 0.86, 0.88],
    options: { hand: 'right', detail: 'full', laptop: null, open: 108, top: 0xc4ab88, shell: 0x464a50, tube: 0x25282c },
    note: 'Student combo chair desk, one piece: a putty laminate top (0.61 x 0.46 m, surface at 0.756 m) with a dark T-mould edge and pencil groove, a moulded charcoal seat (0.455 m) and raked curved back, on ONE continuous bent tube per side (back post, rear leg, floor runner, front post, and on the writing side the rail under the top and the spine down to the seat), a wire book rack and four glides. The student faces -z. hand right|left. laptop null|doc|sheet|chart|dash|off puts the kit laptop on the top, open degrees. detail low is the same tubes coarser, for rows. userData.laptopAt, .seatAt.',
    make(o) {
      const g = buildStudentDesk(o);
      if (o.laptop) {
        const lp = K.make('laptop', { open: o.open, finish: 'space', screen: o.laptop }), a = g.userData.laptopAt;
        lp.position.set(a[0], a[1], a[2] + 0.02); g.add(lp); g.userData.laptop = lp;
      }
      return g;
    },
  });

  /* ROWS OF STUDENT DESKS as instances of the one baked desk, so any count stands on one frame and
   * every desk in it is the hero's own model (the 2026-09-30 frame 2 had a hand made stand-in for
   * the far desks, and the round 5 judge read it as a level-of-detail seam). count is exact, the
   * last row filled from the left. Rows run toward -z; every desk faces -z. lids 'lit' puts a lit
   * laptop lid on every desk, 'off' a dark one, 'none' no laptop. footprint lays a soft dark oval
   * under each desk, since one contact shadow can't seat thousands. userData.units is each desk's
   * [x, z] and userData.drawn the count placed, which a frame asserts against its figure. */
  K.define('student_desk_rows', {
    size: [7.78, 0.96, 5.8],
    options: { count: 30, cols: 6, pitch: [1.4, 1.2], detail: 'low', lids: 'lit', footprint: true },
    note: 'Rows of the student_desk, instanced from the one baked model (detail low by default, full for a near block): count exact, cols across, pitch [x, z] metres, rows running -z, every desk facing -z. lids lit | off | none, footprint true lays a soft oval under each. userData.units [[x, z]] and userData.drawn.',
    make(o) {
      const count = Math.max(1, o.count | 0), cols = Math.max(1, o.cols | 0), px = o.pitch[0], pz = o.pitch[1];
      const rows = Math.ceil(count / cols), g = new THREE.Group(), units = [], list = [];
      const x0 = -(Math.min(cols, count) - 1) * px / 2, z0 = (rows - 1) * pz / 2;
      for (let i = 0; i < count; i++) {
        const x = x0 + (i % cols) * px, z = z0 - Math.floor(i / cols) * pz;
        units.push([+x.toFixed(3), +z.toFixed(3)]); list.push(mat4(x, 0, z, 0, 1));
      }
      const proto = buildStudentDesk({ detail: o.detail, hand: o.hand, top: o.top, shell: o.shell, tube: o.tube });
      if (o.lids !== 'none') {
        // a lid and a base in the laptop's true size, so the silhouette at distance is the laptop's
        const a = proto.userData.laptopAt, ang = (108 - 90) * Math.PI / 180;
        const base = mat('sd-lap', { color: 0x4a4d52, roughness: 0.45, metalness: 0.6 });
        box(0.312, 0.0125, 0.221, base, a[0], a[1], a[2] + 0.02, proto);
        const lid = new THREE.Group(); lid.position.set(a[0], a[1] + 0.012, a[2] + 0.02 - 0.11); lid.rotation.x = -ang; proto.add(lid);
        box(0.312, 0.215, 0.006, base, 0, 0, 0, lid);
        if (o.lids === 'lit') {
          const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.29, 0.19), mat('sd-screen', { color: 0x111418, emissive: 0xdfe6ee, emissiveIntensity: 0.9, roughness: 0.2 }));
          scr.position.set(0, 0.1075, 0.0035); lid.add(scr);
        }
      }
      instanceBaked(bake(proto), list, g);
      g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      if (o.footprint) {
        const fc = document.createElement('canvas'); fc.width = fc.height = 64; const fx = fc.getContext('2d');
        const rg = fx.createRadialGradient(32, 32, 4, 32, 32, 31); rg.addColorStop(0, 'rgba(0,0,0,0.55)'); rg.addColorStop(1, 'rgba(0,0,0,0)');
        fx.fillStyle = rg; fx.fillRect(0, 0, 64, 64);
        const fg = new THREE.PlaneGeometry(0.78, 1.0); fg.rotateX(-Math.PI / 2); fg.translate(0, 0.012, 0);
        const fm = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(fc), transparent: true, depthWrite: false, color: 0x000000, opacity: 0.8 });
        const fim = new THREE.InstancedMesh(fg, fm, list.length);
        list.forEach((M4, i) => fim.setMatrixAt(i, M4)); fim.instanceMatrix.needsUpdate = true;
        // TXT.add turns castShadow on for every mesh it is handed, and a flat quad casting would lay a
        // hard rectangle of shade under each desk, so the flag is pinned off for this one mesh
        Object.defineProperty(fim, 'castShadow', { get: () => false, set: () => {} });
        fim.receiveShadow = false; fim.renderOrder = 1; g.add(fim);
      }
      g.userData.units = units; g.userData.drawn = units.length; g.userData.keepOrigin = true;
      return g;
    },
  });

  /* THE CLASSROOM WINDOW, lifted from the 2026-09-30 chassis's frame 5 AT THE JUDGE'S NAMED FIX.
   * The frame built its window as a flat white MeshBasicMaterial pane with four bars, and the round
   * 5 craft judge ranked the room first of eight defects: "a blown-out window with no exterior". A
   * window reads as a window because there is a place behind it. So this one has an exterior: an
   * overcast campus painted behind the glass (sky, a tree line, a brick wing across the grass),
   * soft as a background out of focus and held below white, then glass that reflects the room, an
   * aluminium frame with mullions and an awning row, mini blinds part way down, a deep casing and
   * stool, and the unit ventilator under the sill that every Texas classroom of that age has.
   *
   * MOUNTED ON A SOLID WALL. TXT.interior's walls are solid, so everything here stands PROUD of the
   * wall face: the origin is the wall's room side face (z = 0) at floor level, centred on x, and the
   * unit projects toward the room (+z). It keeps that origin (keepOrigin), so place it at the wall.
   * The exterior sits 12 mm off the wall: it is scenery at a distance, and scenery that far away
   * barely moves with the viewer anyway. userData.lightAt and .lightNormal say where the daylight
   * comes from, for a frame that aims a light through it. */
  function paintOutside(x, W, H, r, o) {
    const g = x.createLinearGradient(0, 0, 0, H * 0.62);
    g.addColorStop(0, o.clear ? '#9fb6cc' : '#b9c2c9'); g.addColorStop(1, o.clear ? '#dfe7ea' : '#dde1e1');
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    // soft cloud form in the lid, so the sky is not one gradient
    for (let i = 0; i < 26; i++) {
      const cx = r() * W, cy = r() * H * 0.45, rr = 30 + r() * 90;
      const cg = x.createRadialGradient(cx, cy, 0, cx, cy, rr);
      cg.addColorStop(0, 'rgba(236,238,238,' + (0.18 + r() * 0.2) + ')'); cg.addColorStop(1, 'rgba(236,238,238,0)');
      x.fillStyle = cg; x.fillRect(cx - rr, cy - rr, rr * 2, rr * 2);
    }
    const hz = H * 0.52;
    // a brick wing across the field, long and low, with its ribbon of dark windows and a cast stone cap
    const bx0 = W * (0.12 + r() * 0.2), bw = W * 0.5, bh = H * 0.075;
    x.fillStyle = '#a97b58'; x.fillRect(bx0, hz - bh, bw, bh);
    x.fillStyle = '#d9d0bd'; x.fillRect(bx0, hz - bh, bw, H * 0.01);
    x.fillStyle = '#39414a'; for (let k = 0; k < 9; k++) x.fillRect(bx0 + bw * (0.04 + k * 0.106), hz - bh * 0.65, bw * 0.07, bh * 0.32);
    // a tree line of live oak crowns: each crown a cluster of small lobes, lit from above, darker
    // at the base, broad rather than tall the way a live oak grows, thinning in front of the wing
    for (let i = 0; i < 90; i++) {
      const tx = r() * W, inWing = tx > bx0 && tx < bx0 + bw;
      if (inWing && r() < 0.85) continue;
      const tr = 7 + r() * 16, base = hz + r() * 2;
      x.fillStyle = '#3a3a2c'; x.fillRect(tx - 1, base - tr * 0.5, 2, tr * 0.5);                  // trunk
      for (let k = 0; k < 7; k++) {
        const lx = tx + (r() - 0.5) * tr * 2.4, ly = base - tr * (0.6 + r() * 0.7), lr = tr * (0.35 + r() * 0.3);
        const tg = x.createRadialGradient(lx - lr * 0.3, ly - lr * 0.4, lr * 0.1, lx, ly, lr);
        tg.addColorStop(0, '#76804f'); tg.addColorStop(0.6, '#555d3a'); tg.addColorStop(1, '#3d4430');
        x.fillStyle = tg; x.beginPath(); x.ellipse(lx, ly, lr * 1.25, lr, 0, 0, TAU); x.fill();
      }
    }
    // the field, late September straw over green, lighter toward the horizon
    const gg = x.createLinearGradient(0, hz, 0, H);
    gg.addColorStop(0, '#9c9a68'); gg.addColorStop(1, '#7b7a4d');
    x.fillStyle = gg; x.fillRect(0, hz, W, H - hz);
    x.fillStyle = 'rgba(200,198,188,0.55)'; x.fillRect(0, hz + (H - hz) * 0.55, W, (H - hz) * 0.08);   // a walk
    // out of focus: the whole scene softened, the way a lens focused on the room sees it
    const c2 = document.createElement('canvas'); c2.width = W; c2.height = H; const y = c2.getContext('2d');
    y.filter = 'blur(' + Math.max(1, Math.round(W / 450)) + 'px)'; y.drawImage(x.canvas, 0, 0);
    x.clearRect(0, 0, W, H); x.drawImage(c2, 0, 0);
  }
  K.define('classroom_window', {
    size: [6.72, 2.65, 0.43],
    options: { w: 6.4, h: 1.55, sill: 0.95, blinds: 0.3, outside: 0.95, sky: 'overcast', unitVent: true },
    note: 'A classroom ribbon window for a solid wall, with an exterior behind the glass (an overcast campus, sky: clear for a blue day, outside the brightness under white): aluminium frame, mullions about every 1.6 m, an awning row, glass that reflects the room, mini blinds part way (blinds 0 to 1), a deep casing and stool, and a unit ventilator under the sill. Origin: the wall face at floor level, centred; the unit projects toward +z. userData.lightAt, .lightNormal.',
    make(o, r) {
      const W = o.w, H = o.h, S = o.sill, g = new THREE.Group();
      const trim = mat('cw-trim', { color: 0xe7e5df, roughness: 0.6 }), alu = M.alu(0xa8acb0), black = M.black();
      /* the exterior, painted per seed and held under white by `outside` */
      const outT = ltex('cw-out', paintOutside, { seed: o.seed, clear: o.sky === 'clear' }, [1024, Math.round(1024 * (H + 0.3) / (W + 0.3))]);
      outT.wrapS = outT.wrapT = THREE.ClampToEdgeWrapping;
      const outM = new THREE.MeshBasicMaterial({ map: outT, fog: false });
      outM.color.setScalar(o.outside);
      const view = new THREE.Mesh(new THREE.PlaneGeometry(W + 0.3, H + 0.3), outM); view.position.set(0, S + H / 2, 0.012); g.add(view);
      /* the casing: head, jambs and a stool deeper than the casing, standing proud of the wall */
      const CD = 0.2, CT = 0.1;
      rbox(W + 2 * CT, CT, CD, 0.01, trim, 0, S + H, CD / 2, g);
      for (const s of [-1, 1]) rbox(CT, H, CD, 0.01, trim, s * (W / 2 + CT / 2), S, CD / 2, g);
      rbox(W + 2 * CT + 0.12, 0.035, CD + 0.08, 0.008, trim, 0, S - 0.035, (CD + 0.08) / 2, g);
      rbox(W + 2 * CT, 0.06, 0.02, 0.005, trim, 0, S - 0.095, 0.01, g);                          // the apron
      /* the frame, 60 mm aluminium, mullions about every 1.6 m, an awning row at the bottom third */
      const GZ = 0.09, F = 0.055, n = Math.max(1, Math.round(W / 1.6));
      box(W, F, 0.06, alu, 0, S, GZ, g); box(W, F, 0.06, alu, 0, S + H - F, GZ, g);
      for (let k = 0; k <= n; k++) box(F, H, 0.06, alu, -W / 2 + F / 2 + k * (W - F) / n, S, GZ, g);
      box(W, F * 0.8, 0.05, alu, 0, S + H * 0.3, GZ, g);
      for (let k = 0; k < n; k++) {                                                               // awning handles
        const cx = -W / 2 + (k + 0.5) * W / n; box(0.1, 0.018, 0.03, black, cx, S + H * 0.3 - 0.06, GZ + 0.035, g);
      }
      /* the glass, which reflects the room and lets the exterior through */
      const glass = mat('cw-glass', { color: 0xe2e9ee, roughness: 0.04, metalness: 0, transparent: true, opacity: 0.16,
        clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.2, depthWrite: false }, true);
      const pane = new THREE.Mesh(new THREE.PlaneGeometry(W - F, H - F), glass); pane.position.set(0, S + H / 2, GZ); pane.renderOrder = 1; g.add(pane);
      /* mini blinds on the room side, part way down, slats a little open; a cord at each bay */
      if (o.blinds > 0) {
        const drop = H * Math.min(1, o.blinds), slat = new THREE.BoxGeometry(W / n - 0.02, 0.0025, 0.025), list = [];
        const slatM = mat('cw-slat', { color: 0xd9d4c6, roughness: 0.5 });
        for (let k = 0; k < n; k++) for (let y = 0; y < drop; y += 0.022) {
          const m = new THREE.Matrix4().compose(new THREE.Vector3(-W / 2 + (k + 0.5) * W / n, S + H - 0.06 - y, GZ + 0.05),
            new THREE.Quaternion().setFromEuler(new THREE.Euler(0.45, 0, 0)), new THREE.Vector3(1, 1, 1));
          list.push(m);
        }
        const im = new THREE.InstancedMesh(slat, slatM, list.length); list.forEach((m, i) => im.setMatrixAt(i, m)); im.instanceMatrix.needsUpdate = true; g.add(im);
        for (let k = 0; k < n; k++) {
          const cx = -W / 2 + (k + 0.5) * W / n;
          box(W / n - 0.015, 0.035, 0.04, slatM, cx, S + H - 0.06 - drop - 0.035, GZ + 0.05, g);          // bottom rail
          box(W / n - 0.01, 0.05, 0.05, slatM, cx, S + H - 0.06, GZ + 0.05, g);                          // head rail
          K.bar([cx + W / n / 2 - 0.08, S + H - 0.06, GZ + 0.08], [cx + W / n / 2 - 0.08, S + H - drop - 0.35, GZ + 0.08], 0.0015, black, 4, g);
        }
      }
      /* the unit ventilator under the sill: a steel cabinet with a grille on top and a kick plate */
      if (o.unitVent) {
        const uw = Math.min(W * 0.55, 2.4), uh = S - 0.16, ud = 0.42, beige = mat('cw-uv', { color: 0xcfc8b6, roughness: 0.55, metalness: 0.25 });
        rbox(uw, uh - 0.08, ud, 0.012, beige, 0, 0.08, ud / 2, g);
        box(uw - 0.04, 0.08, ud - 0.06, black, 0, 0, ud / 2 - 0.03, g);
        const gr = ltex('cw-grille', (x, Wd, Hd) => { x.fillStyle = '#b8b1a0'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#2b2b2a'; for (let i = 6; i < Wd - 4; i += 10) x.fillRect(i, 6, 5, Hd - 12); }, {}, [256, 64]);
        const grM = mat('cw-grille', { color: 0xffffff, roughness: 0.6, metalness: 0.3, map: gr });
        const top = new THREE.Mesh(new THREE.PlaneGeometry(uw - 0.1, ud - 0.12), grM); top.rotation.x = -Math.PI / 2; top.position.set(0, uh + 0.002, ud / 2 + 0.02); g.add(top);
        for (const s of [-1, 1]) box(0.16, 0.012, 0.02, alu, s * uw * 0.3, uh * 0.55, ud + 0.002, g);   // access panel pulls
      }
      g.userData.lightAt = [0, S + H / 2, GZ]; g.userData.lightNormal = [0, 0, 1];
      g.userData.keepOrigin = true;
      return g;
    },
  });

  /* ========================================================================== THE BENCH
   * fly_vial and vial_tray, lifted 2026-10-02 from the chassis of carousel no. 40
   * (assets/js/deck/2026-10-02-vials.js) AT THE JUDGES' NAMED FIX, not as the chassis shipped them.
   * Every judge in all five rounds read the chassis fly as beads or ants at full size (bodies as
   * spheres, wings as discs, red bead eyes), and the craft card's first defect was frame 6: "no
   * glass wall, rim or plug reads, the food looks like a freestanding cork cylinder". So:
   *   - THE FLY is a Drosophila at macro: a head with two large faceted red eyes and aristate
   *     antennae, a bristled thorax with its scutellum, a tapered abdomen striped by dark tergite
   *     bands, six legs each jointed at the knee and the ankle, and two veined translucent wings
   *     folded over the abdomen past its tip. Built once per page and INSTANCED per vial, five
   *     draw calls a vial however many flies it holds.
   *   - THE GLASS reads by its edge: the wall's opacity rises toward grazing view (a Fresnel term
   *     in the material), a flared lip carries a brighter rim ring at the mouth, and two vertical
   *     glints stand on the wall at `glint` radians (0 faces +z; false for none).
   *   - THE FOOD has a meniscus climbing the wall and a wet contact line where it meets the glass,
   *     so it is food inside a vial and never a freestanding cylinder.
   * Options are the chassis's own, so the dated chassis builds the same scene with the kit's
   * models. A fly is 2.5 mm long at flyScale 1, true to the animal; the default 1.6 is the
   * chassis's legibility choice, kept. */
  const FLY_U = 0.00088;                       // one fly unit in metres: the template is drawn in
  const FLY_FOOT = 0.6 * FLY_U;                // millimetre-like units, 2.85 long, so 2.5 mm
  let FLY_T = null;
  function flyTemplate() {
    if (FLY_T) return FLY_T;
    const V = (x, y, z) => new THREE.Vector3(x, y, z);
    const parts = { body: [], abdo: [], eye: [], leg: [], wing: [] };
    const sph = (list, r, sx, sy, sz, x, y, z, ws, hs) => {
      const m = new THREE.Mesh(new THREE.SphereGeometry(r, ws || 14, hs || 10)); m.scale.set(sx, sy, sz); m.position.set(x, y, z); list.push(m); return m;
    };
    const seg = (list, a, b, r0, r1) => {
      const d = new THREE.Vector3().subVectors(b, a), len = d.length();
      const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, len, 6, 1));
      m.position.copy(a).addScaledVector(d, 0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); list.push(m);
    };
    // head, eyes, thorax, scutellum: head toward +y, back toward +z, the surface it stands on at z = -0.6
    sph(parts.body, 0.34, 1.1, 0.8, 0.95, 0, 1.06, 0.02);
    sph(parts.body, 0.22, 1.3, 0.8, 1, 0, 0.82, 0.05);                       // the neck collar
    sph(parts.body, 0.52, 0.95, 1.12, 0.88, 0, 0.38, 0.06, 18, 14);          // the thorax
    sph(parts.body, 0.26, 1.05, 0.72, 0.5, 0, -0.14, 0.38);                  // the scutellum
    for (const s of [-1, 1]) {
      sph(parts.eye, 0.4, 0.68, 1.05, 1.05, s * 0.3, 1.07, 0.06, 18, 14);   // the eyes ARE most of the head
      // antenna: a stub off the face and a fine arista swept up and out
      seg(parts.leg, V(s * 0.09, 1.36, 0.14), V(s * 0.13, 1.48, 0.2), 0.04, 0.035);
      seg(parts.leg, V(s * 0.13, 1.48, 0.2), V(s * 0.3, 1.62, 0.42), 0.012, 0.006);
    }
    // macrochaetae: the long black bristles of the thorax, swept back
    [[0.18, 0.62], [-0.18, 0.62], [0.3, 0.35], [-0.3, 0.35], [0.22, 0.1], [-0.22, 0.1], [0.1, -0.1], [-0.1, -0.1], [0.36, 0.55], [-0.36, 0.55]].forEach(([x, y]) => {
      const z = 0.06 + 0.45 * Math.sqrt(Math.max(0, 1 - (x / 0.5) ** 2 - ((y - 0.38) / 0.58) ** 2));
      seg(parts.leg, V(x, y, z), V(x * 1.25, y - 0.32, z + 0.18), 0.018, 0.006);
    });
    // the abdomen, a lathe along -y listed tip first (so its faces point out), v = 0 at the tip,
    // flattened a little top to bottom
    const prof = [[0.001, -0.18], [0.3, -0.24], [0.44, -0.4], [0.5, -0.65], [0.48, -0.95], [0.4, -1.22], [0.26, -1.45], [0.1, -1.6], [0.001, -1.64]].reverse();
    const ab = new THREE.Mesh(new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 20));
    ab.scale.set(1, 1, 0.86); ab.position.z = 0.04; parts.abdo.push(ab);
    // six legs, each femur raised to a knee above the body line, then tibia and tarsus to the surface
    const LEGS = [[0.22, 0.62, 0.62, 0.95, 0.85, 1.35, 0.9, 1.6], [0.28, 0.35, 0.85, 0.42, 1.3, 0.2, 1.5, 0.1], [0.25, 0.1, 0.8, -0.25, 1.1, -0.85, 1.2, -1.15]];
    for (const s of [-1, 1]) for (const L of LEGS) {
      const hip = V(s * L[0], L[1], -0.22), knee = V(s * L[2], L[3], 0.06), ank = V(s * L[4], L[5], -0.56), toe = V(s * L[6], L[7], -0.6);
      seg(parts.leg, hip, knee, 0.06, 0.05); seg(parts.leg, knee, ank, 0.045, 0.035); seg(parts.leg, ank, toe, 0.03, 0.022);
      sph(parts.leg, 0.05, 1, 1, 1, knee.x, knee.y, knee.z, 6, 5); sph(parts.leg, 0.036, 1, 1, 1, ank.x, ank.y, ank.z, 6, 5);
    }
    // the wings: a narrow root and a broad rounded tip, anterior edge outward, folded flat over the
    // abdomen and past its tip, the pair nearly overlapping as a resting fly holds them
    const sh = new THREE.Shape(); sh.moveTo(0, 0);
    sh.splineThru([V(0.14, -0.4), V(0.34, -1.1), V(0.42, -1.75), V(0.3, -2.12), V(0.02, -2.24), V(-0.22, -2.05), V(-0.34, -1.5), V(-0.28, -0.8), V(-0.1, -0.22)].map((v) => new THREE.Vector2(v.x, v.y)));
    sh.lineTo(0, 0);
    const wg = new THREE.ShapeGeometry(sh, 16), wp = wg.attributes.position, wuv = wg.attributes.uv;
    for (let i = 0; i < wp.count; i++) wuv.setXY(i, (wp.getX(i) + 0.4) / 0.85, (wp.getY(i) + 2.3) / 2.35);
    for (const s of [-1, 1]) {
      const w = new THREE.Mesh(wg); w.scale.x = s; w.position.set(s * 0.1, 0.08, s > 0 ? 0.5 : 0.53);
      w.rotation.set(0.15, s * 0.1, s * 0.09); parts.wing.push(w);
    }
    // the abdomen's tergite bands: dark across the back, fading toward the belly (lathe u = 0 is +z).
    // In canvas rows, measured from the FRONT of the abdomen (the texture's v = 0 is the tip and the
    // canvas is flipped), each segment's posterior half is a band and the last segment is dark.
    const abT = ltex('fly-abdo', (x, W, H) => {
      x.fillStyle = '#a98250'; x.fillRect(0, 0, W, H);
      for (let k = 0; k < 6; k++) {
        const s0 = 0.12 + k * 0.135, b0 = k === 5 ? s0 : s0 + 0.135 * 0.5, b1 = Math.min(1, s0 + 0.135);
        for (let c = 0; c < W; c++) {
          const u = c / W, dors = Math.max(0, Math.cos(u * Math.PI * 2));
          x.fillStyle = 'rgba(34,22,12,' + (0.85 * Math.pow(dors, 0.6)).toFixed(3) + ')';
          x.fillRect(c, b0 * H, 1, (b1 - b0) * H);
        }
      }
    }, {}, [128, 256]);
    // the wing membrane, nearly clear, its veins drawn: costa on the leading edge, L2 to L5, two crossveins
    const wT = ltex('fly-wing', (x, W, H) => {
      x.clearRect(0, 0, W, H); x.fillStyle = 'rgba(196,204,212,0.4)'; x.fillRect(0, 0, W, H);
      const P = (u, v) => [((u + 0.4) / 0.85) * W, (1 - (v + 2.3) / 2.35) * H];
      const line = (pts, wdt, a) => { x.strokeStyle = 'rgba(52,38,24,' + Math.min(1, a * 1.15).toFixed(2) + ')'; x.lineWidth = wdt; x.beginPath(); pts.forEach((p, i) => { const q = P(p[0], p[1]); if (i) x.lineTo(q[0], q[1]); else x.moveTo(q[0], q[1]); }); x.stroke(); };
      line([[0, 0], [0.14, -0.4], [0.34, -1.1], [0.42, -1.75], [0.3, -2.12]], 5, 0.85);     // costa
      line([[0.02, -0.1], [0.12, -0.6], [0.24, -1.3], [0.36, -1.95]], 2.4, 0.7);           // L2
      line([[0.0, -0.12], [0.04, -0.8], [0.1, -1.5], [0.12, -2.2]], 2.4, 0.7);             // L3
      line([[-0.03, -0.14], [-0.06, -0.8], [-0.12, -1.5], [-0.14, -2.12]], 2.4, 0.7);      // L4
      line([[-0.06, -0.16], [-0.18, -0.7], [-0.28, -1.3], [-0.33, -1.6]], 2.4, 0.65);      // L5
      line([[0.05, -0.85], [-0.07, -0.86]], 2, 0.65);                                      // anterior crossvein
      line([[-0.11, -1.25], [-0.25, -1.2]], 2, 0.65);                                      // posterior crossvein
    }, {}, [256, 512]);
    const eyeT = ltex('fly-eye', (x, W, H, r) => {
      x.fillStyle = '#b5241a'; x.fillRect(0, 0, W, H);
      for (let j = 0; j < H; j += 4) for (let i = (j / 4) % 2 ? 2 : 0; i < W; i += 4) { x.fillStyle = 'rgba(60,4,2,' + (0.25 + r() * 0.2).toFixed(2) + ')'; x.fillRect(i, j, 1.5, 1.5); }
    }, {}, [128, 128]);
    const MM = {
      body: mat('fly-body', { color: 0x7a5630, roughness: 0.42 }),
      abdo: mat('fly-abdo', { color: 0xffffff, roughness: 0.4, map: abT }),
      eye: mat('fly-eye', { color: 0xffffff, roughness: 0.32, map: eyeT }),
      leg: mat('fly-leg', { color: 0x4a321c, roughness: 0.6 }),
      wing: mat('fly-wing', { color: 0xffffff, map: wT, transparent: true, roughness: 0.18, metalness: 0, side: THREE.DoubleSide, depthWrite: false,
        iridescence: 0.55, iridescenceIOR: 1.35, clearcoat: 0.6, envMapIntensity: 1.4 }, true),
    };
    FLY_T = Object.keys(parts).map((k) => ({ k, mesh: K.merge(parts[k], MM[k]) }));
    return FLY_T;
  }
  /* one InstancedMesh per fly material, a matrix per fly */
  function flyInstances(mats, parent) {
    if (!mats.length) return;
    flyTemplate().forEach(({ k, mesh }) => {
      const im = new THREE.InstancedMesh(mesh.geometry, mesh.material, mats.length);
      mats.forEach((m, i) => im.setMatrixAt(i, m)); im.instanceMatrix.needsUpdate = true;
      im.castShadow = k !== 'wing'; im.receiveShadow = k !== 'wing'; im.frustumCulled = false; parent.add(im);
    });
  }

  let VIAL_GLASS = null;
  const GLINT = new Map();
  function vialGlass() {
    if (VIAL_GLASS) return VIAL_GLASS;
    const m = new THREE.MeshPhysicalMaterial({ color: 0xf6f9fb, roughness: 0.04, metalness: 0, transparent: true, opacity: 0.1, envMapIntensity: 1.4,
      clearcoat: 1, clearcoatRoughness: 0.03, specularIntensity: 1, side: THREE.DoubleSide, depthWrite: false });
    // THE EDGE IS WHAT READS AS GLASS: opacity and reflection rise toward grazing view, so the wall
    // draws its own two silhouette lines over whatever stands behind it
    m.onBeforeCompile = (sh) => {
      sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>',
        'float txFr = pow(1.0 - clamp(abs(dot(normalize(normal), normalize(vViewPosition))), 0.0, 1.0), 2.4);\n' +
        'outgoingLight = outgoingLight * (1.0 + 1.6 * txFr) + vec3(0.03) * txFr;\n' +
        'diffuseColor.a = mix(diffuseColor.a, 0.88, txFr);\n#include <opaque_fragment>');
    };
    m.customProgramCacheKey = () => 'kit-vial-glass-fresnel';
    VIAL_GLASS = m;
    return m;
  }
  let MEAL_T = null;
  function mealTex() {
    if (MEAL_T) return MEAL_T;
    MEAL_T = ltex('fly-meal', (x, W, H, r) => {
      x.fillStyle = '#c9c2b4'; x.fillRect(0, 0, W, H);
      for (let i = 0; i < 5200; i++) { const v = r(); x.fillStyle = v < 0.45 ? 'rgba(255,248,230,0.55)' : v < 0.8 ? 'rgba(120,96,64,0.45)' : 'rgba(70,48,28,0.6)'; const z = 1 + r() * 2.4; x.fillRect(r() * W, r() * H, z, z); }
    }, {}, [256, 256]).clone();
    MEAL_T.needsUpdate = true; MEAL_T.repeat.set(5, 1.4);
    return MEAL_T;
  }

  K.define('fly_vial', {
    size: [0.026, 0.106, 0.026],
    options: { state: 'climbing', flies: 18, pupae: 4, plug: true, tape: false, tapeYaw: 0, tapeArc: 3.84, climbTop: 0.42, droplets: 0, flyScale: 1.6, glint: 0.55, front: false, backs: true },
    note: 'A clear polystyrene fruit fly culture vial (25 mm across, 95 mm tall): glass that reads by its edge and a rim at a flared lip, cornmeal food with a meniscus up the wall, a cellulose plug, pupae, and adult Drosophila at macro (red faceted eyes, bristled thorax, striped abdomen, jointed legs, veined wings folded over the abdomen), instanced. state climbing | down | partial | empty places the adults. flyScale 1 is the true 2.5 mm. glint radians (0 faces +z) or false. tape wraps the accent tape at the shoulder. Front +z.',
    make(o) {
      const g = new THREE.Group(), rng = K.rng(+o.seed || 1);
      const R_OUT = 0.0125, H = 0.095, WALL = 0.0009, FOOD = 0.021, rin = R_OUT - WALL, MEN = 0.0016;
      const foodAt = (r) => FOOD - 0.0004 + MEN * Math.pow(Math.min(1, r / rin), 6);   // the meniscus surface
      const MM = {
        rim: mat('fv-rim', { color: 0xf4f8fa, roughness: 0.05, metalness: 0, transparent: true, opacity: 0.55, clearcoat: 1, envMapIntensity: 1.6, depthWrite: false }, true),
        food: mat('fv-food', { color: 0xc89a55, roughness: 0.86, emissive: 0x6a3a10, emissiveIntensity: 0.06, map: mealTex() }),
        foodTop: mat('fv-foodtop', { color: 0x9c6a2c, roughness: 0.55, map: mealTex() }),
        wet: mat('fv-wet', { color: 0x4a2c12, roughness: 0.3 }),
        yeast: mat('fv-yeast', { color: 0xe9dcc0, roughness: 0.9 }),
        plug: mat('fv-plug', { color: 0xece4d2, roughness: 1, emissive: 0xf3d9a8, emissiveIntensity: 0.06 }),
        pupa: mat('fv-pupa', { color: 0x7e5a30, roughness: 0.5 }),
        accent: mat('fv-accent', { color: 0x14503a, emissive: 0x2fd896, emissiveIntensity: 0.85, roughness: 0.55 }),
      };
      // the wall: a lathe with a rounded foot and a flared lip, and a brighter ring at the mouth
      const prof = [[0.0001, 0], [R_OUT - 0.0015, 0], [R_OUT - 0.0004, 0.0003], [R_OUT, 0.0015], [R_OUT, H - 0.0014], [R_OUT + 0.0005, H - 0.0006], [R_OUT + 0.0005, H], [rin + 0.0003, H], [rin, H - 0.0012], [rin, 0.0018], [rin - 0.0012, 0.0011], [0.0001, 0.0011]];
      const wall = new THREE.Mesh(new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 64), vialGlass());
      wall.castShadow = true; wall.renderOrder = 2; g.add(wall);
      const lip = new THREE.Mesh(new THREE.TorusGeometry(R_OUT + 0.0002, 0.00055, 8, 72), MM.rim); lip.rotation.x = Math.PI / 2; lip.position.y = H - 0.0003; lip.renderOrder = 3; g.add(lip);
      const foot = new THREE.Mesh(new THREE.TorusGeometry(R_OUT - 0.0006, 0.0005, 6, 64), MM.rim); foot.rotation.x = Math.PI / 2; foot.position.y = 0.0007; foot.renderOrder = 3; g.add(foot);
      // the glints: two vertical strips of returned light on the wall, a broad one and a thin one
      if (o.glint !== false && o.glint != null) {
        const gT = ltex('fv-glint', (x, W, Hh) => {
          const gr = x.createLinearGradient(0, 0, W, 0); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(0.5, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
          x.fillStyle = gr; x.fillRect(0, 0, W, Hh);
          const fd = x.createLinearGradient(0, 0, 0, Hh); fd.addColorStop(0, 'rgba(0,0,0,1)'); fd.addColorStop(0.12, 'rgba(0,0,0,0)'); fd.addColorStop(0.88, 'rgba(0,0,0,0)'); fd.addColorStop(1, 'rgba(0,0,0,1)');
          x.globalCompositeOperation = 'destination-out'; x.fillStyle = fd; x.fillRect(0, 0, W, Hh); x.globalCompositeOperation = 'source-over';
        }, {}, [64, 256]);
        [[0, 0.2, 0.32], [0.34, 0.06, 0.22]].forEach(([off, arc, op]) => {
          if (!GLINT.has(op)) GLINT.set(op, new THREE.MeshBasicMaterial({ color: 0xffffff, map: gT, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.FrontSide }));
          const gm = GLINT.get(op);
          const yaw = +o.glint + off;
          const gl = new THREE.Mesh(new THREE.CylinderGeometry(R_OUT + 0.00006, R_OUT + 0.00006, H - 0.006, 12, 1, true, yaw - arc / 2, arc), gm);
          gl.position.y = H / 2; gl.renderOrder = 4; g.add(gl);
        });
      }
      // the food: its body, a meniscus climbing the wall, the wet line where it meets the glass, yeast on top
      // the body is OPEN at the top: a capped cylinder stood flat at the meniscus's highest point and
      // buried every fly on the food under it (the first proof, 2026-10-02). The meniscus is the top.
      const food = new THREE.Mesh(new THREE.CylinderGeometry(rin - 0.0001, rin - 0.0001, foodAt(rin) - 0.0011, 64, 1, true), MM.food);
      food.position.y = 0.0011 + (foodAt(rin) - 0.0011) / 2; food.receiveShadow = true; g.add(food);
      const men = []; for (let i = 0; i <= 12; i++) { const r = (rin - 0.0001) * i / 12; men.push(new THREE.Vector2(Math.max(0.00005, r), foodAt(r))); }
      men.reverse();   // outer edge first, so the lathe's face points up
      const top = new THREE.Mesh(new THREE.LatheGeometry(men, 64), MM.foodTop); top.receiveShadow = true; g.add(top);
      const wet = new THREE.Mesh(new THREE.TorusGeometry(rin - 0.0001, 0.00022, 6, 72), MM.wet); wet.rotation.x = Math.PI / 2; wet.position.y = foodAt(rin) - 0.0001; g.add(wet);
      for (let y = 0; y < 26; y++) {
        const a = rng() * Math.PI * 2, rr = Math.sqrt(rng()) * (rin - 0.0018);
        const gr = new THREE.Mesh(new THREE.SphereGeometry(0.00028 + rng() * 0.0002, 6, 5), MM.yeast);
        gr.scale.y = 0.45; gr.position.set(Math.cos(a) * rr, foodAt(rr) + 0.0001, Math.sin(a) * rr); g.add(gr);
      }
      // the plug, pushed in a third of its length, its top a little proud and fibrous
      if (o.plug !== false) {
        const pl = new THREE.Mesh(new THREE.CylinderGeometry(rin * 1.01, rin * 0.99, 0.03, 64, 6), MM.plug);
        const pos = pl.geometry.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const px = pos.getX(i), pz = pos.getZ(i), d = Math.hypot(px, pz);
          if (d > 0.0001) { const k = 1 + (rng() - 0.5) * 0.02; pos.setX(i, px * k); pos.setZ(i, pz * k); }
        }
        pl.geometry.computeVertexNormals(); pl.position.y = H - 0.008; pl.castShadow = true; g.add(pl);
        const cap = new THREE.Mesh(new THREE.SphereGeometry(rin * 1.02, 64, 16, 0, Math.PI * 2, 0, Math.PI / 2), MM.plug);
        cap.scale.y = 0.28; cap.position.y = H + 0.007; cap.castShadow = true; g.add(cap);
      }
      // pupae on the wall a little above the food, segmented, as larvae climb to pupate
      for (let p = 0; p < (+o.pupae || 0); p++) {
        const pa = rng() * Math.PI * 2, py = FOOD + 0.004 + rng() * 0.01;
        const pu = new THREE.Mesh(new THREE.CapsuleGeometry(0.00055, 0.0019, 4, 10), MM.pupa);
        pu.scale.z = 0.8; pu.position.set(Math.cos(pa) * (rin - 0.00045), py, Math.sin(pa) * (rin - 0.00045));
        pu.rotation.y = -pa + Math.PI / 2; pu.rotateZ((rng() - 0.5) * 0.6); g.add(pu);
      }
      // condensation on the inside of the wall, small clear beads denser low
      const nd = o.droplets == null ? 0 : +o.droplets;
      if (nd) {
        const dm = mat('fv-drop', { color: 0xffffff, roughness: 0.05, metalness: 0, transparent: true, opacity: 0.55, envMapIntensity: 2.5 });
        const dg = new THREE.SphereGeometry(1, 8, 6, 0, Math.PI * 2, 0, Math.PI / 2); dg.rotateX(Math.PI / 2);
        const im = new THREE.InstancedMesh(dg, dm, nd), mtx = new THREE.Matrix4(), qt = new THREE.Quaternion(), sc = new THREE.Vector3();
        for (let q = 0; q < nd; q++) {
          const qa = rng() * Math.PI * 2, qy = FOOD + 0.002 + Math.pow(rng(), 1.6) * (H - FOOD - 0.02), r2 = 0.0003 + Math.pow(rng(), 2) * 0.0006;
          qt.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -qa + Math.PI / 2 + Math.PI); sc.set(r2, r2, r2 * 0.5);
          mtx.compose(new THREE.Vector3(Math.cos(qa) * (rin - 0.00005), qy, Math.sin(qa) * (rin - 0.00005)), qt, sc); im.setMatrixAt(q, mtx);
        }
        g.add(im);
      }
      // the adults, by state, in bands between the food and the plug's foot, so the state reads as a
      // POSITION at thumb size. Down: spread over the whole food surface, a few on their backs, never a ring
      const st = o.state || 'climbing', nF = st === 'empty' ? 0 : (+o.flies || 0), PLUGF = H - 0.023, OPEN = PLUGF - FOOD;
      const band = st === 'climbing' ? [PLUGF - OPEN * (+o.climbTop || 0.42), PLUGF - 0.003] : st === 'partial' ? [PLUGF - OPEN * 0.68, PLUGF - OPEN * 0.43] : [FOOD + 0.003, FOOD + 0.008];
      const pFood = st === 'down' ? 0.85 : st === 'partial' ? 0.08 : 0.0, fs = +o.flyScale || 1.6, S = FLY_U * fs, LEN = 2.6 * S;
      const placed = [], mats = [], d = new THREE.Object3D();
      const clear = (x, y, z) => placed.every((q) => Math.hypot(q[0] - x, q[1] - y, q[2] - z) > LEN * 0.8);
      for (let f = 0; f < nF; f++) {
        const onFood = rng() < pFood, back = o.backs !== false && st === 'down' && onFood && rng() < 0.3;
        let x = 0, y = 0, z = 0, fa = 0;
        for (let t = 0; t < 24; t++) {
          fa = (o.front ? (rng() - 0.5) * 2.2 : rng() * Math.PI * 2) + Math.PI / 2;
          if (onFood) { const fr = Math.sqrt(rng()) * (rin - LEN * 0.55); x = Math.cos(fa) * fr; z = Math.sin(fa) * fr; y = foodAt(fr) + (back ? 0.45 * S : FLY_FOOT * fs); }
          else { y = band[0] + rng() * (band[1] - band[0]); x = Math.cos(fa) * (rin - FLY_FOOT * fs); z = Math.sin(fa) * (rin - FLY_FOOT * fs); }
          if (clear(x, y, z)) break;
        }
        placed.push([x, y, z]);
        d.position.set(x, y, z); d.rotation.set(0, 0, 0); d.scale.setScalar(S);
        if (onFood) { d.rotation.set(-Math.PI / 2, back ? Math.PI : 0, rng() * Math.PI * 2); }
        else { d.rotation.y = -fa - Math.PI / 2; d.rotateZ((rng() - 0.5) * (st === 'climbing' ? 0.5 : 1.4)); }
        d.updateMatrix(); mats.push(d.matrix.clone());
      }
      flyInstances(mats, g);
      // the tape at the shoulder: a strip of the accent wrapped round the glass, centred on tapeYaw
      if (o.tape) {
        const ty = +o.tapeYaw || 0, arc = +o.tapeArc || 3.84;
        const t = new THREE.Mesh(new THREE.CylinderGeometry(R_OUT + 0.00025, R_OUT + 0.00025, 0.008, 72, 1, true, ty - arc / 2, arc), MM.accent);
        t.position.y = H - 0.0125; g.add(t);
      }
      g.userData.mouth = { x: 0, y: H, z: 0 };
      g.userData.food = FOOD;
      return g;
    },
  });

  /* a vial tray: a cardboard flat with round wells, cols by rows at `pitch`, lifted unchanged
   * (no judge named a defect in it). Vials stand sunk in it with their foot 6 mm above the bench. */
  K.define('vial_tray', {
    size: [0.312, 0.012, 0.042],
    options: { cols: 10, rows: 1, pitch: 0.03 },
    note: 'A shallow cardboard vial flat, cols x rows wells at pitch metres, 12 mm deep. userData.well(i, j) gives a well centre at the flat\'s mid height. Front +z.',
    make(o) {
      const g = new THREE.Group(), c = +o.cols || 10, r = +o.rows || 1, p = +o.pitch || 0.03;
      const card = mat('vt-card', { color: 0xb08a5a, roughness: 0.95 });
      const b = TXT.roundedBox(c * p + 0.012, 0.012, r * p + 0.012, 0.002, card); b.position.y = 0.006; b.castShadow = true; b.receiveShadow = true; g.add(b);
      const well = mat('vt-well', { color: 0x2a2620, roughness: 1 });
      for (let i = 0; i < c; i++) for (let j = 0; j < r; j++) {
        const w = new THREE.Mesh(new THREE.CircleGeometry(0.0136, 28), well); w.rotation.x = -Math.PI / 2;
        w.position.set(-(c - 1) * p / 2 + i * p, 0.0122, -(r - 1) * p / 2 + j * p); g.add(w);
      }
      g.userData.well = (i, j) => [-(c - 1) * p / 2 + i * p, 0.006, -(r - 1) * p / 2 + j * p];
      return g;
    },
  });

  /* ==== THE CULTURE BENCH, lifted 2026-11-08 by the weekly machine pass at the judges' named fixes ====
   * No. 72 built `microtube`, `tube_rack` and `petri_plate` in its chassis (assets/js/deck/2026-11-08-plate.js)
   * because the kit had none, and the panel charged them on frames 7 and 8 in every round. The tubes were
   * "opaque flat-grey tubes with no translucency or rim glow", "grey cylinders with cone tips under a flat black
   * rail", "a floating rack"; the fix every judge named was "milky translucent tubes backlit", "a solid slate rack
   * with TXT.contact", "fully framed" so the count reads. The dishes were "a stack of pancakes or coins with ghost
   * glass walls", "six dishes hover with dark gaps"; the fix was "one clear polystyrene wall per dish with a single
   * lit rim", "clear polystyrene base and lid with visible wall thickness", "dishes stacked touching", "agar recessed
   * inside", "darker amber agar", "matte colonies on the open plate". These are new NAMES on purpose: no. 72's
   * installKit returns early only on `protein_pair` and defines the chassis names itself, so a lift under those
   * names would throw "defined twice" under the deck that is still in review. */

  /* MILKY POLYPROPYLENE: translucent, and MORE opaque toward grazing view, where the light path through the wall is
   * longest, so a tube reads milky at its edges and lets the dark behind it through its face. The opposite of the
   * vial glass, whose face vanishes and whose edge draws. */
  const PPM = new Map();
  function milkyPP(color) {
    const c = color == null ? 0xf1eee6 : color;
    if (PPM.has(c)) return PPM.get(c);
    const m = new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.36, metalness: 0, transparent: true, opacity: 0.6,
      envMapIntensity: 1.1, clearcoat: 0.35, clearcoatRoughness: 0.3, emissive: c, emissiveIntensity: 0.025, depthWrite: false });
    m.onBeforeCompile = (sh) => {
      sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>',
        'float txPP = pow(1.0 - clamp(abs(dot(normalize(normal), normalize(vViewPosition))), 0.0, 1.0), 1.6);\n' +
        'outgoingLight = outgoingLight * (1.0 + 0.9 * txPP);\n' +
        'diffuseColor.a = mix(diffuseColor.a, 0.94, txPP);\n#include <opaque_fragment>');
    };
    m.customProgramCacheKey = () => 'kit-milky-pp';
    PPM.set(c, m);
    return m;
  }
  const lath = (pts, seg) => new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(p[0], p[1])), seg || 40);

  /* the 1.5 mL tube's outer and inner profiles, tip at y 0, rim lip at the top (10.8 mm across, 40.6 mm with cap) */
  const MT = { RB: 0.0052, RL: 0.0059, TOP: 0.0372, CONE: 0.0185, WALL: 0.0007, CAP_H: 0.0034 };
  const MT_OUT = [[0.0003, 0], [0.0011, 0.0005], [0.0044, MT.CONE], [0.0050, 0.0215], [MT.RB, 0.0225], [MT.RB, MT.TOP - 0.0012],
    [MT.RL, MT.TOP - 0.0008], [MT.RL, MT.TOP], [MT.RB - MT.WALL, MT.TOP], [MT.RB - MT.WALL, 0.0225],
    [0.0044 - MT.WALL, 0.0215 - 0.0004], [0.0037 - MT.WALL, MT.CONE - 0.0004], [0.0006, 0.0012], [0.0001, 0.0012]];
  // inner radius at height y, and the height a volume reaches, integrated from the profile (never a typed table)
  function mtInnerR(y) {
    const P = [[0.0001, 0.0012], [0.0037 - MT.WALL, MT.CONE - 0.0004], [0.0044 - MT.WALL, 0.0211], [MT.RB - MT.WALL, 0.0225], [MT.RB - MT.WALL, MT.TOP]];
    if (y <= P[0][1]) return 0;
    for (let i = 1; i < P.length; i++) if (y <= P[i][1]) { const t = (y - P[i - 1][1]) / (P[i][1] - P[i - 1][1]); return P[i - 1][0] + t * (P[i][0] - P[i - 1][0]); }
    return P[P.length - 1][0];
  }
  function mtHeightFor(mL) {
    const target = Math.max(0, +mL || 0) * 1e-6;   // millilitres to cubic metres
    let v = 0, y = 0.0012; const dy = 0.00005;
    while (v < target && y < MT.TOP - 0.0015) { const r = mtInnerR(y + dy / 2); v += Math.PI * r * r * dy; y += dy; }
    return y;
  }
  /* every part of one tube, by material key, in the tube's own frame (the hinge at -z, the thumb tab at +z) */
  function tubeParts(o) {
    const P = { pp: [], frost: [], liquid: [] };
    P.pp.push(new THREE.Mesh(lath(MT_OUT, 36)));
    // moulded graduation ticks at the volumes the profile computes, short raised arcs on the -x side
    for (const v of [0.1, 0.5, 1.0]) {
      const y = mtHeightFor(v), r = y > 0.0225 ? MT.RB : mtInnerR(y) + MT.WALL;
      const t = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.00012, r + 0.00012, 0.00028, 10, 1, true, Math.PI * 1.25, v === 1.0 ? 0.6 : 0.36));
      t.position.y = y; P.pp.push(t);
    }
    // the frosted writing patch on the front, and the frosted dimple on the cap's top
    const fp = new THREE.Mesh(new THREE.CylinderGeometry(MT.RB + 0.00006, MT.RB + 0.00006, 0.0082, 16, 1, true, -0.46, 0.92));
    fp.position.y = 0.0296; P.frost.push(fp);
    // the snap cap: a skirt over the lip, a top with a raised rim, and its plug inside the mouth
    const cap = new THREE.Group();
    const cp = new THREE.Mesh(lath([[0.0001, MT.CAP_H], [0.0049, MT.CAP_H], [0.0055, MT.CAP_H + 0.0003], [0.0062, MT.CAP_H + 0.0001], [0.0063, MT.CAP_H - 0.0004],
      [0.0063, -0.0006], [0.0061, -0.0009], [MT.RL + 0.0001, -0.0009], [MT.RL + 0.0001, 0.0003], [0.0042, 0.0005], [0.0042, -0.0035], [0.0001, -0.0035]], 36));
    cap.add(cp);
    const tab = new THREE.Mesh(TXT.roundedBox(0.0052, 0.0009, 0.0034, 0.0004));   // geometry when no material is given tab.position.set(0, 0.0005, 0.0071); cap.add(tab);
    const dim = new THREE.Mesh(new THREE.CircleGeometry(0.0043, 28)); dim.rotation.x = -Math.PI / 2; dim.position.y = MT.CAP_H + 0.00002;
    // the hinge strap: a bent flat band from the rim's back to the cap's back
    const strap = new THREE.Mesh(new THREE.TorusGeometry(0.0021, 0.00045, 6, 14, Math.PI)); strap.scale.set(1, 1, 2.2);
    strap.rotation.y = Math.PI / 2; strap.position.set(0, -0.0002, -0.0066);
    const hinge = new THREE.Group(); hinge.position.set(0, MT.TOP, -0.0066);
    cap.add(dim); cap.position.set(0, 0, 0.0066); hinge.add(cap);
    if (o.open) hinge.rotation.x = -2.2;
    const parts = [[cp, 'pp'], [tab, 'pp'], [dim, 'frost']];
    hinge.updateMatrixWorld(true);
    // bake each cap part to the tube's frame through the hinge, so K.merge (which reads a mesh's own matrix) sees it
    for (const [m, k] of parts) { const w = new THREE.Mesh(m.geometry); m.matrixWorld.decompose(w.position, w.quaternion, w.scale); P[k].push(w); }
    strap.position.add(new THREE.Vector3(0, MT.TOP, 0)); P.pp.push(strap);
    // liquid to the fill line, a lathe of the inner profile, its top a shallow meniscus
    const f = +o.fill || 0;
    if (f > 0) {
      const yt = mtHeightFor(f), pts = [];
      for (let i = 0; i <= 16; i++) { const y = 0.0012 + (yt - 0.0012) * i / 16; pts.push([Math.max(0.00005, mtInnerR(y) - 0.00008), y]); }
      pts.push([0.00005, yt - 0.0004]);
      P.liquid.push(new THREE.Mesh(lath(pts.map((p, i) => i === 0 ? [0.00005, p[1]] : p), 28)));
    }
    return P;
  }
  function tubeMats(o) {
    return { pp: milkyPP(o.color), frost: mat('mt-frost', { color: 0xe9e6df, roughness: 0.95, transparent: true, opacity: 0.42, depthWrite: false }),   // frosted, not painted: an opaque patch read as a grey block in the first proof
      liquid: mat('mt-liquid', { color: o.liquidColor != null ? o.liquidColor : 0xd8c9a6, roughness: 0.12, transparent: true, opacity: 0.55, depthWrite: false }, true) };
  }

  K.define('microcentrifuge_tube', {
    size: [0.013, 0.041, 0.018],
    options: { color: null, fill: 0, liquidColor: null, open: false },
    note: 'A 1.5 mL snap cap microcentrifuge tube at true size (10.8 mm across, 40.6 mm tall closed) in milky polypropylene that goes more opaque toward its edges, so it reads translucent against a dark field and milky at the rim: a conical foot, a lip, moulded graduation ticks at 0.1, 0.5 and 1.0 mL computed from the profile, a frosted writing patch on +z, a snap cap with a raised top, a frosted dimple and a thumb tab, on a hinge strap at -z. fill mL of liquid (liquidColor), open swings the cap back on its hinge. color tints the plastic. Base at the tip.',
    make(o) {
      const g = new THREE.Group(), P = tubeParts(o), M = tubeMats(o);
      for (const k of Object.keys(P)) if (P[k].length) { const m = K.merge(P[k], M[k]); m.castShadow = k === 'frost'; m.receiveShadow = true; m.renderOrder = k === 'liquid' ? 1 : 2; g.add(m); }
      g.userData.mouth = { x: 0, y: MT.TOP, z: 0 };
      return g;
    },
  });

  /* A MICROCENTRIFUGE RACK as a lab moulds one: a solid slate body whose walls run to the bench (no legs, nothing
   * floating), a top deck with a chamfered hole per well, grip slots in both ends, an index tick per column on the
   * front margin and per row on the left, and `count` tubes seated from the front row back, left to right, every
   * one standing on the rack's floor with the upper half of its body and its cap above the deck. Tubes are
   * instanced, four draw calls whatever the count. */
  K.define('microcentrifuge_rack', {
    size: [0.223, 0.043, 0.082],
    options: { cols: 16, rows: 5, count: null, pitch: 0.0128, color: 0x2b3037, tube: null, fill: 0, liquidColor: null, jitter: 0.22 },
    note: 'A solid moulded microcentrifuge rack, cols x rows wells at pitch metres (default 16 x 5 at 12.8 mm), its walls to the bench, chamfered holes in a top deck at 22 mm, grip slots in both ends, an index tick per column and per row; count tubes (default all) seated from the front row (+z) back, left to right, instanced. tube tints the plastic, fill mL and liquidColor fill every tube, jitter radians turns each cap\'s hinge a little. userData.well(i, j) gives the deck point of column i, row j (row 0 at the back); userData.count is the number seated. Front +z.',
    make(o) {
      const g = new THREE.Group(), rng = K.rng(+o.seed || 1);
      const cols = Math.max(1, +o.cols || 16), rows = Math.max(1, +o.rows || 5), p = +o.pitch || 0.0128, MRG = 0.009;
      const W = cols * p + 2 * MRG, D = rows * p + 2 * MRG, DECK = 0.022, FLOOR = 0.0025, HOLE = 0.0058;
      const body = mat('mr-body', { color: o.color != null ? o.color : 0x2b3037, roughness: 0.58, clearcoat: 0.15, clearcoatRoughness: 0.6 }, true);
      const shade = mat('mr-slot', { color: new THREE.Color(o.color != null ? o.color : 0x2b3037).multiplyScalar(0.32).getHex(), roughness: 0.8 });
      const wx = (i) => -W / 2 + MRG + (i + 0.5) * p, wz = (j) => -D / 2 + MRG + (j + 0.5) * p;
      // the walls, a hollow rounded shell down to the bench, and the floor the tips stand on
      const T = 0.0016;
      const shell = new THREE.Shape(); const rr = 0.003;
      const rrect = (s, w, d, r) => { s.moveTo(-w / 2 + r, -d / 2); s.lineTo(w / 2 - r, -d / 2); s.quadraticCurveTo(w / 2, -d / 2, w / 2, -d / 2 + r); s.lineTo(w / 2, d / 2 - r);
        s.quadraticCurveTo(w / 2, d / 2, w / 2 - r, d / 2); s.lineTo(-w / 2 + r, d / 2); s.quadraticCurveTo(-w / 2, d / 2, -w / 2, d / 2 - r); s.lineTo(-w / 2, -d / 2 + r); s.quadraticCurveTo(-w / 2, -d / 2, -w / 2 + r, -d / 2); };
      rrect(shell, W, D, rr); const inner = new THREE.Path(); { const s = inner, w = W - 2 * T, d = D - 2 * T, r = rr * 0.5;
        s.moveTo(-w / 2 + r, -d / 2); s.quadraticCurveTo(-w / 2, -d / 2, -w / 2, -d / 2 + r); s.lineTo(-w / 2, d / 2 - r); s.quadraticCurveTo(-w / 2, d / 2, -w / 2 + r, d / 2);
        s.lineTo(w / 2 - r, d / 2); s.quadraticCurveTo(w / 2, d / 2, w / 2, d / 2 - r); s.lineTo(w / 2, -d / 2 + r); s.quadraticCurveTo(w / 2, -d / 2, w / 2 - r, -d / 2); s.lineTo(-w / 2 + r, -d / 2); }
      shell.holes.push(inner);
      const wallG = new THREE.ExtrudeGeometry(shell, { depth: DECK - 0.0018, bevelEnabled: false, curveSegments: 4 }); wallG.rotateX(-Math.PI / 2);
      const walls = new THREE.Mesh(wallG, body); g.add(walls);
      const fl = new THREE.Mesh(new THREE.BoxGeometry(W - 2 * T, FLOOR, D - 2 * T), body); fl.position.y = FLOOR / 2; g.add(fl);
      // the deck: the outline with a hole per well, chamfered on the top edge
      const deckS = new THREE.Shape(); rrect(deckS, W, D, rr);
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { const h = new THREE.Path(); h.absarc(wx(i), -wz(j), HOLE, 0, Math.PI * 2, true); deckS.holes.push(h); }
      const deckG = new THREE.ExtrudeGeometry(deckS, { depth: 0.0012, bevelEnabled: true, bevelThickness: 0.0003, bevelSize: 0.0004, bevelSegments: 2, curveSegments: 14 });
      deckG.rotateX(-Math.PI / 2); const deck = new THREE.Mesh(deckG, body); deck.position.y = DECK - 0.0015; g.add(deck);
      // grip slots in both ends, a dark recess read by its value, and the index ticks, raised on the deck margins
      for (const s of [1, -1]) { const sl = TXT.roundedBox(0.0008, 0.007, D * 0.42, 0.0003, shade); sl.position.set(s * (W / 2 - 0.0003), DECK * 0.55, 0); g.add(sl); }
      const ticks = [];
      for (let i = 0; i < cols; i++) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.0007, 0.00035, (i + 1) % 5 === 0 ? 0.0034 : 0.0018)); t.position.set(wx(i), DECK + 0.0001, D / 2 - MRG * 0.45); ticks.push(t); }
      for (let j = 0; j < rows; j++) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.0018, 0.00035, 0.0007)); t.position.set(-W / 2 + MRG * 0.45, DECK + 0.0001, wz(j)); ticks.push(t); }
      g.add(K.merge(ticks, mat('mr-tick', { color: new THREE.Color(o.color != null ? o.color : 0x2b3037).multiplyScalar(1.7).getHex(), roughness: 0.5 })));
      g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      // the tubes, front row first, each standing on the floor, instanced by material
      const n = o.count == null ? cols * rows : Math.max(0, Math.min(cols * rows, +o.count));
      const P = tubeParts({ fill: o.fill }), M = tubeMats({ color: o.tube, liquidColor: o.liquidColor });
      const mats = []; let k = 0;
      for (let j = rows - 1; j >= 0 && k < n; j--) for (let i = 0; i < cols && k < n; i++, k++) {
        const yaw = (rng() - 0.5) * 2 * (+o.jitter || 0);
        mats.push(new THREE.Matrix4().compose(new THREE.Vector3(wx(i), FLOOR, wz(j)), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), yaw), new THREE.Vector3(1, 1, 1)));
      }
      if (mats.length) for (const key of Object.keys(P)) if (P[key].length) {
        const merged = K.merge(P[key], M[key]);
        const im = new THREE.InstancedMesh(merged.geometry, M[key], mats.length);
        mats.forEach((m, q) => im.setMatrixAt(q, m)); im.instanceMatrix.needsUpdate = true;
        // translucent plastic casts no solid shadow: the second proof drew a dark sliver inside every tube from its
        // neighbours' casts. The rack's own cast and TXT.contact seat the rack; each tube stands in its hole
        im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false; im.renderOrder = key === 'liquid' ? 1 : 2; g.add(im);
      }
      g.userData.count = mats.length;
      g.userData.well = (i, j) => [wx(i), DECK, wz(j)];
      return g;
    },
  });

  /* A 90 MM PETRI DISH in clear polystyrene, built upright and turned over when stored inverted, as a lab stores
   * it: a base 87 mm across with a foot ring under its floor, a lid 90 mm across whose skirt drops over the base's
   * rim, each wall 0.8 mm thick in the vial glass that reads by its edge, so a wall draws ONE lit rim and never a
   * ghost; amber agar 4 mm deep recessed inside the base, climbing the wall in a meniscus; matte cream colonies
   * as low domes that never overlap; a marker scrawl on the base. `stack` dishes stand TOUCHING, each lid on the
   * foot ring of the dish below. `open` lays one dish upright with its colonies up and its lid face down beside it
   * at `lidAt`. */
  /* DISH GLASS: the vial glass's edge term, sharper and lower, so a flat lid seen at a low camera stays clear and
   * only a wall seen edge on draws its rim. The first proof (out/2026-11-08/tmp/upgrade/replay) lathed the dish in
   * the vial glass and every flat face went milky white with radial wedges, because a lathe averages the normal at
   * each corner across the whole face. So the dish is built from parts whose normals are exact. */
  let DISH_GLASS = null;
  function dishGlass() {
    if (DISH_GLASS) return DISH_GLASS;
    const m = new THREE.MeshPhysicalMaterial({ color: 0xf4f7f9, roughness: 0.05, metalness: 0, transparent: true, opacity: 0.05, envMapIntensity: 1.2,
      clearcoat: 1, clearcoatRoughness: 0.04, side: THREE.DoubleSide, depthWrite: false });
    m.onBeforeCompile = (sh) => {
      sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>',
        'float txFr = pow(1.0 - clamp(abs(dot(normalize(normal), normalize(vViewPosition))), 0.0, 1.0), 5.0);\n' +
        'outgoingLight = outgoingLight * (1.0 + 1.3 * txFr) + vec3(0.02) * txFr;\n' +
        'diffuseColor.a = mix(diffuseColor.a, 0.6, txFr);\n#include <opaque_fragment>');
    };
    m.customProgramCacheKey = () => 'kit-dish-glass-fresnel';
    DISH_GLASS = m;
    return m;
  }
  /* a cup of wall thickness T: outer and inner walls, a flat rim ring at the open end and the floor's two faces at
   * the closed end, every normal exact. `up` true opens it upward (a base), false downward (a lid). */
  function glassCup(R, h, T, y0, up, material, parent, seg) {
    const S = seg || 96, yc = up ? y0 : y0 + h, yo = up ? y0 + h : y0, sgn = up ? 1 : -1;
    const add = (geo, y, rx) => { const m = new THREE.Mesh(geo, material); m.position.y = y; if (rx != null) m.rotation.x = rx; m.renderOrder = 3; parent.add(m); return m; };
    add(new THREE.CylinderGeometry(R, R, h, S, 1, true), y0 + h / 2);
    add(new THREE.CylinderGeometry(R - T, R - T, h - T, S, 1, true), up ? y0 + T + (h - T) / 2 : y0 + (h - T) / 2);
    add(new THREE.RingGeometry(R - T, R, S), yo, -sgn * Math.PI / 2);
    add(new THREE.CircleGeometry(R, S), yc, sgn * Math.PI / 2);
    add(new THREE.CircleGeometry(R - T, S), yc + sgn * T, -sgn * Math.PI / 2);
  }
  function paintScrawl(x, W, H, r) {
    x.clearRect(0, 0, W, H); x.strokeStyle = 'rgba(18,20,30,0.85)'; x.lineCap = 'round'; x.lineJoin = 'round';
    for (let line = 0; line < 2; line++) {
      x.lineWidth = 3 + r() * 1.5; x.beginPath(); let px = W * (0.28 + r() * 0.06), py = H * (0.42 + line * 0.16);
      x.moveTo(px, py);
      const n = line ? 5 : 9;
      for (let i = 0; i < n; i++) { const w = W * (0.035 + r() * 0.03); x.bezierCurveTo(px + w * 0.3, py - H * (0.03 + r() * 0.05), px + w * 0.7, py + H * (0.01 + r() * 0.04), px + w, py + (r() - 0.5) * H * 0.02); px += w; }
      x.stroke();
    }
  }
  K.define('petri_dish', {
    size: [0.09, 0.016, 0.09],
    options: { stack: 1, inverted: true, open: false, lidAt: [0.098, 0, -0.03], colonies: 60, agar: 0x6a3c14, colony: 0xe9dfc8, marker: true, seal: false },
    note: 'A 90 x 15 mm polystyrene Petri dish at true size, base 87 mm with a foot ring, lid 90 mm over it, walls 0.8 mm in edge-lit clear plastic so each wall reads as one lit rim, amber agar (agar hex) 4 mm deep recessed in the base with a meniscus, matte cream colonies (colony hex, colonies count) that never overlap, a marker scrawl on the base (marker), parafilm round the join (seal). inverted stores it agar side up as a lab does; stack n dishes touching, pitch userData.pitch. open: one dish upright, colonies up, lid face down at lidAt [x, 0, z]. Origin at the dish centre on the bench; userData.attach.top is the stack top, attach.lid the lid when open.',
    make(o) {
      const g = new THREE.Group(), rng = K.rng((+o.seed || 1) * 31 + 7);
      const T = 0.0008, FR = 0.0005, RB = 0.0435, BH = 0.0138, RL = 0.045, LH = 0.0088, AD = 0.004;
      const yL = FR + BH + 0.0004, HT = yL + T, rin = RB - T;
      const glass = dishGlass();
      const agarM = mat('pd-agar', { color: o.agar != null ? o.agar : 0x6a3c14, roughness: 0.45, specularIntensity: 0.4,
        emissive: o.agar != null ? o.agar : 0x6a3c14, emissiveIntensity: 0.05 }, true);   // no sheen: it paled the agar to cream at a low camera
      // a colony is a little translucent: the emissive term keeps its shadowed side cream, where the first proof under a
      // back key drew every colony as a dark hole in the agar
      const colM = mat('pd-colony', { color: 0xffffff, roughness: 0.6, emissive: o.colony != null ? o.colony : 0xe9dfc8, emissiveIntensity: 0.16 });
      const sealM = mat('pd-seal', { color: 0xf1efe6, roughness: 0.42, transparent: true, opacity: 0.5, depthWrite: false });
      // the colony template: a low dome with a shoulder and a slight raised centre
      const colG = lath([[0, 0.42], [0.35, 0.4], [0.7, 0.3], [0.92, 0.14], [1, 0]].reverse().map((q) => [q[0], q[1]]), 18);
      const colonyField = (n, seed) => {
        const rr = K.rng(seed), placed = [];
        for (let t = 0; t < n * 30 && placed.length < n; t++) {
          const big = rr() < 0.12, r = big ? 0.0018 + rr() * 0.0012 : 0.0005 + Math.pow(rr(), 1.7) * 0.0013;
          const d = Math.sqrt(rr()) * (rin - 0.0025 - r), a = rr() * Math.PI * 2, x = Math.cos(a) * d, z = Math.sin(a) * d;
          if (placed.every((q) => Math.hypot(q[0] - x, q[1] - z) > q[2] + r + 0.0003)) placed.push([x, z, r]);
        }
        return placed;
      };
      const oneDish = (seed, withLid) => {
        const D = new THREE.Group();
        if (FR > 0) { const ring = new THREE.Mesh(new THREE.CylinderGeometry(0.0405, 0.0405, FR, 96, 1, true), glass); ring.position.y = FR / 2; ring.renderOrder = 3; D.add(ring); }
        glassCup(RB, BH, T, FR, true, glass, D);
        // the agar, its surface flat to within 3 mm of the wall and then climbing it. Built in parts with exact
        // normals for the reason the glass is: a lathed agar drew radial wedges on its flat faces in the proof
        const y0 = FR + T, ra = rin - 0.00005, MEN = 0.0011, men = [];
        for (let i = 0; i <= 8; i++) { const s2 = i / 8; men.push([ra - 0.003 * (1 - s2), y0 + AD + MEN * Math.pow(s2, 2.4)]); }
        const agp = (geo, y, rx) => { const m = new THREE.Mesh(geo, agarM); m.position.y = y; if (rx != null) m.rotation.x = rx; m.receiveShadow = true; m.castShadow = true; D.add(m); };
        agp(new THREE.CircleGeometry(ra, 96), y0 + 0.00002, Math.PI / 2);
        agp(new THREE.CylinderGeometry(ra, ra, AD + MEN, 96, 1, true), y0 + (AD + MEN) / 2);
        agp(new THREE.CircleGeometry(ra - 0.003, 96), y0 + AD, -Math.PI / 2);
        agp(lath(men.slice().reverse(), 96), 0);
        // the colonies on the agar's surface, instanced, each its own cream
        const cf = colonyField(+o.colonies || 0, seed);
        if (cf.length) {
          const im = new THREE.InstancedMesh(colG, colM, cf.length), base0 = new THREE.Color(o.colony != null ? o.colony : 0xe9dfc8), q = new THREE.Quaternion();
          cf.forEach(([x, z, r], i) => {
            const h = r * (0.32 + rng() * 0.18);
            im.setMatrixAt(i, new THREE.Matrix4().compose(new THREE.Vector3(x, y0 + AD - 0.00005, z), q, new THREE.Vector3(r, h / 0.42, r)));
            const k = 0.9 + rng() * 0.14; im.setColorAt(i, base0.clone().multiplyScalar(k));
          });
          im.instanceMatrix.needsUpdate = true; im.castShadow = true; im.receiveShadow = true; D.add(im);
        }
        // the marker on the base's underside, readable when the dish is turned over
        if (o.marker) {
          const tx = ltex('pd-scrawl', paintScrawl, { seed: seed % 7 }, [256, 256]);
          // a short label near the rim, where a lab writes it, never across the middle
          const mk = new THREE.Mesh(new THREE.PlaneGeometry(0.03, 0.03), mat('pd-mark', { color: 0xffffff, map: tx, transparent: true, roughness: 0.6, depthWrite: false }));
          const ma = rng() * Math.PI * 2; mk.rotation.set(Math.PI / 2, 0, ma); mk.position.set(Math.cos(ma) * 0.022, FR - 0.00004, Math.sin(ma) * 0.022); mk.renderOrder = 4; D.add(mk);
        }
        if (withLid) {
          glassCup(RL, LH, T, yL + T - LH, false, glass, D);
          if (o.seal) { const s = new THREE.Mesh(new THREE.CylinderGeometry(RL + 0.0003, RL + 0.0003, 0.007, 72, 1, true), sealM); s.position.y = yL + T - LH + 0.0022; s.renderOrder = 4; D.add(s); }
        }
        return D;
      };
      const seed0 = (+o.seed || 1) * 97;
      if (o.open) {
        g.add(oneDish(seed0, false));
        const lid = new THREE.Group(); glassCup(RL, LH, T, 0, false, glass, lid);
        const la = o.lidAt || [0.098, 0, -0.03]; lid.position.set(+la[0] || 0, 0, +la[2] || 0); g.add(lid);
        g.userData.attach = { top: [0, HT - T, 0], lid: [lid.position.x, LH, lid.position.z] };
      } else {
        const n = Math.max(1, Math.round(+o.stack || 1));
        for (let s = 0; s < n; s++) {
          const D = oneDish(seed0 + s * 13, true);
          if (o.inverted !== false) { D.rotation.x = Math.PI; D.position.y = HT * (s + 1); } else D.position.y = HT * s;
          g.add(D);   // no yaw: a turned cylinder's bounding box is 1.41 times the dish (Box3 is axis aligned), and the marker's angle is seeded already
        }
        g.userData.attach = { top: [0, HT * n, 0] };
      }
      g.userData.pitch = HT;
      g.traverse((m) => { if (m.isMesh && m.material === glass) { m.castShadow = true; m.receiveShadow = false; } });   // the walls' faint cast seats the stack
      return g;
    },
  });

  /* ==== THE DEPOSITION SET, lifted 2026-10-15 from no. 51 at the judges' named fixes ============
   * No. 51 built a camcorder and a bound transcript in its chassis (assets/js/deck/2026-10-15-
   * transcript.js) because the kit had neither. Every judge in every panel round ranked the
   * camcorder first on frame 3, "a rounded box with a flat screen", and asked for "a pro camcorder
   * turned three-quarters" with "a lens barrel, hood, glass and a hinged screen". The transcript read
   * as "a plain white block" on frames 1, 4, 5 and 9 in rounds 1 to 3, and the round 3 craft fix was
   * "model the transcript as a real bound deposition transcript". These are new NAMES on purpose:
   * no. 51's installKit returns early once the kit defines `deposition_transcript`, so a lift under
   * that name would take every chassis model out from under the shipped deck. */

  // knurl stripes for a rubber lens ring: dark ribs around U
  function paintKnurl(x, W, H, r) {
    x.fillStyle = '#18191b'; x.fillRect(0, 0, W, H);
    const n = 96, w = W / n;
    for (let i = 0; i < n; i++) { x.fillStyle = 'rgba(255,255,255,' + (0.05 + r() * 0.03) + ')'; x.fillRect(i * w, 0, w * 0.45, H); }
  }
  // the edge of a block of leaves: many fine leaf lines along U, the odd darker one, ragged by a pixel
  function paintLeafEdge(x, W, H, r, o) {
    x.fillStyle = o.color || '#ece5d4'; x.fillRect(0, 0, W, H);
    const n = o.lines || 90, h = H / n;
    for (let j = 0; j < n; j++) {
      x.fillStyle = 'rgba(70,60,45,' + (0.10 + r() * 0.16) + ')';
      x.fillRect(0, j * h + (r() - 0.5), W, Math.max(1, h * (0.18 + r() * 0.22)));
    }
    for (let k = 0; k < 6; k++) { x.fillStyle = 'rgba(60,50,40,0.18)'; x.fillRect(0, r() * H, W, 1.5); }
  }
  // a transcript's cover page under a clear cover: a ruled border, a case caption block, a centred
  // title block and a reporter's block, all greeked so nothing is legible or claimed
  function paintCoverPage(x, W, H, r, o) {
    x.fillStyle = '#f1ece0'; x.fillRect(0, 0, W, H);
    const ink = (a) => 'rgba(38,36,34,' + a + ')';
    x.strokeStyle = ink(0.55); x.lineWidth = 3; x.strokeRect(W * 0.1, H * 0.06, W * 0.82, H * 0.88);
    x.lineWidth = 1.5; x.beginPath(); x.moveTo(W * 0.13, H * 0.06); x.lineTo(W * 0.13, H * 0.94); x.stroke();
    const bar = (cx, y, w, a, h) => { x.fillStyle = ink(a); x.fillRect(cx - w / 2, y, w, h || H * 0.007); };
    for (let k = 0; k < 4; k++) bar(W * 0.32, H * (0.12 + k * 0.02), W * (0.16 + r() * 0.14), 0.45);
    x.fillStyle = ink(0.5); for (let k = 0; k < 5; k++) x.fillRect(W * 0.5, H * (0.115 + k * 0.02), W * 0.008, H * 0.01);
    for (let k = 0; k < 4; k++) bar(W * 0.72, H * (0.12 + k * 0.02), W * (0.14 + r() * 0.1), 0.45);
    bar(W * 0.52, H * 0.27, W * 0.5, 0.7, H * 0.012); bar(W * 0.52, H * 0.3, W * 0.4, 0.7, H * 0.012);
    bar(W * 0.52, H * 0.36, W * 0.32, 0.6, H * 0.01);
    for (let k = 0; k < 7; k++) bar(W * 0.52, H * (0.48 + k * 0.022), W * (0.5 + r() * 0.2), 0.32);
    for (let k = 0; k < 5; k++) bar(W * 0.52, H * (0.72 + k * 0.022), W * (0.36 + r() * 0.2), 0.32);
    x.strokeStyle = ink(0.4); x.lineWidth = 2; x.beginPath(); x.moveTo(W * 0.3, H * 0.88); x.lineTo(W * 0.74, H * 0.88); x.stroke();
  }
  // a page of testimony: line numbers in a ruled margin, Q and A lines of uneven length
  function paintTestimony(x, W, H, r) {
    x.fillStyle = '#f1ece0'; x.fillRect(0, 0, W, H);
    const ink = (a) => 'rgba(38,36,34,' + a + ')';
    x.strokeStyle = ink(0.45); x.lineWidth = 1.5;
    x.beginPath(); x.moveTo(W * 0.15, H * 0.05); x.lineTo(W * 0.15, H * 0.95); x.moveTo(W * 0.9, H * 0.05); x.lineTo(W * 0.9, H * 0.95); x.stroke();
    for (let k = 0; k < 25; k++) {
      const y = H * (0.08 + k * 0.034);
      x.fillStyle = ink(0.4); x.fillRect(W * 0.07, y, W * 0.035, H * 0.008);
      x.fillStyle = ink(0.32); x.fillRect(W * (k % 3 === 0 ? 0.19 : 0.25), y, W * (0.25 + r() * 0.6) * (k % 3 === 0 ? 1 : 0.95), H * 0.008);
    }
  }

  /* A BOUND DEPOSITION TRANSCRIPT as a court reporter delivers one, lying flat, its foot toward +z
   * and its binding on the left (-x). Letter leaves 0.216 x 0.279 m in a block `leaves` m thick whose
   * edges show the leaf lines; a dark back cover and a CLEAR front cover a few millimetres proud of
   * the leaves, so the block reads framed rather than as a white slab; a black binding strip across
   * the head of the left edge with two chrome screw posts through it; a cover page with a caption and
   * title block greeked under the clear cover; the top few leaves fanned at the fore edge, the cover
   * corner lifted by `curl`. `open` 1 lays it open at a page of testimony, both halves cupped toward
   * the posts. `face` 'down' shows the back. `tabs` adds exhibit tabs in `tabColor` out of the fore
   * edge. userData.page is the top page's centre (the right page when open) in the model frame. */
  K.define('bound_transcript', {
    size: [0.24, 0.035, 0.29],
    options: { leaves: 0.026, open: 0, face: 'up', curl: 0.35, tabs: 0, tabColor: 0xd9c27a, back: 0x1a1f27 },
    note: 'A bound deposition transcript, drawn to illustrate: letter leaves 0.216 x 0.279 m in a `leaves` m block with ruled leaf edges, a dark back cover (`back` hex), a clear front cover proud of the leaves, a black binding strip and two chrome screw posts on the left, a greeked caption page, fanned top leaves and a lifted corner (`curl` 0 to 1). open 1 lays it open at a page of testimony; face up | down; tabs n exhibit tabs in tabColor. userData.page is the top (right) page centre. Foot toward +z.',
    make(o, r) {
      const g = new THREE.Group(), W = 0.216, D = 0.279, T = Math.max(0.004, +o.leaves || 0.026);
      const edgeTex = ltex('bt-edge', paintLeafEdge, { lines: Math.round(T / 0.00028) }, [256, 256]);
      const edge = mat('bt-edge', { color: 0xffffff, roughness: 0.93, map: edgeTex });
      const paperTop = mat('bt-paper', { color: 0xefe8d8, roughness: 0.9 });
      const coverTex = ltex('bt-cover', paintCoverPage, { seed: o.seed }, [512, 660]);
      const testTex = ltex('bt-test', paintTestimony, { seed: o.seed }, [512, 660]);
      const back = mat('bt-back', { color: o.back != null ? o.back : 0x1a1f27, roughness: 0.62, metalness: 0.02 });
      const clear = mat('bt-clear', { color: 0xf2f6f8, roughness: 0.06, metalness: 0, transparent: true, opacity: 0.22,
        clearcoat: 1, clearcoatRoughness: 0.03, envMapIntensity: 2.2, depthWrite: false }, true);
      const clearEdge = mat('bt-clearedge', { color: 0xbcd0d4, roughness: 0.1, transparent: true, opacity: 0.55, envMapIntensity: 1.6 }, true);
      const strip = mat('bt-strip', { color: 0x121315, roughness: 0.48, metalness: 0.05 });
      const chrome = K.finish.chrome();
      const tabM = mat('bt-tab', { color: o.tabColor != null ? o.tabColor : 0xd9c27a, roughness: 0.7 });
      // a leaf block with the leaf-edge map on its four sides and paper on top and bottom
      function block(w, h, d) {
        const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [edge, edge, paperTop, paperTop, edge, edge]);
        return m;
      }
      // a sheet curled up at its fore-edge foot corner (+x, +z) by k, a plane with real bend
      function sheet(w, d, map, k, cornerX, cornerZ) {
        const geo = new THREE.PlaneGeometry(w, d, 16, 20); geo.rotateX(-Math.PI / 2);
        const pos = geo.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const u = (pos.getX(i) / w + 0.5), v = (pos.getZ(i) / d + 0.5);
          const cu = cornerX > 0 ? u : 1 - u, cv = cornerZ > 0 ? v : 1 - v;
          const t = Math.max(0, (cu + cv - 1.35) / 0.65);
          pos.setY(i, k * 0.022 * t * t);
        }
        geo.computeVertexNormals();
        return new THREE.Mesh(geo, mat('bt-sheet', { color: 0xffffff, roughness: 0.88, map, side: THREE.DoubleSide }));
      }
      function posts(parent, x0, yTop, h) {
        [-1, 1].forEach((s) => {
          K.cyl(0.0042, 0.0042, h, chrome, x0, yTop - h, s * 0.08, 18, parent);
          const cap = K.cyl(0.0068, 0.0068, 0.0016, chrome, x0, yTop, s * 0.08, 24, parent);
          const slot = K.box(0.0095, 0.0006, 0.0011, strip, x0, yTop + 0.0013, s * 0.08, 0, parent);
          slot.rotation.y = r() * Math.PI; cap.rotation.y = slot.rotation.y;
        });
      }
      function tabs(parent, n, x, y0, h) {
        for (let k = 0; k < n; k++) {
          const t = K.box(0.016, 0.0005, 0.03, tabM, x + 0.006, y0 + h * (0.25 + 0.5 * (k + 0.5) / n), -D / 2 + 0.05 + k * 0.045, 0.0003, parent);
          t.rotation.z = (r() - 0.5) * 0.04;
        }
      }
      if (!o.open) {
        const body = new THREE.Group();
        K.box(W + 0.008, 0.0016, D + 0.006, back, 0.001, 0, 0, 0.0012, body);
        // the block in three lifts, each a hair off square, so the fore edge reads as leaves
        const lifts = 3; let y = 0.0016;
        for (let k = 0; k < lifts; k++) {
          const h = T / lifts, b = block(W - 0.002 - k * 0.0006, h, D - 0.002);
          b.position.set((r() - 0.5) * 0.0016, y + h / 2, (r() - 0.5) * 0.0016); body.add(b); y += h;
        }
        if (o.tabs) tabs(body, Math.min(6, o.tabs | 0), W / 2 - 0.002, 0.0016, T);
        // two fanned top leaves and the cover page, each lifted a little more at the corner
        const c = Math.max(0, Math.min(1, o.curl != null ? +o.curl : 0.35));
        for (let k = 0; k < 2; k++) {
          const s = sheet(W - 0.003, D - 0.003, testTex, c * (0.35 + k * 0.3), 1, 1);
          s.position.set(0.0008 * (k + 1), y + 0.0003 * (k + 1), 0.0006 * k); body.add(s);
        }
        const top = sheet(W - 0.002, D - 0.002, coverTex, c, 1, 1); top.position.set(0.0004, y + 0.0011, 0); body.add(top);
        // the clear cover, proud of the leaves on three sides, its cut edge a faint green line
        const cv = sheet(W + 0.006, D + 0.006, null, c * 1.25, 1, 1); cv.material = clear; cv.position.set(0.002, y + 0.0022, 0); body.add(cv);
        const ce = K.box(W + 0.006, 0.0007, 0.0012, clearEdge, 0.002, y + 0.0018, -(D + 0.006) / 2, 0, body);
        ce.renderOrder = 2;
        // the binding strip across the head of the left edge, top and bottom, and the posts
        const sx = -W / 2 + 0.013;
        K.box(0.026, 0.0024, D + 0.004, strip, sx, y + 0.0026, 0, 0.001, body);
        K.box(0.026, 0.0016, D + 0.004, strip, sx, -0.0016, 0, 0.0008, body);
        posts(body, sx, y + 0.005, T + 0.008);
        if (o.face === 'down') body.rotation.z = Math.PI;
        // stand it on its lowest point, whichever face is up: the strip under the back cover is the foot
        body.updateMatrixWorld(true); const lift = -new THREE.Box3().setFromObject(body).min.y; body.position.y += lift;
        g.add(body);
        g.userData.page = [0, o.face === 'down' ? lift - 0.0016 : y + 0.0012 + lift, 0];
        return g;
      }
      // OPEN: two halves cupped toward the posts at x = 0, a page of testimony each side
      const half = T / 2, tilt = 0.05;
      [-1, 1].forEach((side) => {
        const h = new THREE.Group();
        K.box(W + 0.006, 0.0016, D + 0.006, side < 0 ? clear : back, 0, 0, 0, 0.001, h);
        const b = block(W - 0.002, half, D - 0.002); b.position.set(0, 0.0016 + half / 2, 0); h.add(b);
        const s = sheet(W - 0.003, D - 0.003, testTex, 0.12, -side, 1); s.position.y = 0.0016 + half + 0.0004; h.add(s);
        if (side > 0 && o.tabs) tabs(h, Math.min(6, o.tabs | 0), W / 2 - 0.002, 0.0016, half);
        h.position.x = side * (W / 2 + 0.004); h.rotation.z = side * tilt; g.add(h);
      });
      K.box(0.012, 0.004, D + 0.004, strip, 0, 0, 0, 0.001, g);
      posts(g, 0, half + 0.006, half + 0.01);
      // seat the open book on its lowest point, as the closed branch does: the tilted halves dip below
      // y = 0 at the spine, so lift every part by that much and carry the lift into the page centre
      g.updateMatrixWorld(true);
      const lift = Math.max(0, -new THREE.Box3().setFromObject(g).min.y);
      g.children.forEach((ch) => { ch.position.y += lift; });
      g.userData.keepOrigin = true;
      g.userData.page = [W / 2 + 0.004, 0.0016 + half + 0.0004 + (W / 2) * Math.sin(tilt) + lift, 0];
      return g;
    },
  });

  /* A PROFESSIONAL CAMCORDER, lens toward +z, on a video tripod when `tripod` is true. The body is a
   * bevelled side profile, not a box: a chamfered nose, a sloped belly into a ribbed rear battery,
   * a hand grip strap on the right. A barrel of three rings (knurled focus and zoom, a smooth iris)
   * ends in a square petal hood with front glass carrying a coating sheen. A top handle carries an
   * XLR block and a shotgun microphone in its clip; a viewfinder and eyecup at the rear left; a flip
   * screen hinged on the left at `screenAngle` radians open (0 shut, PI/2 facing the operator) and
   * lit at `screenGlow`; a tally lamp lit by `tally` 0 to 1. On the tripod: a fluid head with a pan
   * bar, twin tube upper legs, clamps, a mid spreader and rubber feet. `height` is the lens axis
   * height. userData.lens and userData.screen are in the model frame. */
  K.define('pro_camcorder', {
    size: [0.95, 1.38, 1.06],
    anchor: 'base',
    options: { tripod: true, height: 1.2, spread: 0.46, screenAngle: 1.75, screenGlow: 0.45, tally: 0, mic: true },
    note: 'A professional camcorder, drawn to illustrate: a bevelled body 0.13 m wide and 0.36 m long, a barrel with knurled focus and zoom rings, a square petal hood and coated front glass facing +z, a top handle with XLR block and shotgun mic (mic), a viewfinder, a flip screen hinged on the left open screenAngle radians and lit screenGlow, a tally lamp (tally 0 to 1). tripod true stands it on a fluid head and twin tube legs with its lens axis at height m, legs spread spread m; tripod false sets it on the ground. userData.lens, userData.screen.',
    make(o, r) {
      const g = new THREE.Group();
      const onTri = o.tripod !== false && o.tripod !== 0;
      const H = onTri ? Math.max(0.5, +o.height || 1.2) : 0.087;   // off the tripod the base plate sits on the ground
      const bodyM = mat('pc-body', { color: 0x1c1d20, roughness: 0.46, metalness: 0.08, clearcoat: 0.25, clearcoatRoughness: 0.5 }, true);
      const darkM = mat('pc-dark', { color: 0x101113, roughness: 0.6, metalness: 0.05 });
      const greyM = mat('pc-grey', { color: 0x3b3e43, roughness: 0.38, metalness: 0.55 });
      const rubber = K.finish.rubber();
      const knurl = mat('pc-knurl', { color: 0xffffff, roughness: 0.82, map: ltex('pc-knurl', paintKnurl, {}, [512, 32]) });
      const cam = new THREE.Group(); cam.position.y = H; g.add(cam);
      // body: a side profile in (z, y) about the lens axis, extruded 0.13 m across x and bevelled
      const bw = 0.13, sh = new THREE.Shape();
      const P = [[-0.2, -0.06], [-0.2, 0.035], [-0.17, 0.065], [0.07, 0.065], [0.13, 0.04], [0.15, 0.0], [0.15, -0.055], [0.11, -0.075], [-0.12, -0.075]];
      sh.moveTo(P[0][0], P[0][1]); P.slice(1).forEach((p) => sh.lineTo(p[0], p[1])); sh.closePath();
      const bg = new THREE.ExtrudeGeometry(sh, { depth: bw - 0.016, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.007, bevelSegments: 4, curveSegments: 6 });
      bg.translate(0, 0, -(bw - 0.016) / 2); bg.rotateY(-Math.PI / 2);   // shape x runs along +z
      const body = new THREE.Mesh(bg, bodyM); cam.add(body);
      // a parting line and side panel recess on the operator's left, buttons on it
      K.box(0.002, 0.07, 0.2, darkM, -bw / 2 - 0.0005, -0.035, -0.03, 0, cam);
      for (let k = 0; k < 6; k++) {
        const b = K.cyl(0.0045, 0.0045, 0.004, greyM, 0, 0, 0, 14, null); b.rotation.z = Math.PI / 2;
        b.position.set(-bw / 2 - 0.003, -0.05 + (k % 2) * 0.016, -0.11 + Math.floor(k / 2) * 0.022); cam.add(b);
      }
      // the rear battery, ribbed, and the base plate
      const bat = K.box(0.11, 0.09, 0.07, darkM, 0, -0.07, -0.235, 0.008, cam);
      for (let k = 0; k < 4; k++) K.box(0.112, 0.003, 0.072, greyM, 0, -0.06 + k * 0.02, -0.235, 0, cam);
      K.box(0.1, 0.012, 0.2, greyM, 0, -0.087, -0.02, 0.003, cam);
      // the grip strap on the right
      K.box(0.022, 0.07, 0.17, mat('pc-strap', { color: 0x15161a, roughness: 0.9 }), bw / 2 + 0.012, -0.045, 0.02, 0.009, cam);
      // the barrel: mount, zoom (knurled), focus (knurled), iris (smooth), then the square hood
      const ring = (r0, len, z0, m, seg) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(r0, r0, len, seg || 48), m);
        c.rotation.x = Math.PI / 2; c.position.set(0, -0.004, z0 + len / 2); cam.add(c); return c; };
      ring(0.047, 0.02, 0.145, greyM); ring(0.05, 0.05, 0.165, knurl); ring(0.046, 0.006, 0.215, greyM);
      ring(0.052, 0.045, 0.221, knurl); ring(0.049, 0.03, 0.266, bodyM);
      // zoom rocker on the barrel's right side
      K.box(0.012, 0.022, 0.05, darkM, 0.055, -0.03, 0.19, 0.004, cam);
      const hoodG = new THREE.CylinderGeometry(0.083, 0.06, 0.08, 4, 1, true); hoodG.rotateY(Math.PI / 4); hoodG.rotateX(Math.PI / 2);
      const hood = new THREE.Mesh(hoodG, mat('pc-hood', { color: 0x141517, roughness: 0.55, side: THREE.DoubleSide }));
      hood.scale.set(1.15, 0.82, 1); hood.position.set(0, -0.004, 0.336); cam.add(hood);
      // the front glass: a shallow cap with a coating sheen, a black retaining ring behind it
      ring(0.05, 0.004, 0.294, darkM);
      const glassG = new THREE.SphereGeometry(0.06, 40, 12, 0, Math.PI * 2, 0, 0.62); glassG.rotateX(Math.PI / 2);
      const glass = new THREE.Mesh(glassG, mat('pc-glass', { color: 0x0c1220, metalness: 0.1, roughness: 0.03, clearcoat: 1,
        clearcoatRoughness: 0.02, iridescence: 0.8, iridescenceIOR: 1.35, envMapIntensity: 2.0 }, true));
      glass.position.set(0, -0.004, 0.246); cam.add(glass);
      // top handle on two uprights, the XLR block at its front, the shotgun mic in a clip
      const hz0 = -0.12, hz1 = 0.08;
      K.box(0.03, 0.05, 0.03, bodyM, 0, 0.065, hz0, 0.006, cam); K.box(0.03, 0.05, 0.03, bodyM, 0, 0.065, hz1, 0.006, cam);
      K.box(0.034, 0.024, 0.26, bodyM, 0, 0.112, (hz0 + hz1) / 2 + 0.02, 0.009, cam);
      const xlr = K.box(0.05, 0.034, 0.04, darkM, 0, 0.104, 0.15, 0.004, cam);
      for (const s of [-1, 1]) { const j = K.cyl(0.008, 0.008, 0.005, greyM, 0, 0, 0, 16, null); j.rotation.x = Math.PI / 2; j.position.set(s * 0.013, 0.121, 0.172); cam.add(j); }
      if (o.mic !== false) {
        const mic = K.cyl(0.0105, 0.0105, 0.2, mat('pc-mic', { color: 0x2a2b2e, roughness: 0.35, metalness: 0.6 }), 0, 0, 0, 20, null);
        mic.rotation.x = Math.PI / 2; mic.position.set(-0.035, 0.15, 0.09); cam.add(mic);
        const grille = K.cyl(0.0108, 0.0108, 0.08, mat('pc-grille', { color: 0x3d3f43, roughness: 0.75, metalness: 0.3 }), 0, 0, 0, 20, null);
        grille.rotation.x = Math.PI / 2; grille.position.set(-0.035, 0.15, 0.2); cam.add(grille);
        [0.03, 0.12].forEach((z) => { const t = new THREE.Mesh(new THREE.TorusGeometry(0.015, 0.003, 8, 20), rubber); t.position.set(-0.035, 0.15, z); cam.add(t); });
        K.box(0.008, 0.02, 0.01, darkM, -0.026, 0.12, 0.075, 0, cam);
      }
      // viewfinder: a tube at the rear left, a soft rubber eyecup
      const vf = K.cyl(0.02, 0.022, 0.09, darkM, 0, 0, 0, 24, null); vf.rotation.x = Math.PI / 2; vf.position.set(-0.035, 0.085, -0.19); cam.add(vf);
      const cup = K.cyl(0.026, 0.021, 0.03, rubber, 0, 0, 0, 24, null); cup.rotation.x = Math.PI / 2; cup.position.set(-0.035, 0.085, -0.25); cam.add(cup);
      // the tally lamp, front top
      const tally = new THREE.Mesh(new THREE.SphereGeometry(0.0055, 14, 10), mat('pc-tally' + (o.tally ? 'on' : ''),
        { color: 0x2a0606, emissive: 0xff2a1a, emissiveIntensity: Math.max(0, Math.min(1, +o.tally || 0)) * 3, roughness: 0.3 }));
      tally.position.set(0.035, 0.066, 0.115); cam.add(tally);
      // the flip screen: hinge barrel at the front of the left side, a panel swung out about it
      const hx = -bw / 2 - 0.01, hzF = 0.115;
      K.cyl(0.006, 0.006, 0.06, greyM, hx, 0.0, hzF, 16, cam);
      const scr = new THREE.Group(); scr.position.set(hx, 0.03, hzF); cam.add(scr);
      scr.rotation.y = +o.screenAngle || 0;   // positive swings the panel out to the left, its LCD toward the operator
      const panel = TXT.roundedBox(0.012, 0.068, 0.105, 0.004, darkM); panel.position.set(-0.002, 0, -0.058); scr.add(panel);
      const lcd = new THREE.Mesh(new THREE.PlaneGeometry(0.094, 0.058), mat('pc-lcd' + o.screenGlow, { color: 0x0b0d10, emissive: 0x6f8399,
        emissiveIntensity: Math.max(0, +o.screenGlow || 0), roughness: 0.15 }));
      lcd.rotation.y = Math.PI / 2; lcd.position.set(0.0045, 0, -0.058); scr.add(lcd);   // the LCD faces the body when shut
      if (onTri) {
        const legM = mat('pc-legs', { color: 0x232427, metalness: 0.55, roughness: 0.4 }), clampM = mat('pc-clamp', { color: 0x8c9096, metalness: 0.8, roughness: 0.35 });
        // fluid head: a bowl, the head block, a pan bar back and to the right with its grip
        K.cyl(0.055, 0.045, 0.06, legM, 0, H - 0.2, 0, 28, g);
        K.cyl(0.04, 0.05, 0.04, darkM, 0, H - 0.14, 0, 28, g);
        K.box(0.09, 0.03, 0.13, darkM, 0, H - 0.115, -0.01, 0.008, g);
        const pb0 = [0.03, H - 0.11, -0.06], pb1 = [0.22, H - 0.17, -0.42];
        K.bar(pb0, pb1, 0.009, greyM, 12, g);
        K.bar([pb1[0] - (pb1[0] - pb0[0]) * 0.28, pb1[1] - (pb1[1] - pb0[1]) * 0.28, pb1[2] - (pb1[2] - pb0[2]) * 0.28], pb1, 0.013, rubber, 12, g);
        const S = Math.max(0.25, +o.spread || 0.46), top = H - 0.2, kneeH = H * 0.47;
        for (let k = 0; k < 3; k++) {
          const a = k * TAU / 3 + 0.5 + (r() - 0.5) * 0.06, ca = Math.cos(a), sa = Math.sin(a);
          const foot = [sa * S, 0.02, ca * S], knee = [sa * S * 0.55, kneeH, ca * S * 0.55], hip = [sa * 0.05, top, ca * 0.05];
          const px = ca * 0.014, pz = -sa * 0.014;   // the twin tubes sit side by side across the leg
          for (const s of [-1, 1]) K.bar([hip[0] + s * px, hip[1], hip[2] + s * pz], [knee[0] + s * px, knee[1], knee[2] + s * pz], 0.0075, legM, 10, g);
          K.bar(knee, foot, 0.0085, legM, 10, g);
          const cl = K.box(0.04, 0.03, 0.03, clampM, knee[0], knee[1] - 0.015, knee[2], 0.004, g); cl.rotation.y = a;
          K.cyl(0.018, 0.022, 0.03, rubber, foot[0], 0, foot[2], 14, g);
          K.bar([sa * S * 0.3, H * 0.3, ca * S * 0.3], [0, H * 0.33, 0], 0.005, legM, 8, g);
        }
        K.cyl(0.02, 0.02, 0.03, clampM, 0, H * 0.33 - 0.015, 0, 16, g);
      }
      const hp = scr.position.clone(); const off = new THREE.Vector3(0.0045, 0, -0.058).applyEuler(scr.rotation);
      g.userData.lens = [0, H - 0.004, 0.296];
      g.userData.screen = [hp.x + off.x, H + hp.y, hp.z + off.z];
      return g;
    },
  });

  /* ---- THE PATIENT RECORD FAMILY: a wristband and an index card drawer ----------------------------------------
   * LIFTED 2026-10-23 from no. 58's chassis (assets/js/deck/2026-10-23-ledger.js) at the judges' named fix, under
   * NEW names, because that chassis's installKit returns early once the kit defines `record_card` and defines its own
   * `wristband` and `card_drawer` otherwise, so reusing either name would throw on a re-render of the shipped deck.
   *
   * patient_wristband. The chassis band was an open CylinderGeometry pair, single sided, with no strap, label or
   * closure, and every pixel round and all nine panel judges read it as an open C-ring or a napkin ring. The round 3
   * fixes, verbatim in substance: "a closed vinyl loop with real thickness and double-sided material, add a flat ID
   * tab" (integrity), "a flat strap with a snap tab and an ember tab ... resting on the ledge top" (craft), "a flat
   * vinyl strap with a white label patch and a snap, not a ring" (reader). So the band is a SOLID swept strap (outer
   * face, inner face and both edges, every face wound outward, so no face is missing from any side), a raised label
   * patch with greeked print, the strap's free end passing over the band under a snap and running on as a tail with
   * adjustment holes, and an optional alert clip. Its default pose lies on its side, the way a band rests on a
   * surface, so a camera above sees a strap and a label and never looks down a ring's bore. */
  function strapGeo(pts, B, w, th, closed, caps) {
    // A rectangular strap swept along pts (Vector3[]) whose width runs along B (a unit Vector3, the loop's own axis)
    // and whose thickness runs along N = T x B. Smooth normals along the path, crisp at the edges. u = arc length.
    const n = pts.length, T = [], N = [], L = [0];
    for (let i = 0; i < n; i++) {
      const a = pts[closed ? (i - 1 + n) % n : Math.max(0, i - 1)], b = pts[closed ? (i + 1) % n : Math.min(n - 1, i + 1)];
      const t = b.clone().sub(a).normalize(); T.push(t); N.push(new THREE.Vector3().crossVectors(t, B).normalize());
      if (i) L.push(L[i - 1] + pts[i].distanceTo(pts[i - 1]));
    }
    const pos = [], nor = [], uv = [], idx = [], m = closed ? n + 1 : n;
    const at = (i) => i % n;
    // one strip per face: [offset along N, offset along B] for its two rails, its normal, and its winding
    function strip(r0, r1, normal, flip) {
      const base = pos.length / 3;
      for (let k = 0; k < m; k++) {
        const i = at(k), p = pts[i], u = k < n ? L[i] : L[n - 1] + pts[n - 1].distanceTo(pts[0]);
        [r0, r1].forEach((r, j) => {
          const q = p.clone().addScaledVector(N[i], r[0]).addScaledVector(B, r[1]); pos.push(q.x, q.y, q.z);
          const nv = normal(i); nor.push(nv.x, nv.y, nv.z); uv.push(u, j);
        });
      }
      for (let k = 0; k < m - 1; k++) {
        const a = base + k * 2, b = a + 1, c = a + 2, d = a + 3;
        if (flip) idx.push(a, b, c, b, d, c); else idx.push(a, c, b, b, c, d);
      }
    }
    const h = th / 2, hw = w / 2, negB = B.clone().negate();
    strip([h, -hw], [h, hw], (i) => N[i], false);                  // outer face, normal +N
    strip([-h, -hw], [-h, hw], (i) => N[i].clone().negate(), true); // inner face, normal -N
    strip([-h, hw], [h, hw], () => B, true);                       // upper edge, normal +B
    strip([-h, -hw], [h, -hw], () => negB, false);                 // lower edge, normal -B
    if (!closed && caps) {
      [[0, -1], [n - 1, 1]].forEach(([i, s]) => {
        const p = pts[i], base = pos.length / 3, tn = T[i].clone().multiplyScalar(s);
        [[-h, -hw], [h, -hw], [-h, hw], [h, hw]].forEach((r) => {
          const q = p.clone().addScaledVector(N[i], r[0]).addScaledVector(B, r[1]); pos.push(q.x, q.y, q.z);
          nor.push(tn.x, tn.y, tn.z); uv.push(0, 0);
        });
        if (s > 0) idx.push(base, base + 1, base + 2, base + 1, base + 3, base + 2);
        else idx.push(base, base + 2, base + 1, base + 1, base + 2, base + 3);
      });
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    g.setIndex(idx);
    return g;
  }
  // the label's print, greeked: a barcode block and name lines, nothing legible
  function paintBandLabel(x, W, H, r) {
    x.fillStyle = '#f4f1ea'; x.fillRect(0, 0, W, H);
    x.fillStyle = 'rgba(28,30,36,0.85)';
    let bx = W * 0.62; while (bx < W * 0.94) { const bw = 1 + Math.floor(r() * 3); x.fillRect(bx, H * 0.2, bw, H * 0.6); bx += bw + 1 + Math.floor(r() * 3); }
    // name lines as printed type reads at a distance: thin, grey, uneven lengths, never a solid bar
    [0.2, 0.36, 0.5, 0.64, 0.78].forEach((y, k) => {
      x.fillStyle = k ? 'rgba(52,54,62,0.5)' : 'rgba(36,38,46,0.78)';
      x.fillRect(W * 0.06, H * y, W * (k ? 0.22 + r() * 0.26 : 0.46), H * (k ? 0.045 : 0.075));
    });
  }

  K.define('patient_wristband', {
    size: [0.11, 0.03, 0.08],
    options: { pose: 'side', girth: 0.2, width: 0.025, thick: 0.0009, color: 0xe6e2d8, label: true, snap: 0xf0ede6,
               tail: 0.045, tab: 0xb4664f, aspect: 1.3 },
    note: 'A closed hospital patient wristband, drawn to illustrate: a solid vinyl strap `width` m wide and `thick` m thick (every face present, double sided by construction) closed to a loop `girth` m round, a raised white label patch with a greeked barcode and name lines (label false drops it), the free end passing over the band under a plastic snap (`snap` hex, or null) and running on as a `tail` m tail with adjustment holes, and an alert clip in `tab` hex (null for none). pose side (default) lies it on its side as a band rests on a surface, the label facing +z; pose edge stands it on its edge with a flattened foot and the label on top. aspect is the loop oval. Base on y = 0.',
    make(o, r) {
      const g = new THREE.Group(), w = +o.width || 0.025, th = Math.max(0.0004, +o.thick || 0.0009);
      const asp = (+o.aspect || 1.3) * (0.94 + r() * 0.12), edge = o.pose === 'edge';
      // the loop's oval, scaled so the strap's centreline is `girth` round
      const S = 96, unit = [];
      for (let i = 0; i < S; i++) { const t = i / S * TAU; unit.push([asp * Math.cos(t), Math.sin(t)]); }
      let per = 0; for (let i = 0; i < S; i++) { const a = unit[i], b = unit[(i + 1) % S]; per += Math.hypot(b[0] - a[0], b[1] - a[1]); }
      const k = (+o.girth || 0.2) / per, by = edge ? 0 : w / 2;
      // pose side: the loop lies in XZ and its width stands along y. pose edge: the loop stands in XY, width along z,
      // its foot flattened where it bears on the ground so it rests there instead of balancing on a line.
      const B = edge ? new THREE.Vector3(0, 0, 1) : new THREE.Vector3(0, 1, 0);
      const footY = -0.7;
      const P = (t) => {
        const c = Math.cos(t), s = Math.sin(t);
        if (!edge) return new THREE.Vector3(asp * c * k, by, s * k);
        // the foot: below footY the loop eases into a nearly flat bearing, with no kink where it starts
        const y = s >= footY ? s : footY - 0.2 * (1 - Math.exp((s - footY) / 0.2));
        return new THREE.Vector3(asp * 0.85 * c * k, y * k, 0);
      };
      // pose side runs t clockwise seen from above so N = T x B points out of the loop; pose edge runs it the other way
      const dir = edge ? 1 : -1, pts = [];
      for (let i = 0; i < S; i++) pts.push(P(dir * i / S * TAU));
      // matte vinyl, no clearcoat: a glossy coat mirrored the lastLight navy dome as blue down every shaded face
      const strap = mat('wb-strap' + o.color, { color: o.color != null ? o.color : 0xe6e2d8, roughness: 0.6 });
      g.add(new THREE.Mesh(strapGeo(pts, B, w, th, true), strap));
      const out = (t, d) => { const p = P(t), q = P(t + 0.01 * dir), tt = q.clone().sub(p).normalize(); return p.addScaledVector(new THREE.Vector3().crossVectors(tt, B).normalize(), d); };
      // THE LABEL, on the front of the loop (+z for side, the top for edge), raised and a little wider than the strap
      const front = Math.PI / 2;
      if (o.label !== false) {
        const span = 0.62, lp = [];
        for (let i = 0; i <= 24; i++) lp.push(out(front + dir * (-span / 2 + span * i / 24), th * 0.95));
        const lt = ltex('wb-label', paintBandLabel, { seed: o.seed }, [512, 128]);
        lt.wrapS = lt.wrapT = THREE.ClampToEdgeWrapping;
        const lg = strapGeo(lp, B, w * 1.16, th * 0.9, false, true), uvA = lg.attributes.uv;
        let Lm = 1e-6; for (let i = 0; i < uvA.count; i++) Lm = Math.max(Lm, uvA.getX(i));
        for (let i = 0; i < uvA.count; i++) uvA.setX(i, uvA.getX(i) / Lm);
        g.add(new THREE.Mesh(lg, mat('wb-label', { color: 0xffffff, roughness: 0.5, map: lt, clearcoat: 0.6, clearcoatRoughness: 0.15 }, true)));
      }
      // THE CLOSURE: the free end overlaps the band, a snap holds it, and the tail runs on with its adjustment holes.
      // Lying on its side the tail leaves toward the back; standing on its edge it leaves UPWARD, because a tail
      // leaving downward would be the lowest point and hold the whole band off the ground.
      const sgn = edge ? -1 : 1, ts = dir * ((edge ? -0.1 : -0.28) + (r() - 0.5) * 0.2);
      const lap = [], tailLen = Math.max(0.01, +o.tail || 0.045) * (0.85 + r() * 0.3);
      for (let i = 0; i <= 10; i++) lap.push(out(ts + dir * sgn * 0.32 * (1 - i / 10), th * 1.02));
      const end = lap[lap.length - 1], prev = lap[lap.length - 2], tdir = end.clone().sub(prev).normalize();
      const nOut = new THREE.Vector3().crossVectors(tdir, B).normalize();
      for (let i = 1; i <= 12; i++) {
        const s = i / 12 * tailLen;
        lap.push(end.clone().addScaledVector(tdir, s).addScaledVector(nOut, -0.12 * sgn * s * s / tailLen));   // the tail lifts a little away from the loop
      }
      g.add(new THREE.Mesh(strapGeo(lap, B, w * 0.96, th, false, true), strap));
      const dark = mat('wb-hole', { color: 0x141416, roughness: 0.9 });
      for (let i = 0; i < 5; i++) {
        const j = 13 + Math.round(i * 1.9);
        if (j >= lap.length - 1) break;
        const p = lap[j], q = lap[j + 1], tt = q.clone().sub(p).normalize(), nn = new THREE.Vector3().crossVectors(tt, B).normalize();
        const h = new THREE.Mesh(new THREE.CylinderGeometry(0.0013, 0.0013, th * 1.5, 12), dark);
        h.position.copy(p); h.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), nn); g.add(h);
      }
      if (o.snap != null) {
        const sp = out(ts + dir * sgn * 0.2, th * 1.5), nn = sp.clone().sub(P(ts + dir * sgn * 0.2)).normalize();
        const sm = mat('wb-snap' + o.snap, { color: o.snap, roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.12 }, true);
        const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.0052, 0.0058, 0.0024, 24), sm);
        cap.position.copy(sp).addScaledVector(nn, 0.0012); cap.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), nn); g.add(cap);
        const dome = new THREE.Mesh(new THREE.SphereGeometry(0.0042, 20, 8, 0, TAU, 0, Math.PI / 2), sm);
        dome.scale.set(1, 0.38, 1); dome.position.copy(sp).addScaledVector(nn, 0.0024); dome.quaternion.copy(cap.quaternion); g.add(dome);
      }
      // THE ALERT CLIP, wrapped round the strap on the far side of the label from the snap
      if (o.tab != null) {
        const tt = dir * (front + 0.95), p = P(tt), q = P(tt + 0.01 * dir), td = q.clone().sub(p).normalize();
        const nn = new THREE.Vector3().crossVectors(td, B).normalize();
        const clip = TXT.roundedBox(0.013, w + 0.0024, th * 3.4, 0.0007, mat('wb-tab' + o.tab, { color: o.tab, roughness: 0.38, clearcoat: 0.7, clearcoatRoughness: 0.1 }, true));
        const basis = new THREE.Matrix4().makeBasis(td, B, nn); clip.quaternion.setFromRotationMatrix(basis);
        clip.position.copy(p).addScaledVector(nn, th * 0.4); g.add(clip);
      }
      // rest it on the ground: the lowest point of the band, its snap and its clip at y = 0
      const bb = new THREE.Box3().setFromObject(g); g.children.forEach((c) => { c.position.y -= bb.min.y; });
      return g;
    },
  });

  /* index_card_drawer. The chassis card_drawer spaced its blocks on a fixed 2.6 mm pitch whatever `length` said, so
   * a shorter drawer moved its walls and not its cards and the end wall ran off the frame on every render of no. 58's
   * frame 7 (queue card-drawer-spacing-ignores-length); its front was a flat slab every round 3 judge named as the
   * frame's dead mass, and its tabbed dividers stood LOWER than the cards, so the blocks of ten never read as blocks.
   * Here the card pitch is DERIVED from the inside length, so every block always fits between the walls, and a count
   * that cannot fit throws rather than overflowing the drawer. Guide cards stand proud of the cards with their tabs,
   * a follower plate holds the last block, and the front is a bevelled panel with a label holder and a cup pull. */
  function paintIndexFace(x, W, H, r) {
    x.fillStyle = '#e9e2d0'; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 2600; i++) { x.fillStyle = r() < 0.5 ? 'rgba(90,80,60,0.12)' : 'rgba(255,250,236,0.15)'; x.fillRect(r() * W, r() * H, 1.5, 1); }
    x.fillStyle = 'rgba(150,62,52,0.55)'; x.fillRect(W * 0.04, H * 0.2, W * 0.92, 2);
    x.fillStyle = 'rgba(80,98,130,0.32)'; for (let k = 1; k <= 8; k++) x.fillRect(W * 0.04, H * (0.2 + k * 0.09), W * 0.92, 1);
  }
  K.define('index_card_drawer', {
    size: [0.16, 0.11, 0.42],
    options: { length: 0.4, blocks: 10, per: 10, flagged: 1, fill: 0.84, color: 0x3a3c42, divider: 0x6c675b, flag: 0xb4664f, flagFront: false, veneer: null, pull: 'cup', hardware: 'nickel' },
    note: 'A steel 3 by 5 index card drawer, drawn to illustrate: `length` m long with the front on +z, `blocks` blocks of `per` upright cards separated by pressboard guide cards whose tabs stand proud of the cards (`divider` hex), the card pitch DERIVED from the inside length so the blocks always fill `fill` of it and a count that cannot fit throws. The last `flagged` blocks (the first, nearest the front, with flagFront true) carry a folded flag on every card (`flag` hex). A follower plate on the rod holds the last block. The front is a bevelled panel with a label holder and a cup pull, in `color`; `veneer` (a hex) builds the body and front in oak veneer of that tone instead, pull `bar` swaps the cup for a bar pull on two posts, and hardware `brass` makes the lips, rod, holder and pull brass (card_catalog passes all three). userData.blocks gives each block centre z, userData.flagged the flagged blocks, userData.top the card tops, userData.pitch the derived pitch.',
    make(o, r) {
      const g = new THREE.Group(), Lz = Math.max(0.12, +o.length || 0.4), CW = 0.127, CH = 0.0762, CT = 0.00025;
      const wall = 0.0012, iw = CW + 0.008, ht = 0.06, blocks = Math.max(1, o.blocks | 0), per = Math.max(1, o.per | 0);
      const flagged = Math.max(0, Math.min(blocks, o.flagged | 0));
      const steel = o.veneer != null ? M.veneer(o.veneer) : mat('icd-steel' + o.color, { color: o.color != null ? o.color : 0x3a3c42, roughness: 0.5, metalness: 0.35 });
      const nickel = o.hardware === 'brass' ? M.brass() : mat('icd-nickel', { color: 0xb9bcbf, roughness: 0.3, metalness: 0.85 });
      const stock = mat('icd-stock', { color: 0xd6cfbd, roughness: 0.9 });
      const face = mat('icd-face', { color: 0xffffff, roughness: 0.86, map: ltex('icd-face', paintIndexFace, {}, [256, 154]) });
      const press = mat('icd-press' + o.divider, { color: o.divider != null ? o.divider : 0x6c675b, roughness: 0.82 });
      const flagM = mat('icd-flag' + o.flag, { color: o.flag != null ? o.flag : 0xb4664f, roughness: 0.4, clearcoat: 0.6, clearcoatRoughness: 0.15 }, true);
      // the body: floor, two sides with rolled nickel lips, a back, all centred on the origin
      rbox(iw + 2 * wall, wall, Lz, 0.0005, steel, 0, 0, 0, g);
      [-1, 1].forEach((s) => {
        rbox(wall, ht, Lz, 0.0005, steel, s * (iw / 2 + wall / 2), 0, 0, g);
        const lip = new THREE.Mesh(new THREE.CylinderGeometry(0.0022, 0.0022, Lz, 10), nickel);
        lip.rotation.x = Math.PI / 2; lip.position.set(s * (iw / 2 + wall / 2), ht, 0); g.add(lip);
      });
      rbox(iw + 2 * wall, ht, wall, 0.0005, steel, 0, 0, -Lz / 2 + wall / 2, g);
      // THE FRONT: a bevelled panel proud of the body, a label holder with a card in it, and a cup pull under it
      const FW = iw + 2 * wall + 0.01, FH = ht + 0.022, fz = Lz / 2 + 0.006;
      rbox(FW, FH, 0.012, 0.0035, steel, 0, 0, fz, g, 3);
      const lh = new THREE.Group(); lh.position.set(0, FH * 0.64, fz + 0.0062); g.add(lh);
      rbox(0.064, 0.026, 0.0012, 0.0006, nickel, 0, -0.013, 0, lh);
      rbox(0.056, 0.019, 0.0006, 0.0002, mat('icd-labelcard', { color: 0xf0ebe0, roughness: 0.8 }), 0, -0.0095, 0.0009, lh);
      if (o.pull === 'bar') {
        // no. 97 frame 9 replaced the cup, which read as a blurred second plate under the label holder, with this bar
        rbox(0.056, 0.011, 0.012, 0.005, nickel, 0, FH * 0.3 - 0.0055, fz + 0.016, g);
        [-1, 1].forEach((s) => rbox(0.008, 0.009, 0.012, 0.003, nickel, s * 0.024, FH * 0.3 - 0.0045, fz + 0.009, g));
      } else {
        const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.014, 0.05, 20, 1, false, 0, Math.PI), nickel);
        cup.rotation.z = Math.PI / 2; cup.rotation.y = 0; cup.position.set(0, FH * 0.3, fz + 0.006); cup.scale.set(1, 1, 0.55); g.add(cup);
      }
      const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.0025, 0.0025, Lz - 0.004, 10), nickel);
      rod.rotation.x = Math.PI / 2; rod.position.y = 0.012; g.add(rod);
      // THE PITCH IS DERIVED. Inside length minus the follower's room, `fill` of it holding cards and guide gaps,
      // a guide gap being GAP card pitches. A count whose pitch would fall under a card's own thickness can't fit.
      const GAP = 5, inside = Lz - 2 * wall - 0.026, fill = Math.max(0.3, Math.min(0.97, +o.fill || 0.84));
      const steps = blocks * (per - 1) + (blocks - 1) * GAP + 1;
      const pitch = fill * inside / steps;
      if (pitch < CT * 1.2) throw new Error('index_card_drawer: ' + blocks * per + ' cards need more than ' + Lz + ' m');
      const lean = -0.07;
      let z = -Lz / 2 + wall + 0.02 + fill * inside;   // the front block's first card, the content ending at the follower
      const plainN = (blocks - flagged) * per, flagN = flagged * per;
      const cardGeo = new THREE.BoxGeometry(CW, CH, CT);
      const mats = [stock, stock, stock, stock, face, stock];
      const plain = new THREE.InstancedMesh(cardGeo, mats, Math.max(1, plainN)), fl = new THREE.InstancedMesh(cardGeo, mats, Math.max(1, flagN));
      const flagGeo = new THREE.BoxGeometry(0.016, 0.026, CT * 6), flags = new THREE.InstancedMesh(flagGeo, flagM, Math.max(1, flagN));
      const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1);
      let pi = 0, fi = 0; const centres = [], flaggedZ = [];
      for (let b = 0; b < blocks; b++) {
        const isFlag = o.flagFront ? b < flagged : b >= blocks - flagged, z0 = z;
        for (let c = 0; c < per; c++) {
          const zc = z - c * pitch;
          e.set(lean + (r() - 0.5) * 0.03, (r() - 0.5) * 0.015, (r() - 0.5) * 0.006); q.setFromEuler(e);
          v.set((r() - 0.5) * 0.0012, 0.003 + CH / 2, zc); m4.compose(v, q, one);
          if (isFlag) {
            fl.setMatrixAt(fi, m4);
            // the flag folded over the card's top edge, stepped across the block so every flag shows
            const fx = -CW / 2 + 0.014 + (CW - 0.028) * (per > 1 ? c / (per - 1) : 0.5);
            const fm = new THREE.Matrix4().compose(new THREE.Vector3(fx, CH / 2 - 0.004, 0), new THREE.Quaternion(), one);
            flags.setMatrixAt(fi, m4.clone().multiply(fm)); fi++;
          } else plain.setMatrixAt(pi++, m4);
        }
        const zEnd = z - (per - 1) * pitch; centres.push(+((z0 + zEnd) / 2).toFixed(4)); if (isFlag) flaggedZ.push(centres[b]);
        z = zEnd;
        if (b < blocks - 1) {
          // a pressboard guide card in the middle of the gap, its tab standing proud of the cards, stepped across
          const gz = z - GAP * pitch / 2, gd = new THREE.Group(); gd.position.set(0, 0.003, gz); gd.rotation.x = lean; g.add(gd);
          rbox(CW, CH, 0.0006, 0.0002, press, 0, 0, 0, gd);
          const tx = -CW / 2 + 0.02 + (b % 4) * (CW - 0.04) / 3;
          rbox(0.03, 0.012, 0.0006, 0.0003, press, tx, CH - 0.0005, 0, gd);
          rbox(0.024, 0.008, 0.0009, 0.0002, mat('icd-tabcard', { color: 0xe7e1d3, roughness: 0.8 }), tx, CH + 0.0015, 0, gd);
          z -= GAP * pitch;
        }
      }
      plain.count = plainN; fl.count = flagN; flags.count = flagN;
      [plain, fl, flags].forEach((im) => { im.instanceMatrix.needsUpdate = true; if (im.count) g.add(im); });
      // the follower: a steel plate leaning back against the last block, on the rod
      const fol = new THREE.Group(); fol.position.set(0, 0.002, z - 0.006); fol.rotation.x = lean - 0.12; g.add(fol);
      rbox(CW - 0.006, CH * 0.8, 0.0015, 0.0006, steel, 0, 0, 0, fol);
      g.userData.keepOrigin = true; g.userData.blocks = centres; g.userData.flagged = flaggedZ;
      g.userData.top = +(0.003 + CH).toFixed(4); g.userData.pitch = +pitch.toFixed(5); g.userData.height = ht;
      return g;
    },
  });

  /* card_catalog (weekly machine pass 2026-12-11). Carousel no. 97 closed on the kit's index_card_drawer pulled out of
   * a cabinet, and the kit had no cabinet, so frame 9 built one in its chassis: a single bay carcass no taller than the
   * drawer, the drawer held up by two drop legs on runners that never touched it. The judges ranked it the deck's first
   * artwork defect in round 1 ("a flat chunky drawer front on legs with no carcass") and again in round 3 ("a short
   * drawer on posts ... FIX: a full-height carcass on the sweep, a long drawer"), and the integrity judge's last fix
   * was "stand frame 9's cabinet on feet with contact and mate the runners to the drawer". The week's digest counted
   * the themes this answers on five decks of five (primitive model where a kit model belongs, no contact where things
   * meet the ground) and four of five (largest object unmodelled).
   *
   * So: a library card catalog at true size, `rows` x `cols` drawer bays in a carcass with sides, a back, a moulded top
   * and a face frame, on a recessed plinth standing on four glides that meet the ground at y = 0. Every closed bay
   * carries a front with a label holder (a BLANK card, never letters) and a bar pull. The `open` bay ([row, col], row 0
   * at the top) is a real hollow lined by its neighbours' cores, and its drawer, built by index_card_drawer itself so its
   * derived card pitch, blocks and flags come with it, is pulled `pull` of its length toward +z and carried on full
   * extension side slides: an outer member on the bay wall, an intermediate member, and an inner member on the drawer's
   * own side, so nothing under the drawer reaches the ground. A long drawer seen down its length from an eye over the
   * front lip is the shot the judges asked for; `length` sets it. */
  K.define('card_catalog', {
    size: [0.53, 0.75, 0.73],
    options: { rows: 6, cols: 3, open: [2, 1], pull: 0.62, length: 0.42, finish: 'oak', color: 0x8a5a32, hardware: 'brass', plinth: 0.1,
      blocks: 8, per: 12, flagged: 0, fill: 0.86, divider: 0x9a8288, flag: 0xb4664f, flagFront: false },
    note: 'A library card catalog cabinet at true size: `rows` x `cols` index card drawer bays (fronts 0.147 x 0.082 m) in a carcass with a moulded top, face frame and back, on a recessed plinth (`plinth` m) with four glides on the ground. finish oak (veneer in `color`) or steel (powder coat in `color`); hardware brass or nickel. Every closed bay has a front with a blank label card and a bar pull, seeded a millimetre or two ajar. `open` [row, col] (row 0 at the top, null for none) is a hollow bay whose drawer, an index_card_drawer `length` m long with `blocks`, `per`, `flagged`, `fill`, `divider`, `flag`, `flagFront` passed through, is pulled `pull` of its length out toward +z on full extension side slides mated to the drawer. userData.drawer is that drawer group (its userData.blocks, top and pitch are in the drawer\'s own coordinates, so read them through drawer.localToWorld), userData.open the bay, userData.lip the height of the drawer front\'s top edge above the ground, userData.pulled how far it is out and userData.drawerLen its length. Parts are named (cc-glide, cc-plinth, cc-side, cc-core, cc-front, cc-drawer, cc-slide-outer, cc-slide-mid, cc-slide-inner) so a deck can find them, and scripts/carousel/kit_catalog_check.mjs proves the drawer is carried by its slides and the cabinet stands on its glides.',
    make(o, r) {
      const g = new THREE.Group();
      const rows = Math.max(1, Math.min(12, o.rows | 0)), cols = Math.max(1, Math.min(8, o.cols | 0));
      const L = Math.max(0.2, +o.length || 0.42), P = Math.max(0.04, +o.plinth || 0.1);
      // the drawer front's own size, read from index_card_drawer's construction (iw + 2 walls + 0.01, ht + 0.022)
      const BW = 0.127 + 0.008 + 0.0024 + 0.01, BH = 0.06 + 0.022, BODY = 0.127 + 0.008 + 0.0024;
      const STILE = 0.012, RAIL = 0.014, SIDE = 0.018, BACK = 0.012, FRAME = 0.02;
      const PX = BW + STILE, PY = BH + RAIL;
      const innerW = cols * PX + STILE, W = innerW + 2 * SIDE, D = L + 0.05;
      const caseH = rows * PY + RAIL, top = P + caseH;
      const oak = o.finish !== 'steel';
      const body = oak ? M.veneer(o.color) : mat('cc-coat' + o.color, { color: o.color, roughness: 0.55, metalness: 0.2 });
      const inside = mat('cc-inside' + o.color + oak, { color: new THREE.Color(o.color).multiplyScalar(oak ? 0.42 : 0.5).getHex(), roughness: 0.9 });
      const hw = o.hardware === 'nickel' ? mat('icd-nickel', { color: 0xb9bcbf, roughness: 0.3, metalness: 0.85 }) : M.brass();
      const slideM = mat('cc-slide', { color: 0xaeb2b6, roughness: 0.34, metalness: 0.9 });
      const glide = M.rubber();
      const fz = D / 2;   // the face frame's front plane
      // THE PLINTH, recessed 0.03 behind the face and the sides, on four glides that meet the ground at y = 0
      const GL = 0.012;
      rbox(W - 0.03, P - GL, D - 0.05, 0.004, inside, 0, GL, -0.01, g).name = 'cc-plinth';
      rbox(W - 0.02, 0.018, D - 0.03, 0.004, body, 0, P - 0.018, -0.005, g);
      [-1, 1].forEach((sx) => [-1, 1].forEach((sz) => {
        const c = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.019, GL, 20), glide);
        c.name = 'cc-glide'; c.position.set(sx * (W / 2 - 0.04), GL / 2, sz * (D / 2 - 0.05) - 0.01); g.add(c);
      }));
      // THE CARCASS: two sides, a back, a moulded top in two steps
      [-1, 1].forEach((sx) => { rbox(SIDE, caseH, D, 0.003, body, sx * (W / 2 - SIDE / 2), P, 0, g).name = 'cc-side'; });
      rbox(W - 2 * SIDE, caseH, BACK, 0.002, body, 0, P, -D / 2 + BACK / 2, g);
      rbox(W + 0.012, 0.012, D + 0.01, 0.004, body, 0, top, 0.001, g);
      rbox(W + 0.026, 0.016, D + 0.02, 0.006, body, 0, top + 0.012, 0.004, g);
      // THE FACE FRAME: rails between rows, stiles between columns
      const x0 = -innerW / 2, yb = (row) => P + RAIL + (rows - 1 - row) * PY, xc = (col) => x0 + STILE + col * PX + BW / 2;
      for (let i = 0; i <= rows; i++) rbox(innerW, RAIL, FRAME, 0.002, body, 0, P + i * PY, fz - FRAME / 2, g);
      for (let j = 0; j <= cols; j++) rbox(STILE, caseH, FRAME, 0.002, body, x0 + STILE / 2 + j * PX, P, fz - FRAME / 2, g);
      const open = Array.isArray(o.open) ? [Math.max(0, Math.min(rows - 1, o.open[0] | 0)), Math.max(0, Math.min(cols - 1, o.open[1] | 0))] : null;
      // THE CORES behind the face frame, one block per bay so the open bay is a hollow lined by its neighbours
      const coreD = D - BACK - FRAME, coreZ = -D / 2 + BACK + coreD / 2;
      for (let row = 0; row < rows; row++) for (let col = 0; col < cols; col++) {
        if (open && open[0] === row && open[1] === col) continue;
        box(PX, PY, coreD, inside, xc(col), yb(row) - RAIL / 2, coreZ, g).name = 'cc-core';
      }
      // THE CLOSED FRONTS: a panel standing 3 mm proud, a label holder with a blank card, a bar pull; seeded ajar
      const card = mat('cc-label', { color: 0xf0e8d6, roughness: 0.85 }), AJAR = 0.002;
      for (let row = 0; row < rows; row++) for (let col = 0; col < cols; col++) {
        if (open && open[0] === row && open[1] === col) continue;
        const f = new THREE.Group(); f.name = 'cc-front'; f.position.set(xc(col), yb(row), fz + 0.003 + r() * AJAR); g.add(f);
        rbox(BW - 0.003, BH - 0.003, 0.012, 0.003, body, 0, 0.0015, -0.006, f, 3);
        rbox(0.064, 0.026, 0.0012, 0.0006, hw, 0, BH * 0.64 - 0.013, 0.0006, f);
        rbox(0.056, 0.019, 0.0006, 0.0002, card, 0, BH * 0.64 - 0.0095, 0.0015, f);
        rbox(0.056, 0.011, 0.012, 0.005, hw, 0, BH * 0.3 - 0.0055, 0.01, f);
        [-1, 1].forEach((s) => rbox(0.008, 0.009, 0.012, 0.003, hw, s * 0.024, BH * 0.3 - 0.0045, 0.003, f));
      }
      g.userData.open = open;
      if (open) {
        const pullF = Math.max(0, Math.min(0.92, o.pull == null ? 0.62 : +o.pull)), out = pullF * L;
        const dr = K.make('index_card_drawer', { seed: o.seed, length: L, blocks: o.blocks, per: o.per, flagged: o.flagged, fill: o.fill,
          divider: o.divider, flag: o.flag, flagFront: o.flagFront, color: o.color, veneer: oak ? o.color : null, pull: 'bar', hardware: o.hardware });
        // index_card_drawer's front stands 0.006 + 0.006 proud of its body's front end at +L/2: closed, that face sits
        // where the closed fronts do, and `out` slides it forward
        const closedZ = fz + 0.003 - (L / 2 + 0.012);
        dr.name = 'cc-drawer'; dr.position.set(xc(open[1]), yb(open[0]), closedZ + out); g.add(dr);
        // FULL EXTENSION SIDE SLIDES in the 0.005 m between the drawer body and the bay wall, both sides: the outer member
        // on the wall from the back to the face frame, the inner member on the drawer side along its whole length, and
        // the intermediate member between them bridging the mouth, so the drawer is carried and nothing props it
        const yS = yb(open[0]) + 0.024, half = BODY / 2, wallX = PX / 2, gap = wallX - half;
        const back = -D / 2 + BACK, mouth = fz - 0.002, dBack = dr.position.z - L / 2, dFront = dr.position.z + L / 2 - 0.004;
        const mid = [Math.max(back + 0.01, mouth - L * 0.5), Math.max(mouth - L * 0.5 + 0.05, Math.min(dFront - 0.03, mouth + out * 0.6))];
        [-1, 1].forEach((sx) => {
          const xw = xc(open[1]) + sx * (wallX - gap * 0.22), xm = xc(open[1]) + sx * (half + gap * 0.55), xi = xc(open[1]) + sx * (half + gap * 0.2);
          rbox(gap * 0.42, 0.022, mouth - back, 0.0008, slideM, xw, yS - 0.011, (mouth + back) / 2, g).name = 'cc-slide-outer';
          rbox(gap * 0.36, 0.016, Math.max(0.05, mid[1] - mid[0]), 0.0008, slideM, xm, yS - 0.008, (mid[0] + mid[1]) / 2, g).name = 'cc-slide-mid';
          rbox(gap * 0.36, 0.012, dFront - dBack - 0.02, 0.0006, slideM, xi, yS - 0.006, (dFront + dBack) / 2, g).name = 'cc-slide-inner';
        });
        g.userData.drawer = dr;
        g.userData.lip = +(yb(open[0]) + BH).toFixed(4);
        g.userData.pulled = +out.toFixed(4); g.userData.drawerLen = L;
      }
      g.userData.bays = rows * cols; g.userData.ajar = AJAR; g.userData.top = +(top + 0.028).toFixed(4);
      return g;
    },
  });


  // the paper section: reams and piles at true size (weekly machine pass 2026-11-27, from no. 89's chassis)
  installPaper(K, THREE, TXT, { ltex, mat });
}

/* ---- PAPER: reams of letter paper at true size (weekly machine pass 2026-11-27) ---------------------------------------
 *
 * WHY. Carousel no. 89 drew its money as paper, one sheet a million dollars, and built `paper_ream` and `ream_stack` in
 * its chassis. The art director refused the bare ream boxes in four readings ("ream material reads as flat cartons,
 * sawtooth torn top, floating loose sheets", "dead-on reams flat", "asked for a yawed view"), and the frame that passed
 * built its wrapper fibre, per-ream end folds, cream sheet edges at every seam and a torn top in the slide, which frame 7
 * then copied by hand. The judges' round 1 fixes asked for the same things on frames 6 and 7 ("ream wrappers and sheet
 * edges visible", "the stack's ream wrappers and torn top read", "the 2027 pile reads as a flat box"). Queue
 * paper-models-built-in-chassis. These are that frame's accepted build, in the kit's conventions, so a deck calls them.
 *
 * NAMES. `wrapped_ream` and `ream_pile`, never the chassis's `paper_ream` and `ream_stack`: no. 89's chassis guards its
 * installer on `paper_ream` and K.define throws on a second definition, so reusing either name would stop the shipped
 * deck rendering again.
 *
 * WHAT IS HONEST ABOUT THE COUNT. A pile's height is EXACTLY sheets x 0.1 mm (20 lb bond), with nothing proud of it: the
 * end folds and the overlap seam are painted on the wrapper rather than modelled as flaps standing 0.4 mm over the top
 * as the chassis's did, the fanned top sheets are three of the counted sheets rather than three more, and the torn
 * wrapper stays under the block's top. scripts/carousel/kit_paper_check.mjs measures it and replays the proud flap.
 *
 * PAPER TAKES NO SURFACE PASS. Every paper and kraft material sets userData.txSurface = false: the engine's pass read
 * the kraft as mineral and mottled it into an orange sponge on no. 89 (queue surface-pass-speckles-paper). The fibre
 * is in the painted maps, at sheet scale.
 */
function installPaper(K, THREE, TXT, H) {
  const W = 0.216, D = 0.279, SHEET = 0.0001, REAM = 500, SEAM = 0.0022;
  const noSurf = (m) => { if (m) { m.userData = m.userData || {}; m.userData.txSurface = false; } return m; };
  const css = (hex, k) => { const c = new THREE.Color(hex).multiplyScalar(k == null ? 1 : k); return '#' + c.getHexString(); };

  // kraft: mottled, with short fibres both light and dark and a few long creases, tileable enough at ream scale
  function paintKraft(x, w, h, r, o) {
    x.fillStyle = o.color; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 140; i++) {
      const cx = r() * w, cy = r() * h, rr = 18 + r() * 70, g = x.createRadialGradient(cx, cy, 1, cx, cy, rr);
      g.addColorStop(0, r() < 0.5 ? 'rgba(255,226,180,0.05)' : 'rgba(90,52,20,0.05)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = g; x.fillRect(cx - rr, cy - rr, rr * 2, rr * 2);
    }
    for (let i = 0; i < (w * h) / 30; i++) {
      const fx = r() * w, fy = r() * h, L = 3 + r() * 14, a = (r() - 0.5) * 1.2;
      x.strokeStyle = r() < 0.5 ? 'rgba(100,60,24,' + (0.06 + r() * 0.1).toFixed(2) + ')' : 'rgba(255,232,190,' + (0.05 + r() * 0.09).toFixed(2) + ')';
      x.lineWidth = 0.6 + r() * 0.8; x.beginPath(); x.moveTo(fx, fy); x.lineTo(fx + Math.cos(a) * L, fy + Math.sin(a) * L); x.stroke();
    }
    for (let i = 0; i < 6; i++) {
      const cx = r() * w, cy = r() * h; x.strokeStyle = 'rgba(80,46,16,0.22)'; x.lineWidth = 0.9;
      x.beginPath(); x.moveTo(cx, cy); x.bezierCurveTo(cx + 40, cy + 8, cx + 80, cy - 8, cx + 140, cy + 4); x.stroke();
    }
    if (o.folds === 'top') {
      // the top face: both ends folded over, each flap's edge a soft shadowed line across the short width
      for (const f of [0.18 + r() * 0.04, 0.80 + r() * 0.04]) {
        x.fillStyle = 'rgba(40,22,8,0.22)'; x.fillRect(0, f * h - 2, w, 3);
        x.fillStyle = 'rgba(255,238,208,0.16)'; x.fillRect(0, f * h + 1, w, 5);
      }
    }
    if (o.folds === 'end') {
      // an end face: side flaps folded in sit darker, the top and bottom flaps over them catch the light, and the
      // overlap seam where the wrapper's two ends meet is a ragged line at its own place on each variant
      const a = 0.12 + r() * 0.14, a2 = 0.12 + r() * 0.14, mid = h * (0.38 + r() * 0.24), hi = h * (0.04 + r() * 0.08), m2 = mid + (r() - 0.5) * 20;
      x.fillStyle = 'rgba(255,238,208,0.16)'; x.beginPath(); x.moveTo(3, hi); x.lineTo(w * a, mid); x.lineTo(w * (1 - a2), m2); x.lineTo(w - 3, hi); x.closePath(); x.fill();
      x.fillStyle = 'rgba(40,22,8,0.22)';
      x.beginPath(); x.moveTo(3, hi); x.lineTo(w * a, mid); x.lineTo(3, h - 3); x.closePath(); x.fill();
      x.beginPath(); x.moveTo(w - 3, hi); x.lineTo(w * (1 - a2), m2); x.lineTo(w - 3, h - 3); x.closePath(); x.fill();
      x.strokeStyle = 'rgba(40,24,10,0.5)'; x.lineWidth = 2.5;
      x.beginPath(); x.moveTo(3, hi); x.lineTo(w * a, mid); x.lineTo(3, h - 3); x.stroke();
      x.beginPath(); x.moveTo(w - 3, hi); x.lineTo(w * (1 - a2), m2); x.lineTo(w - 3, h - 3); x.stroke();
      const sx = w * (0.25 + r() * 0.5); x.strokeStyle = 'rgba(50,28,10,0.45)'; x.lineWidth = 2; x.beginPath(); x.moveTo(sx, 4);
      for (let y = 4; y < h - 4; y += 8) x.lineTo(sx + (r() - 0.5) * 3, y); x.stroke();
      x.fillStyle = 'rgba(255,236,206,0.18)'; x.fillRect(sx + 2, 4, 6, h - 8);
      x.fillStyle = 'rgba(40,24,10,0.5)'; x.fillRect(0, 0, w, 2); x.fillRect(0, h - 2, w, 2);
    }
  }
  // the band round a ream: its colour with greeked print bars, nothing legible, no mark
  function paintBand(x, w, h, r, o) {
    x.fillStyle = o.color; x.fillRect(0, 0, w, h);
    x.fillStyle = 'rgba(255,240,225,0.55)'; x.fillRect(0, h * 0.12, w, 2); x.fillRect(0, h * 0.86, w, 2);
    // greeked print as words, two thin lines of irregular bars set in blocks, so it reads as printing and never as a
    // road's dashes (the proof render of 2026-11-27 read evenly spaced bars that way)
    x.fillStyle = 'rgba(255,240,225,0.38)';
    for (let bx = 24; bx < w - 120; bx += 220 + r() * 160) {
      for (const [y0, hh] of [[0.32, 0.12], [0.54, 0.09]]) {
        let px = bx; const end = bx + 110 + r() * 90;
        while (px < end) { const ww = 6 + r() * 18; x.fillRect(px, h * y0, ww, h * hh); px += ww + 3 + r() * 3; }
      }
    }
  }
  // sheet edges seen side on: cream striations, an occasional darker sheet
  function paintEdges(x, w, h, r, o) {
    x.fillStyle = '#f1e7d4'; x.fillRect(0, 0, w, h);
    const n = o.lines, s = h / n;
    for (let j = 0; j < n; j++) { x.fillStyle = 'rgba(110,88,70,' + (0.18 + r() * 0.3).toFixed(3) + ')'; x.fillRect(0, j * s, w, Math.max(1, s * 0.35)); if (r() < 0.06) { x.fillStyle = 'rgba(80,60,50,0.55)'; x.fillRect(0, j * s, w, Math.max(1, s * 0.6)); } }
    for (let k = 0; k < 6; k++) { x.fillStyle = 'rgba(255,252,244,0.8)'; x.fillRect(r() * w * 0.7, r() * h, 40 + r() * 120, 1.2); }
  }

  const kraftColor = (o, v) => css(o.kraft != null ? o.kraft : 0xb48a5c, [1, 0.93, 1.06][v]);
  const sat = (map, key) => noSurf(H.mat(key, { color: 0xffffff, map, roughness: 0.5, clearcoat: 0.18, clearcoatRoughness: 0.5,
    sheen: 0.45, sheenColor: new THREE.Color(0xffe0b8), sheenRoughness: 0.5 }, true));
  const kraftSide = (o, v) => sat(H.ltex('pp-kraft-side', paintKraft, { color: kraftColor(o, v), seed: v + 1 }, [1024, 192]), 'pp-kraft-side');
  const kraftEnd = (o, v, e) => sat(H.ltex('pp-kraft-end', paintKraft, { color: kraftColor(o, v), seed: 11 + e, folds: 'end' }, [864, 200]), 'pp-kraft-end');
  const kraftTop = (o, v) => sat(H.ltex('pp-kraft-top', paintKraft, { color: kraftColor(o, v), seed: 21 + v, folds: 'top' }, [768, 1024]), 'pp-kraft-top');
  const edges = (h) => noSurf(H.mat('pp-paper-edge', { color: 0xffffff, roughness: 0.92,
    map: H.ltex('pp-paper-edge', paintEdges, { lines: Math.max(4, Math.min(200, Math.round(h / 0.0005))) }, [256, 256]) }));
  const plain = () => noSurf(H.mat('pp-paper-top', { color: 0xf1e7d4, roughness: 0.9 }));
  const shadowAll = (g) => { g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; };

  // an opened block of n sheets, cream edges on four sides, plain cream top (greeking at stack scale aliases)
  function block(g, n, y0) {
    const h = n * SHEET, e = edges(h), p = plain();
    const m = new THREE.Mesh(new THREE.BoxGeometry(W, h, D), [e, e, p, p, e, e]); m.position.y = y0 + h / 2; g.add(m);
    return y0 + h;
  }
  // a torn wrapper wall: kraft 0.4 mm thick whose top edge is a random walk, never teeth, between a fifth and most of h
  function tornWall(len, h, r, km) {
    const sh = new THREE.Shape(); sh.moveTo(-len / 2, 0); sh.lineTo(len / 2, 0);
    let y = h * (0.45 + r() * 0.2);
    for (let x = len / 2; x >= -len / 2; x -= 0.003) {
      y += (r() - 0.5) * 0.004 + (r() < 0.08 ? (r() - 0.5) * 0.01 : 0);
      y = Math.min(h * 0.85, Math.max(h * 0.2, y)); sh.lineTo(x, y);
    }
    sh.lineTo(-len / 2, 0);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.0004, bevelEnabled: false, curveSegments: 2 });
    const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / D, uv.getY(i) / D);
    const m = new THREE.Mesh(geo, km); m.userData.txBevel = false; return m;
  }

  K.define('wrapped_ream', {
    size: [0.22, 0.05, 0.3],
    options: { sheets: 500, torn: false, face: 'end', seam: true, band: 0x7a4e52, kraft: 0xb48a5c },
    note: 'One ream of letter paper at true size, 0.216 x 0.279 m, drawn to illustrate. sheets 500 (default) is a wrapped ream 50 mm tall: a satin kraft wrapper with fibre, end folds and an overlap seam painted on each end, folded flaps on top, a printed band (`band` hex, greeked, no mark) and, with seam true, a band of cream sheet edges at its base so a stack counts by ream at feed size. sheets under 500 is an opened block of exactly that many sheets, n x 0.1 mm. torn true opens it: the block with the wrapper torn down round it in a ragged edge, the front peeling outward, and the top three counted sheets fanned. face end puts an end toward +z (the folds), face side the long side. Height is exactly sheets x 0.1 mm; userData.height says so. seed picks the fibre and fold variant.',
    make(o, r) {
      const n = Math.max(1, Math.min(REAM, Math.round(+o.sheets || REAM))), h = n * SHEET;
      const g = new THREE.Group(), body = new THREE.Group(); g.add(body);
      const v = Math.floor(r() * 3), e = Math.floor(r() * 4);
      if (o.torn) {
        const fan = n >= 4 ? 3 : 0;
        const top = block(body, n - fan, 0);
        const km = kraftSide(o, v).clone(); km.side = THREE.DoubleSide; noSurf(km);
        const walls = [[W + 0.001, 0, D / 2 + 0.0004, 0], [W + 0.001, 0, -D / 2 - 0.0008, 0],
                       [D + 0.001, -W / 2 - 0.0008, 0, -Math.PI / 2], [D + 0.001, W / 2 + 0.0004, 0, Math.PI / 2]];
        walls.forEach(([len, x, z, ry], i) => {
          const m = tornWall(len, h, r, km); m.position.set(x, 0, z); m.rotation.y = ry; body.add(m);
          if (i === 0) {   // the front peels away from the sheets, bent outward from its bottom fold
            const P = m.geometry.attributes.position;
            for (let j = 0; j < P.count; j++) { const t = Math.max(0, P.getY(j) / h); P.setZ(j, P.getZ(j) + t * t * 0.012 + Math.sin(P.getX(j) * 60) * 0.0008 * t); }
            m.geometry.computeVertexNormals();
          }
        });
        // the top counted sheets, each one sheet thick, a little askew inside the footprint, offset in depth so none flickers
        for (let k = 0; k < fan; k++) {
          const sm = noSurf(H.mat('pp-paper-sheet-' + k, { color: 0xf4ead8, roughness: 0.9, polygonOffset: true,
            polygonOffsetFactor: -1 - k, polygonOffsetUnits: -2 - 2 * k }));
          const s = new THREE.Mesh(new THREE.BoxGeometry(W - 0.012, SHEET, D - 0.012), sm);
          s.position.set((r() - 0.5) * 0.006, top + (k + 0.5) * SHEET, (r() - 0.5) * 0.006); s.rotation.y = (r() - 0.5) * 0.06;
          s.userData.txBevel = false; body.add(s);
        }
      } else if (n < REAM) {
        block(body, n, 0);
      } else {
        const sh = o.seam ? SEAM : 0;
        if (sh) { const se = new THREE.Mesh(new THREE.BoxGeometry(W - 0.002, sh, D - 0.002), edges(sh)); se.position.y = sh / 2; body.add(se); }
        const side = kraftSide(o, v), end = kraftEnd(o, v, e), top = kraftTop(o, v);
        const bh = h - sh, wrap = new THREE.Mesh(new THREE.BoxGeometry(W, bh, D), [side, side, top, top, end, end]);
        wrap.position.y = sh + bh / 2; body.add(wrap);
        const bandH = bh * 0.3, bm = noSurf(H.mat('pp-ream-band', { color: 0xffffff, roughness: 0.6,
          map: H.ltex('pp-ream-band', paintBand, { color: css(o.band != null ? o.band : 0x7a4e52) }, [1024, 64]) }));
        const band = new THREE.Mesh(new THREE.BoxGeometry(W + 0.0008, bandH, D + 0.0008), bm);
        band.position.y = sh + bh / 2; band.userData.txBevel = false; body.add(band);
      }
      if (o.face === 'side') body.rotation.y = Math.PI / 2;
      g.userData.height = +h.toFixed(6); g.userData.sheets = n; g.userData.keepOrigin = true;
      return shadowAll(g);
    },
  });

  K.define('ream_pile', {
    size: [0.23, 0.1, 0.3],
    options: { sheets: 1000, top: 'torn', face: 'end', jitter: 0.002, band: 0x7a4e52, kraft: 0xb48a5c },
    note: 'A pile of letter paper holding EXACTLY `sheets` sheets, drawn to illustrate: floor(sheets / 500) wrapped reams settled with a small jitter, then the remainder as an opened block on top. top torn (default) tears the top open (the remainder block in a torn wrapper, or the top whole ream torn when there is no remainder), block leaves the remainder bare, wrapped tears nothing. The bottom ream sits on the ground with no seam band. Height is exactly sheets x 0.1 mm; userData.top, .reams, .loose and .sheets let a frame assert what it drew. face side turns every ream so the pile shows its long side to +z; yaw the whole pile about 30 degrees to show an end and a side, which is the view no. 89 was accepted in.',
    make(o, r) {
      const n = Math.max(1, Math.floor(+o.sheets || 1)), reams = Math.floor(n / REAM), loose = n % REAM;
      const g = new THREE.Group(), j = +o.jitter || 0;
      let y = 0;
      const put = (m) => { m.position.set((r() - 0.5) * 2 * j, y, (r() - 0.5) * 2 * j); m.rotation.y += (r() - 0.5) * 0.03; g.add(m); y += m.userData.height; };
      for (let i = 0; i < reams; i++) {
        const tearThis = o.top === 'torn' && loose === 0 && i === reams - 1;
        put(K.make('wrapped_ream', { sheets: REAM, torn: tearThis, seam: i > 0, face: o.face, band: o.band, kraft: o.kraft, seed: o.seed * 31 + i }));
      }
      if (loose > 0) put(K.make('wrapped_ream', { sheets: loose, torn: o.top === 'torn', face: o.face, kraft: o.kraft, seed: o.seed * 31 + reams }));
      g.userData.top = +y.toFixed(6); g.userData.reams = reams; g.userData.loose = loose; g.userData.sheets = n;
      g.userData.height = g.userData.top; g.userData.keepOrigin = true;
      return g;
    },
  });
}
