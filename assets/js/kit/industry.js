/* kit/industry.js, see assets/js/txkit.js for the conventions.
 *
 * The industrial things Texas is made of: the hyperscale data hall and its generator yard (this
 * project's most frequent subject), the genset, mechanical and natural draft cooling towers, the
 * elevated water tank, the beam pumping unit, the tank battery, the tilt wall distribution
 * warehouse, the ISO container, the air cooled chiller and the server rack.
 *
 * Everything here is modelled from the real object's standard dimensions: a 40 ft ISO box is
 * 12.192 x 2.438 x 2.591 m, a 42U rack is 0.6 x 2.0 x 1.07 m with 44.45 mm units, a 400 bbl
 * stock tank is 12 ft across and 20 ft tall, a conventional pumping unit's horsehead arc is
 * centred on the saddle bearing so the bridle always hangs plumb over the well.
 *
 * LOCAL CONVENTIONS. Materials that carry a canvas texture are cached here by an explicit key,
 * never through K.mat, because K.mat keys its cache on JSON.stringify(params) and a Texture's
 * toJSON encodes its whole canvas to a data URL on every call. Lettering (the water tower's
 * town name) is drawn as stroked paths from a block font below, never with fillText, so no
 * art string is mistaken for slide copy by render.py's canvas text probe.
 */
export function install(K, THREE, TXT) {
  const TAU = Math.PI * 2, D2R = Math.PI / 180;
  const BEFORE = new Set(Object.keys(K.registry));
  const V3 = THREE.Vector3;
  const pick = (r, a) => a[Math.min(a.length - 1, Math.floor(r() * a.length))];
  const rr = (r, a, b) => a + (b - a) * r();

  /* ---- materials, cached by explicit key ------------------------------------------------ */
  const MAT = new Map();
  function lmat(key, make) { if (!MAT.has(key)) MAT.set(key, make()); return MAT.get(key); }
  function std(key, p) {
    return lmat(K.matKey('s|' + key, p), () => new THREE.MeshStandardMaterial(Object.assign({ roughness: 0.8, metalness: 0 }, p)));
  }
  const hex = (c) => (c >>> 0).toString(16);
  const paint = (c, rough, metal) => std('paint' + hex(c) + '|' + (rough || 0.5) + '|' + (metal != null ? metal : 0.3),
    { color: c, roughness: rough || 0.5, metalness: metal != null ? metal : 0.3 });
  const galv = () => std('galv', { color: 0xa9adb0, metalness: 0.85, roughness: 0.42 });
  const darkSteel = () => std('darksteel', { color: 0x2b2d30, metalness: 0.5, roughness: 0.55 });
  const blackPaint = () => std('blackpaint', { color: 0x1d1e20, metalness: 0.2, roughness: 0.6 });
  const rubber = () => std('rubber', { color: 0x1a1a1b, roughness: 0.78 });
  const chrome = () => std('chrome', { color: 0xdfe3e6, metalness: 1, roughness: 0.14 });
  const hole = () => std('hole', { color: 0x070808, roughness: 0.95 });
  const glass = (t) => lmat('glass' + hex(t || 0x2a3640), () => new THREE.MeshPhysicalMaterial({
    color: t || 0x2a3640, metalness: 0.15, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.04,
    envMapIntensity: 1.5 }));
  const lamp = (c, i) => std('lamp' + hex(c) + '|' + i, { color: 0x111111, emissive: c, emissiveIntensity: i });
  const concrete = (c) => lmat('conc' + (c || ''), () => new THREE.MeshStandardMaterial({
    color: 0xffffff, roughness: 0.93, map: K.tex('concrete', { color: c || '#aaa69d' }) }));
  const gravel = () => lmat('gravel', () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1,
    map: ctex('gravel', 256, 256, paintGravel), bumpMap: ctex('gravelB', 256, 256, (x, w, h) => paintGravel(x, w, h, true), true),
    bumpScale: 2 }));
  const asphalt = () => lmat('asph', () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.92,
    map: ctex('asph', 256, 256, (x, w, h) => { x.fillStyle = '#3d3e40'; x.fillRect(0, 0, w, h); speckle(x, w, h, 7, 0.12); }) }));

  /* ---- canvas textures (painted once, cached, tileable) --------------------------------- */
  const TEX = new Map();
  function ctex(key, w, h, painter, data, clamp) {
    if (TEX.has(key)) return TEX.get(key);
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    painter(c.getContext('2d'), w, h);
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = clamp ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping;
    if (!data) t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    TEX.set(key, t);
    return t;
  }
  function rgb(c, k) {
    const f = (v) => Math.max(0, Math.min(255, Math.round(v * k)));
    return 'rgb(' + f((c >> 16) & 255) + ',' + f((c >> 8) & 255) + ',' + f(c & 255) + ')';
  }
  function speckle(x, w, h, seed, a) {
    const r = K.rng(seed), im = x.getImageData(0, 0, w, h), d = im.data;
    for (let i = 0; i < d.length; i += 4) { const k = 1 + (r() - 0.5) * 2 * a; d[i] *= k; d[i + 1] *= k; d[i + 2] *= k; }
    x.putImageData(im, 0, 0);
  }
  function paintGravel(x, w, h, bump) {
    const r = K.rng(311);
    x.fillStyle = bump ? '#444' : '#8e877b'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) {
      const px = r() * w, py = r() * h, s = 1.5 + r() * 3.5, k = 0.7 + r() * 0.5;
      x.fillStyle = bump ? rgb(0xffffff, 0.4 + r() * 0.6) : rgb(pick(r, [0x9b9385, 0xb3aa98, 0x7d766c, 0xa89d8a]), k);
      x.beginPath(); x.ellipse(px, py, s, s * (0.6 + r() * 0.4), r() * 3, 0, TAU); x.fill();
    }
  }
  /* LOUVRE: 5 blades per tile, tile = 0.5 m. Each blade's top lip catches the sky, its face
   * falls into the shadow of the blade above, and the gap between reads nearly black. */
  function louvreMat(c, key) {
    key = key || '';
    return lmat('louvre' + hex(c) + key, () => new THREE.MeshStandardMaterial({
      color: 0xffffff, roughness: 0.5, metalness: 0.45,
      map: ctex('louvreC' + hex(c), 128, 256, (x, w, h) => {
        const n = 5, p = h / n;
        for (let j = 0; j < n; j++) {
          const y = j * p, g = x.createLinearGradient(0, y, 0, y + p);
          g.addColorStop(0, rgb(c, 0.16)); g.addColorStop(0.16, rgb(c, 0.22)); g.addColorStop(0.2, rgb(c, 1.12));
          g.addColorStop(0.32, rgb(c, 0.98)); g.addColorStop(0.85, rgb(c, 0.66)); g.addColorStop(1, rgb(c, 0.42));
          x.fillStyle = g; x.fillRect(0, y, w, p);
        }
        speckle(x, w, h, 5, 0.04);
      }),
      bumpMap: ctex('louvreB', 128, 256, (x, w, h) => {
        const n = 5, p = h / n;
        for (let j = 0; j < n; j++) {
          const y = j * p, g = x.createLinearGradient(0, y, 0, y + p);
          g.addColorStop(0, '#000'); g.addColorStop(0.18, '#000'); g.addColorStop(0.21, '#fff'); g.addColorStop(1, '#555');
          x.fillStyle = g; x.fillRect(0, y, w, p);
        }
      }, true),
      bumpScale: 3 }));
  }
  /* INSULATED METAL PANEL: 1 m panels, a joint every metre, fine striations between. Tile 2 m. */
  function panelMat(c, horizontal) {
    return lmat('imp' + hex(c) + (horizontal ? 'h' : 'v'), () => {
      const paintIt = (x, w, h, bump) => {
        x.save();
        if (horizontal) { x.translate(w, 0); x.rotate(Math.PI / 2); }
        const r = K.rng(77);
        x.fillStyle = bump ? '#808080' : rgb(c, 1); x.fillRect(0, 0, w, h);
        for (let p = 0; p < 2; p++) {
          const x0 = p * w / 2;
          for (let s = 1; s < 12; s++) {                            // shallow striations
            x.fillStyle = bump ? 'rgba(255,255,255,0.35)' : 'rgba(255,255,255,0.06)';
            x.fillRect(x0 + s * w / 24, 0, 2, h);
          }
          if (!bump) { x.fillStyle = rgb(c, 0.95 + r() * 0.07); x.globalAlpha = 0.35; x.fillRect(x0 + 4, 0, w / 2 - 8, h); x.globalAlpha = 1; }
          x.fillStyle = bump ? '#000' : rgb(c, 0.55); x.fillRect(x0, 0, 3, h);   // the joint
          x.fillStyle = bump ? '#fff' : rgb(c, 1.08); x.fillRect(x0 + 3, 0, 2, h);
        }
        x.restore();
        if (!bump) speckle(x, w, h, 9, 0.025);
      };
      return new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.42, metalness: 0.35,
        map: ctex('impC' + hex(c) + horizontal, 256, 256, (x, w, h) => paintIt(x, w, h, false)),
        bumpMap: ctex('impB' + horizontal, 256, 256, (x, w, h) => paintIt(x, w, h, true), true), bumpScale: 1.2 });
    });
  }
  /* CONDENSER COIL: aluminium fins over copper, a fine vertical grain; tile 0.25 m. */
  function coilMat() {
    return lmat('coil', () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.45, metalness: 0.6,
      map: ctex('coilC', 128, 128, (x, w, h) => {
        x.fillStyle = '#7f878b'; x.fillRect(0, 0, w, h);
        for (let i = 0; i < w; i += 2) { x.fillStyle = i % 4 ? '#aab1b4' : '#5a6064'; x.fillRect(i, 0, 1, h); }
        for (let j = 0; j < h; j += 16) { x.fillStyle = 'rgba(150,90,60,0.35)'; x.fillRect(0, j + 7, w, 2); }
      }) }));
  }
  /* FAN GUARD: concentric wire rings and eight spokes, alpha tested. */
  function guardMat() {
    return lmat('guard', () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.4, metalness: 0.7,
      side: THREE.DoubleSide, alphaTest: 0.35,
      map: ctex('guardC', 256, 256, (x, w, h) => {
        x.clearRect(0, 0, w, h); x.strokeStyle = '#b7bbbd'; x.lineWidth = 2.6;
        for (let rad = 14; rad < 126; rad += 9.5) { x.beginPath(); x.arc(128, 128, rad, 0, TAU); x.stroke(); }
        x.lineWidth = 4;
        for (let s = 0; s < 8; s++) { const a = s * TAU / 8; x.beginPath(); x.moveTo(128, 128);
          x.lineTo(128 + Math.cos(a) * 126, 128 + Math.sin(a) * 126); x.stroke(); }
        x.beginPath(); x.arc(128, 128, 125, 0, TAU); x.lineWidth = 5; x.stroke();
        x.fillStyle = '#9a9ea0'; x.beginPath(); x.arc(128, 128, 16, 0, TAU); x.fill();
      }, false, true) }));
  }
  /* CHAIN LINK: 50 mm diamonds, galvanized wire. Mipmapped alpha fades to the grey veil a real
   * fence is at distance; it casts no shadow of its own (a solid slab of shadow would lie). */
  function chainMat() {
    return lmat('chain', () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.45, metalness: 0.7,
      side: THREE.DoubleSide, transparent: true, depthWrite: false,
      map: ctex('chainC', 128, 128, (x, w, h) => {
        x.clearRect(0, 0, w, h); x.strokeStyle = 'rgba(190,195,198,0.95)'; x.lineWidth = 3.2;
        const n = 4, s = w / n;
        for (let i = -n; i <= 2 * n; i++) {
          x.beginPath(); x.moveTo(i * s, 0); x.lineTo(i * s + h, h); x.stroke();
          x.beginPath(); x.moveTo(i * s, 0); x.lineTo(i * s - h, h); x.stroke();
        }
      }) }));
  }
  const noShadow = lmat('noShadowDepth', () => new THREE.MeshDepthMaterial({ alphaTest: 2 }));
  /* SECTIONAL OVERHEAD DOOR: one door per 0..1 UV, five ribbed panels. */
  function sectionalMat(c) {
    return lmat('sect' + hex(c), () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.5, metalness: 0.3,
      map: ctex('sectC' + hex(c), 256, 256, (x, w, h) => {
        x.fillStyle = rgb(c, 1); x.fillRect(0, 0, w, h);
        const n = 5, p = h / n;
        for (let j = 0; j < n; j++) {
          const g = x.createLinearGradient(0, j * p, 0, j * p + p);
          g.addColorStop(0, rgb(c, 0.7)); g.addColorStop(0.06, rgb(c, 1.05)); g.addColorStop(0.5, rgb(c, 0.97)); g.addColorStop(1, rgb(c, 0.88));
          x.fillStyle = g; x.fillRect(0, j * p, w, p);
          x.fillStyle = rgb(c, 0.92); x.fillRect(0, j * p + p * 0.48, w, 2);
        }
        x.fillStyle = rgb(c, 0.6); x.fillRect(0, 0, 3, h); x.fillRect(w - 3, 0, 3, h);
        speckle(x, w, h, 13, 0.03);
      }) }));
  }

  /* ---- geometry helpers ------------------------------------------------------------------ */
  function grp(parent) { const g = new THREE.Group(); if (parent) parent.add(g); return g; }
  // centred box with optional Euler rotation
  function cbox(w, h, d, mat, x, y, z, parent, rot) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
    m.position.set(x || 0, y || 0, z || 0);
    if (rot) m.rotation.set(rot[0] || 0, rot[1] || 0, rot[2] || 0);
    if (parent) parent.add(m);
    return m;
  }
  // box standing on y0; metres => UVs in metres for a tiled map; bevel => rounded edges
  function tbox(w, h, d, mat, x, y0, z, parent, metres, bevel) {
    const m = K.box(w, h, d, mat, x, y0, z, bevel, parent);
    if (metres) K.uvBox(m.geometry, metres);
    return m;
  }
  function cyl(rt, rb, h, mat, x, y0, z, seg, parent, open) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg || 20, 1, !!open), mat);
    m.position.set(x || 0, (y0 || 0) + h / 2, z || 0);
    if (parent) parent.add(m);
    return m;
  }
  // horizontal cylinder, centred, along 'x' or 'z'
  function hcyl(r, len, mat, x, y, z, axis, seg, parent, open) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, seg || 20, 1, !!open), mat);
    m.position.set(x, y, z);
    if (axis === 'z') m.rotation.x = Math.PI / 2; else m.rotation.z = Math.PI / 2;
    if (parent) parent.add(m);
    return m;
  }
  function bar(a, b, r, mat, parent, seg) { return K.bar(a, b, r, mat, seg || 8, parent); }
  // square section member between two points (structural steel), cross section w x t
  function sbar(a, b, w, t, mat, parent, roll) {
    const A = new V3(a[0], a[1], a[2]), B = new V3(b[0], b[1], b[2]), L = A.distanceTo(B);
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, L, t), mat);
    m.position.copy(A).add(B).multiplyScalar(0.5);
    m.quaternion.setFromUnitVectors(new V3(0, 1, 0), B.clone().sub(A).normalize());
    if (roll) m.rotateY(roll);
    if (parent) parent.add(m);
    return m;
  }
  // a pipe run along a polyline with an elbow ball at every bend
  function pipe(pts, r, mat, parent, low) {
    for (let i = 0; i < pts.length - 1; i++) bar(pts[i], pts[i + 1], r, mat, parent, low ? 8 : 12);
    for (let i = 1; i < pts.length - 1; i++) {
      const s = new THREE.Mesh(new THREE.SphereGeometry(r * 1.08, low ? 8 : 12, low ? 5 : 8), mat);
      s.position.set(pts[i][0], pts[i][1], pts[i][2]); parent.add(s);
    }
  }
  // flange: a short fat disc on a pipe axis
  function flange(r, x, y, z, axis, mat, parent) {
    const f = hcyl(r, 0.04, mat, x, y, z, axis, 16, parent);
    if (axis === 'y') { f.rotation.set(0, 0, 0); }
    return f;
  }
  // a gate valve: body, bonnet and handwheel, on a horizontal pipe along `axis`
  function valve(r, x, y, z, axis, mat, wheelMat, parent) {
    const g = grp(parent); g.position.set(x, y, z);
    if (axis === 'z') g.rotation.y = Math.PI / 2;
    hcyl(r * 1.5, r * 3, mat, 0, 0, 0, 'x', 16, g);
    flange(r * 1.9, -r * 1.6, 0, 0, 'x', mat, g); flange(r * 1.9, r * 1.6, 0, 0, 'x', mat, g);
    cyl(r * 0.9, r * 1.2, r * 3, mat, 0, r * 1.2, 0, 12, g);
    cyl(r * 0.18, r * 0.18, r * 2, galv(), 0, r * 4, 0, 8, g);
    const w = new THREE.Mesh(new THREE.TorusGeometry(r * 1.5, r * 0.16, 6, 20), wheelMat || mat);
    w.rotation.x = Math.PI / 2; w.position.y = r * 5.4; g.add(w);
    return g;
  }
  // a guard rail along a polyline: posts at most `sp` apart, a top and a knee rail
  function railing(parent, pts, h, mat, sp, r) {
    sp = sp || 1.8; r = r || 0.022;
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1];
      const L = Math.hypot(b[0] - a[0], b[2] - a[2]), n = Math.max(1, Math.ceil(L / sp));
      for (let k = 0; k <= n; k++) {
        if (k === 0 && i > 0) continue;
        const t = k / n, x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t, z = a[2] + (b[2] - a[2]) * t;
        bar([x, y, z], [x, y + h, z], r, mat, parent, 6);
      }
      bar([a[0], a[1] + h, a[2]], [b[0], b[1] + h, b[2]], r, mat, parent, 6);
      bar([a[0], a[1] + h * 0.5, a[2]], [b[0], b[1] + h * 0.5, b[2]], r * 0.8, mat, parent, 6);
    }
  }
  // a straight stair flight from bottom point to top point, `wd` wide, with rails both sides
  function stair(parent, a, b, wd, mat, treadMat) {
    const dx = b[0] - a[0], dz = b[2] - a[2], run = Math.hypot(dx, dz), rise = b[1] - a[1];
    const ux = dx / run, uz = dz / run, nx = -uz, nz = ux, ang = -Math.atan2(dz, dx);
    const n = Math.max(2, Math.round(rise / 0.19));
    for (const s of [-1, 1]) {
      const ox = nx * s * wd / 2, oz = nz * s * wd / 2;
      sbar([a[0] + ox, a[1] - 0.1, a[2] + oz], [b[0] + ox, b[1] - 0.1, b[2] + oz], 0.02, 0.24, mat, parent);
      bar([a[0] + ox, a[1] + 0.95, a[2] + oz], [b[0] + ox, b[1] + 0.95, b[2] + oz], 0.02, mat, parent, 6);
      bar([a[0] + ox, a[1] + 0.5, a[2] + oz], [b[0] + ox, b[1] + 0.5, b[2] + oz], 0.016, mat, parent, 6);
      const posts = Math.max(2, Math.ceil(Math.hypot(run, rise) / 1.6));
      for (let k = 0; k <= posts; k++) {
        const t = k / posts, x = a[0] + dx * t + ox, y = a[1] + rise * t, z = a[2] + dz * t + oz;
        bar([x, y - 0.1, z], [x, y + 0.95, z], 0.02, mat, parent, 6);
      }
    }
    for (let i = 0; i < n; i++) {
      const t = (i + 0.5) / n;
      cbox(run / n + 0.03, 0.035, wd - 0.05, treadMat || mat, a[0] + dx * t, a[1] + rise * (i + 1) / n - 0.02, a[2] + dz * t, parent, [0, ang, 0]);
    }
  }
  // a caged ladder up the face of something, rungs every 0.3 m, facing +z from x, z
  function ladder(parent, x, y0, y1, z, mat, cage, rotY) {
    const g = grp(parent); g.position.set(x, 0, z); g.rotation.y = rotY || 0;
    bar([-0.22, y0, 0.18], [-0.22, y1 + 1.1, 0.18], 0.025, mat, g, 6);
    bar([0.22, y0, 0.18], [0.22, y1 + 1.1, 0.18], 0.025, mat, g, 6);
    for (let y = y0 + 0.3; y < y1; y += 0.3) bar([-0.22, y, 0.18], [0.22, y, 0.18], 0.013, mat, g, 5);
    for (let y = y0 + 0.6; y < y1; y += 1.5) { bar([-0.22, y, 0.18], [-0.22, y, 0.02], 0.015, mat, g, 5); bar([0.22, y, 0.18], [0.22, y, 0.02], 0.015, mat, g, 5); }
    if (cage && y1 - y0 > 3) {
      for (let y = y0 + 2.3; y <= y1 + 1.0; y += 0.9) {
        const hoop = new THREE.Mesh(new THREE.TorusGeometry(0.36, 0.012, 4, 16, Math.PI), mat);
        hoop.rotation.x = -Math.PI / 2; hoop.rotation.z = Math.PI; hoop.position.set(0, y, 0.18); hoop.scale.set(1, 1.1, 1); g.add(hoop);
      }
      for (let k = 0; k < 5; k++) { const a = Math.PI * (k + 0.5) / 5;
        bar([Math.cos(a) * 0.36, y0 + 2.3, 0.18 + Math.sin(a) * 0.4], [Math.cos(a) * 0.36, y1 + 1.0, 0.18 + Math.sin(a) * 0.4], 0.01, mat, g, 4); }
    }
    return g;
  }

  /* ---- merging: one mesh per material, so a hero costs a handful of draw calls --------- */
  function collect(root) {
    root.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(root.matrixWorld).invert(), parts = [], keep = [];
    root.traverse((o) => {
      if (!o.isMesh) return;
      if (o.isInstancedMesh || o.userData.keep) { keep.push(o); return; }
      let g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
      g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld));
      parts.push({ mat: o.material, geo: g });
    });
    return { parts, keep };
  }
  function emit(parts, out) {
    const by = new Map();
    parts.forEach((p) => { if (!by.has(p.mat)) by.set(p.mat, []); by.get(p.mat).push(p.geo); });
    for (const [mat, geos] of by) {
      let n = 0; geos.forEach((g) => { n += g.attributes.position.count; });
      const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2);
      let o = 0;
      geos.forEach((g) => {
        if (!g.attributes.normal) g.computeVertexNormals();
        pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3);
        if (g.attributes.uv) uv.set(g.attributes.uv.array, o * 2);
        o += g.attributes.position.count; g.dispose();
      });
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
      geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
      geo.computeBoundingSphere(); geo.computeBoundingBox();
      const m = new THREE.Mesh(geo, mat);
      if (mat === chainMat()) m.customDepthMaterial = noShadow;
      out.add(m);
    }
    return out;
  }
  // bake a freshly built group (identity transform) into one mesh per material
  function bake(root) {
    const { parts, keep } = collect(root), out = new THREE.Group();
    emit(parts, out);
    keep.forEach((o) => { o.updateMatrixWorld(true); o.matrixWorld.decompose(o.position, o.quaternion, o.scale); out.add(o); });
    Object.assign(out.userData, root.userData);        // a builder's published API (tick, attach) survives baking
    return out;
  }
  // stamp copies of a template group's parts at [x, y, z, rotY] placements into a parts list
  function stamp(tpl, places, into) {
    const { parts } = collect(tpl), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), one = new V3(1, 1, 1);
    places.forEach((p) => {
      e.set(0, p[3] || 0, 0); q.setFromEuler(e); M.compose(new V3(p[0], p[1], p[2]), q, one);
      parts.forEach((pt) => into.push({ mat: pt.mat, geo: pt.geo.clone().applyMatrix4(M) }));
    });
    parts.forEach((pt) => pt.geo.dispose());
    return into;
  }

  /* Instanced copies of a template: one InstancedMesh per material, far cheaper to build than a
   * stamp for a yard or a roof of identical units. Instances are not grimed by TXT.weather. */
  function instanced(tpl, places, out) {
    const g = bake(tpl), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), one = new V3(1, 1, 1);
    g.children.forEach((m) => {
      const im = new THREE.InstancedMesh(m.geometry, m.material, places.length);
      places.forEach((p, i) => { e.set(0, p[3] || 0, 0); q.setFromEuler(e); M.compose(new V3(p[0], p[1], p[2]), q, one); im.setMatrixAt(i, M); });
      im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere(); im.computeBoundingBox();
      if (m.customDepthMaterial) im.customDepthMaterial = m.customDepthMaterial;
      out.add(im);
    });
    return out;
  }

  /* ---- a stroked block font, so lettering is geometry of the art and not canvas text ----- */
  const GLYPH = {
    A: [[[0, 6], [0, 1.6], [1.4, 0], [2.6, 0], [4, 1.6], [4, 6]], [[0, 3.6], [4, 3.6]]],
    B: [[[0, 3], [3, 3], [4, 4], [4, 5], [3, 6], [0, 6], [0, 0], [2.8, 0], [3.8, 0.9], [3.8, 2.1], [3, 3]]],
    C: [[[4, 1.2], [3, 0], [1, 0], [0, 1], [0, 5], [1, 6], [3, 6], [4, 4.8]]],
    D: [[[0, 0], [0, 6], [2.6, 6], [4, 4.6], [4, 1.4], [2.6, 0], [0, 0]]],
    E: [[[4, 0], [0, 0], [0, 6], [4, 6]], [[0, 3], [3.2, 3]]],
    F: [[[4, 0], [0, 0], [0, 6]], [[0, 3], [3.2, 3]]],
    G: [[[4, 1.2], [3, 0], [1, 0], [0, 1], [0, 5], [1, 6], [3, 6], [4, 5], [4, 3.3], [2.2, 3.3]]],
    H: [[[0, 0], [0, 6]], [[4, 0], [4, 6]], [[0, 3], [4, 3]]],
    I: [[[2, 0], [2, 6]], [[0.9, 0], [3.1, 0]], [[0.9, 6], [3.1, 6]]],
    J: [[[4, 0], [4, 5], [3, 6], [1, 6], [0, 5]]],
    K: [[[0, 0], [0, 6]], [[4, 0], [0, 3.6]], [[1.4, 2.4], [4, 6]]],
    L: [[[0, 0], [0, 6], [4, 6]]],
    M: [[[0, 6], [0, 0], [2, 3.2], [4, 0], [4, 6]]],
    N: [[[0, 6], [0, 0], [4, 6], [4, 0]]],
    O: [[[1, 0], [3, 0], [4, 1], [4, 5], [3, 6], [1, 6], [0, 5], [0, 1], [1, 0]]],
    P: [[[0, 6], [0, 0], [3, 0], [4, 1], [4, 2.2], [3, 3.2], [0, 3.2]]],
    Q: [[[1, 0], [3, 0], [4, 1], [4, 5], [3, 6], [1, 6], [0, 5], [0, 1], [1, 0]], [[2.4, 4.3], [4.2, 6.2]]],
    R: [[[0, 6], [0, 0], [3, 0], [4, 1], [4, 2.2], [3, 3.2], [0, 3.2]], [[2, 3.2], [4, 6]]],
    S: [[[4, 1], [3, 0], [1, 0], [0, 1], [0, 2], [1, 3], [3, 3], [4, 4], [4, 5], [3, 6], [1, 6], [0, 5]]],
    T: [[[0, 0], [4, 0]], [[2, 0], [2, 6]]],
    U: [[[0, 0], [0, 5], [1, 6], [3, 6], [4, 5], [4, 0]]],
    V: [[[0, 0], [2, 6], [4, 0]]],
    W: [[[0, 0], [0.9, 6], [2, 2.4], [3.1, 6], [4, 0]]],
    X: [[[0, 0], [4, 6]], [[4, 0], [0, 6]]],
    Y: [[[0, 0], [2, 3], [4, 0]], [[2, 3], [2, 6]]],
    Z: [[[0, 0], [4, 0], [0, 6], [4, 6]]],
    '-': [[[0.8, 3], [3.2, 3]]], '.': [[[1.8, 5.8], [2.2, 5.8]]],
    '0': [[[1, 0], [3, 0], [4, 1], [4, 5], [3, 6], [1, 6], [0, 5], [0, 1], [1, 0]], [[3.6, 0.8], [0.4, 5.2]]],
    '1': [[[0.8, 1.2], [2, 0], [2, 6]], [[0.8, 6], [3.2, 6]]],
    '2': [[[0, 1], [1, 0], [3, 0], [4, 1], [4, 2.2], [0, 6], [4, 6]]],
    '3': [[[0, 1], [1, 0], [3, 0], [4, 1], [4, 2], [3, 3], [1.6, 3]], [[3, 3], [4, 4], [4, 5], [3, 6], [1, 6], [0, 5]]],
    '4': [[[3, 6], [3, 0], [0, 4], [4, 4]]],
    '5': [[[4, 0], [0, 0], [0, 2.8], [3, 2.8], [4, 3.8], [4, 5], [3, 6], [0.6, 6], [0, 5.4]]],
    '6': [[[3.6, 0.4], [3, 0], [1, 0], [0, 1], [0, 5], [1, 6], [3, 6], [4, 5], [4, 3.8], [3, 2.8], [0, 2.8]]],
    '7': [[[0, 0], [4, 0], [1.4, 6]]],
    '8': [[[1, 3], [0, 2], [0, 1], [1, 0], [3, 0], [4, 1], [4, 2], [3, 3], [1, 3], [0, 4], [0, 5], [1, 6], [3, 6], [4, 5], [4, 4], [3, 3]]],
    '9': [[[0.4, 5.6], [1, 6], [3, 6], [4, 5], [4, 1], [3, 0], [1, 0], [0, 1], [0, 2.2], [1, 3.2], [4, 3.2]]],
  };
  // draw `txt` centred at (cx, cy) with cap height `ch` px
  function strokeText(x, txt, cx, cy, ch, color, weight) {
    const u = ch / 6, adv = 5.6 * u, sp = 3.2 * u;
    let wdt = 0; for (const c of txt) wdt += c === ' ' ? sp : adv; wdt -= 1.6 * u;
    let px = cx - wdt / 2;
    x.strokeStyle = color; x.lineWidth = u * (weight || 1.25); x.lineCap = 'square'; x.lineJoin = 'miter';
    for (const c of txt.toUpperCase()) {
      const g = GLYPH[c];
      if (g) for (const line of g) { x.beginPath(); line.forEach((p, i) => (i ? x.lineTo : x.moveTo).call(x, px + p[0] * u, cy - ch / 2 + p[1] * u)); x.stroke(); }
      px += c === ' ' ? sp : adv;
    }
    return wdt;
  }
  function starPath(x, cx, cy, R) {
    x.beginPath();
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rad = i % 2 ? R * 0.382 : R;
      x.lineTo(cx + Math.cos(a) * rad, cy + Math.sin(a) * rad); }
    x.closePath();
  }

  /* ---- shared parts ---------------------------------------------------------------------- */
  // An axial condenser fan as seen from above: shroud ring, guard, hub and five blades. Top at y = h.
  function fanUnit(parent, x, y0, z, rad, h, shroudMat, low) {
    const g = grp(parent); g.position.set(x, y0, z);
    const seg = low ? 16 : 28;
    cyl(rad + 0.03, rad + 0.03, h, shroudMat, 0, 0, 0, seg, g, true);
    if (!low) { const lip = new THREE.Mesh(new THREE.TorusGeometry(rad + 0.04, 0.035, 4, seg), shroudMat);
      lip.rotation.x = Math.PI / 2; lip.position.y = h; g.add(lip); }
    const th = new THREE.Mesh(new THREE.CircleGeometry(rad, seg), hole()); th.rotation.x = -Math.PI / 2; th.position.y = 0.03; g.add(th);
    cyl(rad * 0.16, rad * 0.2, 0.18, darkSteel(), 0, h * 0.35, 0, low ? 8 : 14, g, low);
    for (let b = 0; b < (low ? 4 : 5); b++) {
      const bl = cbox(rad * 0.78, 0.012, rad * 0.3, std('fanblade', { color: 0x3b3e40, metalness: 0.4, roughness: 0.5 }), 0, h * 0.42, 0, g);
      bl.geometry.translate(rad * 0.52, 0, 0);
      bl.rotation.set(0, b * TAU / 5, 0); bl.rotateX(0.32);
    }
    const guard = new THREE.Mesh(new THREE.CircleGeometry(rad + 0.02, seg), guardMat());
    guard.rotation.x = -Math.PI / 2; guard.position.y = h + 0.02; g.add(guard);
    return g;
  }
  // a chain link fence run from a to b (x, z), height h, with barbed outriggers
  function fenceRun(parent, a, b, h, barbed) {
    const post = galv(), L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.ceil(L / 3.05));
    const ux = (b[0] - a[0]) / L, uz = (b[1] - a[1]) / L;
    for (let k = 0; k <= n; k++) {
      const x = a[0] + (b[0] - a[0]) * k / n, z = a[1] + (b[1] - a[1]) * k / n;
      const end = k === 0 || k === n;
      cyl(end ? 0.05 : 0.036, end ? 0.05 : 0.036, h, post, x, 0, z, 8, parent);
      cyl(0.09, 0.13, 0.08, concrete(), x, 0, z, 8, parent);
      if (barbed) bar([x, h, z], [x - uz * 0.4, h + 0.4, z + ux * 0.4], 0.018, post, parent, 5);
    }
    bar([a[0], h - 0.03, a[1]], [b[0], h - 0.03, b[1]], 0.021, post, parent, 6);
    bar([a[0], 0.08, a[1]], [b[0], 0.08, b[1]], 0.01, post, parent, 4);
    const fab = new THREE.Mesh(new THREE.PlaneGeometry(L, h - 0.05), chainMat());
    fab.position.set((a[0] + b[0]) / 2, (h - 0.05) / 2 + 0.03, (a[1] + b[1]) / 2);
    fab.rotation.y = -Math.atan2(uz, ux);
    const uv = fab.geometry.attributes.uv;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * L / 0.2, uv.getY(i) * (h - 0.05) / 0.2);
    parent.add(fab);
    if (barbed) for (let s = 1; s <= 3; s++) {
      const off = s * 0.13;
      bar([a[0] - uz * off, h + off, a[1] + ux * off], [b[0] - uz * off, h + off, b[1] + ux * off], 0.006, post, parent, 3);
    }
  }
  // a 53 ft dry van trailer, nose at -z, doors at +z, body 16.15 x 2.6 x 4.1 m
  function trailer(parent, x, z, rotY, c, r) {
    const g = grp(parent); g.position.set(x, 0, z); g.rotation.y = rotY || 0;
    const body = paint(c, 0.45, 0.2), L = 16.15, W = 2.59;
    tbox(W, 2.85, L, body, 0, 1.2, 0, g, 0, 0.04);
    for (let k = -L / 2 + 0.4; k < L / 2; k += 0.62) {           // the side posts
      cbox(0.02, 2.8, 0.06, body, W / 2 + 0.01, 2.62, k, g); cbox(0.02, 2.8, 0.06, body, -W / 2 - 0.01, 2.62, k, g);
    }
    cbox(W + 0.04, 0.12, L, galv(), 0, 1.2, 0, g);                         // bottom rail
    cbox(W + 0.04, 0.08, L, galv(), 0, 4.03, 0, g);                        // top rail
    cbox(W - 0.1, 0.18, L - 2, darkSteel(), 0, 1.02, 0, g);                // crossmembers
    // tandem axles at the rear, landing gear forward
    for (const az of [L / 2 - 2.2, L / 2 - 3.45]) for (const s of [-1, 1]) {
      const t = hcyl(0.5, 0.56, rubber(), s * 0.82, 0.5, az, 'x', 20, g);
      hcyl(0.28, 0.58, galv(), s * 0.82, 0.5, az, 'x', 14, g);
    }
    cbox(W - 0.2, 0.25, 4.2, darkSteel(), 0, 0.95, L / 2 - 2.8, g);
    for (const s of [-1, 1]) { cbox(0.1, 1.0, 0.1, galv(), s * 0.8, 0.55, -L / 2 + 3.6, g); cbox(0.3, 0.05, 0.3, galv(), s * 0.8, 0.04, -L / 2 + 3.6, g); }
    cbox(W, 0.3, 0.1, std('bumper', { color: 0x222222, metalness: 0.4, roughness: 0.5 }), 0, 0.95, L / 2 + 0.1, g);
    for (const s of [-1, 1]) cbox(0.08, 0.08, 0.02, lamp(0xff2a10, 1.2), s * 1.0, 1.0, L / 2 + 0.16, g);
    return g;
  }

  /* ======================================================================================
   * SHIPPING CONTAINER. 40 ft ISO dry box, 12.192 x 2.591 x 2.438 m (high cube 2.896).
   * Length runs along z with the cargo doors on +z, the end a reader recognises.
   * ==================================================================================== */
  const CONTAINER_COLOURS = [0x2a6e9c, 0xa63d29, 0x3a6b48, 0x8c8f91, 0xd2652a, 0xb23a2e, 0x34508a, 0xd9d4c7, 0x82492f, 0x4a8090];
  /* PROFILED SHEET. A pressed steel profile, given as [u, depth] points, swept straight along y.
   * Every facet gets its own vertex columns, so each bend is a crisp crease that catches a line of
   * light, while along the sweep the vertices are shared, so a dent (dent(u, y) metres, + = out)
   * shades as a smooth hollow, not as facets. Faces +z, u along x, y from 0 to h. UV 0..1 over
   * the sheet, so one canvas paints the whole wall. */
  function trapProfile(len, pitch, depth, outer, slope, chamf) {
    const n = Math.max(1, Math.round(len / pitch)), p = len / n, raw = [];
    const o = outer * p, s = slope * p, inner = p - o - 2 * s;
    for (let i = 0; i < n; i++) {
      const x0 = -len / 2 + i * p;
      raw.push([x0, 0], [x0 + o, 0], [x0 + o + s, -depth], [x0 + o + s + inner, -depth]);
    }
    raw.push([len / 2, 0]);
    if (!chamf) return raw;
    const out = [raw[0]];                               // each bend becomes a short chamfer facet
    for (let i = 1; i < raw.length - 1; i++) {
      const a = raw[i - 1], b = raw[i], c = raw[i + 1];
      const la = Math.hypot(b[0] - a[0], b[1] - a[1]), lc = Math.hypot(c[0] - b[0], c[1] - b[1]);
      const k1 = Math.min(chamf, la / 3) / la, k2 = Math.min(chamf, lc / 3) / lc;
      out.push([b[0] + (a[0] - b[0]) * k1, b[1] + (a[1] - b[1]) * k1], [b[0] + (c[0] - b[0]) * k2, b[1] + (c[1] - b[1]) * k2]);
    }
    out.push(raw[raw.length - 1]);
    return out;
  }
  function profileSheet(prof, h, rows, dent) {
    const P = [], U = [], I = [], len = prof[prof.length - 1][0] - prof[0][0], u0 = prof[0][0];
    for (let s = 0; s < prof.length - 1; s++) {
      const a = prof[s], b = prof[s + 1], base = P.length / 3;
      for (let j = 0; j <= rows; j++) {
        const y = h * j / rows;
        for (const q of [a, b]) { P.push(q[0], y, q[1] + (dent ? dent(q[0], y) : 0)); U.push((q[0] - u0) / len, y / h); }
      }
      for (let j = 0; j < rows; j++) { const i0 = base + j * 2; I.push(i0, i0 + 1, i0 + 3, i0, i0 + 3, i0 + 2); }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
    g.setIndex(I); g.computeVertexNormals();
    return g;
  }
  // seeded dents: a few soft hollows, more of them low where forklifts and chains hit, and a faint
  // oil-canning wave over the whole sheet
  function dentField(r, len, h, k, n) {
    const D = [];
    for (let i = 0; i < n; i++) {
      const low = r() < 0.65;
      D.push([rr(r, -len / 2 + 0.3, len / 2 - 0.3), low ? rr(r, 0.1, 0.8) : rr(r, 0.4, h - 0.3), rr(r, 0.12, 0.55), rr(r, 0.1, 0.35), rr(r, 0.004, 0.018) * k]);
    }
    const ph = r() * 6;
    return (u, y) => {
      let z = 0.0022 * k * Math.sin(u * 2.1 + ph) * Math.sin(y * 2.6 + ph * 0.7);
      for (const d of D) { const a = (u - d[0]) / d[2], b = (y - d[1]) / d[3]; z -= d[4] * Math.exp(-(a * a + b * b)); }
      return z;
    };
  }
  // A plate with an oval or rounded hole, t thick, in the xy plane, extruded toward +z.
  function holedPlate(w, h, t, hw, hh) {
    const sh = new THREE.Shape();
    sh.moveTo(-w / 2, -h / 2); sh.lineTo(w / 2, -h / 2); sh.lineTo(w / 2, h / 2); sh.lineTo(-w / 2, h / 2); sh.lineTo(-w / 2, -h / 2);
    if (hw) { const hp = new THREE.Path(); hp.absellipse(0, 0, hw / 2, hh / 2, 0, TAU, true); sh.holes.push(hp); }
    return new THREE.ExtrudeGeometry(sh, { depth: t, bevelEnabled: true, bevelThickness: 0.003, bevelSize: 0.003, bevelSegments: 1, curveSegments: 18 });
  }
  /* ISO 1161 CORNER CASTING, 178 x 162 x 118 mm: a hollow steel box, an oval aperture in its
   * side, end and top (or bottom) faces, so the dark inside shows through with a real wall. */
  function cornerCasting(parent, mat, x, y0, z, sx, sz, top) {
    const g = grp(parent); g.position.set(x, y0 + 0.059, z);
    const X = 0.162, Y = 0.118, Z = 0.178, t = 0.017;
    const face = (geo, rx, ry, px, py, pz) => { const m = new THREE.Mesh(geo, mat); m.rotation.set(rx, ry, 0); m.position.set(px, py, pz); g.add(m); };
    // side (normal sx) and end (normal sz) faces: plates extruded inward from the outer surface
    face(holedPlate(Z, Y, t, 0.078, 0.052), 0, sx > 0 ? -Math.PI / 2 : Math.PI / 2, sx * X / 2, 0, 0);
    face(holedPlate(Z, Y, t), 0, sx > 0 ? Math.PI / 2 : -Math.PI / 2, -sx * X / 2, 0, 0);
    face(holedPlate(X, Y, t, 0.068, 0.05), 0, sz > 0 ? Math.PI : 0, 0, 0, sz * Z / 2);
    face(holedPlate(X, Y, t), 0, sz > 0 ? 0 : Math.PI, 0, 0, -sz * Z / 2);
    face(holedPlate(X, Z, t, 0.0635, 0.124), top ? Math.PI / 2 : -Math.PI / 2, 0, 0, top ? Y / 2 : -Y / 2, 0);
    face(holedPlate(X, Z, t), top ? -Math.PI / 2 : Math.PI / 2, 0, 0, top ? -Y / 2 : Y / 2, 0);
    cbox(X - 2 * t, Y - 2 * t, Z - 2 * t, std('castCavity', { color: 0x0b0a09, roughness: 1 }), 0, 0, 0, g);
    return g;
  }
  const RUSTC = ['#3e1f10', '#5a2c15', '#74391b', '#8c4620', '#a65a2b', '#6b3a22'];
  function rustBlot(x, r, cx, cy, rad, k) {        // a rust bloom: dark pits under an orange crust
    const n = Math.ceil(14 * (k || 1));
    for (let i = 0; i < n; i++) {
      const a = r() * TAU, d = rad * Math.sqrt(r()), s = rad * (0.12 + r() * 0.4);
      x.globalAlpha = 0.45 + r() * 0.5; x.fillStyle = pick(r, RUSTC);
      x.beginPath(); x.ellipse(cx + Math.cos(a) * d, cy + Math.sin(a) * d * 0.75, s, s * (0.45 + r() * 0.55), r() * 3, 0, TAU); x.fill();
    }
    x.globalAlpha = 1;
  }
  function rustStreak(x, r, cx, y0, len, wd, a) {   // run-off: a thin tapering tear of rust down the paint
    let px = cx;
    for (let t = 0; t < 1; t += 0.05) {
      px += (r() - 0.5) * wd * 0.35;
      x.globalAlpha = a * (1 - t) * (0.7 + r() * 0.3); x.fillStyle = t < 0.15 ? '#5a2c15' : '#7a3f1e';
      x.fillRect(px - wd * (1 - t * 0.7) / 2, y0 + len * t, wd * (1 - t * 0.7), len * 0.06);
    }
    x.globalAlpha = 1;
  }
  function chip(x, r, cx, cy, s, c) {               // a paint chip to bare steel: primer rim, rust core
    x.fillStyle = rgb(c, 1.25); x.globalAlpha = 0.7;
    x.beginPath(); for (let i = 0; i < 7; i++) { const a = i * TAU / 7, q = s * (0.7 + r() * 0.6); x.lineTo(cx + Math.cos(a) * q * 1.15, cy + Math.sin(a) * q * 1.15); } x.fill();
    x.globalAlpha = 1; x.fillStyle = pick(r, RUSTC);
    x.beginPath(); for (let i = 0; i < 7; i++) { const a = i * TAU / 7, q = s * (0.6 + r() * 0.6); x.lineTo(cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill();
  }
  // the common ground of every painted container surface: bleach, mottle, touch-up patches
  function paintBase(x, w, h, r, c, ppm, patches) {
    x.fillStyle = rgb(c, 1); x.fillRect(0, 0, w, h);
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, 'rgba(255,240,225,0.12)'); g.addColorStop(0.5, 'rgba(255,240,225,0.02)'); g.addColorStop(1, 'rgba(30,20,10,0.12)');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 40; i++) {
      const cx = r() * w, cy = r() * h, rad = (0.3 + r() * 1.2) * ppm, rg = x.createRadialGradient(cx, cy, 0, cx, cy, rad);
      const lt = r() < 0.5; rg.addColorStop(0, lt ? 'rgba(255,250,240,0.07)' : 'rgba(20,10,5,0.08)'); rg.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = rg; x.fillRect(cx - rad, cy - rad, rad * 2, rad * 2);
    }
    for (let i = 0; i < patches; i++) {          // touch-up paint: a near match, rolled on in a block
      const pw = rr(r, 0.25, 1.4) * ppm, ph = rr(r, 0.2, 0.9) * ppm, px = r() * (w - pw), py = r() * (h - ph);
      x.fillStyle = rgb(c, rr(r, 0.82, 1.12)); x.globalAlpha = 0.9;
      x.beginPath(); x.moveTo(px, py);
      for (let t = 0; t <= 1; t += 0.1) x.lineTo(px + pw * t, py + (r() - 0.5) * 3);
      for (let t = 0; t <= 1; t += 0.1) x.lineTo(px + pw + (r() - 0.5) * 3, py + ph * t);
      for (let t = 1; t >= 0; t -= 0.1) x.lineTo(px + pw * t, py + ph + (r() - 0.5) * 3);
      x.closePath(); x.fill(); x.globalAlpha = 1;
    }
  }
  function weatherIt(x, w, h, r, c, ppm, rust, opt) {
    const k = rust;
    // run-off streaks from the top rail and from every seam above
    for (let i = 0; i < 70 * k; i++) rustStreak(x, r, r() * w, rr(r, -0.02, 0.15) * ppm, rr(r, 0.2, 1.3) * ppm, rr(r, 0.01, 0.035) * ppm, rr(r, 0.25, 0.7));
    // the bottom 25 cm, where water sits: a broken band of rust bloom
    for (let i = 0; i < 26 * k; i++) {                    // clusters of small blooms, densest at the very bottom
      const cx = r() * w, spread = rr(r, 0.1, 0.6) * ppm;
      for (let j = 0; j < 14; j++) { const t = r(); rustBlot(x, r, cx + (r() - 0.5) * spread, h - t * t * 0.24 * ppm, rr(r, 0.006, 0.03) * ppm, 0.45); }
    }
    // chips, scuffs and scrapes to bare steel
    for (let i = 0; i < 120 * k; i++) chip(x, r, r() * w, r() * h, rr(r, 0.004, 0.018) * ppm, c);
    for (let i = 0; i < 10 * k; i++) {
      const sx = r() * w, sy = (r() < 0.6 ? rr(r, 0.55, 0.95) : r()) * h, sl = rr(r, 0.2, 1.2) * ppm;
      x.strokeStyle = r() < 0.5 ? rgb(c, 1.35) : '#7a4426'; x.lineWidth = rr(r, 1, 2.5); x.globalAlpha = 0.6;
      x.beginPath(); x.moveTo(sx, sy); x.lineTo(sx + sl, sy + (r() - 0.5) * 0.1 * ppm); x.stroke(); x.globalAlpha = 1;
    }
    if (opt && opt.edges) for (const ex of opt.edges) for (let i = 0; i < 26 * k; i++) rustBlot(x, r, ex + (r() - 0.5) * 0.08 * ppm, r() * h, rr(r, 0.01, 0.05) * ppm, 0.5);
    // grime: road dust darkening toward the bottom
    const g = x.createLinearGradient(0, h * 0.55, 0, h); g.addColorStop(0, 'rgba(60,45,30,0)'); g.addColorStop(1, 'rgba(60,45,30,0.22)');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
  }
  const OPERATORS = [['BRAZOS', 'BRZU'], ['PECOS LINE', 'PCLU'], ['LLANO', 'LLNU'], ['NUECES', 'NCSU'], ['SABINE', 'SBNU']];
  K.define('shipping_container', {
    size: [2.44, 2.59, 12.3],
    options: { color: null, highCube: false, doorsOpen: false, rust: 0.5 },
    note: '40 ft ISO dry container: pressed trapezoid corrugation on sides, roof, front and doors, hollow ISO corner castings, four locking bars with cams, keepers and handles, hinges, CSC plate, seeded paint, touch-ups, dents, rust and markings.',
    make(o, r) {
      const root = new THREE.Group();
      const c = o.color != null ? o.color : pick(r, CONTAINER_COLOURS);
      const L = 12.192, W = 2.438, H = o.highCube ? 2.896 : 2.591, rust = Math.max(0, Math.min(1, o.rust));
      const seed = (o.seed | 0) + 1, op = pick(r, OPERATORS), serial = String(100000 + Math.floor(r() * 899999)), check = String(Math.floor(r() * 10));
      const ppmS = 2048 / (L - 0.32);
      const sideTex = (doorLeft) => ctex('ctSide' + hex(c) + '|' + seed + '|' + rust + '|' + H + doorLeft, 2048, 512, (x, w, h) => {
        const rs = K.rng(seed * 31 + (doorLeft ? 7 : 3)), ppm = ppmS;
        paintBase(x, w, h, rs, c, ppm, Math.round(2 + rs() * 4));
        x.fillStyle = 'rgba(232,218,204,0.08)'; x.fillRect(0, 0, w, h);             // chalked by the sun
        const ink = (c === 0xd9d4c7) ? '#24272b' : 'rgba(242,240,232,0.92)';
        strokeText(x, op[0], w * 0.5, h * 0.42, 0.42 * ppm, ink, 1.5);
        const nx = doorLeft ? 0.95 * ppm : w - 0.95 * ppm;
        strokeText(x, op[1] + ' ' + serial + ' ' + check, nx, 0.22 * ppm, 0.095 * ppm, ink, 1.3);
        strokeText(x, o.highCube ? '45G1' : '42G1', nx + (doorLeft ? -0.33 : 0.33) * ppm, 0.4 * ppm, 0.085 * ppm, ink, 1.3);
        weatherIt(x, w, h, rs, c, ppm, rust, { edges: [2, w - 2] });
        speckle(x, w, h, seed + 11, 0.035);
      });
      const roofTex = ctex('ctRoof' + hex(c) + '|' + seed + '|' + rust, 1024, 256, (x, w, h) => {
        const rs = K.rng(seed * 17 + 5), ppm = w / L;
        paintBase(x, w, h, rs, c, ppm, 2);
        x.fillStyle = 'rgba(255,245,230,0.10)'; x.fillRect(0, 0, w, h);          // a roof bakes paler
        for (let i = 0; i < 12 * rust + 2; i++) {          // standing water rust: a soft stain, pitted
          const cx = rs() * w, cy = rs() * h, rad = rr(rs, 0.12, 0.45) * ppm, g = x.createRadialGradient(cx, cy, 0, cx, cy, rad);
          g.addColorStop(0, 'rgba(92,46,22,0.75)'); g.addColorStop(0.6, 'rgba(110,56,28,0.35)'); g.addColorStop(1, 'rgba(110,56,28,0)');
          x.fillStyle = g; x.beginPath(); x.ellipse(cx, cy, rad, rad * rr(rs, 0.5, 0.9), rs() * 3, 0, TAU); x.fill();
          for (let j = 0; j < 30; j++) { const a = rs() * TAU, d = rad * 0.8 * Math.sqrt(rs()); rustBlot(x, rs, cx + Math.cos(a) * d, cy + Math.sin(a) * d, rr(rs, 0.004, 0.02) * ppm, 0.3); }
        }
        for (let i = 0; i < 30; i++) { x.fillStyle = 'rgba(70,55,40,0.10)'; x.beginPath(); x.ellipse(rs() * w, rs() * h, rr(rs, 0.2, 0.8) * ppm, rr(rs, 0.1, 0.4) * ppm, 0, 0, TAU); x.fill(); }
        for (let i = 0; i < 60 * rust; i++) chip(x, rs, rs() * w, rs() * h, rr(rs, 0.005, 0.02) * ppm, c);
        speckle(x, w, h, seed + 3, 0.04);
      });
      const frameTex = ctex('ctFrame' + hex(c) + '|' + rust, 512, 512, (x, w, h) => {
        const rs = K.rng(hex(c).length * 13 + 1), ppm = w;
        paintBase(x, w, h, rs, c, ppm, 0);
        x.fillStyle = 'rgba(0,0,0,0.06)'; x.fillRect(0, 0, w, h);
        for (let i = 0; i < 40 * rust + 4; i++) chip(x, rs, rs() * w, rs() * h, rr(rs, 0.004, 0.016) * ppm, c);
        for (let i = 0; i < 5 * rust; i++) rustBlot(x, rs, rs() * w, rs() * h, rr(rs, 0.02, 0.06) * ppm, 1);
        speckle(x, w, h, 21, 0.04);
      });
      const doorTex = (s) => ctex('ctDoor' + hex(c) + '|' + seed + '|' + rust + '|' + H + s, 512, 1024, (x, w, h) => {
        const rs = K.rng(seed * 43 + s + 2), ppm = w / 1.07;
        paintBase(x, w, h, rs, c, ppm, Math.round(rs() * 2));
        const ink = (c === 0xd9d4c7) ? '#24272b' : 'rgba(242,240,232,0.92)';
        if (s > 0) {                                  // right leaf: the owner code and number, size type
          strokeText(x, op[1], w * 0.5, 0.2 * ppm, 0.1 * ppm, ink, 1.35);
          strokeText(x, serial + ' ' + check, w * 0.5, 0.36 * ppm, 0.1 * ppm, ink, 1.35);
          strokeText(x, o.highCube ? '45G1' : '42G1', w * 0.5, 0.52 * ppm, 0.085 * ppm, ink, 1.35);
        } else {                                      // left leaf: the weight table
          const rows = [['MAX GROSS', '30480 KG'], ['TARE', o.highCube ? '3900 KG' : '3750 KG'], ['NET', o.highCube ? '26580 KG' : '26730 KG'], ['CU CAP', o.highCube ? '76.3 CU.M' : '67.7 CU.M']];
          rows.forEach((rw, i) => { strokeText(x, rw[0], w * 0.3, (0.32 + i * 0.075) * ppm, 0.034 * ppm, ink, 1.2); strokeText(x, rw[1], w * 0.68, (0.32 + i * 0.075) * ppm, 0.034 * ppm, ink, 1.2); });
          strokeText(x, op[0], w * 0.5, 0.15 * ppm, 0.07 * ppm, ink, 1.35);
        }
        weatherIt(x, w, h, rs, c, ppm, rust * 0.9, { edges: [4, w - 4] });
        speckle(x, w, h, seed + s + 19, 0.035);
      });
      const skinS = (dl) => K.mat('cont-corten-paint', { color: 0xffffff, map: sideTex(dl), roughness: 0.42, metalness: 0.0 });
      const roofM = K.mat('cont-corten-paint', { color: 0xffffff, map: roofTex, roughness: 0.6, metalness: 0.04 });
      const frame = K.mat('cont-frame-paint', { color: 0xffffff, map: frameTex, roughness: 0.52, metalness: 0.05 });
      const castM = K.mat('cont-casting-cast-steel-paint', { color: 0xffffff, map: frameTex, roughness: 0.62, metalness: 0.05 });
      const galvM = K.mat('galv-steel', { color: 0xa7aaab, metalness: 0.8, roughness: 0.48 });
      const gasket = K.mat('rubber-gasket', { color: 0x161617, roughness: 0.85 });
      const under = K.mat('cont-underframe-steel', { color: 0x1d1c1b, roughness: 0.8, metalness: 0.2 });
      const fbox = (w, h, d, x, y0, z, parent, m) => tbox(w, h, d, m || frame, x, y0, z, parent || root, 1.0);

      // ---- base frame: castings, bottom side rails (C channel), cross members, front and rear sills
      const cast = (sx, sz, top) => cornerCasting(root, castM, sx * (W / 2 - 0.081), top ? H - 0.118 : 0, sz * (L / 2 - 0.089), sx, sz, top);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) { cast(sx, sz, false); cast(sx, sz, true); }
      const zi = L / 2 - 0.178;
      for (const sx of [-1, 1]) {
        fbox(0.012, 0.16, 2 * zi, sx * (W / 2 - 0.006), 0.012, 0);                  // C channel web
        for (const y of [0.012, 0.158]) fbox(0.05, 0.014, 2 * zi, sx * (W / 2 - 0.03), y, 0);
        // top side rail, a 60 x 100 tube
        fbox(0.06, 0.1, 2 * zi, sx * (W / 2 - 0.032), H - 0.112, 0);
      }
      tbox(W - 0.1, 0.12, L - 0.4, under, 0, 0.03, 0, root);
      for (let z = -L / 2 + 0.5; z < L / 2 - 0.4; z += 0.6) cbox(W - 0.06, 0.12, 0.05, under, 0, 0.09, z, root);
      // front end: posts, rails, corrugated wall
      for (const sx of [-1, 1]) fbox(0.15, H - 0.236, 0.11, sx * (W / 2 - 0.08), 0.118, -L / 2 + 0.06);
      fbox(W - 0.32, 0.16, 0.1, 0, 0.012, -L / 2 + 0.06); fbox(W - 0.32, 0.12, 0.1, 0, H - 0.13, -L / 2 + 0.06);
      {
        const fh = H - 0.31, g = profileSheet(trapProfile(W - 0.3, 0.33, 0.045, 0.33, 0.1, 0.006), fh, 10, dentField(r, W - 0.3, fh, 0.5, 2));
        const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (W - 0.3), uv.getY(i) * fh);
        const m = new THREE.Mesh(g, frame); m.rotation.y = Math.PI; m.position.set(0, 0.172, -L / 2 + 0.04); root.add(m);
      }
      // ---- side walls: 278 mm pitch, 36 mm deep, chamfered bends, dented
      const sh = H - 0.172 - 0.112, sl = 2 * zi + 0.06;
      for (const s of [-1, 1]) {
        const g = profileSheet(trapProfile(sl, 0.278, 0.036, 0.26, 0.24, 0.007), sh, 26, dentField(r, sl, sh, 1, 3 + Math.floor(r() * 4)));
        const m = new THREE.Mesh(g, skinS(s > 0)); m.rotation.y = s * Math.PI / 2; m.position.set(s * (W / 2 - 0.012), 0.172, 0); root.add(m);
      }
      // ---- roof: shallow transverse pressings between the top rails, a little sag and a few dents
      {
        const rw = W - 0.12, g = profileSheet(trapProfile(L - 0.36, 0.23, 0.018, 0.3, 0.22, 0.006), rw, 8, dentField(r, L - 0.36, rw, 0.8, 4));
        g.applyMatrix4(new THREE.Matrix4().set(0, 1, 0, -rw / 2, 0, 0, 1, H - 0.014, 1, 0, 0, 0, 0, 0, 0, 1));
        g.computeVertexNormals();
        root.add(new THREE.Mesh(g, roofM));
        fbox(W - 0.2, 0.012, L - 0.36, 0, H - 0.06, 0, root, under);                  // roof bows show as a shadow
      }
      // ---- rear end: corner posts (open section), header with its plate, sill
      const zr = L / 2, postW = 0.15;
      for (const sx of [-1, 1]) {
        fbox(postW, H - 0.236, 0.035, sx * (W / 2 - postW / 2), 0.118, zr - 0.0175);
        fbox(0.02, H - 0.236, 0.14, sx * (W / 2 - 0.01), 0.118, zr - 0.09);
        fbox(0.02, H - 0.236, 0.1, sx * (W / 2 - postW + 0.01), 0.118, zr - 0.07);
      }
      fbox(W - 0.32, 0.17, 0.06, 0, H - 0.2, zr - 0.03);                              // header
      fbox(W - 0.32, 0.03, 0.12, 0, H - 0.2, zr - 0.06);
      fbox(W - 0.32, 0.12, 0.05, 0, 0.012, zr - 0.025);                               // sill
      fbox(W - 0.32, 0.02, 0.15, 0, 0.11, zr - 0.075);

      // ---- cargo doors
      const zd = zr - 0.085, y0 = 0.135, doorH = H - 0.2 - y0 - 0.008, open = W - 2 * postW, leafW = open / 2 - 0.004;
      const nRib = 5, ribP = (doorH - 0.16) / nRib;
      for (const s of [-1, 1]) {
        const hingeX = s * (W / 2 - postW + 0.004);
        const hinge = grp(root); hinge.position.set(hingeX, y0, zd);
        hinge.rotation.y = o.doorsOpen ? s * 1.8 : 0;
        const leaf = grp(hinge); leaf.position.x = -s * leafW / 2;          // leaf centred, face at z = 0
        const dm = K.mat('cont-corten-paint', { color: 0xffffff, map: doorTex(s), roughness: 0.55, metalness: 0.04 });
        // pressed panel with horizontal ribs: profile along y
        const pg = profileSheet(trapProfile(doorH - 0.12, ribP, 0.03, 0.42, 0.12, 0.006), leafW - 0.1, 4, dentField(r, doorH, leafW, 0.5, 1));
        pg.applyMatrix4(new THREE.Matrix4().set(0, -1, 0, (leafW - 0.1) / 2, 1, 0, 0, doorH / 2, 0, 0, 1, 0, 0, 0, 0, 1));
        const puv = pg.attributes.uv, pp = pg.attributes.position;
        for (let i = 0; i < puv.count; i++) puv.setXY(i, (pp.getX(i) + leafW / 2) / leafW, pp.getY(i) / doorH);
        leaf.add(new THREE.Mesh(pg, dm));
        // leaf frame: a rectangular tube all round, closing stile a little deeper
        const lf = (w, h, d, x, yb, z) => tbox(w, h, d, dm, x, yb, z, leaf, 1.07);
        lf(leafW, 0.07, 0.06, 0, 0, -0.01); lf(leafW, 0.07, 0.06, 0, doorH - 0.07, -0.01);
        lf(0.06, doorH - 0.14, 0.06, s * (leafW / 2 - 0.03), 0.07, -0.01);
        lf(0.05, doorH - 0.14, 0.07, -s * (leafW / 2 - 0.025), 0.07, -0.005);
        for (const m of leaf.children) if (m.geometry && m.geometry.attributes.uv && m !== leaf.children[0]) {
          const uv = m.geometry.attributes.uv, p = m.geometry.attributes.position;
          for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + m.position.x + leafW / 2) / leafW, (p.getY(i) + m.position.y) / doorH);
        }
        // the J seal: a black line round the leaf and at the centre meeting
        cbox(0.016, doorH, 0.03, gasket, -s * (leafW / 2 + 0.002), doorH / 2, -0.02, leaf);
        cbox(leafW, 0.014, 0.03, gasket, 0, doorH + 0.004, -0.02, leaf);
        cbox(0.014, doorH, 0.03, gasket, s * (leafW / 2 + 0.004), doorH / 2, -0.02, leaf);
        // hinges: welded blades on the leaf, knuckles and pins on the post
        for (const hy of [0.22, 0.8, doorH - 0.8, doorH - 0.22]) {
          cbox(0.17, 0.055, 0.022, castM, s * (leafW / 2 - 0.055), hy, 0.045, leaf);
          const kn = new THREE.Mesh(new THREE.CylinderGeometry(0.024, 0.024, 0.075, 12), galvM); kn.position.set(s * (leafW / 2 + 0.01), hy, 0.045); leaf.add(kn);
          const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.105, 8), galvM); pin.position.copy(kn.position); leaf.add(pin);
          cbox(0.06, 0.07, 0.04, frame, s * (leafW / 2 + 0.035), hy, 0.03, leaf);
        }
        // four locking bars per door pair: two per leaf, on guides, cams top and bottom, a handle each
        const barZ = 0.058;
        for (const bu of [0.26, leafW - 0.2]) {
          const bx = s * (leafW / 2 - bu);
          bar([bx, -0.075, barZ], [bx, doorH + 0.075, barZ], 0.0135, galvM, leaf, 12);
          for (const gy of [0.36, doorH * 0.52, doorH - 0.36]) {                 // guide brackets
            cbox(0.075, 0.045, 0.008, galvM, bx, gy, barZ + 0.02, leaf);
            for (const e of [-1, 1]) cbox(0.008, 0.045, 0.05, galvM, bx + e * 0.034, gy, barZ - 0.005, leaf);
            cbox(0.035, 0.012, 0.012, galvM, bx, gy + 0.03, barZ, leaf);          // collar stop
          }
          for (const e of [-1, 1]) {                                                // cams and keepers
            const cy = e < 0 ? -0.06 : doorH + 0.06;
            const cam = cbox(0.06, 0.032, 0.026, galvM, bx + 0.018, cy, barZ, leaf); cam.rotation.y = 0.25;
            cbox(0.09, 0.05, 0.008, castM, bx, cy, barZ - 0.032, leaf);
            for (const k of [-1, 1]) cbox(0.012, 0.05, 0.07, castM, bx + k * 0.045, cy, barZ, leaf);
            cbox(0.09, 0.012, 0.07, castM, bx, cy + e * 0.025, barZ, leaf);
          }
          // handle hub at 1.1 m, a pressed handle swung flat toward the hinge, held in its retainer
          const inner = bu > 0.5, hy = (inner ? 1.22 : 1.02) - y0;
          const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.026, 0.026, 0.09, 12), galvM); hub.position.set(bx, hy, barZ); leaf.add(hub);
          const hd = inner ? s : -s, hl = 0.3;                                      // inner swings to the hinge, outer to the seam
          cbox(hl, 0.032, 0.012, galvM, bx + hd * hl / 2, hy, barZ + 0.032, leaf);
          cbox(0.06, 0.028, 0.03, galvM, bx + hd * hl, hy, barZ + 0.022, leaf);     // grip end
          cbox(0.05, 0.075, 0.012, castM, bx + hd * (hl + 0.02), hy, barZ - 0.02, leaf);  // retainer plate
          cbox(0.02, 0.04, 0.05, galvM, bx + hd * (hl + 0.045), hy + 0.035, barZ + 0.005, leaf); // catch
          const seal = new THREE.Mesh(new THREE.TorusGeometry(0.012, 0.003, 4, 10), galvM); seal.position.set(bx + hd * (hl - 0.03), hy - 0.03, barZ + 0.035); leaf.add(seal);
        }
        if (s < 0) {                                                                // CSC and customs plates
          const plate = K.mat('csc-plate-stainless', { color: 0xc9c9c2, metalness: 0.75, roughness: 0.38 });
          const plateInk = K.mat('csc-plate-stamped-steel', { color: 0x4a4a46, metalness: 0.6, roughness: 0.5 });
          const px = 0.12, py = 1.45 - y0;
          cbox(0.26, 0.15, 0.004, plate, px, py, 0.003, leaf);
          for (let i = 0; i < 6; i++) cbox(0.2 - (i % 3) * 0.04, 0.007, 0.002, plateInk, px - 0.01, py + 0.05 - i * 0.018, 0.0055, leaf);
          for (const e of [[-1, -1], [-1, 1], [1, -1], [1, 1]]) {
            const rv = new THREE.Mesh(new THREE.SphereGeometry(0.006, 8, 4, 0, TAU, 0, Math.PI / 2), plate);
            rv.rotation.x = Math.PI / 2; rv.position.set(px + e[0] * 0.115, py + e[1] * 0.06, 0.005); leaf.add(rv);
          }
          cbox(0.16, 0.08, 0.004, plate, px + 0.02, py - 0.14, 0.003, leaf);
          for (let i = 0; i < 3; i++) cbox(0.12, 0.006, 0.002, plateInk, px + 0.02, py - 0.12 - i * 0.017, 0.0055, leaf);
        }
      }
      if (o.doorsOpen) tbox(W - 0.32, H - 0.4, 0.02, hole(), 0, 0.2, zr - 0.4, root);
      return bake(root);
    },
  });

  /* ======================================================================================
   * GENSET. A containerised 2 to 3 MW diesel generator: a sound attenuated enclosure on a
   * double wall belly tank, radiator discharge louvres on +x, intake louvres and personnel doors
   * down both long sides, a residential silencer and a stack with a rain cap on the roof.
   * ==================================================================================== */
  const GENSET_COLOURS = [0xe8e6df, 0xdcd9d0, 0xc8ccce, 0xe0d6bd, 0xd4a82a, 0xb9bdbd];
  function buildGenset(o, r) {
    const root = new THREE.Group(), low = o.lod === 'low';
    const col = o.color != null ? o.color : pick(r, GENSET_COLOURS);
    const skin = paint(col, 0.42, 0.28), trim = paint(col === 0xd4a82a ? 0x2a2a2a : col, 0.5, 0.28);
    const tankCol = r() < 0.55 ? col : 0x34373a, tank = paint(tankCol, 0.55, 0.3);
    const L = 12.2, W = 2.9, TK = 1.25, EH = 3.05, pad = o.pad ? 0.2 : 0;
    const bv = (v) => (low ? 0 : v), SG = low ? 12 : 28;
    const y1 = pad + TK, y2 = y1 + EH;
    if (o.pad) tbox(L + 1.4, pad, W + 1.4, concrete(), 0, 0, 0, root, 3);
    // the belly tank, with its welded top lip, fill box, vents and lifting lugs
    tbox(L + 0.2, TK, W + 0.34, tank, 0, pad, 0, root, 0, bv(0.05));
    tbox(L + 0.26, 0.05, W + 0.4, tank, 0, y1 - 0.05, 0, root);
    for (const x of [-L / 2 + 0.4, -L / 2 + 4.2, L / 2 - 4.2, L / 2 - 0.4]) tbox(0.08, TK - 0.15, 0.03, tank, x, pad + 0.05, (W + 0.34) / 2, root);
    tbox(0.6, 0.42, 0.34, tank, -3.6, pad + 0.6, W / 2 + 0.3, root, 0, bv(0.02));        // fill spill box
    tbox(0.64, 0.04, 0.38, tank, -3.6, pad + 1.02, W / 2 + 0.3, root);
    if (!low) {
      cyl(0.09, 0.09, 0.04, chrome(), -2.6, pad + 0.7, W / 2 + 0.19, 16, root).rotation.x = Math.PI / 2;   // level gauge
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) tbox(0.16, 0.2, 0.05, tank, sx * (L / 2 - 0.2), pad + TK - 0.3, sz * (W / 2 + 0.2), root);
    }
    if (!low) for (const sx of [-0.5, 0.35]) {                                         // tank vents to the roof
      const x = sx * L;
      pipe([[x, y1, -W / 2 - 0.1], [x, y2 + 0.5, -W / 2 - 0.1]], 0.035, galv(), root);
      const cap = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 6, 0, TAU, 0, Math.PI / 2), galv());
      cap.position.set(x, y2 + 0.5, -W / 2 - 0.1); root.add(cap);
    }
    // the enclosure, its roof cap with a drip edge, and standing seams every 1.22 m
    tbox(L, EH, W, skin, 0, y1, 0, root, 0, bv(0.035));
    tbox(L + 0.12, 0.09, W + 0.12, trim, 0, y2, 0, root, 0, bv(0.02));
    for (let x = -L / 2 + 0.61; x < L / 2 - 0.2; x += 1.22) for (const s of [-1, 1])
      cbox(0.05, EH - 0.12, 0.028, skin, x, y1 + EH / 2, s * (W / 2 + 0.014), root);
    // each long side: doors and intake louvres (the radiator bay at +x stays blank)
    const doorAt = [-5.0, -2.1, 0.8], louvAt = [-3.55, -0.65, 2.3];
    function door(parent, x, sz) {
      const dw = 0.95, dh = 2.15, y0 = y1 + 0.28, z = sz * (W / 2 + 0.03);
      cbox(dw + 0.1, 0.05, 0.03, trim, x, y0 + dh + 0.02, z, parent);
      cbox(0.05, dh, 0.03, trim, x - dw / 2 - 0.02, y0 + dh / 2, z, parent);
      cbox(0.05, dh, 0.03, trim, x + dw / 2 + 0.02, y0 + dh / 2, z, parent);
      cbox(dw - 0.02, dh - 0.02, 0.02, skin, x, y0 + dh / 2, z - sz * 0.002, parent);
      cbox(dw - 0.02, 0.01, 0.025, hole(), x, y0 + 0.005, z, parent);
      if (!low) {
        for (const hy of [0.25, dh / 2, dh - 0.25]) cyl(0.02, 0.02, 0.14, chrome(), x - dw / 2 + 0.02, y0 + hy - 0.07, z + sz * 0.02, 8, parent);
        cbox(0.05, 0.16, 0.03, chrome(), x + dw / 2 - 0.12, y0 + 1.05, z + sz * 0.025, parent);
        cbox(0.13, 0.03, 0.03, chrome(), x + dw / 2 - 0.17, y0 + 1.0, z + sz * 0.045, parent);
        // an upper vent on the door, and a warning placard
        louvrePanel(parent, x, y0 + dh - 0.45, z + sz * 0.012, 0.6, 0.35, sz, 0x9fa3a5, true);
        cbox(0.24, 0.16, 0.005, std('placard', { color: 0xf1efe8, roughness: 0.6 }), x, y0 + 1.45, z + sz * 0.015, parent);
        cbox(0.24, 0.05, 0.006, std('placardR', { color: 0xc8261e, roughness: 0.6 }), x, y0 + 1.505, z + sz * 0.016, parent);
        cbox(0.22, 0.12, 0.08, std('wallpack', { color: 0x3a3b3c, metalness: 0.4, roughness: 0.5 }), x, y0 + dh + 0.2, z + sz * 0.05, parent);
        cbox(0.18, 0.02, 0.06, lamp(0xfff1d0, 0.6), x, y0 + dh + 0.14, z + sz * 0.06, parent);
      }
    }
    for (const sz of [-1, 1]) {
      doorAt.forEach((x) => door(root, sz > 0 ? x : -x - 0.9, sz));
      louvAt.forEach((x) => louvrePanel(root, sz > 0 ? x : -x - 0.9, y1 + 0.35, sz * (W / 2 + 0.02), 1.3, 2.3, sz, col, low));
    }
    // radiator end, +x: a discharge grille of angled blades over the dark core
    const rx = L / 2 + 0.02;
    cbox(0.04, EH - 0.4, W - 0.4, coilMat(), rx - 0.12, y1 + EH / 2, 0, root);
    const rg = grp(root); rg.position.set(rx, y1 + 0.2, 0); rg.rotation.y = Math.PI / 2;
    louvrePanel(rg, 0, 0, 0, W - 0.3, EH - 0.4, 1, col, low, 0.13);
    // control end, -x: a door and conduit stub ups
    const ce = grp(root); ce.position.set(-L / 2 - 0.02, 0, 0); ce.rotation.y = -Math.PI / 2;
    door(ce, 0, 0);
    if (!low) for (const z of [-0.8, -0.5, 0.9]) pipe([[-L / 2 - 0.12, 0, z], [-L / 2 - 0.12, y1 + 0.4, z]], 0.045, galv(), root);
    cbox(0.3, 0.5, 1.0, trim, -L / 2 - 0.15, y1 + 0.4, -0.65, root);
    // the roof: silencer(s) on saddles, a flex from the engine, the stack and its rain cap
    const two = o.stacks != null ? o.stacks === 2 : r() < 0.5;
    const silM = r() < 0.5 ? std('silBlack', { color: 0x2a2a2a, metalness: 0.5, roughness: 0.55 }) : std('silAlu', { color: 0xbfc2c3, metalness: 0.75, roughness: 0.38 });
    const zs = two ? [-0.62, 0.62] : [0];
    for (const z of zs) {
      const sx = 0.2, sl = 4.4, sr = two ? 0.42 : 0.55, sy = y2 + 0.09 + 0.35 + sr;
      hcyl(sr, sl, silM, sx, sy, z, 'x', SG, root);
      for (const e of [-1, 1]) {
        const cone = new THREE.Mesh(new THREE.CylinderGeometry(sr * 0.35, sr, 0.35, SG), silM);
        cone.rotation.z = -e * Math.PI / 2; cone.position.set(sx + e * (sl / 2 + 0.175), sy, z); root.add(cone);
        if (!low) hcyl(sr + 0.03, 0.05, silM, sx + e * (sl / 2 - 0.1), sy, z, 'x', SG, root);
      }
      for (const e of [-1, 1]) { tbox(0.18, 0.35 + sr * 0.35, sr * 1.4, silM, sx + e * sl * 0.3, y2 + 0.09, z, root); }
      pipe([[sx - sl / 2 - 0.35, sy, z], [sx - sl / 2 - 0.8, sy, z], [sx - sl / 2 - 0.8, y2 + 0.09, z]], sr * 0.34, silM, root, low);
      hcyl(sr * 0.42, 0.25, galv(), sx - sl / 2 - 0.8, y2 + 0.3, z, 'y', 16, root).rotation.set(0, 0, 0);
      const stx = sx + sl / 2 + 0.35, stTop = sy + 2.4;
      pipe([[stx, sy, z], [stx + 0.4, sy, z], [stx + 0.4, stTop, z]], sr * 0.36, silM, root, low);
      // rain cap: a hinged flapper, propped a little open
      const cap = new THREE.Mesh(new THREE.CylinderGeometry(sr * 0.42, sr * 0.42, 0.02, low ? 10 : 20), silM);
      cap.position.set(stx + 0.4 - sr * 0.1, stTop + 0.07, z); cap.rotation.z = 0.35; root.add(cap);
      if (!low) cyl(sr * 0.41, sr * 0.41, 0.04, silM, stx + 0.4, stTop - 0.02, z, 20, root);
    }
    if (!low) for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
      const eye = new THREE.Mesh(new THREE.TorusGeometry(0.06, 0.018, 6, 12), galv());
      eye.position.set(sx * (L / 2 - 0.3), y2 + 0.15, sz * (W / 2 - 0.2)); root.add(eye);
    }
    return root;
  }
  /* A louvre panel: a frame of width w and height h standing on (x, y0) at face z, facing sz.
   * Real angled blades over a dark plenum at high detail; a textured plate at low detail. */
  function louvrePanel(parent, x, y0, z, w, h, sz, col, low, pitch) {
    const fr = paint(col, 0.45, 0.3);
    const g = grp(parent); g.position.set(x, y0, z); if (sz < 0) g.rotation.y = Math.PI;
    cbox(w + 0.08, 0.05, 0.05, fr, 0, h + 0.025, 0.02, g); cbox(w + 0.08, 0.05, 0.05, fr, 0, -0.025, 0.02, g);
    cbox(0.05, h, 0.05, fr, -w / 2 - 0.015, h / 2, 0.02, g); cbox(0.05, h, 0.05, fr, w / 2 + 0.015, h / 2, 0.02, g);
    if (low) {
      const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), louvreMat(col));
      const uv = p.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / 0.5, uv.getY(i) * h / 0.5);
      p.position.set(0, h / 2, 0.012); g.add(p);
      return g;
    }
    cbox(w, h, 0.01, hole(), 0, h / 2, -0.04, g);
    const p = pitch || 0.1, n = Math.floor(h / p);
    for (let i = 0; i < n; i++) cbox(w, p * 1.25, 0.008, fr, 0, (i + 0.5) * (h / n), 0.0, g, [0.72, 0, 0]);
    if (w > 1.0) cbox(0.03, h, 0.05, fr, 0, h / 2, 0.0, g);
    return g;
  }
  K.define('genset', {
    size: [13.6, 8.05, 4.3],
    options: { color: null, stacks: null, pad: true, lod: 'high' },
    note: 'Containerised 2 to 3 MW diesel genset: 12.2 m sound attenuated enclosure on a belly tank, radiator louvres on +x, personnel doors and intake louvres on both sides, roof silencer and stack. lod:"low" for a yard of them.',
    make(o, r) { return bake(buildGenset(o, r)); },
  });

  /* ======================================================================================
   * CHILLER. An air cooled screw chiller, 11 x 2.3 x 2.5 m: V coils under two rows of fans,
   * a louvred compressor section, a control panel on the -x end, all on a channel base.
   * ==================================================================================== */
  function buildChiller(o, r, low) {
    const root = new THREE.Group();
    const col = o.color != null ? o.color : pick(r, [0xc9c4b5, 0xbfc3c4, 0xd6d3c8, 0xa9b0b3]);
    const n = o.fans || 6, L = n * 1.9 + 0.7, W = 2.26, H = 2.5, cy = 1.25, bayW = (L - 0.7) / n, x0 = -L / 2 + 0.35;
    const skin = K.mat('chiller-cabinet-paint', { color: col, roughness: 0.46, metalness: 0.05 });
    const deckM = K.mat('chiller-deck-panel-paint', { color: col, roughness: 0.5, metalness: 0.05 });
    const frame = K.mat('chiller-base-frame-steel-paint', { color: 0x2a2c2e, roughness: 0.62, metalness: 0.2 });
    const galvM = K.mat('galv-steel', { color: 0xa9adb0, metalness: 0.82, roughness: 0.44 });
    const copper = K.mat('coil-return-bend-copper', { color: 0xb06a42, metalness: 0.9, roughness: 0.38 });
    // rough and non metallic on purpose: seen edge on, a fin pack shows fin after fin, never a mirror of the sky,
    // and a smooth metal fin at grazing incidence returns only the environment (a navy slab, first render)
    const finM = K.mat('coil-fin-alu', { color: 0xe6dccb, metalness: 0.0, roughness: 0.85, side: THREE.DoubleSide });
    const foam = K.mat('pipe-insulation-rubber-foam', { color: 0x151617, roughness: 0.92 });
    const dark = hole();
    // dust and streaks that a louvre bank collects; tile 0.5 m
    const dustTex = ctex('chDust' + hex(col), 256, 256, (x, w, h) => {
      const rs = K.rng(91);
      x.fillStyle = rgb(col, 1); x.fillRect(0, 0, w, h);
      for (let i = 0; i < 60; i++) { x.globalAlpha = rr(rs, 0.04, 0.14); x.fillStyle = rs() < 0.7 ? '#5d554a' : '#2e2b28';
        const sx = rs() * w, sl = rr(rs, 0.2, 1) * h; x.fillRect(sx, rs() * h * 0.3, rr(rs, 1, 4), sl); }
      for (let i = 0; i < 25; i++) { x.globalAlpha = rr(rs, 0.04, 0.1); x.fillStyle = '#6a604f'; x.beginPath(); x.ellipse(rs() * w, rs() * h, rr(rs, 8, 40), rr(rs, 4, 18), 0, 0, TAU); x.fill(); }
      x.globalAlpha = 1; speckle(x, w, h, 17, 0.06);
    });
    const louvM = K.mat('chiller-louvre-blade-paint', { color: 0xffffff, map: dustTex, roughness: 0.55, metalness: 0.05 });
    const louvF = K.mat('chiller-louvre-frame-paint', { color: 0xffffff, map: dustTex, roughness: 0.5, metalness: 0.05 });
    // the coil core seen between fins: rows of copper tubes through dark fin pack, tile 0.1016 m (4 rows)
    const coreTex = ctex('chCore', 128, 128, (x, w, h) => {
      x.fillStyle = '#3c4143'; x.fillRect(0, 0, w, h);
      for (let j = 0; j < 4; j++) {
        const y = (j + 0.5) * h / 4, g = x.createLinearGradient(0, y - 7, 0, y + 7);
        g.addColorStop(0, 'rgba(60,40,28,0)'); g.addColorStop(0.4, 'rgba(110,70,46,0.6)'); g.addColorStop(0.5, 'rgba(150,104,74,0.7)'); g.addColorStop(0.62, 'rgba(70,44,30,0.5)'); g.addColorStop(1, 'rgba(40,25,18,0)');
        x.fillStyle = g; x.fillRect(0, y - 5, w, 10);
      }
      for (let i = 0; i < w; i += 3) { x.fillStyle = 'rgba(150,158,160,0.25)'; x.fillRect(i, 0, 1, h); }
    });
    const coreM = K.mat('coil-core-copper-fin', { color: 0xffffff, map: coreTex, roughness: 0.7, metalness: 0.15 });
    const bolts = [];                                            // [object, local position, local normal]
    const bolt = (obj, x, y, z, nx, ny, nz) => bolts.push([obj, new V3(x, y, z), new V3(nx, ny, nz)]);

    // ---- channel base: C-section rails, cross members, lifting holes
    for (const s of [-1, 1]) {
      const z = s * (W / 2 - 0.006);
      tbox(L, 0.2, 0.012, frame, 0, 0, z, root);
      for (const y of [0, 0.188]) tbox(L, 0.012, 0.075, frame, 0, y, s * (W / 2 - 0.0375), root);
      for (let k = 0; k < 4; k++) {
        const lx = -L / 2 + 0.6 + k * (L - 1.2) / 3, lh = new THREE.Mesh(new THREE.CircleGeometry(0.035, 16), dark);
        lh.scale.set(1.8, 1, 1); lh.position.set(lx, 0.1, s * (W / 2 + 0.001)); lh.rotation.y = s < 0 ? Math.PI : 0; root.add(lh);
      }
      for (let x = -L / 2 + 0.2; x < L / 2; x += 0.5) bolt(root, x, 0.194, s * (W / 2 - 0.04), 0, 1, 0);
    }
    for (let x = -L / 2 + 0.3; x < L / 2; x += 1.2) tbox(0.08, 0.16, W - 0.1, frame, x, 0.02, 0, root);
    tbox(L - 0.1, 0.02, W - 0.1, frame, 0, 0.18, 0, root);

    // ---- lower section: compressors behind a bank of real louvre blades, one panel per bay
    tbox(L - 0.1, cy - 0.25, W - 0.3, dark, 0, 0.2, 0, root);
    for (const x of [-L / 2 + 2.6, -L / 2 + 4.2, L / 2 - 3.6]) {
      hcyl(0.26, 0.9, K.mat('screw-compressor-cast-iron-paint', { color: 0x44545e, metalness: 0.3, roughness: 0.55 }), x, 0.68, W / 2 - 0.45, 'x', 18, root);
      cyl(0.04, 0.04, 0.5, copper, x + 0.3, 0.8, W / 2 - 0.4, 10, root);
    }
    hcyl(0.3, L * 0.55, foam, -L * 0.05, 0.62, W / 2 - 0.95, 'x', 20, root);       // insulated evaporator
    for (const s of [-1, 1]) {
      for (let i = 0; i < n; i++) {
        const bx = x0 + (i + 0.5) * bayW, pw = bayW - 0.07, ph = cy - 0.32, py = 0.24, z = s * (W / 2 - 0.02);
        const g = grp(root); g.position.set(bx, py, z); if (s < 0) g.rotation.y = Math.PI;
        tbox(pw + 0.06, 0.04, 0.04, louvF, 0, ph, 0, g, 0.5); tbox(pw + 0.06, 0.04, 0.04, louvF, 0, -0.04, 0, g, 0.5);
        tbox(0.04, ph, 0.04, louvF, -pw / 2 - 0.01, 0, 0, g, 0.5); tbox(0.04, ph, 0.04, louvF, pw / 2 + 0.01, 0, 0, g, 0.5);
        const nb = Math.floor(ph / 0.072);
        for (let k = 0; k < nb; k++) {
          const m = tbox(pw, 0.085, 0.005, louvM, 0, (k + 0.5) * ph / nb - 0.0425, -0.005, g, 0.5);
          m.rotation.x = 0.78;
        }
        tbox(0.03, ph, 0.03, louvF, 0, 0, -0.015, g, 0.5);                       // the mid stiffener
        for (const e of [-1, 1]) for (const yy of [0.06, ph / 2, ph - 0.06]) bolt(g, e * (pw / 2 + 0.01), yy, 0.02, 0, 0, 1);
      }
    }
    // posts at every bay line, the lower belt rail
    for (let i = 0; i <= n; i++) for (const s of [-1, 1]) {
      const x = x0 + i * bayW;
      tbox(0.07, H - 0.28, 0.07, skin, x, 0.2, s * (W / 2 - 0.035), root);
      for (let y = 0.35; y < cy; y += 0.3) bolt(root, x, y, s * W / 2, 0, 0, s);
    }
    for (const sx of [-1, 1]) for (const s of [-1, 1]) tbox(0.09, H - 0.28, 0.09, skin, sx * (L / 2 - 0.045), 0.2, s * (W / 2 - 0.045), root);
    for (const s of [-1, 1]) {
      tbox(L, 0.1, 0.09, skin, 0, cy - 0.06, s * (W / 2 - 0.045), root);
      for (let x = -L / 2 + 0.15; x < L / 2; x += 0.3) bolt(root, x, cy - 0.01, s * W / 2, 0, 0, s);
    }

    // ---- V coils: a recessed fin pack between the bay posts, tilted out at the top
    const tilt = 0.18, coilH = H - cy - 0.1, cl = coilH / Math.cos(tilt), pitch = 0.016, fd = 0.055, rec = 0.025;
    const bends = [], P = [], Nn = [], U = [];
    const quad = (a, b, c, d, nx) => {
      P.push(...a, ...b, ...c, ...a, ...c, ...d);
      for (let i = 0; i < 6; i++) Nn.push(nx, 0, 0);
      U.push(0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1);
    };
    for (const s of [-1, 1]) {
      const gs = grp(root); gs.position.set(0, cy + 0.02, s * (W / 2 - 0.125)); if (s < 0) gs.rotation.y = Math.PI;
      const gt = grp(gs); gt.rotation.x = tilt;
      const finStart = P.length;
      for (let i = 0; i < n; i++) {
        const bx = x0 + (i + 0.5) * bayW, fw = bayW - 0.08;
        for (let xf = bx - fw / 2 + pitch / 2; xf < bx + fw / 2; xf += pitch) {
          const xj = xf + (r() - 0.5) * 0.003;
          quad([xj, 0.03, -rec], [xj, 0.03, -rec - fd], [xj, cl - 0.03, -rec - fd], [xj, cl - 0.03, -rec], 1);
        }
        const core = new THREE.Mesh(new THREE.PlaneGeometry(fw, cl - 0.06), coreM);
        const uv = core.geometry.attributes.uv; for (let k = 0; k < uv.count; k++) uv.setXY(k, uv.getX(k) * fw / 0.1016, uv.getY(k) * (cl - 0.06) / 0.1016);
        core.position.set(bx, cl / 2, -rec - fd - 0.002); gt.add(core);
        // the coil's galvanised casing: top and bottom channels, side plates at the bay lines
        tbox(fw + 0.02, 0.035, fd + rec, galvM, bx, 0, -(fd + rec) / 2, gt);
        tbox(fw + 0.02, 0.035, fd + rec, galvM, bx, cl - 0.035, -(fd + rec) / 2, gt);
        // a dent or two of flattened fins, and a dark streak of dirt drawn in at the bottom
      }
      // bay posts in front of the coil, bolted
      for (let i = 0; i <= n; i++) {
        const x = x0 + i * bayW;
        tbox(0.075, cl, 0.05, skin, x, 0, 0.0, gt);
        for (let y = 0.15; y < cl - 0.05; y += 0.25) bolt(gt, x, y, 0.025, 0, 0, 1);
      }
      // tube sheets and return bends at both ends, headers at the +x end
      for (const e of [-1, 1]) {
        const xe = e * (L / 2 - 0.35);
        tbox(0.006, cl, fd + rec + 0.02, galvM, xe + e * 0.003, 0, -(fd + rec) / 2, gt);
        for (let c = 0; c < 3; c++) {
          const z = -rec - 0.01 - c * 0.019, off = (c % 2) * 0.0127 + (e > 0 ? 0.0254 : 0);
          for (let y = 0.05 + off; y < cl - 0.07; y += 0.0508) bends.push([gt, xe + e * 0.006, y + 0.0127, z, e]);
        }
        if (e > 0) {
          for (const hz of [-0.02, -0.07]) {
            const hp = new THREE.Mesh(new THREE.CylinderGeometry(0.024, 0.024, cl - 0.1, 14), copper); hp.position.set(xe + 0.14, cl / 2, hz); gt.add(hp);
            for (let y = 0.1; y < cl - 0.1; y += 0.11) bar([xe + 0.006, y, hz], [xe + 0.14, y + 0.02, hz], 0.0065, copper, gt, 6);
          }
          pipe([[xe + 0.14, 0.05, -0.045], [xe + 0.14, -0.25, -0.045], [xe + 0.25, -0.35, -0.3]], 0.04, foam, gt);
        }
      }
      // hand the fin pack to world coordinates through this side's transform
      gs.updateMatrixWorld(true);
      const M = gt.matrixWorld, nm = new THREE.Matrix3().getNormalMatrix(M), v = new V3();
      for (let i = finStart; i < P.length; i += 3) { v.set(P[i], P[i + 1], P[i + 2]).applyMatrix4(M); P[i] = v.x; P[i + 1] = v.y; P[i + 2] = v.z;
        v.set(Nn[i], Nn[i + 1], Nn[i + 2]).applyMatrix3(nm).normalize(); Nn[i] = v.x; Nn[i + 1] = v.y; Nn[i + 2] = v.z; }
    }
    {
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
      g.setAttribute('normal', new THREE.Float32BufferAttribute(Nn, 3));
      g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
      root.add(new THREE.Mesh(g, finM));
    }
    tbox(L - 0.4, coilH, W - 0.9, dark, 0, cy, 0, root);
    // return bends: half rings of copper standing off each tube sheet
    {
      const tg = new THREE.TorusGeometry(0.0127, 0.0046, 5, 8, Math.PI);
      const im = new THREE.InstancedMesh(tg, copper, bends.length), M = new THREE.Matrix4(), R = new THREE.Matrix4();
      root.updateMatrixWorld(true);
      bends.forEach((b, i) => { R.makeRotationZ(b[4] > 0 ? -Math.PI / 2 : Math.PI / 2); M.makeTranslation(b[1], b[2], b[3]).multiply(R); M.premultiply(b[0].matrixWorld); im.setMatrixAt(i, M); });
      im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere(); im.computeBoundingBox(); im.userData.txBevel = false;
      root.add(im);
    }
    // the +x end is open above the base: a lower end panel and a top rail only
    tbox(0.04, cy - 0.28, W - 0.1, skin, L / 2 - 0.02, 0.2, 0, root);
    tbox(0.04, 0.12, W - 0.1, skin, L / 2 - 0.02, H - 0.2, 0, root);
    tbox(0.04, H - 0.28, W - 0.1, skin, -L / 2 + 0.02, 0.2, 0, root);

    // ---- fan deck: a panel per bay, raised seams, a trim angle, bolts along every joint
    tbox(L, 0.06, W, deckM, 0, H - 0.08, 0, root);
    for (let i = 0; i <= n; i++) {
      const x = x0 + i * bayW;
      tbox(0.045, 0.014, W - 0.02, deckM, x, H - 0.02, 0, root);
      for (let z = -W / 2 + 0.12; z < W / 2 - 0.05; z += 0.22) bolt(root, x, H - 0.006, z, 0, 1, 0);
    }
    tbox(L, 0.014, 0.045, deckM, 0, H - 0.02, 0, root);
    for (let x = -L / 2 + 0.12; x < L / 2; x += 0.24) bolt(root, x, H - 0.006, 0, 0, 1, 0);
    for (const s of [-1, 1]) { tbox(L + 0.02, 0.06, 0.035, deckM, 0, H - 0.07, s * (W / 2 + 0.0175), root); tbox(L + 0.02, 0.012, 0.05, deckM, 0, H - 0.022, s * (W / 2 + 0.01), root); }

    // ---- fans: venturi shroud, sickle blades on a motor spider, wire ring guard; one template, instanced
    const fr = 0.43, fh = 0.265, tpl = new THREE.Group();
    {
      const shroud = K.mat('chiller-fan-shroud-paint', { color: col, roughness: 0.48, metalness: 0.05, side: THREE.DoubleSide });
      const prof = [[fr + 0.012, 0], [fr + 0.012, fh - 0.07], [fr + 0.022, fh - 0.03], [fr + 0.045, fh - 0.006], [fr + 0.075, fh], [fr + 0.082, fh - 0.02]];
      const lg = new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 48);
      tpl.add(new THREE.Mesh(lg, shroud));
      const fl = new THREE.Mesh(new THREE.RingGeometry(fr + 0.012, fr + 0.08, 48), shroud); fl.rotation.x = -Math.PI / 2; fl.position.y = 0.004; tpl.add(fl);
      const th = new THREE.Mesh(new THREE.CircleGeometry(fr + 0.012, 40), dark); th.rotation.x = -Math.PI / 2; th.position.y = 0.002; tpl.add(th);
      const motorM = K.mat('fan-motor-cast-alu-housing', { color: 0x3b3f42, metalness: 0.5, roughness: 0.5 });
      const my = fh * 0.32;
      cyl(0.085, 0.095, 0.17, motorM, 0, my - 0.17, 0, 20, tpl);
      for (let k = 0; k < 4; k++) { const a = k * TAU / 4 + 0.4; sbar([Math.cos(a) * 0.09, my - 0.05, Math.sin(a) * 0.09], [Math.cos(a) * (fr + 0.01), my - 0.02, Math.sin(a) * (fr + 0.01)], 0.035, 0.006, galvM, tpl); }
      const hub = cyl(0.075, 0.075, 0.06, motorM, 0, my, 0, 20, tpl);
      cyl(0.06, 0.04, 0.025, motorM, 0, my + 0.06, 0, 16, tpl);
      // five sickle blades, twisted root to tip
      const bladeM = K.mat('fan-blade-polymer-moulded', { color: 0x2a2c2e, roughness: 0.45, metalness: 0.1, side: THREE.DoubleSide });
      const NS = 9, NC = 3, bp = [], bi = [];
      for (let i = 0; i <= NS; i++) {
        const t = i / NS, rad = 0.08 + (fr - 0.1) * t, chord = 0.13 + 0.09 * Math.sin(t * Math.PI * 0.8), sweep = 0.45 * t * t, beta = 0.62 - 0.36 * t;
        for (let j = 0; j <= NC; j++) {
          const c = (j / NC - 0.5) * chord, th2 = sweep + c * Math.cos(beta) / rad;
          bp.push(Math.cos(th2) * rad, my + 0.03 - c * Math.sin(beta) + 0.008 * Math.sin((j / NC) * Math.PI), Math.sin(th2) * rad);
        }
      }
      for (let i = 0; i < NS; i++) for (let j = 0; j < NC; j++) { const a = i * (NC + 1) + j, b = a + NC + 1; bi.push(a, b, a + 1, a + 1, b, b + 1); }
      const bg = new THREE.BufferGeometry(); bg.setAttribute('position', new THREE.Float32BufferAttribute(bp, 3)); bg.setIndex(bi); bg.computeVertexNormals();
      for (let k = 0; k < 5; k++) { const m = new THREE.Mesh(bg, bladeM); m.rotation.y = k * TAU / 5; tpl.add(m); }
      // the guard: concentric wire rings on eight flat spokes and a heavier rim
      const wire = K.mat('fan-guard-wire-steel-paint', { color: 0x1c1d1e, metalness: 0.35, roughness: 0.5 });
      const gy = fh + 0.014;
      for (let rad = 0.07; rad < fr + 0.05; rad += 0.034) {
        const ring = new THREE.Mesh(new THREE.TorusGeometry(rad, 0.0026, 4, Math.max(24, Math.round(rad * 150))), wire); ring.rotation.x = Math.PI / 2; ring.position.y = gy; tpl.add(ring);
      }
      const rim = new THREE.Mesh(new THREE.TorusGeometry(fr + 0.068, 0.005, 5, 64), wire); rim.rotation.x = Math.PI / 2; rim.position.y = gy - 0.004; tpl.add(rim);
      for (let k = 0; k < 8; k++) { const a = k * TAU / 8; sbar([Math.cos(a) * 0.05, gy - 0.006, Math.sin(a) * 0.05], [Math.cos(a) * (fr + 0.068), gy - 0.006, Math.sin(a) * (fr + 0.068)], 0.004, 0.014, wire, tpl, Math.PI / 2); }
      const cp = cyl(0.055, 0.055, 0.006, wire, 0, gy - 0.004, 0, 20, tpl);
      for (let k = 0; k < 8; k++) { const a = k * TAU / 8 + 0.2; const b = cyl(0.008, 0.008, 0.007, galvM, Math.cos(a) * (fr + 0.05), 0.004, Math.sin(a) * (fr + 0.05), 6, tpl); }
      void hub; void cp;
    }
    const places = [];
    for (let i = 0; i < n; i++) for (const sz of [-0.53, 0.53]) places.push([x0 + (i + 0.5) * bayW, H - 0.02, sz, r() * TAU]);
    instanced(tpl, places, root);

    // ---- control panel on -x: an enclosure with two doors, hinges, handles, a display, a data plate
    const cbM = K.mat('chiller-control-panel-paint', { color: col, roughness: 0.42, metalness: 0.05 });
    tbox(0.45, 1.8, W - 0.3, cbM, -L / 2 - 0.22, 0.25, 0, root, 0, 0.015);
    for (const z of [-0.45, 0.45]) {
      tbox(0.02, 1.6, 0.86, cbM, -L / 2 - 0.455, 0.35, z, root, 0, 0.006);
      cbox(0.025, 0.003, 0.86, dark, -L / 2 - 0.452, 1.952, z, root);
      for (const hy of [0.5, 1.75]) cyl(0.012, 0.012, 0.09, galvM, -L / 2 - 0.47, hy, z - Math.sign(z) * -0.44, 10, root);
      cbox(0.03, 0.15, 0.035, K.mat('cabinet-latch-black-plastic', { color: 0x161718, roughness: 0.5 }), -L / 2 - 0.475, 1.15, z + Math.sign(z) * -0.36, root);
    }
    cbox(0.012, 0.11, 0.18, K.mat('hmi-screen-glass', { color: 0x0e1a22, emissive: 0x2a8f6a, emissiveIntensity: 0.5, roughness: 0.1 }), -L / 2 - 0.47, 1.62, -0.45, root);
    cbox(0.006, 0.07, 0.11, K.mat('rating-plate-stainless', { color: 0xc8c8c2, metalness: 0.7, roughness: 0.35 }), -L / 2 - 0.468, 1.3, 0.45, root);
    cbox(0.005, 0.1, 0.16, K.mat('warning-label-sticker-paint', { color: 0xe0b52a, roughness: 0.55 }), -L / 2 - 0.468, 1.45, 0.45, root);
    for (const z of [-0.7, -0.55, 0.6]) pipe([[-L / 2 - 0.3, 0.25, z], [-L / 2 - 0.3, -0.0, z]], 0.022, galvM, root);
    // chilled water nozzles on +x, flanged and bolted
    const chw = K.mat('chw-pipe-steel-paint', { color: 0x2e3f58, metalness: 0.2, roughness: 0.5 });
    for (const z of [W / 2 - 0.35, -W / 2 + 0.35]) {
      const px = L / 2 + (z > 0 ? 0.3 : 0.6);
      pipe([[L / 2 - 0.3, 0.7, z], [px, 0.7, z], [px, 0.02, z]], 0.1, chw, root);
      const f = flange(0.16, L / 2 + 0.05, 0.7, z, 'x', chw, root);
      for (let k = 0; k < 8; k++) { const a = k * TAU / 8; bolt(root, L / 2 + 0.072, 0.7 + Math.cos(a) * 0.13, z + Math.sin(a) * 0.13, 1, 0, 0); }
      void f;
    }
    cbox(0.005, 0.16, 0.24, K.mat('rating-plate-stainless', { color: 0xc8c8c2, metalness: 0.7, roughness: 0.35 }), -L / 2 + 1.0, 0.95, W / 2 + 0.003, root).rotation.y = Math.PI / 2;

    // ---- every bolt head, instanced, hex (kept hex: the surface pass would round it)
    {
      const hg = new THREE.CylinderGeometry(0.0085, 0.0085, 0.006, 6); hg.translate(0, 0.003, 0);
      const im = new THREE.InstancedMesh(hg, K.mat('galv-steel-bolt', { color: 0xb3b6b8, metalness: 0.8, roughness: 0.4 }), bolts.length);
      root.updateMatrixWorld(true);
      const M = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new V3(), nrm = new V3(), one = new V3(1, 1, 1), up = new V3(0, 1, 0);
      bolts.forEach((b, i) => {
        p.copy(b[1]).applyMatrix4(b[0].matrixWorld);
        nrm.copy(b[2]).transformDirection(b[0].matrixWorld);
        q.setFromUnitVectors(up, nrm); M.compose(p, q, one); im.setMatrixAt(i, M);
      });
      im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere(); im.computeBoundingBox(); im.userData.txBevel = false;
      root.add(im);
    }
    return root;
  }
  K.define('chiller', {
    size: [13.3, 2.76, 2.5],
    options: { color: null, fans: 6 },
    note: 'Air cooled screw chiller: V condenser coils under two rows of guarded fans, louvred compressor base, control panel on -x, chilled water nozzles on +x.',
    make(o, r) { return bake(buildChiller(o, r, false)); },
  });

  /* ======================================================================================
   * SERVER RACK. 42U, 0.6 x 2.0 x 1.07 m, black. Seeded equipment: 1U and 2U servers with
   * drive bays, a 4U storage shelf, a top of rack switch with patch cords, blanking panels.
   * LEDs are an instanced unlit layer; userData.tick(t) blinks them for animation.
   * ==================================================================================== */
  const RU = 0.04445;
  function faceAtlas() {
    // rows of 64 px: 0 server1U, 1 server2U (128 px), 3 storage (256 px), 7 switch, 8 blank, 9 patch
    return ctex('rackAtlas', 1024, 1024, (x, w) => {
      x.fillStyle = '#121314'; x.fillRect(0, 0, w, 1024);
      const bays = (y0, hh, cols, rows, dark) => {
        const bw = (w - 180) / cols, bh = hh / rows;
        for (let c = 0; c < cols; c++) for (let rr2 = 0; rr2 < rows; rr2++) {
          const bx = 90 + c * bw, by = y0 + rr2 * bh;
          x.fillStyle = dark ? '#1b1d1f' : '#26292c'; x.fillRect(bx + 2, by + 3, bw - 4, bh - 6);
          x.fillStyle = '#3a3e42'; x.fillRect(bx + 2, by + 3, bw - 4, 3);
          x.fillStyle = '#0c0d0e'; for (let k = 0; k < 6; k++) x.fillRect(bx + 8 + k * 6, by + bh / 2 - 6, 3, 12);
          x.fillStyle = '#7d8388'; x.fillRect(bx + bw - 16, by + bh / 2 - 5, 8, 10);
        }
      };
      // 1U server: ears, 10 drive bays
      x.fillStyle = '#1c1e20'; x.fillRect(0, 0, w, 64); bays(4, 56, 10, 1);
      x.fillStyle = '#2c2f33'; x.fillRect(0, 0, 80, 64); x.fillRect(w - 80, 0, 80, 64);
      // 2U server: 24 small bays in two rows and a bezel grille
      x.fillStyle = '#18191b'; x.fillRect(0, 64, w, 128); bays(70, 116, 12, 2, true);
      x.fillStyle = '#2c2f33'; x.fillRect(0, 64, 80, 128); x.fillRect(w - 80, 64, 80, 128);
      // 4U storage: 4 rows of 3.5 in drives
      x.fillStyle = '#16171a'; x.fillRect(0, 192, w, 256); bays(200, 240, 6, 4);
      x.fillStyle = '#2c2f33'; x.fillRect(0, 192, 80, 256); x.fillRect(w - 80, 192, 80, 256);
      // switch: 48 ports in two rows, 6 uplinks
      x.fillStyle = '#1e2022'; x.fillRect(0, 448, w, 64);
      for (let c = 0; c < 24; c++) for (let rr2 = 0; rr2 < 2; rr2++) {
        const px = 110 + c * 30 + Math.floor(c / 6) * 8, py = 454 + rr2 * 27;
        x.fillStyle = '#6a7075'; x.fillRect(px, py, 24, 22); x.fillStyle = '#060607'; x.fillRect(px + 3, py + 4, 18, 15);
      }
      for (let c = 0; c < 6; c++) { x.fillStyle = '#7d8388'; x.fillRect(880 + (c % 3) * 36, 456 + Math.floor(c / 3) * 27, 30, 22); x.fillStyle = '#070707'; x.fillRect(884 + (c % 3) * 36, 460 + Math.floor(c / 3) * 27, 22, 14); }
      // blanking panel
      x.fillStyle = '#141516'; x.fillRect(0, 512, w, 64); x.fillStyle = '#1d1f21'; for (let i = 0; i < 64; i += 8) x.fillRect(0, 512 + i, w, 2);
      // patch panel: 24 keystones with coloured boots
      x.fillStyle = '#1a1b1d'; x.fillRect(0, 576, w, 64);
      for (let c = 0; c < 24; c++) { const px = 110 + c * 33; x.fillStyle = '#e8e8e2'; x.fillRect(px, 590, 26, 30); x.fillStyle = '#0a0a0a'; x.fillRect(px + 4, 596, 18, 16); }
    });
  }
  // honeycomb vent: hex holes in moulded plastic, tile 0.02 m
  function ventTex(base) {
    return ctex('vent' + base, 64, 64, (x, w) => {
      x.fillStyle = base; x.fillRect(0, 0, w, w); x.fillStyle = '#050506';
      for (let j = -1; j < 6; j++) for (let i = -1; i < 6; i++) {
        const cx = i * 12.8 + (j % 2 ? 6.4 : 0) + 3, cy = j * 11.1 + 4;
        x.beginPath(); for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3 + Math.PI / 6; x.lineTo(cx + Math.cos(a) * 5, cy + Math.sin(a) * 5); } x.fill();
      }
    });
  }
  // EIA-310 rail flange: square holes three per U and the U number beside them, 42U
  function railTex() {
    return ctex('rackRail42', 64, 2048, (x, w, h) => {
      x.fillStyle = '#26282a'; x.fillRect(0, 0, w, h);
      const ppy = h / (42 * RU), ppx = w / 0.04;
      for (let u = 0; u < 42; u++) {
        const yb = h - u * RU * ppy;                    // bottom of unit u, canvas y grows down
        x.fillStyle = 'rgba(220,220,214,0.75)'; x.fillRect(0.022 * ppx, yb - 1, w, 1.5);
        for (const hy of [0.00635, 0.022225, 0.0381]) { x.fillStyle = '#030303'; x.fillRect(0.0058 * ppx, yb - (hy + 0.00475) * ppy, 0.0095 * ppx, 0.0095 * ppy); }
        strokeText(x, String(u + 1), 0.031 * ppx, yb - RU * ppy / 2, 0.0075 * ppy, '#dcdcd6', 1.2);
      }
    });
  }
  // the rear of a server: PSUs with fan grilles on the right, NIC and IO ports on the left; rows 64/128/256 px
  function rearAtlas() {
    return ctex('rackRear', 1024, 512, (x, w) => {
      x.fillStyle = '#141516'; x.fillRect(0, 0, w, 512);
      const row = (y0, hh) => {
        x.fillStyle = '#1b1c1e'; x.fillRect(40, y0 + 2, w - 80, hh - 4);
        for (let p = 0; p < 2; p++) {                    // two PSUs
          const px = w - 300 + p * 130, ph = Math.min(hh - 10, 56);
          x.fillStyle = '#2a2c2f'; x.fillRect(px, y0 + 5, 120, ph);
          x.fillStyle = '#090909'; for (let k = 0; k < 8; k++) { x.beginPath(); x.arc(px + 30, y0 + 5 + ph / 2, 4 + k * 2.6, 0, TAU); x.lineWidth = 1.2; x.strokeStyle = '#0a0a0a'; x.stroke(); }
          x.fillStyle = '#0c0c0c'; x.fillRect(px + 70, y0 + 5 + ph / 2 - 8, 26, 16);
          x.fillStyle = '#b8b2a0'; x.fillRect(px + 102, y0 + 8, 8, ph - 6);
        }
        for (let p = 0; p < 4; p++) { x.fillStyle = '#5c6166'; x.fillRect(120 + p * 34, y0 + 12, 28, 22); x.fillStyle = '#050505'; x.fillRect(123 + p * 34, y0 + 16, 22, 15); }
        for (let p = 0; p < 2; p++) { x.fillStyle = '#7d8388'; x.fillRect(290 + p * 44, y0 + 12, 38, 18); x.fillStyle = '#060606'; x.fillRect(294 + p * 44, y0 + 15, 30, 12); }
        x.fillStyle = '#22409a'; x.fillRect(400, y0 + 14, 30, 14); x.fillStyle = '#0a0a0a'; x.fillRect(450, y0 + 14, 18, 12); x.fillRect(480, y0 + 14, 18, 12);
        if (hh > 64) for (let s = 0; s < 6; s++) { x.fillStyle = '#25272a'; x.fillRect(110 + s * 80, y0 + 52, 70, hh - 60); x.fillStyle = '#101112'; for (let k = 0; k < 7; k++) x.fillRect(115 + s * 80, y0 + 56 + k * 8, 60, 4); }
      };
      row(0, 64); row(64, 128); row(192, 256);
      speckle(x, w, 512, 41, 0.04);
    });
  }
  K.define('server_rack', {
    size: [0.6, 2.03, 1.07],
    options: { door: false, leds: true, fill: 0.85, blink: true },
    note: '42U rack, black steel: door:true adds a hex perforated front door with real depth, EIA rails with U numbers, seeded 1U and 2U servers with individual drive carriers, a 4U JBOD, a UPS, a top of rack switch and patch panel with cords, blanks; PSUs, PDUs and a strapped cable bundle at the rear. LEDs are an unlit instanced layer and userData.tick(t) blinks them.',
    make(o, r) {
      const root = new THREE.Group();
      const W = 0.6, H = 2.03, D = 1.07, U0 = 0.096, zf = D / 2 - 0.11, zr = zf - 0.74;
      const blk = K.mat('rack-frame-steel-paint', { color: 0x18191b, roughness: 0.62, metalness: 0.15 });
      const chassis = K.mat('server-chassis-steel', { color: 0x3a3c3f, metalness: 0.6, roughness: 0.45 });
      const bezel = K.mat('server-bezel-plastic', { color: 0x1a1b1d, roughness: 0.5 });
      const earM = K.mat('server-rack-flange-steel-paint', { color: 0x232427, roughness: 0.45, metalness: 0.2 });
      const carrierM = K.mat('drive-carrier-plastic', { color: 0x2c2f32, roughness: 0.48 });
      const latchM = K.mat('drive-latch-plastic', { color: 0x585d62, roughness: 0.42 });
      const ventM = K.mat('drive-vent-plastic', { color: 0xffffff, map: ventTex('#3a3d41'), roughness: 0.55 });
      const tagM = K.mat('service-tag-plastic', { color: 0xd8d6cf, roughness: 0.5 });
      const screwM = K.mat('rack-screw-steel', { color: 0x9a9da0, metalness: 0.85, roughness: 0.35 });
      const rubberM = K.mat('rubber-brush-strip', { color: 0x0f0f10, roughness: 0.9 });
      const dark = hole();
      const leds = [], screws = [];

      // ---- frame: plinth with levellers and casters, corner posts, top cover with a brush entry, side panels
      tbox(W - 0.02, 0.07, D - 0.02, blk, 0, 0.015, 0, root);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
        cyl(0.022, 0.022, 0.025, blk, sx * 0.24, 0.0, sz * 0.45, 12, root);
        cyl(0.03, 0.03, 0.008, K.mat('leveller-foot-rubber', { color: 0x161616, roughness: 0.85 }), sx * 0.24, 0.0, sz * 0.45, 16, root);
      }
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) tbox(0.04, H - 0.12, 0.04, blk, sx * (W / 2 - 0.035), 0.085, sz * (D / 2 - 0.035), root, 0, 0.004);
      tbox(W, 0.035, D, blk, 0, H - 0.035, 0, root, 0, 0.005);
      tbox(0.26, 0.004, 0.09, rubberM, 0, H + 0.0, -0.3, root);
      tbox(0.26, 0.004, 0.09, rubberM, 0, H + 0.0, 0.22, root);
      for (const s of [-1, 1]) {
        tbox(0.01, H - 0.12, D - 0.07, blk, s * (W / 2 - 0.007), 0.085, 0, root);
        tbox(0.004, H - 0.3, D - 0.25, blk, s * (W / 2 - 0.002), 0.175, 0, root, 0, 0.0015);      // the pressed field
        tbox(0.002, 0.09, 0.025, dark, s * (W / 2 - 0.0005), 1.25, D / 2 - 0.12, root);            // lever recess
        cyl(0.009, 0.009, 0.004, K.mat('lock-cylinder-chrome', { color: 0xd9dcdf, metalness: 1, roughness: 0.2 }), s * (W / 2 - 0.001), 1.38, D / 2 - 0.11, 14, root).rotation.z = Math.PI / 2;
      }
      // ---- rails: front and rear pairs, square holes, U numbers
      const railM = K.mat('rack-rail-steel', { color: 0xffffff, map: railTex(), metalness: 0.4, roughness: 0.5 });
      const rH = 42 * RU;
      for (const z of [zf, zr]) for (const s of [-1, 1]) {
        const fl = new THREE.Mesh(new THREE.BoxGeometry(0.04, rH, 0.002), railM);
        const uv = fl.geometry.attributes.uv, p = fl.geometry.attributes.position;
        for (let i = 0; i < uv.count; i++) { const u = (p.getX(i) + 0.02) / 0.04; uv.setXY(i, s > 0 ? u : 1 - u, (p.getY(i) + rH / 2) / rH); }
        fl.position.set(s * 0.242, U0 + rH / 2, z - 0.001); root.add(fl);
        tbox(0.002, rH, 0.05, blk, s * 0.262, U0, z - 0.026, root);
      }

      // ---- the plan, bottom up: a 2U UPS, then seeded servers and storage, then the network at the top
      const plan = [['ups', 0, 2]];
      let u = 2;
      while (u < 38) {
        const k = r();
        if (r() > o.fill) { plan.push(['bl', u, 1]); u += 1; continue; }
        if (k < 0.42) { plan.push(['s1', u, 1]); u += 1; }
        else if (k < 0.82 && u + 2 <= 38) { plan.push(['s2', u, 2, Math.floor(r() * 3)]); u += 2; }
        else if (u + 4 <= 38) { plan.push(['st', u, 4]); u += 4; }
        else { plan.push(['s1', u, 1]); u += 1; }
      }
      plan.push(['cm', 38, 1], ['bl', 39, 1], ['sw', 40, 1], ['pp', 41, 1]);

      // drive carriers by kind, instanced: [x, y, z] of each carrier's centre
      const CAR = { n1: [], n2: [], h: [] };
      const carrierTpl = (w, h, horiz) => {
        const g = new THREE.Group();
        cbox(w - 0.0014, h - 0.0014, 0.005, carrierM, 0, 0, 0, g);
        const vw = horiz ? w * 0.62 : w * 0.7, vh = horiz ? h * 0.62 : h * 0.5;
        const v = new THREE.Mesh(new THREE.PlaneGeometry(vw, vh), ventM);
        const uv = v.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * vw / 0.02, uv.getY(i) * vh / 0.02);
        v.position.set(horiz ? -w * 0.12 : 0, horiz ? 0 : h * 0.14, 0.0026); g.add(v);
        if (horiz) cbox(0.008, h * 0.7, 0.006, latchM, w / 2 - 0.012, 0, 0.002, g);
        else cbox(w * 0.72, 0.006, 0.006, latchM, 0, -h / 2 + 0.006, 0.002, g);
        return g;
      };
      const zc = zf + 0.0125;                                 // carrier centre plane
      const server = (k, uu, units, variant) => {
        const y = U0 + uu * RU, hU = units * RU - 0.0012, cyy = y + hU / 2 + 0.0006;
        tbox(0.43, hU, 0.72, chassis, 0, y + 0.0006, zf - 0.36, root);
        cbox(0.43, hU, 0.008, bezel, 0, cyy, zf + 0.004, root);
        for (const s of [-1, 1]) {
          cbox(0.026, hU, 0.004, earM, s * 0.2283, cyy, zf + 0.002, root);
          for (let q = 0; q < units; q++) screws.push([s * 0.2325, y + q * RU + 0.0222, zf + 0.0045]);
          if (units >= 2) { bar([s * 0.226, cyy - hU * 0.32, zf + 0.006], [s * 0.226, cyy + hU * 0.32, zf + 0.006], 0.0035, screwM, root, 6);
            for (const e of [-1, 1]) cbox(0.006, 0.006, 0.02, screwM, s * 0.226, cyy + e * hU * 0.32, zf + 0.0, root); }
        }
        // left control panel: power button and health LEDs; right: pull-out tag and a USB port
        const pb = cyl(0.0042, 0.0042, 0.004, K.mat('power-button-plastic', { color: 0x2f3236, roughness: 0.4 }), -0.196, 0, zf + 0.01, 14, root);
        pb.rotation.x = Math.PI / 2; pb.position.y = cyy + hU / 2 - 0.012;
        leds.push([-0.196, cyy + hU / 2 - 0.012, zf + 0.0125, 'b', 1], [-0.204, cyy - hU / 2 + 0.01, zf + 0.0095, r() < 0.1 ? 'a' : 'b', 1]);
        cbox(0.026, 0.0055, 0.003, tagM, 0.196, cyy - hU / 2 + 0.008, zf + 0.0095, root);
        cbox(0.012, 0.005, 0.003, dark, 0.196, cyy + hU / 2 - 0.012, zf + 0.0095, root);
        // the drive bays
        if (k === 's1') {
          const n = 10, bw = 0.033;
          for (let i = 0; i < n; i++) { const cx = -0.165 + (i + 0.5) * bw; CAR.n1.push([cx, cyy, zc]); if (r() < 0.9) leds.push([cx - 0.005, cyy + hU / 2 - 0.006, zc + 0.003, 'g', 1], [cx + 0.005, cyy + hU / 2 - 0.006, zc + 0.003, 'b', 1]); }
        } else if (k === 's2' && variant === 0) {
          const n = 24, bw = 0.0142;
          for (let i = 0; i < n; i++) { const cx = -0.17 + (i + 0.5) * bw; CAR.n2.push([cx, cyy, zc]); if (r() < 0.9) leds.push([cx, cyy + hU / 2 - 0.006, zc + 0.003, 'g', 1]); }
        } else if (k === 's2' && variant === 1) {
          for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const cx = -0.165 + (i + 0.5) * 0.0825, cyj = y + 0.006 + (j + 0.5) * (hU - 0.012) / 3; CAR.h.push([cx, cyj, zc]); if (r() < 0.9) leds.push([cx + 0.029, cyj + 0.0075, zc + 0.006, 'g', 1]); }
        } else if (k === 's2') {                              // a server behind a perforated bezel with a name strip
          const bz = new THREE.Mesh(new THREE.BoxGeometry(0.4, hU - 0.008, 0.012), K.mat('server-front-bezel-plastic', { color: 0xffffff, map: ventTex('#2e3134'), roughness: 0.5 }));
          K.uvBox(bz.geometry, 0.02); bz.position.set(0, cyy, zf + 0.016); root.add(bz);
          cbox(0.09, 0.012, 0.003, K.mat('bezel-badge-brushed-alu', { color: 0xb7bbbe, metalness: 0.85, roughness: 0.3 }), 0, cyy, zf + 0.023, root);
          leds.push([0.15, cyy, zf + 0.0225, 'b', 1]);
        } else if (k === 'st') {
          for (let i = 0; i < 4; i++) for (let j = 0; j < 6; j++) { const cx = -0.165 + (i + 0.5) * 0.0825, cyj = y + 0.008 + (j + 0.5) * (hU - 0.016) / 6; CAR.h.push([cx, cyj, zc]); if (r() < 0.92) leds.push([cx + 0.029, cyj + 0.0075, zc + 0.006, 'g', 1]); }
        }
        // the rear: PSUs, ports, a texture row
        const rv = k === 's1' ? [0, 64] : k === 'st' ? [192, 256] : [64, 128];
        const rp = new THREE.Mesh(new THREE.PlaneGeometry(0.43, hU), K.mat('server-rear-panel-steel', { color: 0xffffff, map: rearAtlas(), metalness: 0.4, roughness: 0.5 }));
        const ruv = rp.geometry.attributes.uv, v0 = 1 - (rv[0] + rv[1]) / 512, v1 = 1 - rv[0] / 512;
        for (let i = 0; i < ruv.count; i++) ruv.setXY(i, ruv.getX(i), ruv.getY(i) > 0.5 ? v1 : v0);
        rp.rotation.y = Math.PI; rp.position.set(0, cyy, zf - 0.7205); root.add(rp);
        for (let p = 0; p < 2; p++) leds.push([-0.133 - p * 0.057, cyy + 0.008, zf - 0.7215, 'g', -1]);
        return { cyy, hU };
      };
      const rearPorts = [];
      plan.forEach(([k, uu, units, variant]) => {
        const y = U0 + uu * RU, hU = units * RU - 0.0012, cyy = y + hU / 2 + 0.0006;
        if (k === 's1' || k === 's2' || k === 'st') { server(k, uu, units, variant); rearPorts.push([0.1 + r() * 0.03, cyy, k]); return; }
        if (k === 'bl') {                                     // ribbed snap-in blank
          const bm = K.mat('blanking-panel-plastic', { color: 0x141516, roughness: 0.6 });
          cbox(0.482, hU, 0.003, bm, 0, cyy, zf + 0.0015, root);
          for (const e of [-0.3, 0, 0.3]) cbox(0.44, 0.0025, 0.003, bm, 0, cyy + e * hU, zf + 0.004, root);
          return;
        }
        if (k === 'cm') {                                     // horizontal finger duct
          const cmM = K.mat('cable-manager-plastic', { color: 0x161718, roughness: 0.55 });
          cbox(0.482, hU, 0.003, cmM, 0, cyy, zf + 0.0015, root);
          for (let i = 0; i < 13; i++) cbox(0.014, hU - 0.004, 0.05, cmM, -0.21 + i * 0.035, cyy, zf + 0.028, root);
          return;
        }
        if (k === 'ups') {
          const um = K.mat('ups-front-bezel-plastic', { color: 0x1e1f21, roughness: 0.45 });
          tbox(0.43, hU, 0.6, chassis, 0, y, zf - 0.3, root);
          tbox(0.44, hU, 0.03, um, 0, y, zf + 0.012, root, 0, 0.004);
          for (const s of [-1, 1]) cbox(0.026, hU, 0.004, earM, s * 0.2283, cyy, zf + 0.002, root);
          cbox(0.06, 0.03, 0.003, K.mat('ups-lcd-screen', { color: 0x0b1820, emissive: 0x3d8fd0, emissiveIntensity: 0.45, roughness: 0.2 }), 0.12, cyy + 0.01, zf + 0.0285, root);
          for (let i = 0; i < 4; i++) cbox(0.008, 0.008, 0.003, K.mat('ups-button-rubber', { color: 0x3a3c3f, roughness: 0.7 }), 0.08 + i * 0.016, cyy - 0.02, zf + 0.0285, root);
          for (let i = 0; i < 5; i++) leds.push([-0.12 + i * 0.014, cyy + 0.015, zf + 0.0285, i < 4 ? 'g' : 'a', 1]);
          return;
        }
        // switch and patch panel: a face from the atlas, ears, then plugs and cords below
        const atlas = faceAtlas();
        const faceM = K.mat('network-front-panel-steel', { color: 0xffffff, map: atlas, roughness: 0.55, metalness: 0.4 });
        const t = k === 'sw' ? [448, 64] : [576, 64];
        const p = new THREE.Mesh(new THREE.PlaneGeometry(0.482, hU), faceM);
        const uv = p.geometry.attributes.uv, v0 = 1 - (t[0] + t[1]) / 1024, v1 = 1 - t[0] / 1024;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i), uv.getY(i) > 0.5 ? v1 : v0);
        p.position.set(0, cyy, zf + 0.004); root.add(p);
        tbox(0.44, hU, k === 'sw' ? 0.42 : 0.12, chassis, 0, y + 0.0006, zf - (k === 'sw' ? 0.21 : 0.06), root);
        if (k === 'sw') for (let q = 0; q < 24; q++) if (r() < 0.8) leds.push([-0.137 + q * 0.0145 + Math.floor(q / 6) * 0.004, cyy + hU / 2 - 0.004, zf + 0.0045, 'g', 1]);
        screws.push([-0.2325, cyy, zf + 0.0045], [0.2325, cyy, zf + 0.0045]);
      });
      // drive carriers
      instanced(carrierTpl(0.033, RU - 0.006, false), CAR.n1, root);
      instanced(carrierTpl(0.0142, 2 * RU - 0.012, false), CAR.n2, root);
      instanced(carrierTpl(0.0825, 0.0245, true), CAR.h, root);

      // ---- patch cords: booted plugs in the switch and patch panel, looping into the side lanes
      const cordCols = [0x2f6fd1, 0xe0b52a, 0x3b9e4f, 0xd9dcdc, 0xc0392b, 0x2f6fd1];
      const ySw = U0 + 40 * RU + RU / 2, yPp = U0 + 41 * RU + RU / 2;
      const bootM = (c) => K.mat('patch-cord-boot-plastic-' + hex(c), { color: c, roughness: 0.45 });
      for (let q = 0; q < 18; q++) {
        const side = q < 9 ? -1 : 1, c = cordCols[q % cordCols.length], m = K.mat('patch-cord-jacket-' + hex(c), { color: c, roughness: 0.55 });
        const xs = -0.137 + q * 0.0145 * 1.33, xp = -0.18 + q * 0.0205;
        for (const [xx, yy, dn] of [[xs, ySw + (q % 2 ? 0.006 : -0.006), -1], [xp, yPp, 1]]) {
          cbox(0.011, 0.009, 0.022, bootM(c), xx, yy, zf + 0.016, root);
          root.add(TXT.tube([[xx, yy, zf + 0.026], [xx, yy + dn * 0.004, zf + 0.06], [xx * 0.6 + side * 0.12, yy - 0.06 - q * 0.003, zf + 0.075], [side * 0.255, yy - 0.12 - q * 0.004, zf + 0.04], [side * 0.255, yy - 0.5 - q * 0.03, zf + 0.03]], 0.0028, m, { segments: 18, radial: 5 }));
        }
      }
      // ---- rear: two 0U PDUs with cords to every PSU, a strapped bundle of network cable up the left lane
      const pduM = K.mat('pdu-housing-alu-black', { color: 0x1d1e20, metalness: 0.5, roughness: 0.45 });
      const cordM = K.mat('power-cord-rubber-jacket', { color: 0x121314, roughness: 0.7 });
      for (const s of [-1, 1]) {
        const px = s * 0.262, pz = zr - 0.06;
        tbox(0.052, 1.7, 0.05, pduM, px, 0.18, pz, root, 0, 0.003);
        for (let k2 = 0; k2 < 24; k2++) cbox(0.03, 0.022, 0.004, K.mat('pdu-outlet-c13-plastic', { color: 0x0b0b0c, roughness: 0.6 }), px - s * 0.0, 0.26 + k2 * 0.066, pz - 0.026, root);
        cbox(0.03, 0.02, 0.003, K.mat('pdu-display-screen', { color: 0x200606, emissive: 0xff3a1a, emissiveIntensity: 0.6, roughness: 0.2 }), px, 1.84, pz - 0.0265, root);
        tbox(0.03, 0.06, 0.03, pduM, px, 1.88, pz, root);
        root.add(TXT.tube([[px, 1.94, pz], [px, 1.975, pz + 0.03], [px * 0.7, 1.99, pz + 0.08]], 0.009, cordM, { segments: 10, radial: 6 }));
      }
      const nicM = K.mat('network-cable-jacket-blue', { color: 0x2f6fd1, roughness: 0.55 });
      const nicY = K.mat('network-cable-jacket-yellow', { color: 0xd8b02a, roughness: 0.55 });
      const strap = K.mat('velcro-strap-fabric', { color: 0x1a1a1c, roughness: 0.9 });
      const bx = 0.19, bz = zr - 0.11;
      rearPorts.forEach(([px, py], i) => {
        // power: each PSU to the nearer PDU, a short drooping loop
        for (let pi = 0; pi < 2; pi++) {
          const sx = pi ? -1 : 1, x0 = -0.124 - pi * 0.054, zz = zf - 0.725;
          root.add(TXT.tube([[x0, py, zz], [x0, py - 0.01, zz - 0.06], [sx * 0.2, py - 0.05, zz - 0.07], [sx * 0.262, py - 0.02, zr - 0.035]], 0.0035, cordM, { segments: 12, radial: 5 }));
        }
        // network: off the NIC, back into the bundle, up to the roof exit
        const a = (i * 2.399) % TAU, ox = Math.cos(a) * 0.012 * Math.sqrt((i % 7) / 7 + 0.15), oz = Math.sin(a) * 0.012 * Math.sqrt((i % 7) / 7 + 0.15);
        const m = i % 5 === 0 ? nicY : nicM;
        root.add(TXT.tube([[px, py, zf - 0.725], [px, py, zf - 0.79], [bx + ox + 0.02, py + 0.02, bz + oz + 0.03], [bx + ox, py + 0.12, bz + oz], [bx + ox, 1.88, bz + oz], [bx + ox * 1.3, 1.985, bz + oz - 0.06]], 0.003, m, { segments: 30, radial: 5 }));
      });
      const nb = rearPorts.length, ymin = rearPorts.length ? Math.min(...rearPorts.map((p) => p[1])) : 1;
      for (let y = ymin + 0.2; y < 1.9; y += 0.28) {
        const ring = new THREE.Mesh(new THREE.TorusGeometry(0.018 + nb * 0.0002, 0.004, 4, 16), strap); ring.rotation.x = Math.PI / 2; ring.position.set(bx, y, bz); root.add(ring);
      }
      // rack screws (cage nut screws), hex kept hex
      if (screws.length) {
        const sg = new THREE.CylinderGeometry(0.0052, 0.0052, 0.003, 12); sg.rotateX(Math.PI / 2);
        const im = new THREE.InstancedMesh(sg, screwM, screws.length), M = new THREE.Matrix4();
        screws.forEach((s, i) => { M.makeTranslation(s[0], s[1], s[2]); im.setMatrixAt(i, M); });
        im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere(); im.computeBoundingBox(); im.userData.txBevel = false;
        root.add(im);
      }

      // ---- LEDs, unlit, instanced, per instance colour; tick(t) blinks the activity ones
      if (o.leds && leds.length) {
        const geo = new THREE.PlaneGeometry(0.0026, 0.0026);
        const im = new THREE.InstancedMesh(geo, lmat('ledBasic', () => new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })), leds.length);
        const M = new THREE.Matrix4(), Ry = new THREE.Matrix4().makeRotationY(Math.PI), col = new THREE.Color();
        const C = { g: 0x39ff7a, b: 0x3aa8ff, a: 0xffa020 };
        leds.forEach((l, i) => { M.makeTranslation(l[0], l[1], l[2]); if (l[4] < 0) M.multiply(Ry); im.setMatrixAt(i, M); im.setColorAt(i, col.setHex(C[l[3]]).multiplyScalar(r() < 0.85 ? 1.8 : 0.05)); });
        im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true;
        im.userData.keep = true; im.castShadow = false; im.userData.txSurface = false;
        root.add(im);
        const seed = o.seed;
        root.userData.tick = function (t) {
          if (!o.blink) return;
          leds.forEach((l, i) => { const on = l[3] === 'g' ? ((Math.sin(t * 17 + i * 12.9898 + seed) * 43758.5453) % 1 + 1) % 1 > 0.35 : true;
            im.setColorAt(i, col.setHex(C[l[3]]).multiplyScalar(on ? 1.8 : 0.05)); });
          im.instanceColor.needsUpdate = true;
        };
      }

      // ---- the front door: a pressed steel frame with returns, a hex perforated field, hinges and a swing handle
      if (o.door) {
        const perf = lmat('rackPerfHex', () => {
          const t = ctex('perfHex', 256, 222, (x, w, h) => {
            x.fillStyle = '#ffffff'; x.fillRect(0, 0, w, h); x.globalCompositeOperation = 'destination-out';
            const px = w / 8, py = h / 8;
            for (let j = -1; j < 10; j++) for (let i = -1; i < 9; i++) {
              const cx = i * px + (j % 2 ? px / 2 : 0), cy = j * py;
              x.beginPath(); for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3 + Math.PI / 6; x.lineTo(cx + Math.cos(a) * px * 0.47, cy + Math.sin(a) * px * 0.47); } x.fill();
            }
            x.globalCompositeOperation = 'source-over';
          });
          const m = new THREE.MeshStandardMaterial({ color: 0x1c1d1f, map: t, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.55, metalness: 0.25 });
          m.name = 'rack-door-perforated-steel-paint';
          return m;
        });
        const dz = D / 2 - 0.022, dh = H - 0.12, dy = 0.09, dw = W - 0.004;
        const pm = new THREE.Mesh(new THREE.PlaneGeometry(dw - 0.07, dh - 0.12), perf);
        // tile 0.04 m across, and the hex rows stay hexagons: tile height = width * 0.866 * (256 / py rows)
        const uv = pm.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (dw - 0.07) / 0.04, uv.getY(i) * (dh - 0.12) / (0.04 * 222 / 256));
        pm.position.set(0, dy + dh / 2, dz - 0.004); root.add(pm);
        for (const s of [-1, 1]) {
          tbox(0.035, dh, 0.004, blk, s * (dw / 2 - 0.0175), dy, dz, root);
          tbox(0.004, dh, 0.028, blk, s * (dw / 2 - 0.002), dy, dz - 0.014, root);            // the return
          tbox(0.004, dh - 0.12, 0.012, blk, s * (dw / 2 - 0.035), dy + 0.06, dz - 0.006, root); // inner lip
        }
        for (const [yy, hh] of [[dy, 0.06], [dy + dh - 0.06, 0.06]]) {
          tbox(dw, hh, 0.004, blk, 0, yy, dz, root);
          tbox(dw - 0.07, 0.004, 0.012, blk, 0, yy === dy ? dy + 0.06 : dy + dh - 0.064, dz - 0.006, root);
        }
        for (const y2 of [dy, dy + dh - 0.004]) tbox(dw, 0.004, 0.028, blk, 0, y2, dz - 0.014, root);
        for (const hy of [dy + 0.15, dy + dh / 2, dy + dh - 0.15]) cyl(0.008, 0.008, 0.06, K.mat('door-hinge-steel-paint', { color: 0x1d1e20, metalness: 0.4, roughness: 0.5 }), -W / 2 + 0.006, hy - 0.03, dz - 0.01, 12, root);
        const hm = K.mat('swing-lever-plastic', { color: 0x141516, roughness: 0.4 });
        tbox(0.034, 0.17, 0.012, hm, W / 2 - 0.04, 1.02, dz + 0.006, root, 0, 0.004);
        tbox(0.018, 0.12, 0.01, hm, W / 2 - 0.04, 1.045, dz + 0.016, root, 0, 0.004);
        cyl(0.007, 0.007, 0.006, K.mat('lock-cylinder-chrome', { color: 0xd9dcdf, metalness: 1, roughness: 0.2 }), W / 2 - 0.04, 1.03, dz + 0.012, 14, root).rotation.x = Math.PI / 2;
      }
      return bake(root);
    },
  });

  installBig(K, THREE, TXT, { std, paint, galv, darkSteel, blackPaint, rubber, chrome, hole, glass, lamp, concrete, gravel, asphalt,
    ctex, rgb, speckle, louvreMat, panelMat, coilMat, guardMat, chainMat, sectionalMat, grp, cbox, tbox, cyl, hcyl, bar, sbar, pipe,
    flange, valve, railing, stair, ladder, collect, emit, bake, stamp, strokeText, starPath, fanUnit, fenceRun, trailer, louvrePanel,
    buildGenset, buildChiller, lmat, pick, rr, TAU, D2R, instanced });
  // K.make merges only { seed: 1 } over the caller's options, so each model's own defaults are applied here
  for (const n of Object.keys(K.registry)) {
    if (BEFORE.has(n)) continue;
    const spec = K.registry[n], make = spec.make;
    spec.make = (o, r) => {
      const g = make(Object.assign({}, spec.options || {}, o), r);
      // origin at the centre of the footprint, on the ground
      const bb = new THREE.Box3().setFromObject(g), cx = (bb.min.x + bb.max.x) / 2, cz = (bb.min.z + bb.max.z) / 2;
      if (Math.abs(cx) > 0.01 || Math.abs(cz) > 0.01) g.children.forEach((c) => { c.position.x -= cx; c.position.z -= cz; c.updateMatrix(); });
      return g;
    };
  }
  // AFTER the wrapper above, on purpose: the machine shop models keep their own origin
  // (userData.keepOrigin), which that wrapper would re-centre away.
  installShop(K, THREE, TXT);
  // AFTER the wrapper too: the frame publishes its column grid in its own coordinates.
  installSite(K, THREE, TXT, { bake, darkSteel, galv, concrete });
  // AFTER the wrapper too: node_rack keeps its origin under the rack body when a tray is pulled.
  installHall(K, THREE, TXT, { ctex, std, hole, rubber, tbox, cbox, cyl });
  installHot(K, THREE, TXT, { ctex, speckle });
  // AFTER the wrapper too: machined_plate publishes its pockets in its own coordinates.
  installMachined(K, THREE, TXT);
}

/* The site scale models live below, sharing the helpers above through `H`. */
function installBig(K, THREE, TXT, H) {
  const { std, paint, galv, darkSteel, blackPaint, rubber, chrome, hole, glass, lamp, concrete, gravel, asphalt,
    ctex, rgb, speckle, louvreMat, panelMat, coilMat, chainMat, sectionalMat, grp, cbox, tbox, cyl, hcyl, bar, sbar, pipe,
    flange, valve, railing, stair, ladder, collect, emit, bake, stamp, strokeText, starPath, fanUnit, fenceRun, trailer,
    louvrePanel, buildGenset, lmat, pick, rr, TAU, D2R, instanced } = H;
  const V3 = THREE.Vector3;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const glassT = (tint) => lmat('glassT' + (tint || 0), () => new THREE.MeshPhysicalMaterial({ color: tint || 0x3c4d58,
    metalness: 0.1, roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.03, transparent: true, opacity: 0.5, envMapIntensity: 1.6 }));
  const flatPlane = (w, d, mat, x, y, z, parent, metres) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), mat); m.rotation.x = -Math.PI / 2; m.position.set(x, y, z);
    if (metres) { const uv = m.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / metres, uv.getY(i) * d / metres); }
    parent.add(m); return m;
  };
  const wallPlane = (w, h, mat, x, y0, z, rotY, parent, mu, mv) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); m.position.set(x, y0 + h / 2, z); m.rotation.y = rotY || 0;
    if (mu) { const uv = m.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / mu, uv.getY(i) * h / (mv || mu)); }
    parent.add(m); return m;
  };
  // A curtain wall: glass over a lit interior, mullions, a spandrel at each floor, a sill.
  function curtainWall(parent, x, y0, z, w, h, rotY, floors, mullion, interior) {
    const g = grp(parent); g.position.set(x, y0, z); g.rotation.y = rotY || 0;
    const mul = std('mullion', { color: 0x2f3337, metalness: 0.7, roughness: 0.35 });
    if (interior !== false) {
      const depth = 5;
      tbox(w, h, 0.05, std('intBack', { color: 0x4a4540, roughness: 0.9 }), 0, 0, -depth, g);
      for (let f = 0; f < floors; f++) {
        const fy = f * h / floors;
        tbox(w, 0.25, depth, std('intFloor', { color: 0x6b6258, roughness: 0.8 }), 0, fy, -depth / 2, g);
        tbox(w, 0.05, depth, std('intCeil', { color: 0xd8d4cc, roughness: 0.9 }), 0, fy + h / floors - 0.45, -depth / 2, g);
        for (let lx = -w / 2 + 1.2; lx < w / 2 - 0.6; lx += 2.4) for (const lz of [-1.2, -3.4])
          cbox(1.2, 0.03, 0.3, lamp(0xfff4dc, 1.8), lx, fy + h / floors - 0.47, lz, g);
        for (let lx = -w / 2 + 1.5; lx < w / 2 - 1; lx += 3.1) tbox(1.4, 0.75, 0.7, std('desk', { color: 0x3b3a38, roughness: 0.7 }), lx, fy + 0.25, -2.2, g);
      }
      for (const s of [-1, 1]) tbox(0.05, h, depth, std('intBack', { color: 0x4a4540, roughness: 0.9 }), s * w / 2, 0, -depth / 2, g);
    }
    wallPlane(w, h, glassT(), 0, 0, 0.0, 0, g);
    const nv = Math.round(w / mullion);
    for (let i = 0; i <= nv; i++) cbox(0.07, h, 0.16, mul, -w / 2 + i * w / nv, h / 2, 0.05, g);
    for (let f = 0; f <= floors; f++) {
      const fy = f * h / floors;
      cbox(w, f === 0 || f === floors ? 0.12 : 0.9, 0.14, f === 0 || f === floors ? mul : std('spandrel', { color: 0x30363b, metalness: 0.5, roughness: 0.3 }), 0, fy, 0.05, g);
      if (f < floors) cbox(w, 0.06, 0.15, mul, 0, fy + (h / floors) * 0.55, 0.05, g);
    }
    return g;
  }

  /* ======================================================================================
   * DATA CENTER. A hyperscale data hall: a long low insulated metal panel box on a precast
   * plinth, louvred intake bays between pilasters, dry coolers in rows on a white membrane
   * roof, a yard of containerised gensets with their stacks along the front, bulk diesel
   * tanks, a glazed office entry, truck docks on the +x end, a perimeter security fence.
   * ==================================================================================== */
  K.define('data_center', {
    size: [227, 16.2, 111.4],
    options: { length: 180, depth: 70, height: 14, gensets: null, fence: true, color: null, panels: null, site: true },
    note: 'Hyperscale data hall: length 100 to 300 m, IMP walls with louvred intake bays, rooftop dry cooler rows, a front genset yard with stacks and bulk fuel tanks, glazed office, docks on +x, security fence. Front (+z) is the generator yard.',
    make(o, r) {
      const L = clamp(o.length, 100, 300), D = clamp(o.depth, 40, 120), Hh = clamp(o.height, 12, 16);
      const root = new THREE.Group(), parts = [];
      const col = o.color != null ? o.color : pick(r, [0xdfe1e0, 0xd3d0c8, 0xc4c8ca, 0xe6e2d8, 0xb7bcbf]);
      const horiz = o.panels ? o.panels === 'horizontal' : r() < 0.5;
      const accent = pick(r, [0x4a5055, 0x6b7176, 0x8b9094, 0x3c4a57]);
      const louvCol = pick(r, [0x5d6266, 0x74797c, 0x4c5156]);
      const yardD = 20, frontM = 8, backM = 12, sideM = 24;
      const Dt = D + yardD + frontM + backM, zb0 = -Dt / 2 + backM, zb1 = zb0 + D, zc = (zb0 + zb1) / 2;
      const Hroof = Hh - 1.0;
      // site: concrete apron, gen yard slab, asphalt drive, gravel verges
      if (o.site) {
        tbox(L + 8, 0.08, D + 8, concrete('#b0aca3'), 0, 0, zc, root, 3);
        tbox(L - 30, 0.1, yardD, concrete('#aba79e'), -15, 0, zb1 + 4 + yardD / 2 - 4, root, 3);
        tbox(14, 0.06, frontM + yardD + 4, asphalt(), L / 2 - 12, 0, zb1 + (frontM + yardD + 4) / 2 - 2, root, 0);
        tbox(sideM - 2, 0.06, 40, asphalt(), L / 2 + sideM / 2 - 1, 0, zc - 4, root, 0);
      }
      // the hall: plinth, IMP walls, parapet with coping, membrane roof with walkway pads
      tbox(L + 0.12, 1.4, D + 0.12, concrete('#9f9b92'), 0, 0, zc, root, 3);
      const body = K.box(L, Hh - 1.4, D, panelMat(col, horiz), 0, 1.4, zc, 0, root);
      K.uvBox(body.geometry, 2);
      tbox(L + 0.3, 0.25, D + 0.3, paint(accent, 0.45, 0.4), 0, Hh - 0.25, zc, root, 0, 0.04);
      const roofM = std('tpo', { color: 0xdedcd4, roughness: 0.75 });
      tbox(L - 0.6, 0.05, D - 0.6, roofM, 0, Hroof, zc, root);
      // pilasters every bay, louvre banks in most bays, on the front and back long walls
      const bays = Math.max(6, Math.round(L / 9.6)), bw = L / bays;
      for (const s of [-1, 1]) {
        const zf = s > 0 ? zb1 : zb0;
        for (let i = 0; i <= bays; i++) tbox(0.7, Hh - 1.4 - 0.3, 0.3, paint(col, 0.5, 0.3), -L / 2 + i * bw, 1.4, zf + s * 0.15, root);
        for (let i = 0; i < bays; i++) {
          const cx = -L / 2 + (i + 0.5) * bw;
          if (s > 0 && cx > L / 2 - 40) continue;                                   // office end stays clean
          if ((i + (s > 0 ? 0 : 1)) % 4 === 3) continue;
          const lh = Hh - 6.2, ly = 3.4;
          wallPlane(bw - 1.3, lh, louvreMat(louvCol, 'dc'), cx, ly, zf + s * 0.04, s > 0 ? 0 : Math.PI, root, 0.5);
          for (const yy of [ly - 0.08, ly + lh]) cbox(bw - 1.1, 0.16, 0.14, paint(accent, 0.45, 0.4), cx, yy + 0.08, zf + s * 0.07, root);
          for (let m = 1; m < 3; m++) cbox(0.1, lh, 0.1, paint(accent, 0.45, 0.4), cx - (bw - 1.3) / 2 + m * (bw - 1.3) / 3, ly + lh / 2, zf + s * 0.06, root);
        }
      }
      // -x end: a full louvre wall; +x end: the docks
      wallPlane(D - 8, Hh - 5.5, louvreMat(louvCol, 'dc'), -L / 2 - 0.04, 3, zc, -Math.PI / 2, root, 0.5);
      for (let i = 0; i <= 6; i++) cbox(0.14, Hh - 5.5, 0.12, paint(accent, 0.45, 0.4), -L / 2 - 0.07, 3 + (Hh - 5.5) / 2, zc - (D - 8) / 2 + i * (D - 8) / 6, root);
      const nd = 3;
      for (let i = 0; i < nd; i++) {
        const dz = zc - 14 + i * 4.6, dx = L / 2;
        const dm = wallPlane(3.0, 3.0, sectionalMat(0xd9dcdc), dx + 0.06, 1.25, dz, Math.PI / 2, root);
        cbox(0.3, 3.3, 0.35, rubber(), dx + 0.2, 1.25 + 1.6, dz - 1.65, root); cbox(0.3, 3.3, 0.35, rubber(), dx + 0.2, 1.25 + 1.6, dz + 1.65, root);
        cbox(0.3, 0.45, 3.6, rubber(), dx + 0.2, 1.25 + 3.2, dz, root);
        for (const s of [-1, 1]) cbox(0.14, 0.45, 0.28, rubber(), dx + 0.08, 0.95, dz + s * 1.0, root);
        cbox(1.2, 0.08, 3.8, paint(accent, 0.45, 0.4), dx + 0.6, 5.3, dz, root);
        cbox(0.18, 0.1, 0.25, darkSteel(), dx + 0.15, 4.9, dz + 2.1, root);
      }
      trailer(root, L / 2 + 8.3, zc - 14 + 4.6, Math.PI / 2, pick(r, [0xe9e9e6, 0xd9d8d2]), r);
      // the office entry: two storeys of curtain wall at the +x front corner, a canopy
      const ox0 = L / 2 - 36, ox1 = L / 2 - 2, oz1 = zb1 + 10, oH = 9;
      tbox(ox1 - ox0, 0.6, oz1 - zb1, concrete('#9f9b92'), (ox0 + ox1) / 2, 0, (zb1 + oz1) / 2, root, 3);
      curtainWall(root, (ox0 + ox1) / 2, 0.6, oz1, ox1 - ox0 - 0.6, oH - 1.4, 0, 2, 1.55);
      curtainWall(root, ox1, 0.6, (zb1 + oz1) / 2, oz1 - zb1 - 0.6, oH - 1.4, Math.PI / 2, 2, 1.55);
      curtainWall(root, ox0, 0.6, (zb1 + oz1) / 2, oz1 - zb1 - 0.6, oH - 1.4, -Math.PI / 2, 2, 1.55, false);
      tbox(ox1 - ox0 + 0.8, 0.8, oz1 - zb1 + 0.8, paint(accent, 0.45, 0.4), (ox0 + ox1) / 2, oH - 0.8, (zb1 + oz1) / 2 + 0.2, root, 0, 0.04);
      tbox(ox1 - ox0 - 1, 0.1, oz1 - zb1 - 1, roofM, (ox0 + ox1) / 2, oH, (zb1 + oz1) / 2, root);
      const ex = ox0 + 9;
      tbox(8, 0.35, 4.5, paint(accent, 0.45, 0.4), ex, 4.2, oz1 + 2.2, root, 0, 0.03);
      for (const s of [-1, 1]) cyl(0.12, 0.12, 3.6, paint(accent, 0.45, 0.4), ex + s * 3.6, 0.6, oz1 + 4.1, 12, root);
      cbox(7.6, 0.02, 4.2, lamp(0xfff1d8, 0.6), ex, 4.19, oz1 + 2.2, root);
      for (let b = 0; b < 5; b++) cyl(0.11, 0.11, 0.95, paint(0xd8b24a, 0.5, 0.2), ex - 4 + b * 2, 0.06, oz1 + 5.2, 12, root);
      // rooftop: rows of dry coolers on dunnage, stamped from one template
      const tpl = new THREE.Group();
      const unitL = 7.2, unitW = 2.2, unitH = 2.1, cm = paint(0xd3d4d2, 0.45, 0.3);
      for (const s of [-1, 1]) sbar([-unitL / 2 - 0.3, 0.25, s * 0.8], [unitL / 2 + 0.3, 0.25, s * 0.8], 0.2, 0.3, darkSteel(), tpl);
      tbox(unitL, 0.25, unitW, cm, 0, 0.4, 0, tpl);
      for (const s of [-1, 1]) {
        const c = new THREE.Mesh(new THREE.PlaneGeometry(unitL - 0.3, unitH - 0.3), coilMat());
        const uv = c.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (unitL - 0.3) / 0.25, uv.getY(i) * (unitH - 0.3) / 0.25);
        c.position.set(0, 0.65 + (unitH - 0.3) / 2, s * (unitW / 2 - 0.12)); c.rotation.set(s * 0.14, s > 0 ? 0 : Math.PI, 0); tpl.add(c);
      }
      tbox(unitL - 0.4, unitH - 0.3, unitW - 0.6, hole(), 0, 0.65, 0, tpl);
      for (const sx of [-1, 1]) tbox(0.06, unitH, unitW, cm, sx * (unitL / 2 - 0.03), 0.4, 0, tpl);
      for (let i = 0; i <= 4; i++) for (const s of [-1, 1]) tbox(0.07, unitH - 0.2, 0.06, cm, -unitL / 2 + i * unitL / 4, 0.55, s * (unitW / 2 - 0.05), tpl);
      tbox(unitL, 0.08, unitW, cm, 0, 0.4 + unitH, 0, tpl);
      for (let i = 0; i < 4; i++) fanUnit(tpl, -unitL / 2 + (i + 0.5) * unitL / 4, 0.48 + unitH, 0, 0.78, 0.32, cm, true);
      const rows = Math.max(2, Math.floor((D - 12) / 10.5)), per = Math.floor((L - 14) / 8.6);
      const places = [];
      for (let j = 0; j < rows; j++) {
        const z = zc - (rows - 1) * 10.5 / 2 + j * 10.5;
        for (let i = 0; i < per; i++) {
          const x = -L / 2 + 7 + (i + 0.5) * (L - 14) / per;
          if (x > L / 2 - 40 && j === rows - 1) continue;
          places.push([x, Hroof + 0.05, z, 0]);
        }
        // walkway pads between the rows, and a pipe rack feeding them
        if (j < rows - 1) tbox(L - 16, 0.03, 1.2, std('pad', { color: 0xb9b8b1, roughness: 0.85 }), 0, Hroof + 0.05, z + 5.25, root);
        for (const s of [-1, 1]) sbar([-L / 2 + 6, Hroof + 0.5, z + s * 1.7], [L / 2 - 6, Hroof + 0.5, z + s * 1.7], 0.28, 0.28,
          std('dcpipe', { color: 0x6f7a80, metalness: 0.5, roughness: 0.45 }), root);
      }
      instanced(tpl, places, root);
      for (const [x, z] of [[-L / 2 + 20, zb0 + 4], [L / 2 - 30, zb0 + 4], [0, zb0 + 4]]) {
        tbox(5, 3.2, 3.5, paint(col, 0.5, 0.3), x, Hroof, z, root, 0, 0.03);
        wallPlane(3, 2, louvreMat(louvCol, 'dc'), x, Hroof + 0.6, z + 1.77, 0, root, 0.5);
      }
      tbox(1.2, 0.5, 1.2, paint(accent, 0.45, 0.4), -L / 2 + 12, Hroof, zb1 - 5, root);
      railing(root, [[-L / 2 + 10.5, Hroof, zb1 - 6.5], [-L / 2 + 13.5, Hroof, zb1 - 6.5], [-L / 2 + 13.5, Hroof, zb1 - 3.5], [-L / 2 + 10.5, Hroof, zb1 - 3.5], [-L / 2 + 10.5, Hroof, zb1 - 6.5]], 1.07, paint(0xd8b24a, 0.5, 0.2), 1.5);
      ladder(root, -L / 2 + 30, 0, Hroof, zb0 - 0.05, galv(), true, Math.PI);
      for (let x = -L / 2 + bw * 2; x < L / 2 - 20; x += bw * 4) for (const zz of [zb0 - 0.2]) pipe([[x, Hh - 0.3, zz], [x, 0.3, zz]], 0.1, paint(accent, 0.45, 0.4), root);
      // the generator yard: gensets side by side, radiators outward, stacks up
      const gcol = pick(r, [0xe8e6df, 0xdcd9d0, 0xc8ccce]);
      const gtpl = buildGenset({ lod: 'low', pad: false, color: gcol, stacks: 1 }, K.rng(o.seed * 31 + 7));
      const yx0 = -L / 2 + 6, yx1 = L / 2 - 42, pitch = 4.7;
      const ng = o.gensets != null ? o.gensets : Math.floor((yx1 - yx0) / pitch);
      const gpl = [];
      for (let i = 0; i < ng; i++) gpl.push([yx0 + (i + 0.5) * (yx1 - yx0) / ng, 0.1, zb1 + 4.2 + 6.8, -Math.PI / 2]);
      instanced(gtpl, gpl, root);
      // a cable tray bridge from the yard into the hall, on bents
      const tray = galv();
      for (let x = yx0; x <= yx1; x += 9) { bar([x, 0.1, zb1 + 2.4], [x, 6.4, zb1 + 2.4], 0.1, tray, root, 8); sbar([x, 6.4, zb1 + 2.4], [x, 6.4, zb1 + 0.05], 0.18, 0.18, tray, root); }
      for (const s of [-1, 1]) sbar([yx0, 6.5, zb1 + 2.4 + s * 0.45], [yx1, 6.5, zb1 + 2.4 + s * 0.45], 0.05, 0.15, tray, root);
      tbox(yx1 - yx0, 0.05, 0.9, tray, (yx0 + yx1) / 2, 6.4, zb1 + 2.4, root);
      bar([yx0 - 1.2, 0.1, zb1 + 12], [yx0 - 1.2, 1.0, zb1 + 12], 0.1, paint(0xd8b24a, 0.5, 0.2), root, 10);   // one bollard at the yard's corner
      for (let x = yx0 - 1.5; x < yx1 + 2; x += 3.5) cyl(0.11, 0.11, 1.1, paint(0xd8b24a, 0.5, 0.2), x, 0, zb1 + yardD + 0.3, 12, root);
      // bulk fuel: two double wall horizontal tanks on saddles, a containment curb, a stair
      for (let t = 0; t < 2; t++) {
        const tx = -L / 2 - 7 - t * 5.5, tz = zb1 + 9, tl = 13, tr = 1.6;
        const tm = paint(0xe6e4dc, 0.4, 0.3);
        hcyl(tr, tl, tm, tx, 1.0 + tr, tz, 'z', 36, root);
        for (const e of [-1, 1]) { const cap = new THREE.Mesh(new THREE.SphereGeometry(tr, 36, 12, 0, TAU, 0, Math.PI * 0.18), tm);
          cap.scale.set(1, 1, 1); cap.rotation.x = e * Math.PI / 2; cap.position.set(tx, 1.0 + tr, tz + e * (tl / 2 - tr * 0.95)); root.add(cap); }
        for (const e of [-0.32, 0.32]) tbox(2.6, 1.0 + tr * 0.4, 0.4, concrete(), tx, 0, tz + e * tl, root, 3);
        cyl(0.3, 0.3, 0.5, tm, tx, 1.0 + tr * 2 - 0.1, tz - 3, 16, root);
        pipe([[tx + 0.5, 1 + tr * 2, tz + 3], [tx + 0.5, 1 + tr * 2 + 1.2, tz + 3]], 0.05, galv(), root);
      }
      tbox(15, 0.6, 18, concrete('#a5a198'), -L / 2 - 9.7, 0, zb1 + 9, root, 3);
      stair(root, [-L / 2 - 2.2, 0.6, zb1 + 0.6], [-L / 2 - 2.2, 4.2, zb1 + 5.2], 0.9, galv());
      // a guard booth at the gate
      const gx = L / 2 - 12, gz = zb1 + yardD + frontM - 3;
      tbox(3, 2.8, 2.4, paint(col, 0.5, 0.3), gx + 9, 0, gz - 2, root, 0, 0.03);
      wallPlane(2.2, 1.2, glass(), gx + 9, 1.1, gz - 2 + 1.21, 0, root);
      tbox(3.4, 0.2, 2.8, paint(accent, 0.45, 0.4), gx + 9, 2.8, gz - 2, root);
      // light poles along the yard
      for (let x = yx0 + 10; x < yx1; x += 36) {
        cyl(0.1, 0.14, 11, galv(), x, 0, zb1 + yardD + 2, 10, root);
        cbox(0.7, 0.18, 0.45, darkSteel(), x, 11.05, zb1 + yardD + 1.7, root);
        cbox(0.6, 0.02, 0.36, lamp(0xfff0cf, 0.8), x, 10.95, zb1 + yardD + 1.7, root);
      }
      // the perimeter fence with a gate gap on the drive
      if (o.fence) {
        const fx = L / 2 + sideM - 1, fz0 = -Dt / 2 + 1, fz1 = Dt / 2 - 1, fh = 2.4;
        const gap0 = L / 2 - 20, gap1 = L / 2 - 4;
        const f = grp(root);
        fenceRun(f, [-fx, fz1], [gap0, fz1], fh, true);
        fenceRun(f, [gap1, fz1], [fx, fz1], fh, true);
        fenceRun(f, [fx, fz1], [fx, fz0], fh, true);
        fenceRun(f, [fx, fz0], [-fx, fz0], fh, true);
        fenceRun(f, [-fx, fz0], [-fx, fz1], fh, true);
        for (const gxp of [gap0, gap1]) cyl(0.09, 0.09, 2.9, galv(), gxp, 0, fz1, 10, f);
      }
      const out = bake(root);
      emit(parts, out);
      return out;
    },
  });

  /* ======================================================================================
   * COOLING TOWER, mechanical draft crossflow: a row of cells on a concrete cold water basin,
   * louvred air inlets down both long faces, FRP casing, hot water basin covers along the deck
   * edges, a flared fan stack per cell with its fan inside, handrails, a switchback stair.
   * ==================================================================================== */
  K.define('cooling_tower', {
    size: [48.5, 13.6, 15.3],
    options: { cells: 4, cell: 11, color: null },
    note: 'Mechanical draft crossflow cooling tower: cells in a row along x, louvred inlets on +z and -z, FRP casing, fan stacks with fans, deck rails, stair on +x.',
    make(o, r) {
      const root = new THREE.Group();
      const n = clamp(Math.round(o.cells), 1, 12), c = o.cell, L = n * c, W = 12.5, Hd = 9.6, bH = 1.0;
      const col = o.color != null ? o.color : pick(r, [0xb9bec0, 0xc9c2b0, 0x9aa7ad, 0xc0c4bd]);
      const frp = lmat('frp' + col, () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.6, metalness: 0.05,
        map: K.tex('corrugated', { color: '#' + col.toString(16).padStart(6, '0') }) }));
      const stackM = paint(col, 0.55, 0.05), steel = paint(0xd4ad2c, 0.5, 0.25);
      tbox(L + 1.6, bH, W + 1.6, concrete('#a8a49b'), 0, 0, 0, root, 3);
      tbox(L + 1.3, 0.05, W + 1.3, std('water', { color: 0x2b3a3c, metalness: 0.2, roughness: 0.08 }), 0, bH - 0.3, 0, root);
      const inH = 4.6;
      for (const s of [-1, 1]) {
        wallPlane(L, inH, louvreMat(0x8e9496, 'ct'), 0, bH + 0.1, s * W / 2, s > 0 ? 0 : Math.PI, root, 0.7);
        const up = tbox(L, Hd - bH - inH - 0.1, 0.12, frp, 0, bH + inH + 0.1, s * W / 2, root);
        K.uvBox(up.geometry, 1);
        for (let i = 0; i <= n; i++) tbox(0.3, Hd - bH, 0.3, stackM, -L / 2 + i * c, bH, s * (W / 2 + 0.1), root);
        tbox(L, 0.2, 0.2, stackM, 0, bH + inH, s * (W / 2 + 0.08), root);
        for (let i = 0; i < n; i++) for (const f of [1 / 3, 2 / 3]) tbox(0.1, inH, 0.12, stackM, -L / 2 + (i + f) * c, bH + 0.1, s * (W / 2 + 0.06), root);
      }
      for (const s of [-1, 1]) { const e = tbox(0.12, Hd - bH, W, frp, s * L / 2, bH, 0, root); K.uvBox(e.geometry, 1); }
      tbox(L + 0.4, 0.3, W + 0.4, paint(0x6d7275, 0.7, 0.2), 0, Hd, 0, root);
      // hot water basin covers along the deck edges, a header with a valve into each cell
      for (const s of [-1, 1]) for (let i = 0; i < n; i++) tbox(c - 0.4, 0.35, 1.5, frp, -L / 2 + (i + 0.5) * c, Hd + 0.3, s * (W / 2 - 1.0), root);
      const pm = std('ctpipe', { color: 0x3f5f78, metalness: 0.35, roughness: 0.45 });
      pipe([[-L / 2 - 1.2, 0, -W / 2 - 1.4], [-L / 2 - 1.2, Hd + 1.5, -W / 2 - 1.4], [L / 2 - 2, Hd + 1.5, -W / 2 - 1.4]], 0.45, pm, root);
      for (let i = 0; i < n; i++) {
        const x = -L / 2 + (i + 0.5) * c;
        pipe([[x, Hd + 1.5, -W / 2 - 1.4], [x, Hd + 1.5, -W / 2 + 0.2], [x, Hd + 0.7, -W / 2 + 0.2]], 0.3, pm, root);
        valve(0.3, x + 1.2, Hd + 1.5, -W / 2 - 1.4, 'x', pm, std('vwheel', { color: 0xc03a2b, roughness: 0.5 }), root);
      }
      for (let x = -L / 2 + 2; x < L / 2 - 1; x += 8) bar([x, 0, -W / 2 - 1.4], [x, Hd + 1.05, -W / 2 - 1.4], 0.15, steel, root, 8);
      // fan stacks: a flared velocity recovery cylinder, ribs, a fan inside
      const fr = Math.min(c, W) * 0.36;
      for (let i = 0; i < n; i++) {
        const x = -L / 2 + (i + 0.5) * c, y0 = Hd + 0.3;
        const prof = [[fr + 0.05, 0], [fr + 0.05, 0.3], [fr - 0.05, 1.3], [fr + 0.1, 2.6], [fr + 0.5, 3.4], [fr + 0.6, 3.5]];
        const pts = prof.map((p) => new THREE.Vector2(p[0], p[1])), g = new THREE.LatheGeometry(pts, 48);
        const st = new THREE.Mesh(g, lmat('stackDS' + col, () => { const m = stackM.clone(); m.side = THREE.DoubleSide; return m; }));
        st.position.set(x, y0, 0); root.add(st);
        for (let k = 0; k < 16; k++) { const a = k * TAU / 16;
          sbar([x + Math.cos(a) * (fr + 0.1), y0, Math.sin(a) * (fr + 0.1)], [x + Math.cos(a) * (fr + 0.66), y0 + 3.45, Math.sin(a) * (fr + 0.66)], 0.08, 0.14, stackM, root, -a); }
        const disc = new THREE.Mesh(new THREE.CircleGeometry(fr, 40), hole()); disc.rotation.x = -Math.PI / 2; disc.position.set(x, y0 + 0.2, 0); root.add(disc);
        cyl(0.5, 0.6, 0.6, darkSteel(), x, y0 + 0.5, 0, 16, root);
        for (let b = 0; b < 8; b++) {
          const bl = cbox(fr - 0.7, 0.05, 0.7, std('ctblade', { color: 0x566067, metalness: 0.3, roughness: 0.45 }), 0, 0, 0);
          bl.geometry.translate((fr - 0.7) / 2 + 0.55, 0, 0);
          bl.position.set(x, y0 + 0.9, 0); bl.rotation.set(0, b * TAU / 8 + i, 0); bl.rotateX(0.25); root.add(bl);
        }
        sbar([x - fr, y0 + 1.1, 0], [x + fr, y0 + 1.1, 0], 0.2, 0.3, darkSteel(), root);
        tbox(1.4, 0.8, 1.0, paint(0x4b5d6a, 0.5, 0.3), x + fr + 1.3, Hd + 0.3, 0, root, 0, 0.03);   // gearbox motor
      }
      railing(root, [[-L / 2, Hd + 0.3, -W / 2], [L / 2, Hd + 0.3, -W / 2], [L / 2, Hd + 0.3, W / 2], [-L / 2, Hd + 0.3, W / 2], [-L / 2, Hd + 0.3, -W / 2]], 1.07, steel, 2.0);
      // switchback stair on +x
      const sx = L / 2 + 0.2, hh = (Hd + 0.3) / 2, run = hh / Math.tan(40 * D2R);
      stair(root, [sx + 0.7, 0, W / 2 - 0.6], [sx + 0.7, hh, W / 2 - 0.6 - run], 0.9, steel);
      tbox(2.6, 0.08, 1.4, galv(), sx + 1.3, hh - 0.08, W / 2 - 1.3 - run, root);
      stair(root, [sx + 1.9, hh, W / 2 - 1.3 - run - 0.1 + 0.8 - 0.8], [sx + 1.9, Hd + 0.3, W / 2 - 1.3], 0.9, steel);
      tbox(2.6, 0.08, 1.4, galv(), sx + 1.3, Hd + 0.22, W / 2 - 0.6, root);
      for (const [px, pz, py] of [[sx + 2.5, W / 2 - 0.7 - run - 1.2, hh], [sx + 2.5, W / 2 - 0.1, Hd + 0.3]]) bar([px, 0, pz], [px, py, pz], 0.06, steel, root, 8);
      railing(root, [[sx + 2.6, hh, W / 2 - 0.6 - run], [sx + 2.6, hh, W / 2 - 2.0 - run], [sx, hh, W / 2 - 2.0 - run]], 1.07, steel);
      return bake(root);
    },
  });

  /* ======================================================================================
   * HYPERBOLIC COOLING TOWER, natural draft: a reinforced concrete hyperboloid shell with its
   * throat at about 78 percent of the height, raker columns in a lattice of Vs under the shell,
   * the ring beam, a cold water basin, the fill showing dark through the columns.
   * ==================================================================================== */
  function streakTex() {
    return ctex('streak', 512, 512, (x, w, h) => {
      const r = K.rng(4242);
      x.fillStyle = '#b8b3a8'; x.fillRect(0, 0, w, h);
      for (let j = 0; j < h; j += 32) { x.fillStyle = 'rgba(0,0,0,0.05)'; x.fillRect(0, j, w, 2); x.fillStyle = 'rgba(255,255,255,0.04)'; x.fillRect(0, j + 2, w, 2); }
      for (let i = 0; i < 220; i++) {
        const sx = r() * w, len = 40 + r() * 460, a = 0.03 + r() * 0.12, sw = 1 + r() * 7;
        const g = x.createLinearGradient(0, 0, 0, len); g.addColorStop(0, 'rgba(40,36,30,' + a + ')'); g.addColorStop(1, 'rgba(40,36,30,0)');
        x.fillStyle = g; x.save(); x.translate(sx, r() * h); x.fillRect(0, 0, sw, len); x.translate(0, -h); x.fillRect(0, 0, sw, len); x.restore();
      }
      speckle(x, w, h, 17, 0.06);
    });
  }
  K.define('hyperbolic_cooling_tower', {
    size: [125, 150.7, 125],
    options: { height: 150, plume: false },
    note: 'Natural draft hyperbolic cooling tower in weathered concrete, 120 m and up (default 150): hyperboloid shell, V raker columns, basin, dark fill inside. plume:true adds a soft vapour plume.',
    make(o, r) {
      const root = new THREE.Group();
      const Ht = Math.max(100, o.height), a = 0.23 * Ht, Rb = 0.39 * Ht, y0 = 0.78 * Ht, ys = 0.072 * Ht;
      const b = (y0 - ys) / Math.sqrt((Rb / a) ** 2 - 1);
      const rad = (y) => a * Math.sqrt(1 + ((y - y0) / b) ** 2);
      const t = 0.45, N = 60, prof = [];
      for (let i = 0; i <= N; i++) { const y = ys + (Ht - ys) * i / N; prof.push([rad(y) + (i === 0 ? 0.9 : 0), y]); }
      const lip = [[rad(Ht) + 0.9, Ht - 1.6], [rad(Ht) + 0.9, Ht], [rad(Ht) - t - 0.2, Ht]];
      const outerPts = prof.slice(0, N).concat(lip);
      const innerPts = prof.slice().reverse().map((p) => [p[0] - t, p[1]]);
      const shellM = lmat('shellConc', () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.93, map: streakTex() }));
      const innerM = std('shellIn', { color: 0x4a4740, roughness: 0.95 });
      const seg = 144;
      function lathe(pts, mat, flip) {
        const g = new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(p[0], p[1])), seg);
        const uv = g.attributes.uv, pos = g.attributes.position;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * TAU * Rb * 0.72 / 24, pos.getY(i) / 24);
        const m = new THREE.Mesh(g, mat); if (flip) m.material = mat; root.add(m); return m;
      }
      lathe(outerPts, shellM);
      lathe(innerPts.concat([[rad(ys) - t, ys]]), lmat('shellInDS', () => { const m = innerM.clone(); m.side = THREE.BackSide; return m; }));
      // ring beam and raker columns: pairs leaning both ways form the V lattice
      const rb = new THREE.Mesh(new THREE.TorusGeometry(rad(ys) - t / 2, 0.9, 8, seg), concrete('#a8a399')); rb.rotation.x = Math.PI / 2; rb.position.y = ys; root.add(rb);
      const nc = 44, colM = concrete('#a39e94');
      for (let i = 0; i < nc; i++) {
        const ang = i * TAU / nc, top = rad(ys) - t / 2, bot = Rb + 1.2, d = Math.PI / nc;
        for (const s of [-1, 1]) {
          const a0 = ang, a1 = ang + s * d;
          bar([Math.cos(a0) * bot, 0, Math.sin(a0) * bot], [Math.cos(a1) * top, ys, Math.sin(a1) * top], 0.45, colM, root, 8);
        }
        cyl(0.9, 1.1, 0.6, colM, Math.cos(ang) * bot, 0, Math.sin(ang) * bot, 8, root);
      }
      // basin wall, water, the fill deck and its supports inside
      const bw = new THREE.Mesh(new THREE.CylinderGeometry(Rb + 4, Rb + 4, 1.4, seg, 1, true), concrete('#a8a49b'));
      bw.position.y = 0.7; root.add(bw);
      const wr = new THREE.Mesh(new THREE.RingGeometry(Rb + 3.6, Rb + 4, seg), concrete('#a8a49b')); wr.rotation.x = -Math.PI / 2; wr.position.y = 1.4; root.add(wr);
      const water = new THREE.Mesh(new THREE.CircleGeometry(Rb + 3.6, seg), std('ctwater', { color: 0x2c3a3b, metalness: 0.3, roughness: 0.06 }));
      water.rotation.x = -Math.PI / 2; water.position.y = 0.9; root.add(water);
      cyl(rad(ys + 3) - 1, rad(ys + 3) - 1, 3.2, std('fill', { color: 0x1f2120, roughness: 1 }), 0, ys - 1.5, 0, 72, root);
      for (let i = 0; i < 36; i++) { const ang = i * TAU / 36 + 0.05, rr0 = rad(ys) * 0.85;
        cyl(0.35, 0.35, ys - 1.5, colM, Math.cos(ang) * rr0, 0, Math.sin(ang) * rr0, 6, root); }
      // aircraft warning lamps and a service ladder track up the outside
      for (let i = 0; i < 4; i++) { const ang = i * TAU / 4 + 0.4, R = rad(Ht) + 1.0;
        cbox(0.4, 0.5, 0.4, lamp(0xff2a1a, 3), Math.cos(ang) * R, Ht + 0.25, Math.sin(ang) * R, root); }
      if (o.plume) {
        const pm = lmat('plume', () => new THREE.MeshStandardMaterial({ color: 0xf2f0ec, roughness: 1, transparent: true, opacity: 0.2, depthWrite: false }));
        for (let i = 0; i < 70; i++) {
          const k = i / 70, rr1 = rad(Ht) * (0.55 + k * 0.9) * (0.6 + r() * 0.5);
          const s = new THREE.Mesh(new THREE.IcosahedronGeometry(rr1, 2), pm);
          s.position.set((r() - 0.3) * rad(Ht) * 0.6 + k * Ht * 0.9, Ht + 6 + k * Ht * 0.55 + (r() - 0.5) * 12, (r() - 0.5) * rad(Ht) * 0.8);
          s.scale.set(1, 0.7, 1); s.userData.keep = true; s.castShadow = false; root.add(s);
        }
      }
      return bake(root);
    },
  });

  /* ======================================================================================
   * WATER TOWER. The Texas elevated tank. 'legs': a spheroid tank on six battered tubular legs
   * with struts and rod bracing, a central riser, a balcony, a conical roof with finial.
   * 'pedestal': a fluted steel column carrying a bowl. The town band is painted on the tank.
   * ==================================================================================== */
  function nameTex(name, star, ink, paintC) {
    return ctex('wtname|' + name + '|' + star + '|' + ink + '|' + paintC, 2048, 256, (x, w, h) => {
      x.fillStyle = rgb(paintC, 1); x.fillRect(0, 0, w, h);
      speckle(x, w, h, 23, 0.03);
      const inkS = rgb(ink, 1);
      for (const cx of [0, w * 0.5, w]) {                      // back (wrapping at the seam) and front
        let tw = 0;
        if (name) tw = strokeText(x, name, cx + (star ? 60 : 0), h * 0.5, h * 0.44, inkS, 1.35);
        if (star) { starPath(x, cx + (name ? 60 - tw / 2 - 125 : 0), h * 0.5, h * 0.3); x.fillStyle = inkS; x.fill(); }
      }
    });
  }
  const TX_COLOURS = [0xe9eae6, 0xdfe7ec, 0xd9e3e8, 0xefe9da, 0xc9dbe6];
  K.define('water_tower', {
    size: [18.8, 41.2, 21.4],
    options: { style: 'legs', name: 'TEXAS', star: true, color: null, ink: 0x1e3a6b, antennas: null },
    note: 'Texas elevated water tank, 45 m. style "legs" (spheroid on six legs, balcony, riser) or "pedestal" (fluted column and bowl). name paints the town band front and back ("" for none), star adds a lone star.',
    make(o, r) {
      const root = new THREE.Group();
      const col = o.color != null ? o.color : pick(r, TX_COLOURS);
      const pm = paint(col, 0.42, 0.2);
      const band = (o.name || o.star) ? lmat('wtband' + o.name + o.star + col + o.ink, () => new THREE.MeshStandardMaterial({
        color: 0xffffff, roughness: 0.42, metalness: 0.2, map: nameTex(o.name || '', !!o.star, o.ink, col) })) : pm;
      const legs = o.style !== 'pedestal';
      let yT, R, shellH;
      function tankLathe(prof, mat, phiStart) {
        const g = new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 96, phiStart || 0);
        const m = new THREE.Mesh(g, mat); root.add(m); return m;
      }
      if (legs) {
        yT = 32; R = 7.8; shellH = 3.2;
        const bot = [], top = [];
        for (let i = 0; i <= 16; i++) { const a = -Math.PI / 2 + (i / 16) * Math.PI / 2; bot.push([Math.cos(a) * R + 0.001, yT + Math.sin(a) * 5.2]); }
        tankLathe(bot, pm);
        // the shell band carries the lettering; u = 0.5 faces +z with phiStart = pi
        const sh = new THREE.LatheGeometry([new THREE.Vector2(R, yT), new THREE.Vector2(R, yT + shellH)], 128, Math.PI);
        root.add(new THREE.Mesh(sh, band));
        for (let i = 0; i <= 12; i++) { const a = (i / 12) * Math.PI / 2; top.push([Math.cos(a) * R + 0.001, yT + shellH + Math.sin(a) * 3.6]); }
        tankLathe(top, pm);
        cyl(0.35, 0.5, 0.9, pm, 0, yT + shellH + 3.5, 0, 16, root);
        cyl(0.55, 0.55, 0.08, pm, 0, yT + shellH + 4.35, 0, 16, root);
        cyl(0.04, 0.04, 1.6, galv(), 0, yT + shellH + 4.4, 0, 6, root);
        // legs: six, battered in from 9.5 m at grade to the shell at R
        const nL = 6, legs0 = [], legM = pm;
        for (let i = 0; i < nL; i++) {
          const a = i * TAU / nL + Math.PI / 6, b0 = [Math.cos(a) * 9.6, 0, Math.sin(a) * 9.6], b1 = [Math.cos(a) * (R - 0.1), yT, Math.sin(a) * (R - 0.1)];
          bar(b0, b1, 0.42, legM, root, 16); legs0.push([b0, b1]);
          cyl(0.9, 1.1, 0.6, concrete(), b0[0], 0, b0[2], 12, root);
        }
        const at = (i, t) => { const [p, q] = legs0[i % nL]; return [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, p[2] + (q[2] - p[2]) * t]; };
        const tiers = [0, 0.36, 0.7, 1.0];
        for (let k = 1; k < tiers.length; k++) for (let i = 0; i < nL; i++) {
          if (k < tiers.length - 1) bar(at(i, tiers[k]), at(i + 1, tiers[k]), 0.16, legM, root, 10);
          bar(at(i, tiers[k - 1] + (k === 1 ? 0.02 : 0)), at(i + 1, tiers[k] - 0.02), 0.03, galv(), root, 5);
          bar(at(i + 1, tiers[k - 1] + (k === 1 ? 0.02 : 0)), at(i, tiers[k] - 0.02), 0.03, galv(), root, 5);
        }
        cyl(0.9, 0.9, yT - 4.8, pm, 0, 0, 0, 24, root);                                   // central riser
        cyl(1.4, 1.4, 1.2, concrete(), 0, 0, 0, 20, root);
        // balcony at the shell's foot: deck ring, rail, brackets
        const deck = new THREE.Mesh(new THREE.RingGeometry(R, R + 0.9, 96), galv()); deck.rotation.x = -Math.PI / 2; deck.position.y = yT - 0.05; root.add(deck);
        const rail = [], rr2 = R + 0.88;
        for (let i = 0; i <= 48; i++) { const a = i * TAU / 48; rail.push([Math.cos(a) * rr2, yT - 0.05, Math.sin(a) * rr2]); }
        railing(root, rail, 1.07, galv(), 1.5, 0.02);
        for (let i = 0; i < 24; i++) { const a = i * TAU / 24; sbar([Math.cos(a) * R, yT - 0.9, Math.sin(a) * R], [Math.cos(a) * (R + 0.85), yT - 0.08, Math.sin(a) * (R + 0.85)], 0.05, 0.05, galv(), root); }
        // ladder up one leg to the balcony, and over the roof
        const la = legs0[1];
        ladder(root, (la[0][0] + la[1][0]) / 2 * 0.9, 2.5, yT - 0.2, (la[0][2] + la[1][2]) / 2 * 0.9, galv(), true, Math.atan2(la[0][0], la[0][2]));
      } else {
        // pedestal: fluted column 6.4 m across, flaring into a bowl
        yT = 30; R = 10.5; shellH = 4.2;
        const colH = 26, cr = 3.2, fl = 24;
        const cg = new THREE.CylinderGeometry(cr, cr * 1.18, colH, fl * 8, 8, true);
        const pos = cg.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const x = pos.getX(i), z = pos.getZ(i), ang = Math.atan2(z, x), k = 1 - 0.045 * Math.pow(Math.abs(Math.cos(ang * fl / 2)), 0.6);
          pos.setX(i, x * k); pos.setZ(i, z * k);
        }
        cg.computeVertexNormals();
        const cm = new THREE.Mesh(cg, pm); cm.position.y = colH / 2; root.add(cm);
        cyl(cr * 1.3, cr * 1.3, 0.5, concrete(), 0, 0, 0, 32, root);
        tbox(1.0, 2.2, 0.3, paint(0x5a5f63, 0.5, 0.3), 0, 0.3, cr * 1.13, root, 0, 0.02);     // access door
        const cone = []; for (let i = 0; i <= 14; i++) { const t = i / 14; cone.push([cr + (R - cr) * Math.pow(t, 0.85), colH + (yT - colH) * t + 0.4 * Math.sin(t * Math.PI)]); }
        tankLathe(cone, pm);
        const sh = new THREE.LatheGeometry([new THREE.Vector2(R, yT), new THREE.Vector2(R, yT + shellH)], 128, Math.PI);
        root.add(new THREE.Mesh(sh, band));
        const roof = []; for (let i = 0; i <= 10; i++) { const t = i / 10; roof.push([R * (1 - t) + 0.001, yT + shellH + 2.2 * Math.sin(t * Math.PI / 2)]); }
        tankLathe(roof, pm);
        const rail = []; for (let i = 0; i <= 24; i++) { const a = i * TAU / 24; rail.push([Math.cos(a) * 2.4, yT + shellH + 2.1, Math.sin(a) * 2.4]); }
        railing(root, rail, 1.07, galv(), 1.5, 0.02);
        cyl(0.5, 0.5, 0.8, pm, 0, yT + shellH + 2.1, 0, 16, root);
      }
      // antennas: sector panels on a ring near the top, cable runs
      // true always carries them, false never, null (the default) is the seeded 4 in 5 it always was
      const roll = o.antennas === false ? 1 : r();
      if (o.antennas === true || (o.antennas == null && roll < 0.8)) {
        const ay = legs ? yT + shellH + 0.6 : yT + shellH + 0.2, aR = legs ? R - 0.6 : R - 1.2;
        for (let i = 0; i < 9; i++) {
          const a = (Math.floor(i / 3) * TAU / 3) + (i % 3 - 1) * 0.12 + 0.5;
          const m = tbox(0.3, 1.8, 0.12, std('antenna', { color: 0xdcdcd6, roughness: 0.6 }), Math.cos(a) * aR, ay, Math.sin(a) * aR, root, 0, 0.03);
          m.rotation.y = -a + Math.PI / 2;
        }
      }
      return bake(root);
    },
  });

  /* ======================================================================================
   * PUMP JACK. A conventional (Class I) beam pumping unit, about a 228 size with an 86 to 100
   * inch stroke: skid, four leg samson post, walking beam, horsehead whose face is an arc
   * centred on the saddle bearing, bridle and carrier bar, polished rod into the stuffing box,
   * equalizer and pitman arms, crank arms with counterweights, gear reducer, belt guard,
   * electric prime mover. `crank` in degrees poses it; the beam is solved from the linkage.
   * ==================================================================================== */
  K.define('pump_jack', {
    size: [12, 7.4, 3],
    options: { crank: 40, color: null, head: null, guard: null },
    note: 'Conventional beam pumping unit, true linkage: crank (degrees) poses crank, pitmans, beam, horsehead, bridle and polished rod together. Well on +x, prime mover on -x, side profile faces +z.',
    make(o, r) {
      const root = new THREE.Group();
      const col = o.color != null ? o.color : pick(r, [0x5e6b52, 0x3e5b74, 0x7e8488, 0x8e3a2c, 0x33404b, 0x6c6a4a]);
      const headC = o.head != null ? o.head : (r() < 0.45 ? col : pick(r, [0x1f2224, 0xd6a824, 0xa33b28]));
      const P = paint(col, 0.55, 0.35), HP = paint(headC, 0.5, 0.35), steel = darkSteel();
      const ox = -0.6;                                           // shifts the unit so the footprint centres
      const S = [1.2 + ox, 6.3], A = 3.8, C = 3.0, E = 0.4, Kc = [-1.9 + ox, 2.2], Rk = 1.05;
      const xw = S[0] + A;
      const tailAt = (phi) => [S[0] + Math.cos(phi) * -C - Math.sin(phi) * -E, S[1] + Math.sin(phi) * -C + Math.cos(phi) * -E];
      const T0 = tailAt(0), Lp = Math.hypot(T0[0] - Kc[0], T0[1] - Kc[1]);
      const th = (o.crank || 0) * D2R, pin = [Kc[0] + Rk * Math.cos(th), Kc[1] + Rk * Math.sin(th)];
      const f = (phi) => { const t = tailAt(phi); return Math.hypot(t[0] - pin[0], t[1] - pin[1]) - Lp; };
      let lo = -0.6, hi = 0.6;
      for (let i = 0; i < 50; i++) { const m = (lo + hi) / 2; if (f(lo) * f(m) <= 0) hi = m; else lo = m; }
      const phi = (lo + hi) / 2, T = tailAt(phi);
      // pad and skid: two I beam rails with cross members
      tbox(9.4, 0.25, 3.0, concrete('#aba79e'), -1.0 + ox, 0, 0, root, 3);
      const ib = (x0, x1, z, h, w) => {
        tbox(x1 - x0, 0.03, w, P, (x0 + x1) / 2, 0.25, z, root); tbox(x1 - x0, 0.03, w, P, (x0 + x1) / 2, 0.25 + h - 0.03, z, root);
        tbox(x1 - x0, h - 0.06, 0.02, P, (x0 + x1) / 2, 0.28, z, root);
      };
      for (const z of [-0.75, 0.75]) ib(-5.4 + ox, 3.0 + ox, z, 0.36, 0.22);
      for (let x = -5.2 + ox; x <= 2.9 + ox; x += 1.35) tbox(0.16, 0.3, 1.3, P, x, 0.28, 0, root);
      // samson post: four legs, bracing, the ladder and a small platform
      const top = [S[0], S[1] - 0.55];
      const legs = [[S[0] + 1.1, 0.61, 0.95], [S[0] + 1.1, 0.61, -0.95], [S[0] - 1.55, 0.61, 0.9], [S[0] - 1.55, 0.61, -0.9]];
      legs.forEach((l) => sbar([l[0], l[1], l[2]], [top[0] + (l[0] > S[0] ? 0.12 : -0.12), top[1], Math.sign(l[2]) * 0.26], 0.2, 0.2, P, root));
      for (const t of [0.35, 0.65]) {
        const at = (l) => [l[0] + (top[0] - l[0]) * t, l[1] + (top[1] - l[1]) * t, l[2] + (Math.sign(l[2]) * 0.26 - l[2]) * t];
        sbar(at(legs[0]), at(legs[1]), 0.08, 0.08, P, root); sbar(at(legs[2]), at(legs[3]), 0.08, 0.08, P, root);
        sbar(at(legs[0]), at(legs[2]), 0.07, 0.07, P, root); sbar(at(legs[1]), at(legs[3]), 0.07, 0.07, P, root);
      }
      tbox(0.7, 0.35, 0.8, P, top[0], top[1] - 0.1, 0, root, 0, 0.02);                // saddle bearing block
      ladder(root, S[0] + 0.62, 0.61, top[1] - 0.6, 1.02, galv(), false, Math.PI / 2 - 0.28);
      // the walking beam group, rotated about the saddle
      const beam = grp(root); beam.position.set(S[0], S[1], 0); beam.rotation.z = phi;
      const bl0 = -C - 0.35, bl1 = A - 0.9, bh = 0.85;
      tbox(bl1 - bl0, 0.045, 0.34, P, (bl0 + bl1) / 2, bh / 2 - 0.045, 0, beam); tbox(bl1 - bl0, 0.045, 0.34, P, (bl0 + bl1) / 2, -bh / 2, 0, beam);
      tbox(bl1 - bl0, bh - 0.09, 0.025, P, (bl0 + bl1) / 2, -bh / 2 + 0.045, 0, beam);
      for (let x = bl0 + 0.4; x < bl1; x += 0.9) for (const s of [-1, 1]) cbox(0.02, bh - 0.1, 0.15, P, x, 0, s * 0.085, beam);
      hcyl(0.22, 0.6, steel, 0, -bh / 2 - 0.12, 0, 'z', 20, beam);                    // centre bearing
      // equalizer and tail bearing
      hcyl(0.18, 0.5, steel, -C, -E, 0, 'z', 18, beam);
      tbox(0.45, 0.28, 1.85, P, -C, -E - 0.2, 0, beam, 0, 0.02);
      // horsehead: an arc face of radius A about the saddle, from +13 deg to -32 deg
      const hs = new THREE.Shape(), a1 = 13 * D2R, a2 = -32 * D2R;
      hs.moveTo(A - 1.45, bh / 2);
      for (let i = 0; i <= 24; i++) { const a = a1 + (a2 - a1) * i / 24; hs.lineTo(Math.cos(a) * A, Math.sin(a) * A); }
      hs.quadraticCurveTo(A - 1.0, -1.35, A - 1.45, -bh / 2);
      hs.lineTo(A - 1.45, bh / 2);
      const hg = new THREE.ExtrudeGeometry(hs, { depth: 0.46, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 2, curveSegments: 12 });
      hg.translate(0, 0, -0.23);
      beam.add(new THREE.Mesh(hg, HP));
      // the face plate with its rope grooves (two flanges proud of the face)
      for (const s of [-1, 0, 1]) {
        const pts = []; for (let i = 0; i <= 24; i++) { const a = a1 + (a2 - a1) * i / 24; pts.push(new THREE.Vector2(Math.cos(a) * (A + (s ? 0.06 : 0.015)), Math.sin(a) * (A + (s ? 0.06 : 0.015)))); }
        const fs = new THREE.Shape(pts.concat(pts.slice().reverse().map((p) => p.clone().multiplyScalar((A - 0.03) / p.length()))));
        const fg = new THREE.ExtrudeGeometry(fs, { depth: s ? 0.025 : 0.55, bevelEnabled: false, curveSegments: 4 });
        fg.translate(0, 0, s ? s * 0.27 - 0.0125 : -0.275);
        beam.add(new THREE.Mesh(fg, HP));
      }
      tbox(0.4, 0.5, 0.5, HP, A - 1.7, -0.25, 0, beam, 0, 0.02);                    // head latch
      // bridle: two wire ropes over the face, dropping plumb at xw
      const wire = std('wire', { color: 0x6a6c6c, metalness: 0.8, roughness: 0.4 });
      const hang0 = S[1] - 2.35, wrapped = A * (a1 + phi), Lrope = (S[1] - hang0) + A * a1;
      const carrierY = S[1] - (Lrope - wrapped);
      for (const z of [-0.14, 0.14]) {
        const pts = [];
        for (let i = 0; i <= 10; i++) { const a = (a1 + phi) - (a1 + phi) * i / 10; pts.push([S[0] + Math.cos(a) * (A + 0.03), S[1] + Math.sin(a) * (A + 0.03), z]); }
        pts.push([xw + 0.03, carrierY + 0.12, z]);
        pipe(pts, 0.013, wire, root);
      }
      tbox(0.16, 0.12, 0.5, steel, xw, carrierY, 0, root, 0, 0.01);                   // carrier bar
      cyl(0.05, 0.05, 0.12, steel, xw, carrierY + 0.12, 0, 12, root);                  // rod clamp
      cyl(0.019, 0.019, carrierY + 0.4 - 1.25, chrome(), xw, 1.25, 0, 12, root);     // polished rod
      // wellhead: casing head, tubing spool, pumping tee, stuffing box, flowline
      const wh = std('wellhead', { color: 0x6d7275, metalness: 0.5, roughness: 0.5 });
      tbox(1.4, 0.1, 1.4, concrete(), xw, 0, 0, root, 3);
      cyl(0.17, 0.17, 0.45, wh, xw, 0, 0, 20, root); flange(0.26, xw, 0.45, 0, 'y', wh, root);
      cyl(0.12, 0.12, 0.35, wh, xw, 0.47, 0, 20, root); flange(0.2, xw, 0.82, 0, 'y', wh, root);
      cyl(0.08, 0.08, 0.25, wh, xw, 0.84, 0, 16, root);
      hcyl(0.075, 0.5, wh, xw, 0.98, 0.22, 'z', 16, root);
      valve(0.075, xw, 0.98, 0.55, 'z', wh, std('vwheel', { color: 0xc03a2b, roughness: 0.5 }), root);
      pipe([[xw, 0.98, 0.7], [xw, 0.98, 1.4], [xw, 0.15, 1.4], [xw - 3, 0.15, 1.4]], 0.05, wh, root);
      cyl(0.09, 0.07, 0.18, wh, xw, 1.09, 0, 16, root);
      for (const s of [-1, 1]) bar([xw, 1.18, 0], [xw + s * 0.2, 1.18, 0], 0.012, wh, root, 6);
      cyl(0.075, 0.075, 0.22, wh, xw, 1.12, 0, 16, root);
      // gear reducer on its base, the crank arms and counterweights, the pitmans
      const gx = Kc[0], gy = Kc[1];
      tbox(1.7, gy - 0.9 - 0.61, 1.2, P, gx - 0.2, 0.61, 0, root, 0, 0.02);           // sub base
      const box = tbox(1.9, 1.05, 1.0, P, gx - 0.25, gy - 0.9, 0, root, 0, 0.12);     // reducer housing
      tbox(2.0, 0.08, 1.1, P, gx - 0.25, gy - 0.28, 0, root, 0, 0.02);                // split line flange
      hcyl(0.42, 1.0, P, gx, gy, 0, 'z', 24, root);
      hcyl(0.1, 1.9, steel, gx, gy, 0, 'z', 16, root);                                 // crankshaft
      hcyl(0.3, 0.96, P, gx - 0.95, gy - 0.5, 0, 'z', 20, root);
      for (const s of [-1, 1]) {
        const z = s * 0.72;
        const arm = grp(root); arm.position.set(gx, gy, z); arm.rotation.z = th;
        tbox(Rk + 0.45, 0.34, 0.1, P, (Rk + 0.45) / 2 - 0.2, -0.17, 0, arm, 0, 0.02);
        hcyl(0.16, 0.14, P, 0, 0, 0, 'z', 20, arm);
        // counterweights: two heavy slabs on the arm's outer face, outboard of the shaft
        for (const [x0, w] of [[-0.55, 0.62], [0.1, 0.5]]) {
          const cs = new THREE.Shape();
          cs.moveTo(x0, -0.5); cs.lineTo(x0 + w, -0.42); cs.lineTo(x0 + w, 0.42); cs.lineTo(x0, 0.5); cs.lineTo(x0, -0.5);
          const cg = new THREE.ExtrudeGeometry(cs, { depth: 0.22, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.02, bevelSegments: 1 });
          const m = new THREE.Mesh(cg, P); m.rotation.z = Math.PI; m.position.z = s > 0 ? 0.05 : -0.27; arm.add(m);
        }
        hcyl(0.07, 0.25, steel, Rk, 0, s * 0.08, 'z', 14, arm);                     // wrist pin
        // pitman arm: from the wrist pin up to the equalizer end
        const pz = s * 0.84;
        sbar([pin[0], pin[1], pz], [T[0], T[1] - 0.15, pz], 0.14, 0.2, P, root);
        hcyl(0.1, 0.18, steel, T[0], T[1] - 0.15, pz, 'z', 14, root);
      }
      // brake: drum on the input shaft, lever up the side
      hcyl(0.34, 0.12, steel, gx - 0.95, gy - 0.5, -0.62, 'z', 24, root);
      bar([gx - 1.4, 0.61, -0.95], [gx - 1.25, 2.0, -0.95], 0.03, paint(0xd8b24a, 0.5, 0.2), root, 6);
      // prime mover: a TEFC electric motor on a slide base, belt guard over the V belts
      const mx = -4.55 + ox, my = 0.95;
      tbox(1.3, 0.2, 1.0, P, mx, 0.61, 0, root);
      const mm = std('motor', { color: 0x2f4f6d, metalness: 0.35, roughness: 0.5 });
      hcyl(0.34, 0.8, mm, mx, my + 0.12, -0.05, 'z', 24, root);
      for (let k = 0; k < 14; k++) { const a = k * TAU / 14; cbox(0.05, 0.02, 0.72, mm, mx + Math.cos(a) * 0.36, my + 0.12 + Math.sin(a) * 0.36, -0.05, root, [0, 0, a]); }
      hcyl(0.3, 0.14, mm, mx, my + 0.12, -0.52, 'z', 24, root);
      tbox(0.3, 0.25, 0.2, mm, mx, my + 0.42, 0.1, root, 0, 0.02);
      const gp = [gx - 0.95, gy - 0.5], mp = [mx, my + 0.12];
      const guardC = o.guard != null ? o.guard : (r() < 0.5 ? col : 0xd8a322);
      const bg = new THREE.Shape(), gl = Math.hypot(gp[0] - mp[0], gp[1] - mp[1]), ga = Math.atan2(gp[1] - mp[1], gp[0] - mp[0]);
      bg.absarc(0, 0, 0.32, Math.PI / 2, -Math.PI / 2, false); bg.lineTo(gl, -0.6); bg.absarc(gl, 0, 0.6, -Math.PI / 2, Math.PI / 2, false); bg.lineTo(0, 0.32);
      const bgg = new THREE.ExtrudeGeometry(bg, { depth: 0.22, bevelEnabled: true, bevelThickness: 0.015, bevelSize: 0.015, bevelSegments: 1, curveSegments: 16 });
      const bgm = new THREE.Mesh(bgg, paint(guardC, 0.5, 0.3)); bgm.position.set(mp[0], mp[1], 0.52); bgm.rotation.z = ga; root.add(bgm);
      // controller on a stand, conduit to the motor
      tbox(0.6, 0.8, 0.3, std('panelGrey', { color: 0x9da2a4, metalness: 0.4, roughness: 0.5 }), -6.0 + ox, 1.0, 1.3, root, 0, 0.02);
      for (const s of [-1, 1]) bar([-6.0 + ox + s * 0.25, 0, 1.3], [-6.0 + ox + s * 0.25, 1.1, 1.3], 0.03, galv(), root, 6);
      pipe([[-6.0 + ox, 1.0, 1.3], [-6.0 + ox, 0.4, 1.3], [mx, 0.4, 0.55], [mx, my + 0.3, 0.2]], 0.02, galv(), root);
      tbox(0.34, 0.24, 0.02, std('placard', { color: 0xf1efe8, roughness: 0.6 }), -6.0 + ox, 1.3, 1.46, root);
      return bake(root);
    },
  });

  /* ======================================================================================
   * OIL TANK BATTERY. Stock tanks (400 bbl: 12 ft across, 20 ft tall) in a row inside a steel
   * containment wall, a walkway across the tops with a stair, thief hatches and vents, a
   * load line manifold, a heater treater, a two phase separator and a combustor outside.
   * ==================================================================================== */
  K.define('oil_tank', {
    size: [36.9, 7.75, 13.5],
    options: { tanks: 4, color: null },
    note: 'Permian tank battery: stock tanks in a steel containment wall with walkway and stair, thief hatches, vents, load line manifold; heater treater, separator and combustor alongside.',
    make(o, r) {
      const root = new THREE.Group();
      const n = clamp(Math.round(o.tanks), 1, 10), R = 1.83, H = 6.1, pitch = 4.5;
      const col = o.color != null ? o.color : pick(r, [0xb9a27b, 0x46543f, 0x2d2e2e, 0xd9d4c4, 0x8a6b4a, 0x6b7a82]);
      const TM = paint(col, 0.6, 0.25), steel = paint(0xb7b9b6, 0.5, 0.5);
      const L = n * pitch, zc = -1.5;
      // containment: a steel ring wall on a gravel pad, a liner floor
      tbox(L + 13, 0.15, 13.5, gravel(), 3.2, 0, 0, root, 2);
      const cw = std('contain', { color: 0x6f6a5f, metalness: 0.4, roughness: 0.6 });
      const x0 = -L / 2 - 1.4, x1 = L / 2 + 1.4, z0 = zc - 3.2, z1 = zc + 3.4;
      for (const [a, b] of [[[x0, z0], [x1, z0]], [[x1, z0], [x1, z1]], [[x1, z1], [x0, z1]], [[x0, z1], [x0, z0]]]) {
        const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
        const m = tbox(len, 0.9, 0.06, cw, (a[0] + b[0]) / 2, 0.15, (a[1] + b[1]) / 2, root);
        m.rotation.y = -Math.atan2(b[1] - a[1], b[0] - a[0]);
        for (let k = 0; k <= Math.ceil(len / 2); k++) { const t = k / Math.ceil(len / 2);
          const p = cbox(0.1, 0.9, 0.14, cw, a[0] + (b[0] - a[0]) * t, 0.6, a[1] + (b[1] - a[1]) * t, root); p.rotation.y = m.rotation.y; }
      }
      tbox(x1 - x0 - 0.1, 0.02, z1 - z0 - 0.1, std('liner', { color: 0x2a2b2c, roughness: 0.7 }), (x0 + x1) / 2, 0.15, (z0 + z1) / 2, root);
      // tanks: shell courses, roof cone, thief hatch, vent, manway, ladder gauge board
      for (let i = 0; i < n; i++) {
        const x = -L / 2 + (i + 0.5) * pitch;
        tbox(R * 2.2, 0.2, R * 2.2, concrete(), x, 0.15, zc, root, 3).geometry;
        cyl(R, R, H, TM, x, 0.35, zc, 48, root);
        for (let k = 1; k < 3; k++) { const ring = new THREE.Mesh(new THREE.TorusGeometry(R + 0.005, 0.012, 4, 48), TM); ring.rotation.x = Math.PI / 2; ring.position.set(x, 0.35 + k * H / 3, zc); root.add(ring); }
        const cone = new THREE.Mesh(new THREE.CylinderGeometry(0.2, R + 0.03, 0.35, 48), TM); cone.position.set(x, 0.35 + H + 0.175, zc); root.add(cone);
        cyl(0.26, 0.26, 0.28, TM, x + 0.6, 0.35 + H + 0.1, zc + 0.5, 16, root);            // thief hatch
        cyl(0.3, 0.3, 0.05, TM, x + 0.6, 0.35 + H + 0.38, zc + 0.5, 16, root);
        pipe([[x - 0.5, 0.35 + H + 0.2, zc], [x - 0.5, 0.35 + H + 1.0, zc], [x - 0.8, 0.35 + H + 1.2, zc]], 0.05, TM, root); // gooseneck vent
        hcyl(0.32, 0.12, TM, x, 0.95, zc + R + 0.03, 'z', 20, root);                       // manway
        for (let k = 0; k < 12; k++) { const a = k * TAU / 12; cyl(0.015, 0.015, 0.05, galv(), x + Math.cos(a) * 0.28, 0.95 + Math.sin(a) * 0.28 - 0.025, zc + R + 0.1, 5, root).rotation.x = Math.PI / 2; }
        // bottom outlet with a valve to the load line
        pipe([[x + 0.8, 0.6, zc + R - 0.2], [x + 0.8, 0.6, zc + R + 0.9], [x + 0.8, 0.45, zc + R + 0.9]], 0.05, steel, root);
        valve(0.05, x + 0.8, 0.6, zc + R + 0.55, 'z', steel, std('vwheel', { color: 0xc03a2b, roughness: 0.5 }), root);
        // equalizer line to the next tank
        if (i < n - 1) pipe([[x + R - 0.1, 5.2, zc - 0.5], [x + pitch - R + 0.1, 5.2, zc - 0.5]], 0.06, steel, root);
        // gauge board
        cbox(0.1, H - 0.5, 0.05, galv(), x - 1.3, 0.35 + H / 2, zc + R - 0.55, root, [0, 0.6, 0]);
      }
      // load line manifold along the front, the truck load connection outside the wall
      pipe([[-L / 2 + 0.5, 0.45, zc + R + 0.9], [L / 2 + 0.5, 0.45, zc + R + 0.9], [L / 2 + 0.5, 0.45, z1 + 0.8], [L / 2 + 0.5, 1.0, z1 + 0.8]], 0.07, steel, root);
      valve(0.07, L / 2 + 0.5, 1.0, z1 + 1.05, 'z', steel, std('vwheel', { color: 0xc03a2b, roughness: 0.5 }), root);
      // walkway across the tops: grating deck on brackets, rails, a stair down the -x end
      const wy = 0.35 + H + 0.05, wz = zc - R - 0.45;
      tbox(L, 0.06, 0.9, galv(), 0, wy, wz, root);
      for (let i = 0; i < n; i++) sbar([-L / 2 + (i + 0.5) * pitch, wy - 0.6, zc - R], [-L / 2 + (i + 0.5) * pitch, wy, wz - 0.4], 0.08, 0.08, galv(), root);
      for (let i = 0; i < n - 1; i++) { const x = -L / 2 + (i + 1) * pitch; tbox(1.4, 0.06, 0.9, galv(), x, wy, zc, root); }
      railing(root, [[-L / 2 - 0.2, wy, wz - 0.45], [L / 2, wy, wz - 0.45], [L / 2, wy, wz + 0.45]], 1.07, galv(), 1.5);
      const run = (wy - 0.15) / Math.tan(42 * D2R);
      stair(root, [-L / 2 - 0.6 - run, 0.15, wz], [-L / 2 - 0.6, wy, wz], 0.8, galv());
      tbox(0.9, 0.06, 0.9, galv(), -L / 2 - 0.2, wy, wz, root);
      for (const x of [-L / 2 - 0.6, -L / 2 - 0.6 - run * 0.5]) bar([x, 0.15, wz - 0.4], [x, wy * (x === -L / 2 - 0.6 ? 1 : 0.5), wz - 0.4], 0.04, galv(), root, 6);
      // heater treater: vertical vessel, fire tube box and stack, ladder
      const hx = L / 2 + 4.2, hz = zc + 0.6, VM = paint(pick(r, [0xd9d4c4, col, 0xb4b8b8]), 0.55, 0.25);
      cyl(0.95, 0.95, 6.4, VM, hx, 0.35, hz, 36, root);
      const hcap = new THREE.Mesh(new THREE.SphereGeometry(0.95, 36, 10, 0, TAU, 0, Math.PI / 2), VM); hcap.scale.y = 0.4; hcap.position.set(hx, 6.75, hz); root.add(hcap);
      for (let k = 0; k < 4; k++) { const a = k * TAU / 4 + 0.4; bar([hx + Math.cos(a) * 0.85, 0.15, hz + Math.sin(a) * 0.85], [hx + Math.cos(a) * 0.85, 0.5, hz + Math.sin(a) * 0.85], 0.07, VM, root, 8); }
      tbox(0.8, 0.8, 0.9, VM, hx, 1.0, hz + 1.2, root, 0, 0.03);
      pipe([[hx + 0.3, 1.6, hz + 1.2], [hx + 0.3, 7.6, hz + 1.2]], 0.14, darkSteel(), root);
      cyl(0.2, 0.2, 0.15, darkSteel(), hx + 0.3, 7.6, hz + 1.2, 12, root);
      ladder(root, hx - 0.96, 0.4, 6.4, hz, galv(), true, -Math.PI / 2);
      pipe([[hx - 0.3, 5.5, hz - 0.8], [hx - 0.3, 5.5, zc - 0.5], [L / 2 - pitch / 2 + R - 0.1, 5.5, zc - 0.5]], 0.06, steel, root);
      // two phase separator on legs
      const sx = L / 2 + 7.2, sz = zc - 0.6;
      cyl(0.46, 0.46, 3.2, VM, sx, 0.9, sz, 28, root);
      for (const e of [0, 1]) { const c = new THREE.Mesh(new THREE.SphereGeometry(0.46, 28, 8, 0, TAU, 0, Math.PI / 2), VM); c.scale.y = 0.45; c.rotation.x = e * Math.PI; c.position.set(sx, e ? 0.9 : 4.1, sz); root.add(c); }
      for (let k = 0; k < 3; k++) { const a = k * TAU / 3; bar([sx + Math.cos(a) * 0.55, 0.15, sz + Math.sin(a) * 0.55], [sx + Math.cos(a) * 0.4, 1.2, sz + Math.sin(a) * 0.4], 0.05, VM, root, 6); }
      pipe([[sx, 4.3, sz], [sx, 4.7, sz], [hx, 4.7, sz], [hx, 4.7, hz - 0.95]], 0.05, steel, root);
      pipe([[sx + 0.46, 2.0, sz], [sx + 2.4, 2.0, sz], [sx + 2.4, 0.2, sz]], 0.05, steel, root);
      valve(0.05, sx + 1.3, 2.0, sz, 'x', steel, std('vwheel', { color: 0xc03a2b, roughness: 0.5 }), root);
      // combustor: a tall insulated stack on a skid, off the pad corner
      const fx = L / 2 + 8.8, fz = zc + 3.8;
      tbox(1.6, 0.2, 1.6, darkSteel(), fx, 0.15, fz, root);
      cyl(0.45, 0.5, 6.5, std('combust', { color: 0x9a9d9b, metalness: 0.5, roughness: 0.5 }), fx, 0.35, fz, 24, root);
      cyl(0.5, 0.45, 0.4, darkSteel(), fx, 6.85, fz, 24, root);
      for (const s of [-1, 1]) bar([fx + s * 0.4, 0.4, fz], [fx + s * 2.4, 0.15, fz + s * 0.4], 0.04, galv(), root, 5);
      // a lease sign on posts
      tbox(0.9, 0.6, 0.03, std('leaseSign', { color: 0xf0eee6, roughness: 0.6 }), x0 - 1.2, 1.1, z1 + 0.6, root);
      for (const s of [-1, 1]) bar([x0 - 1.2 + s * 0.35, 0.15, z1 + 0.58], [x0 - 1.2 + s * 0.35, 1.7, z1 + 0.58], 0.03, galv(), root, 5);
      return bake(root);
    },
  });

  /* ======================================================================================
   * WAREHOUSE. A tilt wall concrete distribution building: painted panels with reveals, a
   * parapet, clerestory glazing, a glazed corner office, a row of dock doors with seals,
   * bumpers and lights on +z, a concrete truck court with trailers at some doors.
   * ==================================================================================== */
  K.define('warehouse', {
    size: [156, 13.4, 126],
    options: { length: 150, depth: 80, height: 12.8, docks: null, trucks: true, color: null },
    note: 'Tilt wall distribution warehouse: painted concrete panels with reveals and accent band, clerestory glazing, glazed office corner at +x, dock doors with seals along +z, truck court with trailers.',
    make(o, r) {
      const root = new THREE.Group();
      const L = clamp(o.length, 60, 360), D = clamp(o.depth, 40, 200), Hh = o.height, court = 40;
      const zb0 = -(D + court) / 2, zb1 = zb0 + D;
      const col = o.color != null ? o.color : pick(r, [0xd8d4ca, 0xcfcbc1, 0xe2dfd6, 0xc9c6bd, 0xdad3c4]);
      const acc = pick(r, [0x5a6670, 0x2f4f6b, 0x7b3b2e, 0x3d5a4a, 0x8c8f91]);
      const wallM = lmat('tilt' + col, () => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.88,
        map: K.tex('concrete', { color: '#' + col.toString(16).padStart(6, '0') }) }));
      const revM = std('reveal' + col, { color: new THREE.Color(col).multiplyScalar(0.55).getHex(), roughness: 0.9 });
      const accM = paint(acc, 0.7, 0.05);
      tbox(L + 6, 0.08, D + 6, concrete('#b0aca3'), 0, 0, (zb0 + zb1) / 2, root, 3);
      tbox(L + 6, 0.08, court, concrete('#a9a59c'), 0, 0, zb1 + court / 2 + 3, root, 3);
      const body = K.box(L, Hh, D, wallM, 0, 0, (zb0 + zb1) / 2, 0, root); K.uvBox(body.geometry, 3);
      tbox(L - 0.4, 0.05, D - 0.4, std('tpo', { color: 0xdedcd4, roughness: 0.75 }), 0, Hh - 0.9, (zb0 + zb1) / 2, root);
      // panel joints every 9.1 m, horizontal reveals, accent band at the parapet
      const pw = 9.1;
      const faces = [[L, zb1, 0, 1], [L, zb0, Math.PI, -1]];
      for (const [len, z, rot, s] of faces) {
        const np = Math.round(len / pw);
        for (let i = 1; i < np; i++) cbox(0.04, Hh, 0.02, revM, -len / 2 + i * len / np, Hh / 2, z + s * 0.01, root);
        for (const y of [Hh - 1.6, Hh - 1.3, 4.6]) cbox(len, 0.05, 0.02, revM, 0, y, z + s * 0.01, root);
        cbox(len, 0.9, 0.03, accM, 0, Hh - 0.5, z + s * 0.012, root);
        // clerestory windows in alternate panels
        for (let i = 0; i < np; i += 2) {
          const cx = -len / 2 + (i + 0.5) * len / np;
          if (s > 0 && cx > L / 2 - 24) continue;
          wallPlane(3.6, 1.2, glass(), cx, Hh - 3.6, z + s * 0.03, rot, root);
          cbox(3.7, 0.08, 0.1, std('mullion', { color: 0x2f3337, metalness: 0.7, roughness: 0.35 }), cx, Hh - 3.64, z + s * 0.05, root);
          cbox(3.7, 0.06, 0.08, std('mullion', { color: 0x2f3337, metalness: 0.7, roughness: 0.35 }), cx, Hh - 2.37, z + s * 0.05, root);
          for (const e of [-1.8, 0, 1.8]) cbox(0.06, 1.2, 0.08, std('mullion', { color: 0x2f3337, metalness: 0.7, roughness: 0.35 }), cx + e, Hh - 3.0, z + s * 0.05, root);
        }
      }
      for (const s of [-1, 1]) {
        const x = s * L / 2, np = Math.round(D / pw);
        for (let i = 1; i < np; i++) cbox(0.02, Hh, 0.04, revM, x + s * 0.01, Hh / 2, zb0 + i * D / np, root);
        for (const y of [Hh - 1.6, Hh - 1.3, 4.6]) cbox(0.02, 0.05, D, revM, x + s * 0.01, y, (zb0 + zb1) / 2, root);
        cbox(0.03, 0.9, D, accM, x + s * 0.012, Hh - 0.5, (zb0 + zb1) / 2, root);
      }
      // dock doors along +z: 2.7 x 3.0 m at 1.2 m dock height, 3.96 m centres
      const docks = o.docks != null ? o.docks : Math.floor((L - 36) / 3.96);
      const dx0 = -L / 2 + 6;
      for (let i = 0; i < docks; i++) {
        const x = dx0 + (i + 0.5) * 3.96, open = r() < 0.18;
        wallPlane(2.74, 3.05, open ? hole() : sectionalMat(pick(r, [0xe4e5e3, 0xdadcdb])), x, 1.22, zb1 + 0.03, 0, root);
        cbox(0.28, 3.4, 0.3, rubber(), x - 1.55, 1.22 + 1.7, zb1 + 0.15, root); cbox(0.28, 3.4, 0.3, rubber(), x + 1.55, 1.22 + 1.7, zb1 + 0.15, root);
        cbox(3.4, 0.4, 0.3, rubber(), x, 1.22 + 3.25, zb1 + 0.15, root);
        for (const e of [-1, 1]) cbox(0.25, 0.45, 0.14, rubber(), x + e * 0.95, 0.95, zb1 + 0.07, root);
        cbox(1.9, 0.06, 0.06, galv(), x, 1.2, zb1 + 0.05, root);
        cbox(0.16, 0.12, 0.22, darkSteel(), x + 1.6, 4.7, zb1 + 0.1, root);
        if (i % 3 === 1) bar([x + 1.95, 0, zb1 + 0.6], [x + 1.95, 1.1, zb1 + 0.6], 0.1, paint(0xd8b24a, 0.5, 0.2), root, 10);
      }
      if (o.trucks) {
        for (let i = 0; i < docks; i++) if (r() < 0.38) trailer(root, dx0 + (i + 0.5) * 3.96, zb1 + 8.3, 0, pick(r, [0xecece8, 0xe0dfd8, 0xd8d8d2, 0xcfd2d4]), r);
      }
      // painted stall lines on the court
      for (let i = 0; i <= docks; i++) cbox(0.12, 0.01, 12, std('stripe', { color: 0xe8e2c6, roughness: 0.7 }), dx0 + i * 3.96, 0.09, zb1 + 12, root);
      // glazed two storey office at the +x front corner, entry canopy
      const ow = 22, ox = L / 2 - ow / 2 - 1;
      curtainWall(root, ox, 0.2, zb1 + 0.25, ow, 8.0, 0, 2, 1.52);
      curtainWall(root, L / 2 + 0.25, 0.2, zb1 - 8, 15, 8.0, Math.PI / 2, 2, 1.52);
      tbox(ow + 1, 1.2, 0.6, accM, ox, 8.2, zb1 + 0.3, root, 0, 0.03);
      tbox(7, 0.3, 3, accM, ox - 4, 3.6, zb1 + 1.7, root, 0, 0.03);
      for (const e of [-1, 1]) bar([ox - 4 + e * 3.2, 0, zb1 + 3], [ox - 4 + e * 3.2, 3.6, zb1 + 3], 0.1, accM, root, 10);
      // downspouts, wall packs, skylights and a few rooftop units
      for (let x = -L / 2 + 12; x < L / 2 - 26; x += 24) pipe([[x, Hh - 0.3, zb1 + 0.12], [x, 0.3, zb1 + 0.12]], 0.09, accM, root);
      for (let i = 0; i < Math.floor(L / 18); i++) for (let j = 0; j < Math.floor(D / 22); j++)
        tbox(1.2, 0.4, 2.4, std('skylight', { color: 0xd9dfe2, metalness: 0.1, roughness: 0.2 }), -L / 2 + (i + 0.5) * L / Math.floor(L / 18), Hh - 0.9, zb0 + (j + 0.5) * D / Math.floor(D / 22), root);
      for (let i = 0; i < 4; i++) tbox(3.2, 1.5, 2.0, paint(0xbfc1bf, 0.5, 0.3), L / 2 - 12 - i * 7, Hh - 0.9, zb1 - 8, root, 0, 0.04);
      return bake(root);
    },
  });
}

/* ======================================================================================
 * THE MACHINE SHOP, lifted 2026-10-21 by the weekly machine pass from carousel no. 56's chassis
 * (assets/js/deck/2026-10-21-cell.js), at the judges' named fix.
 *
 * No. 56 built its machining centre, vise, part and empty bay in the chassis because the kit had
 * no machine shop. Its turn frame was a close on the control pendant, and every judge in all three
 * panel rounds named that pendant "a rounded slab with 36 calculator keys", the chips "flat C
 * rings" and the vise "a plain block". The named fix, round 1: "Model the pendant at full detail:
 * bevel, e-stop mushroom, MPG handwheel, feed/spindle override knobs and a glass screen", and in
 * round 3 "a graphite enclosure, a knurled handwheel and recessed keys raked from the left".
 *
 *   cnc_pendant                 the control pendant on its own, at that detail, with a yoke and a
 *                               published mount point for a swing arm
 *   vertical_machining_centre   the enclosure, doors, table, vise, spindle, tool drum, stack light
 *                               and chip cart, carrying a cnc_pendant on its swing arm and, with
 *                               `chips`, curled helical ribbons rather than flat rings
 *   mill_vise                   a precision vise with a flanged cast body and clamp slots
 *   machined_housing            an illustrative pocketed aluminium part, finished or a sawn billet
 *   machine_pad                 an empty bay: epoxy pad, taped outline, levelling plates, drop cord
 *
 * NEW NAMES, not the chassis's, because no. 56's installKit returns early only on
 * `machining_centre`, and K.define throws on a second definition of any of its other names.
 * Every one is drawn to illustrate and to no maker's design. No mark or lettering is drawn.
 * Each keeps its own origin (userData.keepOrigin) at the centre of its main body on the ground,
 * and publishes the parts a frame aims at as named Object3Ds in userData, which move with it.
 * ==================================================================================== */
function installShop(K, THREE, TXT) {
  const TAU = Math.PI * 2;
  const M = {
    graphite: () => K.mat('shop_graphite', { color: 0x33373c, metalness: 0.25, roughness: 0.42 }),
    pale:     () => K.mat('shop_pale', { color: 0x8c9092, metalness: 0.2, roughness: 0.48 }),
    paint:    () => K.mat('shop_paint', { color: 0x35383d, metalness: 0.25, roughness: 0.5 }),
    plinth:   () => K.mat('shop_plinth', { color: 0x17181b, metalness: 0.15, roughness: 0.6 }),
    steel:    () => K.mat('shop_steel', { color: 0xaeb3b7, metalness: 0.9, roughness: 0.3, anisotropy: 0.5 }, true),
    iron:     () => K.mat('shop_iron', { color: 0x4a4d50, metalness: 0.85, roughness: 0.42 }),
    black:    () => K.mat('shop_black', { color: 0x111214, metalness: 0.1, roughness: 0.55 }),
    rubber:   () => K.mat('shop_rubber', { color: 0x0e0f10, metalness: 0, roughness: 0.85 }),
    chrome:   () => K.mat('shop_chrome', { color: 0xd9dde0, metalness: 1, roughness: 0.16 }),
    hole:     () => K.mat('shop_hole', { color: 0x08090a, roughness: 0.9 }),
    alu:      () => K.mat('shop_alu', { color: 0x98a2ac, metalness: 0.9, roughness: 0.32, anisotropy: 0.7, clearcoat: 0.15, clearcoatRoughness: 0.25 }, true),
    aluRaw:   () => K.mat('shop_alu_raw', { color: 0xb9bdc0, metalness: 0.95, roughness: 0.48 }),
    chip:     () => K.mat('shop_chip', { color: 0xc9cdd1, metalness: 1, roughness: 0.28 }),
    glass:    (lit) => lit ? K.mat('shop_glass_lit', { color: 0x1d2629, metalness: 0.1, roughness: 0.08, emissive: 0x9fb3b8, emissiveIntensity: 0.22 })
                           : K.mat('shop_glass', { color: 0x0a0d0f, metalness: 0.2, roughness: 0.06 }),
  };
  /* a rounded rectangle Shape, x0..x1 by y0..y1, corner radius r */
  function rrect(x0, y0, x1, y1, r) {
    const sh = new THREE.Shape();
    sh.moveTo(x0 + r, y0); sh.lineTo(x1 - r, y0); sh.quadraticCurveTo(x1, y0, x1, y0 + r); sh.lineTo(x1, y1 - r);
    sh.quadraticCurveTo(x1, y1, x1 - r, y1); sh.lineTo(x0 + r, y1); sh.quadraticCurveTo(x0, y1, x0, y1 - r); sh.lineTo(x0, y0 + r);
    sh.quadraticCurveTo(x0, y0, x0 + r, y0); return sh;
  }
  /* A BEVELLED FRAME: a rounded rectangular ring w x h with a border `b`, `depth` proud of its back
   * face, its outer and inner edges chamfered so a raking key draws a bright line along both. The
   * frame's back sits on z 0 and it faces +z. */
  function bezel(w, h, b, depth, r, mat) {
    const sh = rrect(-w / 2, -h / 2, w / 2, h / 2, r);
    sh.holes.push(new THREE.Path(rrect(-w / 2 + b, -h / 2 + b, w / 2 - b, h / 2 - b, Math.max(0.001, r - b * 0.5)).getPoints(10)));
    const bev = Math.min(depth * 0.4, b * 0.3);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: depth - bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 2, curveSegments: 10 });
    return new THREE.Mesh(geo, mat);
  }
  /* KNURLING: a lathe whose rim is fluted, n ridges round it, for every vertex further out than rMin.
   * The ridges are geometry, so the low key draws one bright line per ridge rather than a printed stripe. */
  function knurled(profile, n, rMin, amp, mat, seg) {
    const geo = new THREE.LatheGeometry(profile.map((p) => new THREE.Vector2(p[0], p[1])), seg || n * 4);
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z);
      if (r <= rMin) continue;
      const k = 1 + amp * Math.cos(n * Math.atan2(z, x));
      p.setX(i, x * k); p.setZ(i, z * k);
    }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, mat); m.rotation.x = Math.PI / 2;   // the lathe's axis turned to +z
    return m;
  }
  /* a small mark on a face, centred at (x, y), long side along `ang` radians from +x */
  function mark(w, h, mat, x, y, z, ang) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.0008), mat); m.position.set(x, y, z); m.rotation.z = ang || 0; return m;
  }

  /* ---- THE CONTROL PENDANT ----------------------------------------------------------------- */
  /* 0.48 x 0.62 x 0.10 m housing, front on +z, base on y 0. A chamfered front frame round the face;
   * a screen set behind its own bevelled bezel under coated glass; a row of soft keys; a keypad sunk
   * in a raised surround so the keytops sit 5 mm under it, dark keycaps with light legend bars and a
   * mid grey function row; feed and spindle override knobs, each fluted with a pointer and an arc of
   * eleven ticks; a knurled manual pulse handwheel on a graduated dial with a crank knob; cycle start
   * and feed hold in chrome bezels; a key switch; an emergency stop, a red mushroom on a yellow collar;
   * a rubber grab handle on the right side; vents and screws on the back; and with `yoke` the clamp
   * and stem that carry it off a swing arm, its top published as userData.parts.mount.
   *   housing 'graphite' | 'pale', screen 'off' | 'on', yoke true | false, tilt radians (face up) */
  K.define('cnc_pendant', {
    size: [0.53, 0.79, 0.16],
    options: { housing: 'graphite', screen: 'off', yoke: true, tilt: 0 },
    note: 'CNC control pendant at full detail: chamfered frame, glass screen in a bevel, recessed keypad, feed and spindle override knobs, knurled handwheel, e-stop, cycle buttons, key switch, grab handle, yoke. userData.parts.mount (yoke top), .screen. Front +z.',
    make(o) {
      const g = new THREE.Group(), body = new THREE.Group(); g.add(body);
      const PW = 0.48, PH = 0.62, PD = 0.1, F = PD / 2;
      const HM = o.housing === 'pale' ? M.pale() : M.graphite(), B = M.black(), S = M.steel(), C = M.chrome();
      const frameM = K.mat('pend_frame', { color: 0x2a2d31, metalness: 0.35, roughness: 0.36 });
      const shell = TXT.roundedBox(PW, PH, PD, 0.022, HM); shell.position.set(0, PH / 2, 0); body.add(shell);
      // the chamfered front frame, the edge the raking key finds
      const fr = bezel(PW, PH, 0.018, 0.009, 0.022, frameM); fr.position.set(0, PH / 2, F - 0.001); body.add(fr);
      // THE SCREEN behind its own bezel, under coated glass
      const sy = PH - 0.17;
      const sb = bezel(0.38, 0.26, 0.018, 0.008, 0.008, B); sb.position.set(0, sy, F); body.add(sb);
      const well = K.box(0.35, 0.23, 0.004, B, 0, sy - 0.115, F + 0.001); body.add(well);
      let face = M.glass(false);
      if (o.screen === 'on') {
        const c = document.createElement('canvas'); c.width = 256; c.height = 168; const x = c.getContext('2d');
        x.fillStyle = '#071012'; x.fillRect(0, 0, 256, 168);
        x.fillStyle = '#16343a'; x.fillRect(8, 8, 240, 14); x.fillRect(8, 140, 240, 20);
        x.fillStyle = '#2d6670'; for (let i = 0; i < 6; i++) x.fillRect(12, 32 + i * 16, 90 + (i * 37) % 60, 6);
        x.strokeStyle = '#3f8c96'; x.lineWidth = 2; x.strokeRect(130, 32, 110, 96);
        x.beginPath(); x.moveTo(140, 110); x.lineTo(170, 70); x.lineTo(200, 90); x.lineTo(230, 48); x.stroke();
        const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
        face = new THREE.MeshStandardMaterial({ color: 0x050606, roughness: 0.2, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.55 });
      }
      const scr = K.box(0.344, 0.224, 0.002, face, 0, sy - 0.112, F + 0.003); body.add(scr);
      const coat = new THREE.Mesh(new THREE.BoxGeometry(0.344, 0.224, 0.0015),
        K.mat('pend_coat', { color: 0x050607, metalness: 0, roughness: 0.04, transparent: true, opacity: 0.35, clearcoat: 1, clearcoatRoughness: 0.02, envMapIntensity: 1.4 }, true));
      coat.position.set(0, sy, F + 0.0058); body.add(coat);
      // SOFT KEYS, a row of seven under the screen
      const keyM = K.mat('pend_key', { color: 0x3a3d42, metalness: 0.05, roughness: 0.46 });
      const fnM = K.mat('pend_key_fn', { color: 0x7a7e83, metalness: 0.05, roughness: 0.46 });
      const legM = K.mat('pend_legend', { color: 0xcfd2d4, roughness: 0.6 });
      for (let i = 0; i < 7; i++) { const k = TXT.roundedBox(0.038, 0.016, 0.008, 0.003, keyM); k.position.set(-0.144 + i * 0.048, sy - 0.148, F + 0.004); body.add(k); }
      // THE KEYPAD, sunk in a raised surround: the keytops sit 5 mm under the surround's top
      const kx = -0.065, ky = 0.2175, kw = 0.31, kh = 0.14;
      const sur = bezel(kw, kh, 0.012, 0.013, 0.008, frameM); sur.position.set(kx, ky, F); body.add(sur);
      const floor = K.box(kw - 0.02, kh - 0.02, 0.002, B, kx, ky - (kh - 0.02) / 2, F); body.add(floor);
      const caps = { k: [], f: [], l: [] };
      for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) {
        const x = kx - 0.126 + c * 0.042, y = ky + 0.048 - r * 0.032, fn = r === 0;
        const k = TXT.roundedBox(0.034, 0.025, 0.008, 0.0035, fn ? fnM : keyM); k.position.set(x, y, F + 0.005); (fn ? caps.f : caps.k).push(k);
        // a legend bar or two on each keytop, never lettering
        caps.l.push(mark(0.012 + ((r * 7 + c) % 3) * 0.003, 0.0022, legM, x - 0.004, y + 0.005, F + 0.0094));
        if ((r + c) % 2) caps.l.push(mark(0.007, 0.0022, legM, x - 0.006, y - 0.002, F + 0.0094));
      }
      body.add(K.merge(caps.k, keyM)); body.add(K.merge(caps.f, fnM)); body.add(K.merge(caps.l, legM));
      // FEED AND SPINDLE OVERRIDE KNOBS: a skirt, a fluted grip, a pointer, an arc of eleven ticks
      const knobM = K.mat('pend_knob', { color: 0x1b1c1f, metalness: 0.2, roughness: 0.38 });
      const tickM = K.mat('pend_tick', { color: 0xb9bcbe, roughness: 0.6 });
      for (const [i, y] of [[0, 0.255], [1, 0.175]]) {
        const x = 0.165;
        const kb = knurled([[0, 0], [0.03, 0], [0.03, 0.005], [0.025, 0.008], [0.023, 0.03], [0.019, 0.034], [0, 0.034]], 18, 0.0215, 0.05, knobM, 72);
        kb.position.set(x, y, F); kb.rotation.z = (i ? -0.6 : 0.9); body.add(kb);
        const ptr = mark(0.0028, 0.016, legM, x, y, F + 0.0346, 0); ptr.position.x += Math.sin(-(i ? -0.6 : 0.9)) * 0.009; ptr.position.y += Math.cos(i ? -0.6 : 0.9) * 0.009; ptr.rotation.z = (i ? -0.6 : 0.9); body.add(ptr);
        const ticks = [];
        for (let t = 0; t <= 10; t++) {
          const a = Math.PI / 2 + 2.35 - t * 0.47, r = 0.038;
          ticks.push(mark(0.0022, t % 5 ? 0.005 : 0.008, tickM, x + Math.cos(a) * r, y + Math.sin(a) * r, F + 0.0004, a - Math.PI / 2));
        }
        body.add(K.merge(ticks, tickM));
      }
      // THE MANUAL PULSE HANDWHEEL: a graduated dial, a knurled wheel, a crank knob and a chrome cap
      const hx = -0.13, hy = 0.075;
      const dial = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.061, 0.005, 64), frameM); dial.rotation.x = Math.PI / 2; dial.position.set(hx, hy, F + 0.0025); body.add(dial);
      const grad = [];
      for (let t = 0; t < 50; t++) { const a = t / 50 * TAU, L = t % 5 ? 0.004 : 0.007; grad.push(mark(0.0016, L, tickM, hx + Math.cos(a) * (0.0575 - L / 2), hy + Math.sin(a) * (0.0575 - L / 2), F + 0.0052, a - Math.PI / 2)); }
      body.add(K.merge(grad, tickM));
      const wheel = knurled([[0, 0], [0.047, 0], [0.049, 0.004], [0.049, 0.018], [0.046, 0.022], [0.03, 0.019], [0, 0.017]], 60, 0.0455, 0.025, S, 240);
      wheel.position.set(hx, hy, F + 0.005); body.add(wheel);
      const crank = new THREE.Mesh(new THREE.CylinderGeometry(0.0065, 0.0075, 0.026, 20), knobM); crank.rotation.x = Math.PI / 2; crank.position.set(hx + 0.031, hy + 0.012, F + 0.035); body.add(crank);
      const cap = new THREE.Mesh(new THREE.SphereGeometry(0.011, 20, 10, 0, TAU, 0, Math.PI / 2), C); cap.rotation.x = Math.PI / 2; cap.position.set(hx, hy, F + 0.024); body.add(cap);
      // CYCLE START, FEED HOLD and a KEY SWITCH, each in a chrome bezel
      const btn = (x, y, col) => {
        const ring = new THREE.Mesh(new THREE.TorusGeometry(0.0135, 0.003, 10, 28), C); ring.position.set(x, y, F + 0.002); body.add(ring);
        const c2 = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.0115, 0.008, 28), K.mat('pend_btn' + col.toString(16), { color: col, roughness: 0.32, metalness: 0 })); c2.rotation.x = Math.PI / 2; c2.position.set(x, y, F + 0.004); body.add(c2);
      };
      btn(-0.035, 0.09, 0x2f8f46); btn(0.012, 0.09, 0xd6d1c4);
      const ks = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.012, 0.01, 24), C); ks.rotation.x = Math.PI / 2; ks.position.set(0.06, 0.09, F + 0.005); body.add(ks);
      body.add(mark(0.0025, 0.012, B, 0.06, 0.09, F + 0.0105, 0.5));
      // THE EMERGENCY STOP: a yellow collar and a red mushroom
      const col = new THREE.Mesh(new THREE.CylinderGeometry(0.042, 0.043, 0.008, 40), K.mat('pend_estop_collar', { color: 0xd9a91a, roughness: 0.5 })); col.rotation.x = Math.PI / 2; col.position.set(0.165, 0.075, F + 0.004); body.add(col);
      const mush = TXT.lathe([[0, 0], [0.012, 0], [0.012, 0.012], [0.029, 0.014], [0.031, 0.019], [0.027, 0.027], [0.016, 0.032], [0, 0.0335]],
        K.mat('pend_estop', { color: 0xa8161a, roughness: 0.3, clearcoat: 0.6, clearcoatRoughness: 0.2 }, true), { segments: 48 });
      mush.rotation.x = Math.PI / 2; mush.position.set(0.165, 0.075, F + 0.008); body.add(mush);
      // a rubber grab handle on the right side
      body.add(TXT.tube([[PW / 2 - 0.004, 0.13, 0], [PW / 2 + 0.034, 0.15, 0], [PW / 2 + 0.036, 0.3, 0], [PW / 2 + 0.034, 0.45, 0], [PW / 2 - 0.004, 0.47, 0]], 0.011, M.rubber(), { segments: 40, radial: 14 }));
      // the back: a cover seam, vents and screws
      body.add(K.box(PW - 0.06, 0.004, 0.003, B, 0, PH - 0.05, -F - 0.0005));
      for (let i = 0; i < 8; i++) body.add(K.box(0.12, 0.006, 0.003, B, 0, 0.2 + i * 0.022, -F - 0.0005));
      for (const sx of [-1, 1]) for (const yy of [0.04, PH - 0.04]) { const sc = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.003, 12), S); sc.rotation.x = Math.PI / 2; sc.position.set(sx * (PW / 2 - 0.04), yy, -F - 0.001); body.add(sc); }
      // THE YOKE: a clamp block on the top edge and a stem up into the arm
      const parts = {};
      if (o.yoke) {
        const yM = K.mat('pend_yoke', { color: 0x2b2e32, roughness: 0.4, metalness: 0.6 });
        const yoke = TXT.roundedBox(0.14, 0.05, 0.08, 0.01, yM); yoke.position.set(0, PH + 0.025, -0.01); body.add(yoke);
        for (const sx of [-1, 1]) { const b2 = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.004, 6), S); b2.rotation.x = Math.PI / 2; b2.position.set(sx * 0.045, PH + 0.025, 0.031); body.add(b2); }
        const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.12, 24), yM); stem.position.set(0, PH + 0.11, -0.03); body.add(stem);
        const gl = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.02, 0.03, 16), M.rubber()); gl.position.set(0.13, PH + 0.012, -0.03); body.add(gl);
        parts.mount = new THREE.Object3D(); parts.mount.position.set(0, PH + 0.17, -0.03); body.add(parts.mount);
      }
      parts.screen = new THREE.Object3D(); parts.screen.position.set(0, sy, F + 0.006); body.add(parts.screen);
      parts.handwheel = new THREE.Object3D(); parts.handwheel.position.set(hx, hy, F + 0.02); body.add(parts.handwheel);
      parts.estop = new THREE.Object3D(); parts.estop.position.set(0.165, 0.075, F + 0.03); body.add(parts.estop);
      // tilt the face up about the base's front edge, so it stays on the ground
      if (o.tilt) { body.position.z = F; body.children.forEach((c) => { c.position.z -= F; }); body.rotation.x = -o.tilt; }
      g.userData.parts = parts;
      g.userData.keepOrigin = true;
      return g;
    },
  });

  /* ---- THE VISE -------------------------------------------------------------------------- */
  /* 0.15 m jaws across x, the screw on +z, the jaw gap centred on the origin so a part placed there
   * is held by both hardened plates. A flanged cast body with two clamp slots each side, a bed, the
   * fixed and moving jaws with serrated plates on cap screws, the end housing, a threaded screw, a hex
   * and a crank handle. `open` is the jaw gap in metres. */
  K.define('mill_vise', {
    size: [0.25, 0.12, 0.42],
    options: { open: 0.08 },
    note: 'Precision machine vise: flanged cast body with clamp slots, fixed and moving hardened jaws, screw, crank handle. Jaws across x, screw on +z, jaw gap on the origin.',
    make(o) {
      const g = new THREE.Group(), I = M.iron(), S = M.steel(), B = M.black();
      const JP = K.mat('vise_jawplate', { color: 0x8a8f93, metalness: 0.85, roughness: 0.38 });
      const JB = K.mat('vise_jawbody', { color: 0x6f7478, metalness: 0.8, roughness: 0.5 });
      const h0 = o.open / 2, zF = -h0 - 0.09, zE = h0 + 0.15, L = zE - zF, zc = (zF + zE) / 2;
      const body = TXT.roundedBox(0.15, 0.06, L, 0.006, I); body.position.set(0, 0.03, zc); g.add(body);
      // the cast flange each side with two clamp slots, and a fillet where it meets the body
      for (const s of [-1, 1]) {
        const fl = TXT.roundedBox(0.045, 0.018, L * 0.82, 0.004, I); fl.position.set(s * 0.0975, 0.009, zc); g.add(fl);
        const fil = TXT.roundedBox(0.012, 0.012, L * 0.8, 0.005, I); fil.position.set(s * 0.078, 0.022, zc); g.add(fil);
        for (const dz of [-0.25, 0.25]) { const sl = K.box(0.016, 0.019, 0.05, M.hole(), s * 0.104, 0.0005, zc + dz * L, 0.003); g.add(sl); }
      }
      const bed = TXT.roundedBox(0.11, 0.006, zE - h0 - 0.08, 0.002, K.mat('vise_bed', { color: 0x3e4246, metalness: 0.8, roughness: 0.5 })); bed.position.set(0, 0.063, (h0 + 0.07 + zE - 0.02) / 2); g.add(bed);
      const fixedJ = TXT.roundedBox(0.15, 0.055, 0.09, 0.0025, JB); fixedJ.position.set(0, 0.0875, -h0 - 0.045); g.add(fixedJ);
      const movJ = TXT.roundedBox(0.15, 0.05, 0.06, 0.0025, JB); movJ.position.set(0, 0.085, h0 + 0.03); g.add(movJ);
      for (const sg of [-1, 1]) {
        const jaw = TXT.roundedBox(0.148, 0.04, 0.008, 0.001, JP); jaw.position.set(0, 0.09, sg * (h0 - 0.0035)); g.add(jaw);
        const ser = []; for (let k = 0; k < 6; k++) ser.push(K.box(0.148, 0.0012, 0.0012, B, 0, 0.074 + k * 0.006, sg * (h0 - 0.0078)));
        g.add(K.merge(ser, B));
        for (const x of [-0.05, 0.05]) { const cs = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.0045, 0.003, 16), B); cs.position.set(x, 0.1115, sg * (h0 - 0.0035)); g.add(cs); }
      }
      const endH = TXT.roundedBox(0.12, 0.07, 0.03, 0.006, I); endH.position.set(0, 0.035, zE - 0.015); g.add(endH);
      const screw = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.011, zE - h0 - 0.06, 20), S); screw.rotation.x = Math.PI / 2; screw.position.set(0, 0.045, (h0 + 0.06 + zE) / 2); g.add(screw);
      for (let t = 0; t < 12; t++) { const th = new THREE.Mesh(new THREE.TorusGeometry(0.011, 0.0015, 6, 16), S); th.position.set(0, 0.045, h0 + 0.07 + t * (zE - h0 - 0.08) / 12); g.add(th); }
      const hex = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 0.022, 6), S); hex.rotation.x = Math.PI / 2; hex.position.set(0, 0.045, zE + 0.011); g.add(hex);
      g.add(K.bar([-0.12, 0.045, zE + 0.03], [0.12, 0.045, zE + 0.03], 0.0065, B, 12));
      for (const x of [-0.12, 0.12]) { const knob = new THREE.Mesh(new THREE.SphereGeometry(0.012, 14, 10), B); knob.position.set(x, 0.045, zE + 0.03); g.add(knob); }
      g.userData.keepOrigin = true;
      return g;
    },
  });

  /* ---- THE PART -------------------------------------------------------------------------- */
  /* An illustrative pocketed aluminium housing, 0.12 x 0.03 x 0.08 m: one solid billet with two blind
   * pockets cut through to a milled floor, so each pocket holds its own shadow, a counterbored hole in
   * each pocket floor and four tapped holes in the top. state 'raw' is the sawn billet. */
  K.define('machined_housing', {
    size: [0.13, 0.04, 0.09],
    options: { state: 'finished' },
    note: 'Illustrative pocketed aluminium housing (finished) or its sawn billet (raw), 0.12 x 0.03 x 0.08 m. Drawn to illustrate, no program design.',
    make(o) {
      const g = new THREE.Group(), P = { w: 0.12, d: 0.08, h: 0.03, floor: 0.012, wall: 0.006 };
      if (o.state === 'raw') {
        const b = TXT.roundedBox(0.13, 0.035, 0.09, 0.0015, M.aluRaw()); b.position.y = 0.0175; g.add(b);
        const sm = K.mat('part_saw', { color: 0x7c8084, metalness: 0.9, roughness: 0.6 }), lines = [];
        for (let i = 0; i < 14; i++) for (const x of [-0.0651, 0.0651]) lines.push(K.box(0.0006, 0.034, 0.0006, sm, x, 0.0005, -0.042 + i * 0.0065));
        g.add(K.merge(lines, sm));
        return g;
      }
      const t = P.wall, fl = P.floor, hw = P.w / 2, hd = P.d / 2, pr = 0.004;
      const outline = rrect(-hw, -hd, hw, hd, 0.003);
      const pockets = [[-hw + t, -hd + t, -t / 2, hd - t], [t / 2, -hd + t, hw - t, hd - t]];
      pockets.forEach((q) => outline.holes.push(new THREE.Path(rrect(q[0], q[1], q[2], q[3], pr).getPoints(12))));
      const geo = new THREE.ExtrudeGeometry(outline, { depth: P.h - 0.001, bevelEnabled: true, bevelThickness: 0.0008, bevelSize: 0.0008, bevelSegments: 2, curveSegments: 12 });
      geo.rotateX(-Math.PI / 2); geo.translate(0, 0.0008, 0);
      g.add(new THREE.Mesh(geo, M.alu()));
      const floorM = K.mat('part_floor', { color: 0x8f969c, metalness: 0.75, roughness: 0.45 }), H = M.hole();
      pockets.forEach((q) => {
        g.add(K.box(q[2] - q[0] - 0.0004, fl, q[3] - q[1] - 0.0004, floorM, (q[0] + q[2]) / 2, 0, (q[1] + q[3]) / 2));
        const cx = (q[0] + q[2]) / 2, cz = (q[1] + q[3]) / 2;
        const cb = new THREE.Mesh(new THREE.CylinderGeometry(0.0055, 0.0055, 0.0008, 24), K.mat('part_cb', { color: 0x9da3a8, metalness: 0.8, roughness: 0.4 })); cb.position.set(cx, fl + 0.0001, cz); g.add(cb);
        const bore = new THREE.Mesh(new THREE.CylinderGeometry(0.003, 0.003, 0.001, 16), H); bore.position.set(cx, fl + 0.0004, cz); g.add(bore);
      });
      for (const sg of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
        const th = new THREE.Mesh(new THREE.CylinderGeometry(0.0018, 0.0018, 0.0012, 12), H);
        th.position.set(sg[0] * (hw - t / 2 - 0.0005), P.h + 0.0002, sg[1] * (hd - t / 2 - 0.0005)); g.add(th);
      }
      return g;
    },
  });

  /* ---- CHIPS: curled ribbons, not rings ---------------------------------------------------- */
  /* An end mill in aluminium throws short helical curls of thin ribbon. Each chip here is a 1.2 mm by
   * 0.25 mm ribbon swept along a tapering helix of one and a half to three turns at a pitch wider
   * than the ribbon, so it reads as an open curl with a bright edge on every turn, never a closed
   * ring (the first proof's 2.4 mm ribbon at a 2 mm pitch closed into washers). One merged mesh. */
  function chips(rng, n, area, y) {
    const mat = M.chip(), shape = new THREE.Shape();
    shape.moveTo(-0.0006, -0.000125); shape.lineTo(0.0006, -0.000125); shape.lineTo(0.0006, 0.000125); shape.lineTo(-0.0006, 0.000125); shape.closePath();
    const variants = [];
    for (let v = 0; v < 6; v++) {
      const turns = 1.5 + rng() * 1.5, r0 = 0.003 + rng() * 0.0025, pitch = 0.0035 + rng() * 0.003, pts = [];
      for (let k = 0; k <= 72; k++) { const t = k / 72, a = turns * TAU * t, r = r0 * (1 - 0.4 * t); pts.push(new THREE.Vector3(r * Math.cos(a), pitch * turns * t, r * Math.sin(a))); }
      variants.push(new THREE.ExtrudeGeometry(shape, { steps: 96, bevelEnabled: false, extrudePath: new THREE.CatmullRomCurve3(pts) }));
    }
    const list = [];
    for (let i = 0; i < n; i++) {
      const m = new THREE.Mesh(variants[i % variants.length], mat);
      m.position.set(area[0] + rng() * (area[2] - area[0]), y + 0.003, area[1] + rng() * (area[3] - area[1]));
      m.rotation.set((rng() - 0.5) * 2.4, rng() * TAU, (rng() - 0.5) * 2.4);
      list.push(m);
    }
    return K.merge(list, mat);
  }

  /* ---- THE MACHINING CENTRE ----------------------------------------------------------------- */
  /* An illustrative vertical machining centre, 2.60 m wide, 2.70 m to its roof and 2.35 m deep, front
   * on +z, origin at the enclosure's centre on the ground. Graphite enclosure over a charcoal plinth
   * with a kick recess, a pale fascia band, bi-parting sliding doors over a 1.10 x 0.95 m opening with
   * laminated windows in black gaskets, a cast iron T-slot table with way covers, a mill_vise holding a
   * machined_housing, the spindle head on its column with a holder and a fluted end mill, coolant
   * hoses, a work light bar, a side tool drum under a hood, a cnc_pendant on a swing arm at the front
   * right, a three segment stack light, and a chip conveyor to a cart with the coolant tank behind.
   *   door 0 (shut) to 1 (open), part 'finished' | 'raw' | null, workLight, lamp 'off' | 'warm' |
   *   'green' | 'amber' | 'accent' (accent takes `accent` hex), screen 'off' | 'on', pendant
   *   'graphite' | 'pale', chips, lod 'full' | 'low', zUp (spindle retract, metres).
   * userData.parts: pendant (the cnc_pendant group), table (the table top centre), part, spindle. */
  K.define('vertical_machining_centre', {
    size: [3.4, 3.2, 4.1],
    options: { door: 0, part: 'finished', workLight: false, lamp: 'off', accent: 0x8fe0f0, screen: 'off', pendant: 'graphite', chips: false, lod: 'full', zUp: 0 },
    note: 'Vertical machining centre: enclosure, sliding windowed doors, T-slot table, mill_vise and machined_housing, spindle, tool drum, cnc_pendant on a swing arm, stack light, chip cart; chips are helical ribbons. userData.parts.pendant, .table, .part, .spindle. Front +z.',
    make(o, rng) {
      const g = new THREE.Group(), full = o.lod !== 'low', parts = {};
      const W = 2.6, H = 2.7, D = 2.35, z0 = D / 2, OW = 1.1, OY0 = 0.95, OY1 = 1.9;
      const Pm = M.paint(), PP = M.pale(), PL = M.plinth(), S = M.steel(), I = M.iron(), B = M.black(), R = M.rubber();
      const pl = TXT.roundedBox(W - 0.06, 0.32, D - 0.06, 0.02, PL); pl.position.set(0, 0.16, -0.03); g.add(pl);
      g.add(K.box(W - 0.3, 0.1, 0.02, B, 0, 0.02, z0 - 0.05));
      const lower = TXT.roundedBox(W, OY0 - 0.32, D, 0.03, Pm); lower.position.set(0, 0.32 + (OY0 - 0.32) / 2, 0); g.add(lower);
      const back = TXT.roundedBox(W, H - OY0, D - 0.64, 0.03, Pm); back.position.set(0, OY0 + (H - OY0) / 2, -0.32); g.add(back);
      const sideW = (W - OW) / 2;
      for (const s of [-1, 1]) { const p = TXT.roundedBox(sideW, H - OY0, 0.5, 0.03, Pm); p.position.set(s * (OW / 2 + sideW / 2), OY0 + (H - OY0) / 2, z0 - 0.25); g.add(p); }
      const head = TXT.roundedBox(OW, H - OY1, 0.5, 0.03, Pm); head.position.set(0, OY1 + (H - OY1) / 2, z0 - 0.25); g.add(head);
      const fas = TXT.roundedBox(W + 0.01, 0.12, 0.04, 0.01, PP); fas.position.set(0, H - 0.16, z0 + 0.005); g.add(fas);
      const roof = TXT.roundedBox(W + 0.04, 0.05, D + 0.04, 0.015, Pm); roof.position.set(0, H + 0.02, 0); g.add(roof);
      if (full) { const sm = []; for (const s of [-1, 1]) for (let k = 1; k < 4; k++) sm.push(K.box(0.004, H - 0.4, 0.006, B, s * (W / 2 + 0.001), 0.34, -D / 2 + k * D / 4)); g.add(K.merge(sm, B)); }
      for (const b of [[OW + 0.08, 0.04, 0, OY1 + 0.02], [OW + 0.08, 0.04, 0, OY0 - 0.02]]) { const m = TXT.roundedBox(b[0], b[1], 0.06, 0.01, S); m.position.set(b[2], b[3], z0 + 0.012); g.add(m); }
      for (const s of [-1, 1]) { const m = TXT.roundedBox(0.04, OY1 - OY0 + 0.08, 0.06, 0.01, S); m.position.set(s * (OW / 2 + 0.02), (OY0 + OY1) / 2, z0 + 0.012); g.add(m); }
      const inner = K.mat('vmc_inner', { color: 0x08090a, metalness: 0.2, roughness: 0.85 });
      g.add(K.box(OW, OY1 - OY0, 0.02, inner, 0, OY0, z0 - 0.62));
      for (const s of [-1, 1]) g.add(K.box(0.02, OY1 - OY0, 0.6, inner, s * OW / 2, OY0, z0 - 0.31));
      g.add(K.box(OW, 0.02, 0.6, inner, 0, OY1 - 0.02, z0 - 0.31));
      g.add(K.box(OW, 0.02, 0.6, inner, 0, OY0 - 0.02, z0 - 0.31));
      // the table, its T-slots and way covers, and the vise with the part
      const tY = OY0 + 0.06;
      const table = TXT.roundedBox(0.9, 0.08, 0.42, 0.006, I); table.position.set(0, tY - 0.04, z0 - 0.33); g.add(table);
      parts.table = new THREE.Object3D(); parts.table.position.set(0, tY, z0 - 0.33); g.add(parts.table);
      if (full) { const sl = []; for (let ts = -2; ts <= 2; ts++) sl.push(K.box(0.9, 0.003, 0.018, B, 0, tY - 0.0015, z0 - 0.33 + ts * 0.08)); g.add(K.merge(sl, B)); }
      if (full) for (let wc = 0; wc < 4; wc++) for (const s of [-1, 1]) { const cov = TXT.roundedBox(0.1, 0.012, 0.42, 0.003, S); cov.position.set(s * (0.5 + wc * 0.012), tY - 0.06 + wc * 0.004, z0 - 0.33); g.add(cov); }
      if (o.part || full) {
        const vise = K.make('mill_vise', { open: o.part === 'raw' ? 0.105 : 0.095 }); vise.position.set(0, tY, z0 - 0.34); vise.rotation.y = Math.PI / 2; g.add(vise);
        if (o.part) { const part = K.make('machined_housing', { state: o.part }); part.position.set(0, tY + 0.09, z0 - 0.34); part.rotation.y = Math.PI / 2; g.add(part); parts.part = part; }
      }
      // the spindle head on its column, a holder and a fluted end mill; zUp retracts them together
      const zu = o.zUp || 0;
      const colm = TXT.roundedBox(0.36, 0.5, 0.36, 0.02, Pm); colm.position.set(0, OY1 - 0.2 + zu, z0 - 0.48); g.add(colm);
      const hd = TXT.roundedBox(0.3, 0.26, 0.34, 0.02, Pm); hd.position.set(0, OY1 - 0.32 + zu, z0 - 0.36); g.add(hd);
      if (full) g.add(K.box(0.302, 0.006, 0.342, B, 0, OY1 - 0.343 + zu, z0 - 0.36));
      const nose = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.075, 0.06, 32), S); nose.position.set(0, OY1 - 0.48 + zu, z0 - 0.34); g.add(nose);
      const hold = TXT.lathe([[0, 0], [0.045, 0], [0.045, 0.02], [0.03, 0.025], [0.022, 0.07], [0.02, 0.1], [0, 0.1]], S); hold.rotation.x = Math.PI; hold.position.set(0, OY1 - 0.51 + zu, z0 - 0.34); g.add(hold);
      const mill = new THREE.Mesh(new THREE.CylinderGeometry(0.0062, 0.0062, 0.075, 16), K.mat('vmc_carbide', { color: 0x70757a, metalness: 0.9, roughness: 0.32 })); mill.position.set(0, OY1 - 0.65 + zu, z0 - 0.34); g.add(mill);
      parts.spindle = new THREE.Object3D(); parts.spindle.position.set(0, OY1 - 0.6875 + zu, z0 - 0.34); g.add(parts.spindle);
      if (full) {
        const fl2 = K.mat('vmc_flute', { color: 0x1b1c1e, metalness: 0.6, roughness: 0.4 });
        for (let fk = 0; fk < 3; fk++) { const hp = []; for (let q = 0; q <= 24; q++) { const tq = q / 24, an = fk * 2.094 + tq * 3.6; hp.push([Math.cos(an) * 0.0062, OY1 - 0.6875 + zu + tq * 0.045, z0 - 0.34 + Math.sin(an) * 0.0062]); } g.add(TXT.tube(hp, 0.0014, fl2)); }
        const hm = K.mat('vmc_hose', { color: 0x40566a, metalness: 0.05, roughness: 0.4 });
        for (const s of [-1, 1]) {
          const pts = []; for (let k = 0; k <= 8; k++) { const t = k / 8; pts.push([s * (0.12 - 0.07 * t), OY1 - 0.4 + zu - 0.18 * t, z0 - 0.28 - 0.04 * Math.sin(t * 3)]); }
          g.add(TXT.tube(pts, 0.009, hm));
          for (let sk = 1; sk < pts.length; sk++) { const ring = new THREE.Mesh(new THREE.TorusGeometry(0.0093, 0.0016, 6, 14), hm); ring.position.set(pts[sk][0], pts[sk][1], pts[sk][2]); ring.rotation.x = Math.PI / 2; g.add(ring); }
          const last = pts[pts.length - 1], noz = new THREE.Mesh(new THREE.CylinderGeometry(0.003, 0.008, 0.022, 12), K.mat('vmc_nozzle', { color: 0x2a2c2f, roughness: 0.4 })); noz.position.set(last[0], last[1] - 0.008, last[2]); g.add(noz);
        }
        g.add(K.box(0.6, 0.035, 0.04, o.workLight ? K.mat('vmc_wl_on', { color: 0x111111, emissive: 0xf1e7d6, emissiveIntensity: 2.2 }) : K.mat('vmc_wl_off', { color: 0x2b2d2f, roughness: 0.3 }), -0.2, OY1 - 0.08, z0 - 0.58));
        // CHIPS: curled ribbons on the table either side of the vise, in the T-slots and on the way covers
        if (o.chips) g.add(chips(rng, 140, [-0.44, z0 - 0.53, 0.44, z0 - 0.13], tY));
      }
      // the doors, two leaves, sliding apart by `door`
      const leafW = 0.6, leafH = 1.06, slide = o.door * 0.6;
      for (const s of [-1, 1]) {
        const leaf = new THREE.Group();
        leaf.add(TXT.roundedBox(leafW, leafH, 0.04, 0.01, Pm));
        const gas = TXT.roundedBox(0.44, 0.59, 0.044, 0.01, R); gas.position.set(0, 0.12, 0); leaf.add(gas);
        leaf.add(K.box(0.4, 0.55, 0.046, M.glass(o.workLight), 0, 0.12 - 0.275, 0));
        if (full) for (let sc = 0; sc < 6; sc++) for (const yy of [0.42, -0.18]) { const scr = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.006, 8), S); scr.rotation.x = Math.PI / 2; scr.position.set(-0.21 + sc * 0.084, yy, 0.024); leaf.add(scr); }
        const hdl = new THREE.Mesh(new THREE.CylinderGeometry(0.013, 0.013, 0.32, 16), S); hdl.position.set(-s * 0.24, -0.15, 0.06); leaf.add(hdl);
        for (const dy of [-0.14, 0.14]) { const so = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.05, 10), S); so.rotation.x = Math.PI / 2; so.position.set(-s * 0.24, -0.15 + dy, 0.035); leaf.add(so); }
        leaf.position.set(s * (leafW / 2 + slide), (OY0 + OY1) / 2 + 0.02, z0 + 0.06); g.add(leaf);
      }
      const rail = TXT.roundedBox(W - 0.2, 0.05, 0.05, 0.01, S); rail.position.set(0, OY1 + 0.1, z0 + 0.06); g.add(rail);
      const hood = TXT.roundedBox(0.3, 0.95, 0.95, 0.03, Pm); hood.position.set(-W / 2 - 0.15, 1.65, -0.2); g.add(hood);
      if (full) g.add(K.box(0.02, 0.36, 0.42, M.glass(false), -W / 2 - 0.3, 1.5, -0.2));
      // THE PENDANT on its swing arm at the front right: the arm runs from the roof corner, through a
      // knuckle, down into the pendant's own yoke
      const pend = K.make('cnc_pendant', { housing: o.pendant, screen: o.screen, yoke: true, seed: o.seed });
      pend.position.set(W / 2 + 0.18, 1.14, z0 + 0.35); pend.rotation.y = -0.35; pend.updateMatrix(); pend.updateMatrixWorld(true);
      g.add(pend); parts.pendant = pend;
      const mnt = pend.userData.parts.mount.getWorldPosition(new THREE.Vector3());
      g.add(TXT.tube([[W / 2 - 0.05, H - 0.4, z0 - 0.1], [W / 2 + 0.12, H - 0.4, z0 + 0.1], [mnt.x, H - 0.4, mnt.z], [mnt.x, mnt.y, mnt.z]], 0.035, Pm));
      const knuck = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.08, 20), PP); knuck.position.set(W / 2 + 0.12, H - 0.4, z0 + 0.1); g.add(knuck);
      // the stack light on the roof's rear right corner
      const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.2, 10), S); pole.position.set(W / 2 - 0.2, H + 0.14, -D / 2 + 0.2); g.add(pole);
      const lens = [K.mat('vmc_lens_g', { color: 0x16301e, roughness: 0.3 }), K.mat('vmc_lens_y', { color: 0x3a3214, roughness: 0.3 })];
      const lit = { warm: 0xf1e7d6, green: 0x58d26a, amber: 0xf0a030, accent: o.accent }[o.lamp];
      for (let sg = 0; sg < 3; sg++) {
        const lm = sg === 2 ? (lit != null ? K.mat('vmc_lens_on' + lit.toString(16), { color: 0x222222, emissive: lit, emissiveIntensity: 1.3 }) : K.mat('vmc_lens_off', { color: 0x2c3436, roughness: 0.3 })) : lens[sg];
        const seg = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.06, 24), lm); seg.position.set(W / 2 - 0.2, H + 0.27 + sg * 0.065, -D / 2 + 0.2); g.add(seg);
      }
      const cap = new THREE.Mesh(new THREE.SphereGeometry(0.035, 20, 10, 0, TAU, 0, Math.PI / 2), PL); cap.position.set(W / 2 - 0.2, H + 0.43, -D / 2 + 0.2); g.add(cap);
      if (full) {
        const cv = TXT.roundedBox(0.4, 0.18, 1.4, 0.02, Pm); cv.position.set(W / 2 - 0.45, 0.85, -D / 2 - 0.45); cv.rotation.x = -0.7; g.add(cv);
        const cart = TXT.roundedBox(0.6, 0.5, 0.6, 0.03, K.mat('vmc_cart', { color: 0x2b2e31, metalness: 0.4, roughness: 0.55 })); cart.position.set(W / 2 - 0.45, 0.37, -D / 2 - 0.95); g.add(cart);
        const tank = TXT.roundedBox(1.2, 0.5, 0.4, 0.02, Pm); tank.position.set(-0.4, 0.25, -D / 2 - 0.2); g.add(tank);
      }
      g.userData.opening = { y0: OY0, y1: OY1, w: OW, z: z0 };
      g.userData.parts = parts;
      g.userData.keepOrigin = true;
      return g;
    },
  });

  /* ---- AN EMPTY MACHINE BAY ------------------------------------------------------------------ */
  /* 3.2 x 3.6 m on the floor: a satin epoxy pad 3 mm proud carrying the kit's concrete tooth at its
   * own metres, an outline of 0.10 m floor tape with a rounded 2 mm body so a low key draws a line
   * along it, four steel levelling plates with anchor bolts, a capped conduit stub and a drop cord
   * from `cordTop` metres to 1.9 m. `tape` is the tape's hex. `tapeLit: true` draws the tape's top in
   * an unlit material at that hex, outside the tone curve, so a thin accent holds its colour at feed
   * size (no. 56 frame 6 measured a lit tape under layout_check's accent presence until it was). */
  K.define('machine_pad', {
    size: [3.2, 6, 3.6],
    options: { cordTop: 6, tape: 0xd8b52a, tapeLit: false },
    note: 'An empty machine bay: epoxy pad, taped outline (tape hex, tapeLit holds the hex outside the tone curve), levelling plates, conduit stub, drop cord. Origin at the pad centre.',
    make(o) {
      const g = new THREE.Group(), bw = 3.2, bd = 3.6, tw = 0.1;
      const base = K.tex('concrete'), mtr = base.userData.metres || 3;
      const tex = base.clone(); tex.repeat.set(bw / mtr, bd / mtr); tex.needsUpdate = true;
      const pad = new THREE.Mesh(new THREE.PlaneGeometry(bw, bd), new THREE.MeshStandardMaterial({ color: 0x4a5158, metalness: 0.05, roughness: 0.16, map: tex }));
      pad.rotation.x = -Math.PI / 2; pad.position.y = 0.003; pad.userData.txWear = false; pad.receiveShadow = true; g.add(pad);
      const TM = o.tapeLit ? new THREE.MeshBasicMaterial({ color: new THREE.Color(o.tape), toneMapped: false })
                           : K.mat('pad_tape', { color: o.tape, roughness: 0.6 });
      for (const t of [[bw, tw, 0, -bd / 2 + tw / 2], [bw, tw, 0, bd / 2 - tw / 2], [tw, bd - 2 * tw, -bw / 2 + tw / 2, 0], [tw, bd - 2 * tw, bw / 2 - tw / 2, 0]]) {
        const m = TXT.roundedBox(t[0], 0.004, t[1], 0.0018, TM); m.position.set(t[2], 0.005, t[3]); m.userData.txWear = false; g.add(m);
      }
      const S = M.steel();
      for (const s of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
        const p = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.015, 24), S); p.position.set(s[0] * (bw / 2 - 0.45), 0.0105, s[1] * (bd / 2 - 0.5)); g.add(p);
        const bolt = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.05, 10), S); bolt.position.set(s[0] * (bw / 2 - 0.45), 0.04, s[1] * (bd / 2 - 0.5)); g.add(bolt);
      }
      const stub = new THREE.Mesh(new THREE.CylinderGeometry(0.027, 0.027, 0.12, 14), K.mat('pad_emt', { color: 0x8a8f93, metalness: 0.85, roughness: 0.35 })); stub.position.set(bw / 2 - 0.3, 0.06, -bd / 2 + 0.35); g.add(stub);
      const cord = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, o.cordTop - 1.9, 8), K.mat('pad_cord', { color: 0x141516, roughness: 0.6 })); cord.position.set(bw / 2 - 0.3, 1.9 + (o.cordTop - 1.9) / 2, -bd / 2 + 0.35); g.add(cord);
      const plug = TXT.roundedBox(0.06, 0.12, 0.06, 0.01, K.mat('pad_plug', { color: 0x2b2b2b, roughness: 0.5 })); plug.position.set(bw / 2 - 0.3, 1.86, -bd / 2 + 0.35); g.add(plug);
      g.userData.keepOrigin = true;
      return g;
    },
  });
}

/* ====================================================================================
 * THE CONSTRUCTION SITE: an unclad structural steel frame, lifted 2026-10-24 by the weekly
 * machine pass from no. 59's chassis (assets/js/deck/2026-10-24-apron.js `steel_frame`).
 *
 * WHY. The chassis drew each column as three flat boxes with the flanges facing the camera, so a
 * column read as a painted flat strip, and every judge in all three panel rounds named it ("flat
 * columns", "a wireframe", round 3's named fix "W-section columns ... flanges catching the
 * flood"). A data hall under construction is this project's most frequent subject, so the frame
 * belongs in the kit at the judges' fix, not in the next chassis.
 *
 *   structural_frame   wide flange (W) columns extruded from a filleted section, turned so the
 *                      STRONG AXIS runs along x by default: a camera on +z sees each column's
 *                      profile, the lit outer face of one flange, the web recessed in its shadow
 *                      and the dark face of the other, never a flat strip. W girders along z,
 *                      W edge beams along x on the front and back lines, each on bolted shear
 *                      tabs; open web joists on seats with double angle chords, round bar webs
 *                      and a bridging line; cold formed C girts on clips; galvanized rod X
 *                      bracing with turnbuckles on gusset plates; base plates on grout pads with
 *                      four anchor rods, washers and nuts. Red oxide shop primer with a fine mill
 *                      mottle, two lots so neighbouring members differ a little.
 *
 * OPTIONS cols, rows, bay (m), height (m, top of steel), strong ('x' or 'z', the axis a column's
 * depth runs along), joistBays (how many bays along x carry joists, the rest open, which is a
 * frame mid erection), girts (heights in m on the front and side lines), bracing (X bracing in
 * the front line's end bays), primer (hex). Origin at the centre of the column grid on the
 * ground, kept (userData.keepOrigin), and userData.columns publishes the grid
 * { x0, z0, bay, cols, rows, depth, strong } so a frame places pads and people between them.
 * Drawn to illustrate, to no fabricator's or owner's design.
 * ==================================================================================== */
function installSite(K, THREE, TXT, H) {
  const { bake, darkSteel, galv, concrete } = H;
  const V3 = THREE.Vector3;
  // AISC sections, metres: a W14x90 column, a W21x50 girder, a W16x31 edge beam, a 50 x 50 x 5
  // angle, a 200 x 65 x 2.5 lipped C girt
  const COL = { d: 0.356, bf: 0.369, tf: 0.018, tw: 0.011, r: 0.022 };
  const GIR = { d: 0.529, bf: 0.166, tf: 0.0136, tw: 0.0097, r: 0.018 };
  const EDGE = { d: 0.403, bf: 0.14, tf: 0.0112, tw: 0.007, r: 0.016 };

  /* a wide flange section in the profile plane: x across the flanges, y along the depth, the web
   * meeting each flange in a quarter round fillet so the root catches a line of light */
  function wShape(s) {
    const { d, bf, tf, tw, r } = s, a = d / 2, b = bf / 2, w = tw / 2, sh = new THREE.Shape();
    sh.moveTo(-b, -a); sh.lineTo(b, -a); sh.lineTo(b, -a + tf); sh.lineTo(w + r, -a + tf);
    sh.quadraticCurveTo(w, -a + tf, w, -a + tf + r); sh.lineTo(w, a - tf - r);
    sh.quadraticCurveTo(w, a - tf, w + r, a - tf); sh.lineTo(b, a - tf); sh.lineTo(b, a); sh.lineTo(-b, a);
    sh.lineTo(-b, a - tf); sh.lineTo(-w - r, a - tf); sh.quadraticCurveTo(-w, a - tf, -w, a - tf - r);
    sh.lineTo(-w, -a + tf + r); sh.quadraticCurveTo(-w, -a + tf, -w - r, -a + tf); sh.lineTo(-b, -a + tf);
    sh.closePath(); return sh;
  }
  // MIRRORED IN THE SECTION, never by a negative scale: bake() writes the matrix into the
  // geometry and a mirrored matrix turns every face inside out, so a back culled chord vanishes.
  // ExtrudeGeometry rewinds a clockwise outline itself.
  function poly(pts, sx, sy) {
    const sh = new THREE.Shape(); pts.forEach(([x, y], i) => (i ? sh.lineTo(x * sx, y * sy) : sh.moveTo(x * sx, y * sy)));
    sh.closePath(); return sh;
  }
  // an equal angle, heel at the origin, legs along +x and +y before the mirror (sx, sy)
  function angleShape(l, t, sx, sy) { return poly([[0, 0], [l, 0], [l, t], [t, t], [t, l], [0, l]], sx || 1, sy || 1); }
  // a lipped C: web along y, flanges toward +x (toward -x with sx -1), lips turned in
  function cShape(d, f, lip, t, sx) {
    const a = d / 2;
    return poly([[0, -a], [f, -a], [f, -a + lip], [f - t, -a + lip], [f - t, -a + t], [t, -a + t], [t, a - t], [f - t, a - t],
      [f - t, a - lip], [f, a - lip], [f, a], [0, a]], sx || 1, 1);
  }

  // one extrusion per section and length, so UVs stay in metres and a frame of forty columns
  // builds one geometry
  const GEO = new Map();
  function extruded(key, shapeFn, len) {
    const k = key + '|' + len.toFixed(3);
    if (!GEO.has(k)) {
      const g = new THREE.ExtrudeGeometry(shapeFn(), { depth: len, bevelEnabled: false, curveSegments: 3 });
      g.translate(0, 0, -len / 2); GEO.set(k, g);
    }
    return GEO.get(k);
  }
  /* a member from a to b: the section's y axis points along `up` (made square to the member), its
   * x axis completes the frame, the extrusion runs a to b */
  function member(key, shapeFn, a, b, up, mat, parent) {
    const A = new V3(...a), B = new V3(...b), dir = B.clone().sub(A), len = dir.length(); dir.normalize();
    const y = new V3(...up); y.sub(dir.clone().multiplyScalar(y.dot(dir))).normalize();
    const x = new V3().crossVectors(y, dir);
    const m = new THREE.Mesh(extruded(key, shapeFn, len), mat);
    m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, dir));
    m.position.copy(A).add(B).multiplyScalar(0.5);
    parent.add(m); return m;
  }
  function plate(w, h, d, mat, x, y, z, parent) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); parent.add(m); return m;
  }
  function bolt(x, y, z, axis, mat, parent) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 0.014, 6), mat);
    if (axis === 'x') m.rotation.z = Math.PI / 2; else if (axis === 'z') m.rotation.x = Math.PI / 2;
    m.position.set(x, y, z); parent.add(m); return m;
  }

  /* RED OXIDE SHOP PRIMER, painted once per hex and lot: a fine mill mottle a few levels either
   * side of the base, faint vertical runs and a scatter of darker handling scuffs. Low amplitude
   * and a fine scale on purpose: a broad soft cloud reads as camouflage at feed size (queue
   * limestone-mottle-reads-as-camouflage, no. 57). One metre per tile. */
  const PRIMER = new Map();
  function primer(hex, lot) {
    const key = hex + '|' + lot;
    if (PRIMER.has(key)) return PRIMER.get(key);
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
    const col = new THREE.Color(hex).offsetHSL(0, 0, lot ? -0.025 : 0);
    x.fillStyle = '#' + col.getHexString(); x.fillRect(0, 0, 256, 256);
    const rnd = TXT.rng(9173 + lot * 31 + (hex & 0xffff));
    for (let i = 0; i < 1400; i++) {
      const v = rnd() < 0.5 ? 0 : 255; x.fillStyle = `rgba(${v},${v},${v},${0.02 + rnd() * 0.03})`;
      const s = 1 + rnd() * 3; x.fillRect(rnd() * 256, rnd() * 256, s, s);
    }
    for (let i = 0; i < 14; i++) {
      x.fillStyle = `rgba(30,12,6,${0.03 + rnd() * 0.04})`; x.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 2, 20 + rnd() * 90);
    }
    for (let i = 0; i < 10; i++) {
      x.fillStyle = `rgba(20,10,6,${0.06 + rnd() * 0.06})`;
      x.beginPath(); x.ellipse(rnd() * 256, rnd() * 256, 2 + rnd() * 6, 1 + rnd() * 3, rnd() * 3, 0, Math.PI * 2); x.fill();
    }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    const m = new THREE.MeshStandardMaterial({ color: 0xffffff, map: t, roughness: 0.52, metalness: 0.12 });
    PRIMER.set(key, m); return m;
  }

  K.define('structural_frame', {
    size: [28, 14.2, 18.8],
    options: { cols: 4, rows: 3, bay: 9, height: 14, strong: 'x', joistBays: null, girts: [4.5, 9], bracing: true, primer: 0x8c4630 },
    note: 'An unclad structural steel frame in red oxide primer: W columns turned so their profile reads (strong axis along x by default), W girders and edge beams on bolted shear tabs, open web joists on seats with bridging, C girts on clips, rod X bracing with turnbuckles, base plates with anchor rods on grout pads. joistBays leaves bays open, mid erection, and a long lens across every bay of joists reads as a lattice, so a far shot passes joistBays 0 or 1. Origin at the grid centre; userData.columns is the grid. Drawn to illustrate.',
    make(o, r) {
      const root = new THREE.Group(), Ht = o.height, B = o.bay, nc = o.cols, nr = o.rows;
      const X0 = -(nc - 1) * B / 2, Z0 = -(nr - 1) * B / 2, Xn = -X0, Zn = -Z0;
      const P = [primer(o.primer, 0), primer(o.primer, 1)], lot = () => P[r() < 0.5 ? 0 : 1];
      const DS = darkSteel(), GV = galv(), GROUT = concrete('#b9b4aa');
      const sx = o.strong !== 'z';                       // the column's depth runs along x
      const cdx = sx ? COL.d / 2 : COL.bf / 2, cdz = sx ? COL.bf / 2 : COL.d / 2;
      const bp = 0.032, gr = 0.04, base = gr + bp;        // grout pad, then the base plate
      // COLUMNS on base plates, each with four anchor rods, plate washers and heavy hex nuts
      for (let i = 0; i < nc; i++) for (let j = 0; j < nr; j++) {
        const x = X0 + i * B, z = Z0 + j * B;
        plate(0.76, gr, 0.76, GROUT, x, gr / 2, z, root);
        plate(0.6, bp, 0.6, DS, x, gr + bp / 2, z, root);
        for (const s of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
          const ax = x + s[0] * 0.22, az = z + s[1] * 0.22;
          plate(0.07, 0.008, 0.07, DS, ax, base + 0.004, az, root);
          const nut = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.03, 6), DS); nut.position.set(ax, base + 0.023, az); root.add(nut);
          const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.0125, 0.0125, 0.09, 8), GV); rod.position.set(ax, base + 0.045, az); root.add(rod);
        }
        member('wcol', () => wShape(COL), [x, base, z], [x, Ht, z], sx ? [1, 0, 0] : [0, 0, 1], lot(), root);
      }
      // GIRDERS along z on every column line, top of steel at Ht, on shear tabs with three bolts
      for (let i = 0; i < nc; i++) {
        const x = X0 + i * B;
        for (let j = 0; j < nr - 1; j++) {
          const za = Z0 + j * B + cdz, zb = Z0 + (j + 1) * B - cdz;
          member('wgir', () => wShape(GIR), [x, Ht - GIR.d / 2, za], [x, Ht - GIR.d / 2, zb], [0, 1, 0], lot(), root);
          for (const [zc, sg] of [[za, 1], [zb, -1]]) {
            plate(0.012, 0.3, 0.13, DS, x + GIR.tw / 2 + 0.006, Ht - GIR.d / 2, zc + sg * 0.065, root);
            for (const yy of [-0.09, 0, 0.09]) bolt(x + GIR.tw / 2 + 0.019, Ht - GIR.d / 2 + yy, zc + sg * 0.08, 'x', DS, root);
          }
        }
      }
      // EDGE BEAMS along x on the front and back lines, on tabs at the column faces
      for (const z of [Z0, Zn]) for (let i = 0; i < nc - 1; i++) {
        const xa = X0 + i * B + cdx, xb = X0 + (i + 1) * B - cdx;
        member('wedge', () => wShape(EDGE), [xa, Ht - EDGE.d / 2, z], [xb, Ht - EDGE.d / 2, z], [0, 1, 0], lot(), root);
        for (const [xc, sg] of [[xa, 1], [xb, -1]]) {
          plate(0.13, 0.24, 0.012, DS, xc + sg * 0.065, Ht - EDGE.d / 2, z + EDGE.tw / 2 + 0.006, root);
          for (const yy of [-0.07, 0.07]) bolt(xc + sg * 0.08, Ht - EDGE.d / 2 + yy, z + EDGE.tw / 2 + 0.019, 'z', DS, root);
        }
      }
      // OPEN WEB JOISTS along x between the girders, on seats, at about 1.8 m, double angle chords
      // and a round bar web in panels, one bridging line at mid span top and bottom
      const jd = 0.76, seat = 0.065, jt = Ht + seat, nb = Math.max(0, Math.min(nc - 1, o.joistBays == null ? nc - 1 : o.joistBays));
      const nj = Math.max(1, Math.round((nr - 1) * B / 1.8)), pitch = (nr - 1) * B / nj;
      // top chord: horizontal legs on top, vertical legs hanging; bottom chord the other way up.
      // Each pair's horizontal legs point outward (section x runs to world -z on a member along x).
      const LT = (s) => () => angleShape(0.05, 0.005, -s, -1), LB = (s) => () => angleShape(0.04, 0.004, -s, 1);
      const L40 = () => angleShape(0.04, 0.004, 1, 1);
      for (let i = 0; i < nb; i++) {
        const xa = X0 + i * B + GIR.bf / 2 + 0.02, xb = X0 + (i + 1) * B - GIR.bf / 2 - 0.02, span = xb - xa;
        const panels = Math.max(4, Math.round(span / 0.6)), pw = span / panels, J = lot();
        for (let k = 1; k < nj; k++) {
          const z = Z0 + k * pitch;
          for (const s of [-1, 1]) {             // two angles back to back, a bar's width apart
            member('jtop' + s, LT(s), [xa - 0.1, jt, z + s * 0.012], [xb + 0.1, jt, z + s * 0.012], [0, 1, 0], J, root);
            member('jbot' + s, LB(s), [xa + pw, jt - jd, z + s * 0.012], [xb - pw, jt - jd, z + s * 0.012], [0, 1, 0], J, root);
          }
          // the bearing seats, standing on the girders' top flanges
          plate(0.1, seat, 0.11, J, xa - 0.05, Ht + seat / 2, z, root); plate(0.1, seat, 0.11, J, xb + 0.05, Ht + seat / 2, z, root);
          for (let p = 0; p < panels; p++) {
            const xA = xa + p * pw, xB = xA + pw, up = p % 2 === 0;
            if (p === 0 || p === panels - 1) { root.add(K.bar([p === 0 ? xa : xb, jt - 0.05, z], [p === 0 ? xa + pw : xb - pw, jt - jd + 0.02, z], 0.012, J, 6)); continue; }
            root.add(K.bar([xA, up ? jt - jd + 0.02 : jt - 0.05, z], [xB, up ? jt - 0.05 : jt - jd + 0.02, z], 0.0095, J, 6));
          }
        }
        const xm = (xa + xb) / 2;
        member('bridgeT', L40, [xm, jt - 0.06, Z0 + pitch], [xm, jt - 0.06, Zn - pitch], [0, 1, 0], J, root);
        member('bridgeB', L40, [xm, jt - jd - 0.002, Z0 + pitch], [xm, jt - jd - 0.002, Zn - pitch], [0, 1, 0], J, root);
      }
      // GIRTS, lipped Cs on clips outside the front line and both side lines
      const C = (sx) => () => cShape(0.2, 0.065, 0.018, 0.0025, sx);
      for (const gy of (o.girts || []).filter((h) => h > 1 && h < Ht - 1)) {
        const zf = Zn + cdz + 0.12;
        member('girt', C(1), [X0 - cdx - 0.05, gy, zf], [Xn + cdx + 0.05, gy, zf], [0, 1, 0], lot(), root);
        for (let i = 0; i < nc; i++) plate(0.1, 0.19, 0.12, DS, X0 + i * B, gy, Zn + cdz + 0.06, root);
        for (const sgn of [-1, 1]) {
          const xs = sgn * (Xn + cdx + 0.12);
          member('girt' + sgn, C(-sgn), [xs, gy, Z0 - cdz], [xs, gy, Zn + cdz + 0.05], [0, 1, 0], lot(), root);
          for (let j = 0; j < nr; j++) plate(0.12, 0.19, 0.1, DS, sgn * (Xn + cdx + 0.06), gy, Z0 + j * B, root);
        }
      }
      // ROD X BRACING in the front line's two end bays: gusset plates on the column flanges, a
      // turnbuckle on each rod
      if (o.bracing && nc > 1) {
        const ends = nc > 2 ? [0, nc - 2] : [0];
        for (const i of ends) {
          const xa = X0 + i * B + cdx + 0.16, xb = X0 + (i + 1) * B - cdx - 0.16, ylo = base + 0.55, yhi = Ht - GIR.d - 0.5;
          for (const [x1, y1, x2, y2] of [[xa, ylo, xb, yhi], [xb, ylo, xa, yhi]]) {
            for (const [gx, gy] of [[x1, y1], [x2, y2]]) plate(0.34, 0.34, 0.012, DS, gx + (gx < (xa + xb) / 2 ? -0.06 : 0.06), gy, Zn, root);
            root.add(K.bar([x1, y1, Zn + 0.014], [x2, y2, Zn + 0.014], 0.016, GV, 8));
            const t = 0.3, tx = x1 + (x2 - x1) * t, ty = y1 + (y2 - y1) * t, L = 0.32;
            const dx = (x2 - x1), dy = (y2 - y1), n = Math.hypot(dx, dy);
            root.add(K.bar([tx - dx / n * L / 2, ty - dy / n * L / 2, Zn + 0.014], [tx + dx / n * L / 2, ty + dy / n * L / 2, Zn + 0.014], 0.03, GV, 8));
          }
        }
      }
      root.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      const out = bake(root);
      out.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      out.userData.keepOrigin = true;
      out.userData.columns = { x0: X0, z0: Z0, bay: B, cols: nc, rows: nr, depth: COL.d, strong: sx ? 'x' : 'z' };
      return out;
    },
  });
}


/* THE DATA HALL'S SMALL THINGS (lifted 2026-11-10 from carousel no. 73's chassis, assets/js/deck/2026-11-10-tray.js,
 * by the weekly machine pass). The kit had a 42U `server_rack` and a hall, and nothing between: no single node a
 * frame can count, no frame that holds a counted stack, no floor the stack stands on. No. 73 built all three in its
 * chassis, and its open frame (four posts, rails, nothing else) was charged by two judges in round 2 as a skeletal rod
 * frame ("solid side panels") and in round 3 as "bare wireframe racks" ("crop in on the half filled tower with lit
 * chamfers"); the reader asked for "the deck's own rack, half populated, a few trays sliding in, empty slots dark".
 * So `node_rack` is an ENCLOSURE, never a cage: solid side panels with proud chamfered stiles that catch the key, a
 * top cap and plinth with lit chamfers, a dark back so an empty slot reads as a dark slot, and front rails punched
 * at the slot pitch. An emptied rack (fill 0) still reads as a rack. New names on purpose: the chassis keeps its own
 * `compute_tray`, `tray_tower` and `raised_floor`, so no. 73's reviewed frames render exactly as they shipped. */
function installHall(K, THREE, TXT, H) {
  const { ctex, std, hole, rubber, tbox, cbox, cyl } = H;
  const T = { w: 0.44, h: 0.044, d: 0.70, pitch: 0.089 };   // one 1U node tray, stacked at a 2U pitch
  const steel = () => std('hallSteel', { color: 0xb4b9be, roughness: 0.34, metalness: 1.0 });
  const steelD = () => std('hallSteelD', { color: 0x5c6168, roughness: 0.45, metalness: 0.9 });
  const anod = () => std('hallAnod', { color: 0x111317, roughness: 0.4, metalness: 0.7 });
  const board = () => std('hallBoard', { color: 0x1b2420, roughness: 0.7, metalness: 0.1 });
  const copper = () => std('hallCopper', { color: 0xc98a5a, roughness: 0.42, metalness: 0.85 });
  const fanM = () => std('hallFan', { color: 0x0c0d0f, roughness: 0.6, metalness: 0 });
  const dimm = () => std('hallDimm', { color: 0x2a2d32, roughness: 0.5, metalness: 0.3 });
  // SATIN POWDER COAT, not bare metal: a metalness near 1 reflects a staged world's black sky and renders the
  // whole enclosure black but for one glint, which is how no. 73's posts read as lines. A low metalness takes the
  // key diffusely, so a side panel is a lit plane and its chamfered stile is the brightest edge on it.
  const coat = (c) => std('hallCoat' + c.toString(16), { color: c, roughness: 0.46, metalness: 0.25 });
  const perf = (dark) => {
    const key = dark ? 'hallPerfD' : 'hallPerf';
    if (!perf[key]) perf[key] = new THREE.MeshStandardMaterial({ roughness: dark ? 0.45 : 0.4, metalness: dark ? 0.6 : 0.9,
      map: ctex(key, 256, 32, (g) => { g.fillStyle = dark ? '#1a1c20' : '#c4c8cc'; g.fillRect(0, 0, 256, 32); g.fillStyle = '#050506';
        for (let y = 5; y < 30; y += 6) for (let x = 4 + ((y / 6) % 2) * 3; x < 252; x += 6) { g.beginPath(); g.arc(x, y, 1.6, 0, 7); g.fill(); } }, false, true) });
    return perf[key];
  };
  const shadowAll = (G) => G.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });

  /* NODE TRAY: one compute node, drawn to illustrate and never to size. kind 'cpu' is brushed stainless; open shows
   * the board, `sinks` copper heat sinks of `fins` fins, memory either side of each socket and a fan wall. kind 'gpu'
   * is black anodise with a light bar along the bezel, unlit and outside the tone curve so it renders its own colour
   * (lit:false turns it dark; `glow` sets the colour). Origin on the ground under the tray, front on +z. Carried from
   * no. 73's compute_tray, the frame its craft judge called the best render in the deck. */
  K.define('node_tray', {
    size: [0.44, 0.05, 0.73],
    options: { kind: 'cpu', open: false, lit: true, sinks: 2, fins: 13, glow: 0x8FE0F0 },
    note: 'One 1U compute node tray, drawn to illustrate: rounded stainless (cpu) or black anodised (gpu) body, perforated bezel with two handles; open shows copper heat sinks, memory and a fan wall; gpu carries a light bar (glow). Stack them in node_rack.',
    make(o) {
      const G = new THREE.Group(), gpu = o.kind === 'gpu', BODY = gpu ? anod() : steel();
      if (!o.open) {
        const body = TXT.roundedBox(T.w, T.h, T.d - 0.02, 0.004, BODY); body.position.set(0, T.h / 2, -0.01); G.add(body);
        cbox(T.w - 0.03, 0.0015, 0.004, gpu ? fanM() : steelD(), 0, T.h + 0.0002, 0.08, G);          // the lid seam
      } else {
        const floor = TXT.roundedBox(T.w, 0.004, T.d - 0.02, 0.0015, BODY); floor.position.set(0, 0.002, -0.01); G.add(floor);
        for (const s of [-1, 1]) {
          const wall = TXT.roundedBox(0.003, T.h, T.d - 0.02, 0.001, BODY); wall.position.set(s * (T.w / 2 - 0.0015), T.h / 2, -0.01); G.add(wall);
          const lip = TXT.roundedBox(0.012, 0.003, T.d - 0.02, 0.001, BODY); lip.position.set(s * (T.w / 2 - 0.006), T.h, -0.01); G.add(lip);
        }
        cbox(T.w - 0.02, 0.002, T.d - 0.12, board(), 0, 0.006, 0, G);
        const n = o.sinks || 2, nf = Math.max(2, o.fins || 13);
        for (let k = 0; k < n; k++) {
          const cx = (k - (n - 1) / 2) * 0.15, cz = 0.04;
          const base = TXT.roundedBox(0.09, 0.008, 0.09, 0.002, copper()); base.position.set(cx, 0.011, cz); G.add(base);
          for (let f = 0; f < nf; f++) cbox(0.0012, 0.026, 0.088, copper(), cx - 0.042 + f * (0.084 / (nf - 1)), 0.028, cz, G);
          for (const s of [-1, 1]) for (let m = 0; m < 3; m++) cbox(0.0035, 0.03, 0.13, dimm(), cx + s * (0.058 + m * 0.009), 0.022, cz, G);
        }
        for (let q = 0; q < 6; q++) {
          const fan = TXT.roundedBox(0.04, 0.038, 0.028, 0.003, fanM()); fan.position.set(-0.17 + q * 0.068, 0.022, -0.24); G.add(fan);
          const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.03, 16), steelD()); hub.rotation.x = Math.PI / 2; hub.position.set(-0.17 + q * 0.068, 0.022, -0.24); G.add(hub);
        }
      }
      cbox(T.w, T.h, 0.012, perf(gpu), 0, T.h / 2, T.d / 2 - 0.006, G);                                 // the bezel
      for (const s of [-1, 1]) { const h = TXT.roundedBox(0.012, T.h * 0.7, 0.026, 0.004, gpu ? steelD() : steel()); h.position.set(s * (T.w / 2 - 0.02), T.h / 2, T.d / 2 + 0.012); G.add(h); }
      const off = std('hallDot', { color: 0x0a0b0d, roughness: 0.6 });
      if (gpu) {
        const key = 'glow' + (o.glow >>> 0).toString(16);
        if (o.lit && !perf[key]) { perf[key] = new THREE.MeshBasicMaterial({ color: o.glow, toneMapped: false }); perf[key].userData = { txWear: false }; }
        const bar = o.lit ? perf[key] : off;
        cbox(T.w - 0.08, 0.014, 0.004, bar, 0, 0.012, T.d / 2 + 0.001, G);   // a light bar a third of the bezel tall, so it reads at feed size
        cbox(0.008, 0.004, 0.003, bar, T.w / 2 - 0.05, T.h - 0.01, T.d / 2 + 0.001, G);
      } else {
        cbox(0.006, 0.004, 0.003, off, T.w / 2 - 0.05, T.h - 0.01, T.d / 2 + 0.001, G);
      }
      shadowAll(G);
      G.userData.tray = { w: T.w, h: T.h, d: T.d };
      return G;
    },
  });

  /* NODE RACK: an ENCLOSURE holding `slots` node trays at the 2U pitch, filled from the bottom by `fill` (null is
   * full, 0 is empty), so a half populated rack reads as one with dark slots waiting. Solid side panels framed by
   * proud chamfered stiles, a top cap and a plinth with chamfered edges and levelling feet, a near black back and
   * front rails punched at the pitch. `pull` (metres) draws the topmost tray out toward +z on telescoping slides,
   * and with a pull the origin stays under the rack body (userData.keepOrigin) so a frame's placement does not move
   * when the drawer does. userData.slots publishes the stack, in the rack's own coordinates. */
  K.define('node_rack', {
    size: [0.54, 0.83, 0.79],
    options: { kind: 'cpu', slots: 8, fill: null, lit: true, pull: 0, openTop: false, coat: 0x353a41 },
    note: 'A counted stack of node_tray in a powder coated enclosure: solid side panels with lit chamfered stiles, top cap, plinth on feet, a dark back so an empty slot reads dark, rails punched at the pitch. fill sets how many slots hold a tray (null all, 0 none); pull slides the top tray out.',
    make(o) {
      const G = new THREE.Group(), n = Math.max(1, o.slots | 0), fill = o.fill == null ? n : Math.max(0, Math.min(n, o.fill | 0));
      const CL = 0.012, PT = 0.014, IW = T.w + 2 * CL, W = IW + 2 * PT, D = T.d + 0.06, PLINTH = 0.07, Y0 = PLINTH + 0.012;
      const HS = n * T.pitch + 0.02, CAP = 0.024, H = Y0 + HS + CAP, COAT = coat(o.coat), DARK = coat(0x16181b);
      // feet and plinth: a chamfered plinth on four levelling feet, its toe kick recessed and dark
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(0.016, 0.02, 0.022, rubber(), sx * (W / 2 - 0.04), 0, sz * (D / 2 - 0.05), 14, G);
      tbox(W - 0.02, PLINTH - 0.022, D - 0.04, DARK, 0, 0.022, 0, G, 0, 0.006);
      tbox(W, 0.014, D, COAT, 0, PLINTH - 0.002, 0, G, 0, 0.005);
      // side panels, each framed by proud stiles and rails whose chamfers are the brightest edge on the rack
      for (const s of [-1, 1]) {
        const x = s * (IW / 2 + PT / 2);
        tbox(PT, HS, D - 0.03, COAT, x, Y0, 0, G, 0, 0.004);
        for (const z of [-1, 1]) tbox(PT + 0.006, HS, 0.03, COAT, x + s * 0.003, Y0, z * (D / 2 - 0.015), G, 0, 0.008);
        for (const y of [Y0, Y0 + HS - 0.026]) tbox(PT + 0.006, 0.026, D - 0.06, COAT, x + s * 0.003, y, 0, G, 0, 0.008);
        // the slide each slot's tray rides on, an angle along the inner face
        for (let i = 0; i < n; i++) tbox(0.008, 0.01, T.d - 0.04, std('hallSlide', { color: 0x4a4f56, roughness: 0.4, metalness: 0.85 }), s * (T.w / 2 + 0.006), Y0 + 0.01 + i * T.pitch - 0.002, 0, G);
      }
      // the back: near black, so a slot with no tray reads as a dark slot rather than as a gap in a cage
      tbox(IW, HS, 0.01, hole(), 0, Y0, -D / 2 + 0.012, G);
      tbox(W, CAP, D, COAT, 0, Y0 + HS, 0, G, 0, 0.008);                               // the top cap
      tbox(W - 0.06, 0.004, D - 0.08, DARK, 0, Y0 + HS + CAP, 0, G, 0, 0.0015);          // its recessed top panel
      // front mounting rails, punched at the tray pitch
      const rail = (() => {
        if (!perf.rail) perf.rail = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.42, metalness: 0.5,
          map: ctex('hallRail', 16, 64, (g, w, h) => { g.fillStyle = '#3a3e45'; g.fillRect(0, 0, w, h); g.fillStyle = '#060607';
            for (let k = 0; k < 3; k++) g.fillRect(5, 6 + k * 20, 6, 6); }) });
        return perf.rail;
      })();
      for (const s of [-1, 1]) {
        const r = new THREE.Mesh(new THREE.BoxGeometry(0.016, HS, 0.006), rail);
        const uv = r.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, uv.getY(i) * HS / T.pitch);
        r.material.map.wrapT = THREE.RepeatWrapping; r.position.set(s * (IW / 2 - 0.008), Y0 + HS / 2, D / 2 - 0.02); G.add(r);
      }
      // the trays, bottom up; the topmost populated one may be pulled out on telescoping slides
      const front = D / 2 - 0.028 - T.d / 2;
      for (let i = 0; i < fill; i++) {
        const top = i === fill - 1, pull = top ? Math.max(0, +o.pull || 0) : 0;
        const t = K.make('node_tray', { kind: o.kind, lit: o.lit, open: top && o.openTop, seed: i + 1 });
        t.position.set(0, Y0 + 0.012 + i * T.pitch, front + pull); G.add(t);
        if (pull) for (const s of [-1, 1]) tbox(0.006, 0.008, pull + 0.08, steel(), s * (T.w / 2 + 0.006), Y0 + 0.012 + i * T.pitch + 0.01, D / 2 - 0.08 + pull / 2, G, 0, 0.002);
      }
      shadowAll(G);
      G.userData.slots = { n, fill, y0: Y0 + 0.012, pitch: T.pitch, front, tray: { w: T.w, h: T.h, d: T.d } };
      G.userData.topY = H;
      if (o.pull > 0 && fill > 0) G.userData.keepOrigin = true;
      return G;
    },
  });

  /* ACCESS FLOOR: a data hall raised floor, cols x rows tiles of `tile` metres with tops at `height` on pedestals
   * over a dark plenum. `lift` lists tile indices (row * cols + col) taken up to open the plenum, `perf` lists
   * perforated supply tiles. The laminate carries a fine speckle, scuffs and a darker grime rim in the albedo.
   * Origin under the floor's centre (keepOrigin); userData.tileAt(c, r) gives a tile's centre on the walking surface.
   * Carried from no. 73's raised_floor. */
  K.define('access_floor', {
    size: [8.4, 0.45, 7.2],
    options: { cols: 14, rows: 12, tile: 0.6, height: 0.45, lift: [], perf: [] },
    note: 'A data hall raised floor: graphite laminate tiles with steel edges on pedestals over a dark plenum; lift opens tiles, perf makes supply tiles; userData.tileAt(c, r).',
    make(o) {
      const G = new THREE.Group(), S = o.tile, C = o.cols, Rw = o.rows, Hf = o.height, lift = {}, perfd = {};
      (o.lift || []).forEach((i) => { lift[i] = 1; }); (o.perf || []).forEach((i) => { perfd[i] = 1; });
      const LAM = std('hallLam', { color: 0xffffff, roughness: 0.62, metalness: 0.05, map: ctex('hallLam', 256, 256, (lg) => {
        const lr = K.rng(733); lg.fillStyle = '#2a2d33'; lg.fillRect(0, 0, 256, 256);
        for (let q = 0; q < 2600; q++) { const v = 30 + (lr() * 34 | 0); lg.fillStyle = 'rgba(' + v + ',' + (v + 3) + ',' + (v + 8) + ',0.55)'; lg.fillRect(lr() * 256, lr() * 256, 1 + lr() * 2, 1 + lr() * 2); }
        for (let q = 0; q < 14; q++) { lg.strokeStyle = 'rgba(10,11,13,' + (0.25 + lr() * 0.35) + ')'; lg.lineWidth = 0.6 + lr() * 1.4; lg.beginPath(); const sx = lr() * 256, sy = lr() * 256; lg.moveTo(sx, sy); lg.lineTo(sx + (lr() - 0.5) * 120, sy + (lr() - 0.5) * 40); lg.stroke(); }
        const rim = lg.createRadialGradient(128, 128, 90, 128, 128, 182); rim.addColorStop(0, 'rgba(0,0,0,0)'); rim.addColorStop(1, 'rgba(0,0,0,0.45)'); lg.fillStyle = rim; lg.fillRect(0, 0, 256, 256);
      }, false, true) });
      const PERFT = std('hallPerfTile', { color: 0xffffff, roughness: 0.55, metalness: 0.3, map: ctex('hallPerfTile', 128, 128, (g) => {
        g.fillStyle = '#2a2d32'; g.fillRect(0, 0, 128, 128); g.fillStyle = '#060607';
        for (let y = 6; y < 124; y += 8) for (let x = 6; x < 124; x += 8) { g.beginPath(); g.arc(x, y, 2.2, 0, 7); g.fill(); } }, false, true) });
      const EDGE = std('hallEdge', { color: 0x6a6f76, roughness: 0.4, metalness: 0.9 });
      const PLEN = std('hallPlen', { color: 0x08090b, roughness: 0.9, metalness: 0 });
      const geo = TXT.roundedBox(S - 0.004, 0.03, S - 0.004, 0.003, LAM).geometry, egeo = new THREE.BoxGeometry(S, 0.006, S);
      const solid = [], holed = [];
      for (let r = 0; r < Rw; r++) for (let c = 0; c < C; c++) { const i = r * C + c; if (lift[i]) continue; (perfd[i] ? holed : solid).push([(c - (C - 1) / 2) * S, (r - (Rw - 1) / 2) * S]); }
      const inst = (list, mat, g, y) => { if (!list.length) return; const im = new THREE.InstancedMesh(g, mat, list.length), M = new THREE.Matrix4();
        list.forEach((p, k) => { M.makeTranslation(p[0], y, p[1]); im.setMatrixAt(k, M); }); im.castShadow = true; im.receiveShadow = true; G.add(im); };
      inst(solid, LAM, geo, Hf - 0.015); inst(holed, PERFT, geo, Hf - 0.015); inst(solid.concat(holed), EDGE, egeo, Hf - 0.033);
      const pl = cbox(C * S, 0.02, Rw * S, PLEN, 0, 0.01, 0, G); pl.receiveShadow = true;
      const ped = [];
      for (let rr = 0; rr <= Rw; rr++) for (let cc = 0; cc <= C; cc++) ped.push([(cc - C / 2) * S, (rr - Rw / 2) * S]);
      const pim = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.012, 0.012, Hf - 0.04, 10), EDGE, ped.length), MM = new THREE.Matrix4();
      ped.forEach((p, k) => { MM.makeTranslation(p[0], (Hf - 0.04) / 2, p[1]); pim.setMatrixAt(k, MM); }); pim.castShadow = true; G.add(pim);
      G.userData.tileAt = (c, r) => [(c - (C - 1) / 2) * S, Hf, (r - (Rw - 1) / 2) * S];
      G.userData.keepOrigin = true;
      return G;
    },
  });
}


/* THE HOT SECTION (lifted 2026-11-26 from carousel no. 88's chassis, assets/js/deck/2026-11-26-flightrecord-bespoke.js,
 * by the weekly machine pass). New names on purpose: the chassis keeps its own `blisk`, so no. 88's reviewed frames
 * render exactly as they shipped, and K.define would throw on a second `blisk`. */
function installHot(K, THREE, TXT, H) {
  const { ctex, speckle } = H;
  /* ---- THE HOT SECTION: a turbine blade and a blisk, lifted 2026-11-26 from carousel no. 88 -------------- */
  /* WHY THESE EXIST. No. 88's frame 7 built a turbine blade by hand (a NACA section, a parallelogram slab of a
   * platform, three round scallops for a fir tree) and the round 3 craft judge still ranked it 'Primitive blade'
   * with the fix 'true fir tree root, a flaw at the probe'; round 1 had asked for 'a twisted airfoil'. The
   * chassis's blisk also returned each blade's tip mirrored in x and laid its accent line straight across a
   * twisted blade (queue blisk-bladeAt-mirrored). So the section is a TURBINE section here, not a wing's: the
   * camber line turns the flow through a large angle (inlet about 40 degrees, exit about 60 the other way, from
   * the textbook velocity triangles of an impulse-reaction stage), the nose is thick, the trailing edge thin,
   * and the stack twists from hub to tip. The fir tree is drawn with straight loaded flanks and small radii, the
   * way a broached root is, never as round lobes. Every placement (leading edge, flaw, tip) is published from
   * the same function that builds the surface, so a frame can't place against a different blade than it drew.
   * Everything is drawn to illustrate: no maker's blade, no part number. */
  const BLADE = {
    /* the section at span fraction f, in (axial a, tangential t), chord bx, as a closed ring of 2n points,
     * suction side (+t) from the trailing edge to the leading edge, then the pressure side back. Index n is the
     * leading edge. */
    section(f, bx, n, o) {
      const D = Math.PI / 180, b1 = (o.inlet + (o.inletTip - o.inlet) * f) * D, b2 = (o.exit + (o.exitTip - o.exit) * f) * D;
      const k1 = Math.tan(b1), k2 = Math.tan(b2), tc = o.thick + (o.thickTip - o.thick) * f;
      const yc = (s) => bx * (k1 * s + (k2 - k1) * s * s / 2), dy = (s) => k1 + (k2 - k1) * s;
      const half = (s) => bx * (5 * tc * (0.2969 * Math.sqrt(s) - 0.126 * s - 0.3516 * s * s + 0.2843 * s * s * s - 0.1036 * s * s * s * s) + 0.006 * s);
      const at = (s, side) => { const nx = -dy(s), ny = 1, L = Math.hypot(nx, ny), h = half(s) * side;
        return [s * bx + h * nx / L, yc(s) + h * ny / L]; };
      const pts = [];
      for (let i = 0; i <= n; i++) { const s = 0.5 - 0.5 * Math.cos(Math.PI * (1 - i / n)); pts.push(at(s, 1)); }
      for (let i = 1; i < n; i++) { const s = 0.5 - 0.5 * Math.cos(Math.PI * i / n); pts.push(at(s, -1)); }
      // centre the section on its own centroid, the stacking line, so the twist turns it about itself
      let ca = 0, ct = 0; pts.forEach((p) => { ca += p[0]; ct += p[1]; }); ca /= pts.length; ct /= pts.length;
      return pts.map((p) => [p[0] - ca, p[1] - ct]);
    },
    /* the airfoil surface, span on +y from y0, axial on x, tangential (suction side) on +z. Returns the geometry
     * and the published functions. o.flaw (a span fraction or null) notches the leading edge there. */
    airfoil(THREE, o) {
      const n = o.n || 28, ns = o.ns || 30, ring = 2 * n, D = Math.PI / 180, pos = [], uv = [], idx = [], rows = [];
      const chordAt = (f) => o.chord * (1 - 0.2 * f), twistAt = (f) => o.twist * D * (f - 0.5);
      // the hub fillet: the section grows toward the platform over the bottom of the span, so the airfoil
      // flares into it instead of standing on it like a post
      const flare = (f) => (o.fillet ? 1 + 0.16 * Math.pow(Math.max(0, 1 - f / 0.05), 2) : 1);
      const flawW = 0.05, flawD = 0.07;
      const place = (f, p, i) => {
        const tw = twistAt(f), k = flare(f); let a = p[0] * k, t = p[1] * k;
        if (o.flaw != null && Math.abs(f - o.flaw) < flawW) {        // a leading edge nick: the nose pushed back
          const s = Math.abs(i - n) / n, w = 0.5 + 0.5 * Math.cos(Math.PI * (f - o.flaw) / flawW);
          if (s < 0.22) a += flawD * o.chord * w * (1 - s / 0.22);
        }
        return [a * Math.cos(tw) - t * Math.sin(tw), o.y0 + f * o.span, a * Math.sin(tw) + t * Math.cos(tw)];
      };
      for (let j = 0; j <= ns; j++) {
        const f = j / ns, S = BLADE.section(f, chordAt(f), n, o), row = S.map((p, i) => place(f, p, i)); rows.push(row);
        row.forEach((q, i) => { pos.push(q[0], q[1], q[2]); uv.push(i / ring, f); });
      }
      for (let j = 0; j < ns; j++) for (let i = 0; i < ring; i++) {
        const a = j * ring + i, b = j * ring + (i + 1) % ring; idx.push(a, b, a + ring, b, b + ring, a + ring);
      }
      // the tip: a squealer (a rim round a recessed floor) or a flat cap. A turbine section is a crescent, so its
      // centroid can sit outside it, and a fan from the centroid or an inset scaled about it spills past the
      // section. So the cap is a strip between each suction point and its pressure side partner at the same
      // chord station (ring index i and ring - i), and the squealer's rim is inset toward that partner.
      const top = rows[ns], partner = (i) => (ring - i) % ring;
      const yT = o.y0 + o.span, dep = o.squealer ? o.span * 0.035 : 0;
      const ringAt = (k, y) => top.map((q, i) => { const r = top[partner(i)], mx = (q[0] + r[0]) / 2, mz = (q[2] + r[2]) / 2;
        return [q[0] + (mx - q[0]) * k, y, q[2] + (mz - q[2]) * k]; });
      const addRing = (r, v) => { const b = pos.length / 3; r.forEach((q, i) => { pos.push(q[0], q[1], q[2]); uv.push(i / ring, v); }); return b; };
      // the tip's own copy of the top ring, so the cap takes a hard edge and never averages its normal into the walls
      const oTop = addRing(ringAt(0, yT), 1);
      let floorBase = oTop;
      if (o.squealer) {
        const iTop = addRing(ringAt(0.45, yT), 1), iLow = addRing(ringAt(0.45, yT - dep), 1);
        for (let i = 0; i < ring; i++) { const i2 = (i + 1) % ring;
          idx.push(oTop + i, iTop + i, oTop + i2, oTop + i2, iTop + i, iTop + i2);                     // the rim's top
          idx.push(iTop + i, iLow + i, iTop + i2, iTop + i2, iLow + i, iLow + i2); }                   // the rim's inner wall
        floorBase = iLow;
      }
      for (let i = 0; i < n; i++) { const a = floorBase + i, b = floorBase + i + 1, c = floorBase + partner(i + 1), d = floorBase + partner(i);
        idx.push(a, b, c, a, c, d); }
      // wind every face outward: test one wall quad against the outward direction and flip all if it points in
      const P = (k) => new THREE.Vector3(pos[k * 3], pos[k * 3 + 1], pos[k * 3 + 2]);
      const qa = P(idx[0]), qb = P(idx[1]), qc = P(idx[2]), nrm = qb.clone().sub(qa).cross(qc.clone().sub(qa));
      const out = qa.clone().setY(0); if (nrm.dot(out) < 0) for (let k = 0; k < idx.length; k += 3) { const s = idx[k + 1]; idx[k + 1] = idx[k + 2]; idx[k + 2] = s; }
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
      geo.setIndex(idx); geo.computeVertexNormals();
      const lerpRow = (f, i) => { const x = Math.max(0, Math.min(1, f)) * ns, j = Math.min(ns - 1, Math.floor(x)), u = x - j, A = rows[j][i], B = rows[j + 1][i];
        return new THREE.Vector3(A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, A[2] + (B[2] - A[2]) * u); };
      return { geo, leAt: (f) => lerpRow(f, n), teAt: (f) => lerpRow(f, 0), ring, n };
    },
    /* the fir tree root's profile in (t, y): `lobes` serrations a side, each a straight loaded upper flank, a
     * small tip radius and a steeper lower flank into a neck, narrowing toward the base. w is the top neck's
     * half width, p the serration pitch. */
    firTree(THREE, w, p, lobes) {
      const s = new THREE.Shape(), side = [];
      let y = 0, wi = w;
      for (let k = 0; k < lobes; k++) {
        const wo = wi + p * 0.8, wn = wi - p * 0.12;
        side.push([wi, y], [wo - p * 0.1, y - p * 0.42], [wo, y - p * 0.5], [wo - p * 0.06, y - p * 0.6], [wn + p * 0.04, y - p * 0.94], [wn, y - p]);
        wi = wn; y -= p;
      }
      const yb = y - p * 0.35;
      side.push([wi * 0.92, yb + p * 0.08], [wi * 0.7, yb]);
      s.moveTo(-side[0][0], side[0][1]); s.lineTo(side[0][0], side[0][1]);
      for (let i = 1; i < side.length; i++) s.lineTo(side[i][0], side[i][1]);
      for (let i = side.length - 1; i >= 0; i--) s.lineTo(-side[i][0], side[i][1]);
      s.closePath();
      return { shape: s, depth: -yb };
    },
  };
  const BLADE_OPTS = { inlet: 40, inletTip: 30, exit: -62, exitTip: -58, thick: 0.24, thickTip: 0.14 };
  /* heat tint along the span (straw at the root, bronze, peacock blue, a dull grey tip), the finish a run in
   * service gives a nickel alloy blade; cooling: a showerhead of film holes on the leading edge and bleed slots
   * on the pressure side near the trailing edge, painted where the ring's u puts them */
  const bladeTex = (finish, cooling, n) => ctex('tblade|' + finish + '|' + (cooling ? 1 : 0) + '|' + n, 256, 512, (x, w, h) => {
    const g = x.createLinearGradient(0, h, 0, 0);
    if (finish === 'heat') { g.addColorStop(0, '#c8b27a'); g.addColorStop(0.3, '#b07a42'); g.addColorStop(0.55, '#6c4b7e'); g.addColorStop(0.8, '#3f73ad'); g.addColorStop(1, '#8e98a4'); }
    else if (finish === 'coated') { g.addColorStop(0, '#d8d2c4'); g.addColorStop(1, '#cfc8b8'); }
    else { g.addColorStop(0, '#a9a49b'); g.addColorStop(1, '#9c9890'); }
    x.fillStyle = g; x.fillRect(0, 0, w, h); speckle(x, w, h, 41, finish === 'coated' ? 0.08 : 0.05);
    if (cooling) {
      x.fillStyle = 'rgba(14,12,18,0.92)';
      const uLE = 0.5;                                     // index n of a 2n ring
      for (const du of [-0.012, 0, 0.012]) for (let v = 0.1; v < 0.95; v += 0.045) { x.beginPath(); x.arc((uLE + du) * w, h - (v + (du ? 0.022 : 0)) * h, 1.6, 0, 7); x.fill(); }
      for (let v = 0.08; v < 0.92; v += 0.06) x.fillRect(0.94 * w, h - (v + 0.025) * h, 3, 0.03 * h);   // pressure side, near the TE
    }
  }, false, true);
  const bladeMat = (finish, cooling, n) => K.mat('tblade_' + finish, { color: 0xffffff, map: bladeTex(finish, cooling, n),
    // a heat tinted oxide is not a mirror: at 0.82 metalness the leading edge's nose reflected the ground and read as a
    // gap between the blade and its own flag line in the first proof render, so the tint takes a satin metal
    metalness: finish === 'coated' ? 0.05 : 0.6, roughness: finish === 'coated' ? 0.7 : 0.44, side: THREE.DoubleSide }, true);
  const rootMat = () => K.mat('tblade_root', { color: 0xc9c2b4, metalness: 0.92, roughness: 0.3 }, true);
  const flagLine = (pts, r, color) => {
    const c = new THREE.CatmullRomCurve3(pts);
    return new THREE.Mesh(new THREE.TubeGeometry(c, 48, r, 8, false), K.mat('tblade_flag', { color, metalness: 0.15, roughness: 0.32, emissive: color, emissiveIntensity: 0.25 }, true));
  };

  /* TURBINE BLADE: one gas turbine blade standing on its root, `span` m of airfoil (default 0.08, about a
   * turboshaft's stage), chord `chord` on x with the leading edge at -x, the convex suction side facing +z, the
   * stack twisted `twist` degrees from hub to tip. Under the platform: a shank with angel wing seals fore and
   * aft, then a fir tree root of `lobes` serrations a side, its profile on the x faces (the root slides into
   * its disc slot along x). Options: finish 'heat' | 'cast' | 'coated', cooling (film holes and bleed slots),
   * squealer (a rimmed tip), flaw (a span fraction: a nick in the leading edge there), flag (an accent line
   * along the twisted leading edge, colour `flagColor`). Origin at the root's base, centred. userData:
   * leAt(f) and teAt(f) (model space points on the leading and trailing edge at span fraction f), flawAt,
   * tipAt, platformY. */
  K.define('turbine_blade', {
    size: [0.063, 0.12, 0.042],   // measured in node by scripts/carousel/kit_hot_check.mjs's harness and by examples/kit/sizes.py, 2026-11-26
    options: { span: 0.08, chord: 0.036, twist: 32, lobes: 3, finish: 'heat', cooling: true, squealer: true, flaw: null, flag: false, flagColor: 0xe0956a },
    note: 'One gas turbine blade on its fir tree root: cambered, twisted turbine section, hub fillet, squealer tip, film cooling holes, platform, shank with angel wings, broached fir tree; flaw nicks the leading edge; flag runs the accent along it. Drawn to illustrate.',
    make(o) {
      const g = new THREE.Group(), RM = rootMat(), c = o.chord;
      const pTop = 0.0, firP = c * 0.13, firW = c * 0.2;
      const fir = BLADE.firTree(THREE, firW, firP, Math.max(2, Math.min(5, o.lobes | 0)));
      const rootLen = c * 1.15, shankH = c * 0.55, platT = c * 0.13;
      const yFir = fir.depth, yShank = yFir + shankH, yPlat = yShank + platT;
      // the root, extruded along x, its base on the ground
      const fg = new THREE.ExtrudeGeometry(fir.shape, { depth: rootLen, bevelEnabled: true, bevelThickness: c * 0.012, bevelSize: c * 0.008, bevelSegments: 2, curveSegments: 4 });
      fg.translate(0, fir.depth, -rootLen / 2); fg.rotateY(Math.PI / 2);
      g.add(new THREE.Mesh(fg, RM));
      // the shank, narrower than the platform, and the angel wings: thin seal plates fore and aft
      const sh = TXT.roundedBox(rootLen * 0.94, shankH, firW * 2.1, c * 0.01, RM); sh.position.set(0, yFir + shankH / 2, 0); g.add(sh);
      for (const s of [-1, 1]) { const aw = TXT.roundedBox(c * 0.22, c * 0.05, firW * 2.4, c * 0.012, RM); aw.position.set(s * (rootLen * 0.47 + c * 0.1), yFir + shankH * 0.62, 0); aw.rotation.z = s * 0.12; g.add(aw); }
      // the platform: a skewed plate, its long sides parallel to the airfoil's stagger
      const pl = new THREE.Shape(), pa = rootLen * 0.62, pb = c * 0.52, sk = c * 0.14;
      pl.moveTo(-pa - sk, -pb); pl.lineTo(pa - sk, -pb); pl.lineTo(pa + sk, pb); pl.lineTo(-pa + sk, pb); pl.closePath();
      const pg = new THREE.ExtrudeGeometry(pl, { depth: platT * 0.7, bevelEnabled: true, bevelThickness: platT * 0.15, bevelSize: platT * 0.15, bevelSegments: 2 });
      pg.rotateX(-Math.PI / 2); pg.translate(0, yShank + platT * 0.15, 0); g.add(new THREE.Mesh(pg, RM));
      // the airfoil, its leading edge toward -x
      const A = BLADE.airfoil(THREE, Object.assign({}, BLADE_OPTS, { span: o.span, chord: c, twist: o.twist, y0: yPlat - platT * 0.1, fillet: true, squealer: o.squealer, flaw: o.flaw }));
      g.add(new THREE.Mesh(A.geo, bladeMat(o.finish, o.cooling, A.n)));
      if (o.flag) {
        const pts = []; for (let k = 0; k <= 16; k++) pts.push(A.leAt(0.06 + 0.9 * k / 16));
        g.add(flagLine(pts, c * 0.04, o.flagColor));
      }
      g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      g.userData.leAt = A.leAt; g.userData.teAt = A.teAt;
      g.userData.flawAt = o.flaw != null ? A.leAt(o.flaw) : null;
      g.userData.tipAt = A.leAt(1).clone().lerp(A.teAt(1), 0.5);
      g.userData.platformY = yPlat;
      g.userData.keepOrigin = true;
      return g;
    },
  });

  /* TURBINE BLISK: a turbine disc `diameter` m across with `blades` blades grown integrally from its rim (a
   * blisk has no roots: the blades and disc are one forging, so each blade flares into the rim through a
   * fillet). Lies flat, axis on y, the bore over the origin and the lowest point of disc or blade on the ground
   * (keepOrigin: the disc's centre stays at x = z = 0; userData.midY is the disc's mid plane). Blade 0 points to +z
   * and the count runs counterclockwise seen from above. flag: a blade index whose twisted leading edge
   * carries the accent line (-1 for none). userData.bladeAt(i) is blade i's tip centre and leAt(i, f) a point
   * on its leading edge, both from the same basis that places the blade, and make() throws if a built blade
   * and bladeAt disagree, which is the check the chassis it was lifted from did not have. */
  K.define('turbine_blisk', {
    size: [0.379, 0.041, 0.378],  // measured the same way, 2026-11-26
    options: { blades: 31, diameter: 0.38, flag: -1, finish: 'heat', flagColor: 0xe0956a },
    note: 'Turbine blisk: a lathe turned disc with web, rim and bore, cambered twisted blades grown from the rim through fillets; flag runs the accent along one blade leading edge; userData.bladeAt(i) and leAt(i, f). Drawn to illustrate.',
    make(o) {
      const G = new THREE.Group(), g = new THREE.Group(), R = o.diameter / 2, rh = R * 0.6, span = R - rh, nb = Math.max(3, o.blades | 0);
      const pitch = 2 * Math.PI * rh / nb, chord = Math.min(pitch * 1.35, span * 0.75), H = chord * 1.05;
      const hubMat = K.mat('tblisk_hub', { color: 0xb0a492, metalness: 0.9, roughness: 0.3 }, true);
      // the disc in section: bore, thin web, thick rim, turned on a lathe about y
      const prof = [[0.08 * R, -H * 0.62], [0.2 * R, -H * 0.62], [0.26 * R, -H * 0.3], [0.48 * R, -H * 0.18], [rh * 0.96, -H * 0.5], [rh, -H * 0.5],
        [rh, H * 0.5], [rh * 0.96, H * 0.5], [0.48 * R, H * 0.18], [0.26 * R, H * 0.3], [0.2 * R, H * 0.62], [0.08 * R, H * 0.62], [0.08 * R, -H * 0.62]];
      const disc = TXT.lathe(prof, hubMat, { segments: 160 }); g.add(disc);
      const A = BLADE.airfoil(THREE, Object.assign({}, BLADE_OPTS, { span: span, chord, twist: 22, y0: -chord * 0.04, fillet: true, squealer: false, flaw: null, n: 20, ns: 18 }));
      const mat = bladeMat(o.finish, false, A.n), tips = [], bases = [];
      for (let i = 0; i < nb; i++) {
        const a = i / nb * Math.PI * 2;
        // the blade's chord axis runs down the disc's axis, so each leading edge faces UP (+y), where a camera above
        // a disc on the ground can see a flag on it; makeBasis takes chord, span, then their cross product
        const radial = new THREE.Vector3(Math.sin(a), 0, Math.cos(a)), axial = new THREE.Vector3(0, -1, 0), tang = new THREE.Vector3().crossVectors(axial, radial);
        const B = new THREE.Matrix4().makeBasis(axial, radial, tang).setPosition(radial.clone().multiplyScalar(rh));
        const m = new THREE.Mesh(A.geo, mat); m.matrixAutoUpdate = true; m.matrix.copy(B); m.matrix.decompose(m.position, m.quaternion, m.scale); g.add(m);
        tips.push(A.leAt(1).clone().lerp(A.teAt(1), 0.5).applyMatrix4(B)); bases.push(B);
        if (i === o.flag) { const pts = []; for (let k = 0; k <= 14; k++) pts.push(A.leAt(0.08 + 0.88 * k / 14).applyMatrix4(B)); g.add(flagLine(pts, chord * 0.1, o.flagColor)); }
      }
      // THE SELF CHECK. Each blade's built mesh centre must lie in the direction bladeAt publishes for it.
      g.updateMatrixWorld(true);
      g.children.filter((c) => c.geometry === A.geo).forEach((m, i) => {
        const bb = new THREE.Box3().setFromObject(m), cen = bb.getCenter(new THREE.Vector3()).setY(0).normalize(), t = tips[i].clone().setY(0).normalize();
        if (cen.dot(t) < 0.98) throw new Error('turbine_blisk: blade ' + i + ' is built away from bladeAt(' + i + ')');
      });
      g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      const lift = -new THREE.Box3().setFromObject(g).min.y, up = new THREE.Vector3(0, lift, 0);
      g.position.y = lift; G.add(g);
      G.userData.bladeAt = (i) => tips[((i % nb) + nb) % nb].clone().add(up);
      G.userData.leAt = (i, f) => A.leAt(f).applyMatrix4(bases[((i % nb) + nb) % nb]).add(up);
      G.userData.midY = lift;
      G.userData.keepOrigin = true;
      return G;
    },
  });
}

/* ---- MACHINED METAL: named finishes and the pocketed plate, lifted 2026-11-29 from carousel no. 90 ---------- */
/* WHY THIS EXISTS (weekly machine pass 2026-11-29, queue procedural-metal-texture-aliases-to-moire, digest theme
 * 'render artifact (banding, aliasing, facets, stripes)' in 4 runs of 5 and 8 rounds). No. 90's frame 5 painted its
 * own copper map: 46 overlapping spot-face swirls and 520 scratches. All three judges in round 2 read concentric
 * moire rings across the plate. Frame 8's pocket floors carried 7000 one texel horizontal scratches and banded into
 * stripes. The round 3 craft judge ranked frame 8 first: 'streak banded metal and no depth in the voids', fix 'real
 * anisotropic metal' under 'a low raking key so each near wall casts'. The run cured frame 5 by hand. These are the
 * frequencies of that cure, so an artist calls a finish instead of painting one.
 *
 *   K.machinedFinish(finish, { metal, tile, pxPerMetre })   ->  { map, roughnessMap, finish }
 *     finish  'face_mill' | 'fly_cut' | 'ground'
 *     metal   'copper' | 'steel' | 'aluminium' | 'blued'
 *     tile    metres of surface one repeat covers (map it with K.uvBox(geo, tile))
 *     pxPerMetre  published pixels (of the 1080 wide frame) per metre at the subject. When given, every mark is
 *             coarsened until its period spans at least NYQUIST published pixels. Read finish.periodPx back.
 *
 * WHERE EVERY QUANTITY COMES FROM.
 *  - The periods are no. 90 frame 5's cure, on a 1024 texel tile: the fly cut bands every 8 texels with a 4 texel
 *    stroke (a third of the swirl frequency that rang), the face mill every 22 texels with an 11 texel stroke under
 *    a 3 texel blur. Those cleared the rings for every judge in round 3 and held layout_check's detail at 0.59,
 *    where a face mill alone fell to 0.17.
 *  - NYQUIST = 2. The sampling theorem: a period under two samples aliases into a false lower frequency, which is
 *    what a ring is. Counted in PUBLISHED pixels, which are two render pixels, so the render's own pass has margin.
 *  - The ground finish has no period, only random scratches, so its scratch WIDTH takes the same floor: frame 8's
 *    one texel scratches were the banding.
 *  - One family of arcs per finish. Two overlapping arc families of near periods beat against each other into a
 *    moire whatever the sampling, which is what 46 overlapping swirls did. The face mill under the fly cut is the
 *    one pair no. 90 proved, at a period ratio of 22 to 8, blurred, and it stays the only overlay.
 *  - KNOWN LIMIT, read at full size in the proof (out/2026-11-29/tmp/kit/machined): copper reflects what is around it,
 *    and under a navy world its land goes near black while its cut walls stay copper. Steel and blued read in any
 *    LOOK V2 world. A copper frame builds a warm environment the way no. 90 frame 5 did (a butter dome and softbox).
 *  - Every map is a power of two square, mipmapped with trilinear minification and anisotropy 16 (three.js clamps
 *    it to the context's maximum). scripts/carousel/kit_machined_check.mjs checks all of it.
 */
function installMachined(K, THREE, TXT) {
  const N = 1024, NYQUIST = 2;
  const PERIOD = { fly_cut: 8, face_mill: 22 };           // texels on N, no. 90 frame 5
  const STROKE = { fly_cut: 4, face_mill: 11 };
  const METAL = {   // albedo, the light and dark of the marks, metalness, roughness
    copper:    { base: '#b8734a', lite: [255, 210, 174], dark: [116, 50, 30], metalness: 0.8, roughness: 0.32 },   // at 1 it went near black in a navy world
    steel:     { base: '#b9c0c6', lite: [255, 255, 255], dark: [70, 78, 86], metalness: 0.9, roughness: 0.32 },
    aluminium: { base: '#c8ccd0', lite: [255, 255, 255], dark: [96, 102, 110], metalness: 0.9, roughness: 0.36 },
    blued:     { base: '#1d5aa8', lite: [120, 190, 230], dark: [8, 24, 70], metalness: 0.45, roughness: 0.42 },
  };
  const FINISHES = ['face_mill', 'fly_cut', 'ground'];
  const rgba = (c, a) => 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')';
  const CACHE = new Map();

  /* The finest period each finish draws, in texels: the fly cut's ring spacing, the face mill's, and twice a ground
   * scratch's width (a line is half a light and dark cycle). The scale every mark takes is 1 at no. 90's cure and
   * more when the subject is small in the frame, until that period spans NYQUIST published pixels. */
  const FINEST = { fly_cut: PERIOD.fly_cut, face_mill: PERIOD.face_mill, ground: 2 };
  function coarsen(finish, o) {
    const texelPx = o.pxPerMetre > 0 ? (o.tile / N) * o.pxPerMetre : null;   // published px per texel
    const k = texelPx ? Math.max(1, NYQUIST / (FINEST[finish] * texelPx)) : 1;
    return { k, texelPx };
  }
  function arcs(g, family, k, lite, dark, passes) {
    const p = PERIOD[family] * k, stroke = STROKE[family] * k;
    const R0 = family === 'fly_cut' ? 900 : 1400, rings = Math.ceil((family === 'fly_cut' ? 480 : 286) / p);
    for (let i = 0; i < passes; i++) {
      const cy = -R0 + (family === 'fly_cut' ? 60 + i * 380 : 120 + i * 270);
      const cx = N * (family === 'fly_cut' ? 0.3 + 0.25 * i : 0.35 + 0.18 * (i % 2));
      for (let j = 0; j < rings; j++) {
        g.strokeStyle = j % 2 ? lite : dark; g.lineWidth = stroke;
        g.beginPath(); g.arc(cx, cy, R0 + j * p, 0.15, Math.PI - 0.15); g.stroke();
      }
    }
  }
  /* Scratches at every angle, never one direction: the first proof of this finish drew them all horizontal, and
   * under a grazing camera the parallel scratches merged into the same streaks frame 8 shipped. */
  function scratches(g, k, rng, lite, dark) {
    const w = FINEST.ground / 2 * k;                  // one texel at the cure, coarsened with the rest
    for (let i = 0; i < 2600; i++) {
      const x = rng() * N, y = rng() * N, L = 20 + rng() * 100, a = rng() * Math.PI;
      g.save(); g.translate(x, y); g.rotate(a);
      g.fillStyle = rng() < 0.5 ? lite : dark; g.fillRect(-L / 2, -w / 2, L, w);
      g.restore();
    }
  }
  function paint(g, finish, m, k, grey, rng) {
    const lite = (a) => grey ? 'rgba(90,90,90,' + a + ')' : rgba(m.lite, a);
    const dark = (a) => grey ? 'rgba(255,255,255,' + a + ')' : rgba(m.dark, a);   // a bright mark is a smoother one
    g.fillStyle = grey ? 'rgb(200,200,200)' : m.base; g.fillRect(0, 0, N, N);
    if (finish === 'ground') { scratches(g, k, rng, lite(0.08), dark(0.08)); return; }
    if (g.filter !== undefined) g.filter = 'blur(' + 3 * k + 'px)';
    arcs(g, 'face_mill', k, lite(0.14), dark(0.14), 4);
    if (g.filter !== undefined) g.filter = 'none';
    if (finish === 'fly_cut') arcs(g, 'fly_cut', k, lite(0.2), dark(0.2), 3);
  }
  function tex(finish, m, k, grey) {
    const c = document.createElement('canvas'); c.width = c.height = N;
    paint(c.getContext('2d'), finish, m, k, grey, K.rng(N + FINISHES.indexOf(finish)));
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter;
    t.anisotropy = 16;
    t.colorSpace = grey ? THREE.NoColorSpace : THREE.SRGBColorSpace;
    t.userData.metres = null;
    return t;
  }
  K.machinedFinish = K.machinedFinish || function (finish, opts) {
    const o = Object.assign({ metal: 'steel', tile: 1, pxPerMetre: null }, opts || {});
    if (!FINISHES.includes(finish)) throw new Error('machinedFinish: no finish "' + finish + '" (' + FINISHES.join(', ') + ')');
    const m = METAL[o.metal];
    if (!m) throw new Error('machinedFinish: no metal "' + o.metal + '" (' + Object.keys(METAL).join(', ') + ')');
    const { k, texelPx } = coarsen(finish, o);
    const key = finish + '|' + o.metal + '|' + k.toFixed(3);
    if (!CACHE.has(key)) CACHE.set(key, { map: tex(finish, m, k, false), roughnessMap: tex(finish, m, k, true) });
    const pair = CACHE.get(key);
    const info = { name: finish, metal: o.metal, tile: o.tile, coarsen: k, periodTexels: FINEST[finish] * k,
                   periodPx: texelPx ? FINEST[finish] * k * texelPx : null, metalness: m.metalness, roughness: m.roughness };
    for (const t of [pair.map, pair.roughnessMap]) t.userData.finish = info;
    return { map: pair.map, roughnessMap: pair.roughnessMap, finish: info };
  };

  /* THE POCKETED PLATE. An illustrative tooling plate, 400 x 300 x 30 mm by default, with `pockets` square ended
   * pockets cut in a row through a top layer `pocketDepth` deep, their walls real geometry so a low key casts each
   * near wall into its pocket (no. 90 frame 8, 'no depth in the voids'). The land takes `finish`, the floors take
   * `floor`, both through K.machinedFinish, the walls a brighter cut metal. Corners take an end mill radius of half
   * the wall. userData.pockets lists each pocket's centre, size and floor height in the plate's own coordinates, so
   * a slide seats parts in a pocket without measuring; userData.finish carries the land's finish record.
   *   w, d, h metres, pockets 1 to 8, pocketDepth metres, wall metres, finish, floor, metal, pxPerMetre */
  K.define('machined_plate', {
    size: [0.4, 0.03, 0.3],
    options: { w: 0.4, d: 0.3, h: 0.03, pockets: 4, pocketDepth: 0.012, wall: 0.018, finish: 'fly_cut', floor: 'ground', metal: 'steel', pxPerMetre: null },
    note: 'Illustrative pocketed tooling plate with machined finishes that hold at feed size. Drawn to illustrate.',
    make(o) {
      const n = Math.max(1, Math.min(8, Math.round(o.pockets)));
      const W = o.w, D = o.d, H = o.h, PD = Math.min(o.pocketDepth, H * 0.8), t = o.wall;
      const pw = (W - (n + 1) * t) / n, pd = D - 2 * t, cr = t / 2;
      if (!(pw > 2 * cr && pd > 2 * cr)) throw new Error('machined_plate: ' + n + ' pockets do not fit ' + W + ' m with a ' + t + ' m wall');
      const land = K.machinedFinish(o.finish, { metal: o.metal, tile: W, pxPerMetre: o.pxPerMetre });
      const flo = K.machinedFinish(o.floor, { metal: o.metal, tile: W, pxPerMetre: o.pxPerMetre });
      const M = METAL[o.metal];
      const landMat = K.mat('machined-land-' + o.metal + '-' + o.finish, { color: 0xffffff, map: land.map, roughnessMap: land.roughnessMap,
        metalness: M.metalness, roughness: M.roughness, anisotropy: 0.5, clearcoat: 0.15, clearcoatRoughness: 0.3 }, true);
      const floorMat = K.mat('machined-floor-' + o.metal + '-' + o.floor, { color: 0xffffff, map: flo.map, roughnessMap: flo.roughnessMap,
        metalness: M.metalness, roughness: M.roughness * 0.9, anisotropy: 0.3 }, true);
      const wallMat = K.mat('machined-wall-' + o.metal, { color: new THREE.Color(M.base).offsetHSL(0, 0, 0.08), metalness: M.metalness, roughness: M.roughness * 0.85 }, true);
      const rr = (s, x, y, w, h, r) => { s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r);
        s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); };
      // K.uvBox maps x / W, which runs -0.5 to 0.5 on a centred plate and wraps at its centre line, where the arcs
      // break (the first proof showed the seam). Shifted half a tile, one repeat spans the plate edge to edge.
      const shiftUv = (geo) => { const uv = geo.attributes.uv; if (uv) { for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) + 0.5, uv.getY(i) + 0.5); uv.needsUpdate = true; } return geo; };
      const g = new THREE.Group(), pockets = [];
      const bev = Math.min(0.0012, PD * 0.1);
      // the bevel grows the outline by `bev`, so the outline is drawn `bev` inside the footprint and the cut layer
      // stands flush on the base (the first proof showed a lip)
      const outer = new THREE.Shape(); rr(outer, -W / 2 + bev, -D / 2 + bev, W - 2 * bev, D - 2 * bev, Math.min(W, D) * 0.03);
      for (let i = 0; i < n; i++) {
        const x = -W / 2 + t + pw / 2 + i * (pw + t);
        const p = new THREE.Path(); rr(p, x - pw / 2, -pd / 2, pw, pd, cr); outer.holes.push(p);
        pockets.push({ x, z: 0, w: pw, d: pd, floorY: H - PD });
      }
      // ONE BLOCK, full height, the pockets cut through it and floored at floorY (floor planes hide the wall below them). A cut layer on a separate base read
      // as two stacked plates in the proof, whatever their materials.
      const geo = new THREE.ExtrudeGeometry(outer, { depth: H - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 16 });
      geo.rotateX(-Math.PI / 2); geo.translate(0, bev, 0);
      K.uvBox(geo, W); shiftUv(geo);
      const top = new THREE.Mesh(geo, [landMat, wallMat]); top.userData.txBevel = false; g.add(top);
      for (const p of pockets) {
        const fg = new THREE.PlaneGeometry(p.w, p.d); fg.rotateX(-Math.PI / 2); fg.translate(p.x, p.floorY + 0.0002, p.z); K.uvBox(fg, W); shiftUv(fg);
        const f = new THREE.Mesh(fg, floorMat); f.userData.txBevel = false; g.add(f);
      }
      g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      g.userData.pockets = pockets; g.userData.top = H; g.userData.finish = land.finish; g.userData.keepOrigin = true;
      return g;
    },
  });
}
