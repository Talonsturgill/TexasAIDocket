window.renderReady = (async () => {
  const FIG = window.FIG;
  if (Object.keys(FIG).join(',') !== 'test_alerts') throw new Error('FIG must carry exactly test_alerts');
  if (!Number.isInteger(FIG.test_alerts) || FIG.test_alerts <= 0) throw new Error('test_alerts is not a positive whole number');
  const TXT = init(THREE);
  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "Still not public", counter: "09 / 09", src: "c10 c19 c25", fit: { min: 80, max: 98, maxLines: 2 } });
  const PI = Math.PI;
  const std = (name, o, surf) => { const m = new THREE.MeshStandardMaterial(Object.assign({ name }, o)); if (surf !== undefined) m.userData.txSurface = surf; return m; };

  /* ---- THE CABINET: a blue enamel card catalog, six columns by five rows, the top row's two middle drawers pulled ---- */
  const PX = 0.17, PY = 0.135, COLS = [-0.425, -0.255, -0.085, 0.085, 0.255, 0.425], ROWS = 5;
  const yc = (r) => 0.0545 - r * PY;             /* the centre of row r's cell; row 0's drawers stand on y 0 */
  const enamel = new THREE.MeshPhysicalMaterial({ name: 'blue-enamel-paint-carcass', color: 0x2f6fb5, roughness: 0.36, metalness: 0.15, clearcoat: 0.6, clearcoatRoughness: 0.3 });
  const cavity = std('drawer-cavity-navy-paint', { color: 0x1a2a66, roughness: 0.9 }, false);
  const wornSteel = std('worn-bright-steel-edge', { color: 0xe4eaf4, metalness: 0.9, roughness: 0.28 }, 'metal');
  const rimChrome = std('chrome-label-rim', { color: 0xeef1f6, metalness: 1.0, roughness: 0.16 }, 'metal');
  const labelCard = std('label-card-dull', { color: 0xe6dcc4, roughness: 0.92 }, 'paper');
  const film = new THREE.MeshPhysicalMaterial({ name: 'label-film-clear', color: 0xffffff, roughness: 0.06, metalness: 0, transparent: true, opacity: 0.22, clearcoat: 1 });
  film.userData.txSurface = false;
  const slideSteel = std('zinc-plated-steel-slide', { color: 0xd6dde8, metalness: 0.85, roughness: 0.32 }, 'metal');
  const cab = new THREE.Group(); cab.name = 'cabinet';
  const top0 = yc(0) + PY / 2, bot = yc(ROWS - 1) - PY / 2, CW = COLS.length * PX + 0.024;
  const body = new THREE.Mesh(new THREE.BoxGeometry(CW, top0 - bot + 0.06, 0.5), enamel); body.position.set(0, (top0 + bot - 0.06) / 2, -0.254); body.receiveShadow = true; body.castShadow = true; cab.add(body);
  const lid = TXT.roundedBox(CW + 0.02, 0.022, 0.52, 0.006, enamel); lid.position.set(0, top0 + 0.011, -0.25); lid.name = 'cabinet-top'; lid.receiveShadow = true; lid.castShadow = true; cab.add(lid);
  /* the face frame: rails and stiles between the cells, rounded, standing a few millimetres proud of the recessed body */
  for (let r = 0; r <= ROWS; r++) { const b = TXT.roundedBox(CW, 0.012, 0.01, 0.003, enamel); b.position.set(0, yc(0) + PY / 2 - r * PY, -0.001); b.receiveShadow = true; cab.add(b); }
  for (let c = 0; c <= COLS.length; c++) { const b = TXT.roundedBox(0.012, top0 - bot, 0.01, 0.003, enamel); b.position.set(COLS[0] - PX / 2 + c * PX, (top0 + bot) / 2, -0.001); b.receiveShadow = true; cab.add(b); }

  /* ---- THE DRAWERS ---- */
  const full = K.make('index_drawer', { count: FIG.test_alerts });
  const empty = K.make('index_drawer', { count: 0 });
  const nCards = (g) => { let n = 0; g.traverse((m) => { if (m.isMesh && m.name === 'card') n++; }); return n; };
  if (full.userData.cards !== FIG.test_alerts || nCards(full) !== FIG.test_alerts) throw new Error('the full drawer holds ' + nCards(full) + ' cards, the test had ' + FIG.test_alerts + ' alerts');
  if (empty.userData.cards !== 0 || nCards(empty) !== 0) throw new Error('the empty drawer is not empty');
  const FRONT = 0.192, L = 0.36;
  const XF = -0.085, XE = 0.085, FZF = 0.26, FZE = 0.355;     /* the fronts' faces; the empty one pulled a hand further, nearer the lens */
  full.position.set(XF, 0, FZF - FRONT); empty.position.set(XE, 0, FZE - FRONT);
  if (empty.position.z - L / 2 > -0.004) throw new Error('the empty drawer is pulled past its slides');
  full.name = 'drawer-full'; empty.name = 'drawer-empty';
  const wr = CH.rng(909);
  /* every drawer front: a recessed dull label card behind a clear film in a chrome rim, and bright steel where the enamel wore off */
  function finish(dr) {
    let label = null; dr.traverse((m) => { if (m.isMesh && m.material && m.material.name === 'rw-label') label = m; });
    if (label) {
      label.material = labelCard; const z = label.position.z;
      const fm = new THREE.Mesh(new THREE.BoxGeometry(0.063, 0.024, 0.0005), film); fm.position.set(0, label.position.y, z + 0.0013); fm.userData.txBevel = false; dr.add(fm);
      [[0, 0.0135, 0.07, 0.0028], [0, -0.0135, 0.07, 0.0028]].forEach((b) => { const m = TXT.roundedBox(b[2], b[3], 0.0024, 0.0008, rimChrome); m.position.set(b[0], label.position.y + b[1], z + 0.0016); dr.add(m); });
      [-0.0335, 0.0335].forEach((x) => { const m = TXT.roundedBox(0.0028, 0.03, 0.0024, 0.0008, rimChrome); m.position.set(x, label.position.y, z + 0.0016); dr.add(m); });
    }
    const n = 2 + Math.floor(wr() * 4);
    for (let i = 0; i < n; i++) {
      const side = wr(); let m;
      if (side < 0.55) { m = TXT.roundedBox(0.008 + wr() * 0.03, 0.0016, 0.0016, 0.0006, wornSteel); m.position.set((wr() - 0.5) * 0.13, 0.1128, FRONT - 0.0004); }
      else if (side < 0.8) { m = TXT.roundedBox(0.0016, 0.008 + wr() * 0.025, 0.0016, 0.0006, wornSteel); m.position.set((wr() < 0.5 ? -1 : 1) * 0.0786, 0.02 + wr() * 0.07, FRONT - 0.0004); }
      else { m = TXT.roundedBox(0.008 + wr() * 0.02, 0.0016, 0.0016, 0.0006, wornSteel); m.position.set((wr() - 0.5) * 0.12, -0.0034, FRONT - 0.0004); }
      m.userData.txBevel = false; dr.add(m);
    }
  }
  /* the neighbours: closed drawers pushed home, faces flush in the frame */
  const closed = [];
  for (let r = 0; r < ROWS; r++) COLS.forEach((x, c) => {
    if (r === 0 && (x === XF || x === XE)) return;
    const d = K.make('index_drawer', { count: 0 }); d.position.set(x, yc(r) - 0.0545, -FRONT + 0.012); d.name = 'drawer-closed-' + r + '-' + c; finish(d); cab.add(d); closed.push(d);
  });
  /* the two open cells show their navy cavity round the drawer */
  [XF, XE].forEach((x) => { const h = new THREE.Mesh(new THREE.BoxGeometry(PX - 0.012, PY - 0.012, 0.004), cavity); h.position.set(x, yc(0), 0.0005); h.userData.txBevel = false; cab.add(h); });
  finish(full); finish(empty);
  /* the slides: a zinc plated rail along each side of each open drawer, running back into the cabinet */
  [full, empty].forEach((dr) => [1, -1].forEach((s) => {
    const rl = TXT.roundedBox(0.005, 0.013, L + 0.14, 0.0015, slideSteel); rl.position.set(s * 0.0745, 0.052, -0.07); rl.name = 'slide-rail'; dr.add(rl);
    const lip = TXT.roundedBox(0.0035, 0.004, L + 0.14, 0.001, slideSteel); lip.position.set(s * 0.0775, 0.06, -0.07); dr.add(lip);
  }));

  /* ---- THE 97 CARDS: handled paper, each its own height, lean and curl, a worn top edge and a shadow line behind it ---- */
  const hr = CH.rng(97);
  const cardTones = [0xf0c878, 0xf3d08a, 0xe6bc66, 0xf5d898, 0xe0b260, 0xeec67a].map((c, i) => std('manila-card-paper-' + i, { color: c, roughness: 0.84 }, 'paper'));
  const edgeTones = [0xc99a55, 0xfbecc6, 0xd5a862].map((c, i) => std('manila-worn-edge-' + i, { color: c, roughness: 0.95 }, 'paper'));
  const gapMat = std('card-gap-shade', { color: 0x3f3560, roughness: 1 }, false);
  const guideTone = [[CH.TEAL, -0.036], [CH.CORAL, 0.0], [CH.AMBER, 0.036], [CH.TEAL, -0.036], [CH.CORAL, 0.0]].map((t, i) => [std('pressboard-guide-tab-' + i, { color: t[0], roughness: 0.7 }, 'paper'), t[1]]);
  const cards = []; full.traverse((m) => { if (m.isMesh && m.name === 'card') cards.push(m); });
  cards.sort((a, b) => b.position.z - a.position.z);              /* front to back */
  if (cards.length !== FIG.test_alerts) throw new Error('cards drawn ' + cards.length + ' against ' + FIG.test_alerts);
  const tabAt = [9, 28, 47, 66, 85]; let nGuide = 0;
  cards.forEach((m, i) => {
    const geo = m.geometry.clone(), pos = geo.attributes.position, bow = (hr() - 0.35) * 0.003, curl = hr() * 0.0016;
    for (let k = 0; k < pos.count; k++) { const x = pos.getX(k), y = pos.getY(k); const ux = x / 0.0635, uy = (y + 0.0381) / 0.0762;
      pos.setZ(k, pos.getZ(k) + bow * ux * ux + curl * uy * uy * (0.5 + 0.5 * Math.sin(ux * 3 + i))); }
    geo.computeVertexNormals(); m.geometry = geo;
    m.material = cardTones[Math.floor(hr() * cardTones.length)];
    const sy = 0.95 + hr() * 0.08; m.scale.y = sy;
    m.position.y += (sy - 1) * 0.0381 + hr() * 0.003; m.position.x += (hr() - 0.5) * 0.002;
    m.rotation.z = (hr() - 0.5) * 0.03; m.rotation.x += (hr() - 0.5) * 0.07;
    const edge = new THREE.Mesh(new THREE.BoxGeometry(0.1235, 0.0012 / sy, 0.0013), edgeTones[Math.floor(hr() * edgeTones.length)]); edge.position.set((hr() - 0.5) * 0.002, 0.0381 - 0.0004 / sy, 0); edge.userData.txBevel = false; m.add(edge);
    const gap = new THREE.Mesh(new THREE.BoxGeometry(0.122, 0.006 / sy, 0.0004), gapMat); gap.position.set(0, 0.0381 - 0.0042 / sy, -0.0009); gap.userData.txBevel = false; gap.castShadow = false; m.add(gap);
    const ti = tabAt.indexOf(i);
    if (ti >= 0) { const g = guideTone[ti]; const tab = TXT.roundedBox(0.032, 0.013 / sy, 0.0013, 0.0016, g[0]); tab.position.set(g[1], 0.0381 + 0.0055 / sy, 0); tab.name = 'guide-tab'; m.add(tab); nGuide++; }
    m.userData.rx = m.rotation.x; m.userData.i = i;
  });
  if (nGuide !== tabAt.length) throw new Error('guide tabs ' + nGuide + ' are not on ' + tabAt.length + ' of the cards');
  empty.traverse((m) => { if (m.name === 'card' || m.name === 'guide-tab') throw new Error('the empty drawer holds paper'); });

  /* ---- THE EMPTY FLOOR: bare brushed steel, scratched where cards once slid, a paperclip and a line of dust ---- */
  const scratch = (bump) => (g, w, h) => {
    const r = CH.rng(bump ? 91 : 92); g.fillStyle = bump ? '#808080' : '#dcd6d8'; g.fillRect(0, 0, w, h);
    g.lineCap = 'round';
    for (let i = 0; i < 4200; i++) { const x = r() * w, y = r() * h, Lq = 40 + r() * 420; const c = r() < 0.5;
      g.strokeStyle = bump ? (c ? 'rgba(0,0,0,.3)' : 'rgba(255,255,255,.3)') : (c ? 'rgba(110,104,132,' + (0.14 + r() * 0.2) + ')' : 'rgba(255,255,255,' + (0.18 + r() * 0.25) + ')');
      g.lineWidth = 0.5 + r() * 0.9; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 1.5, y + Lq); g.stroke(); }
    for (let i = 0; i < 340; i++) { const along = r() < 0.7, x = r() * w, y = r() * h, Lq = 20 + r() * (along ? 200 : 80), a = along ? PI / 2 + (r() - 0.5) * 0.15 : r() * PI;
      g.strokeStyle = bump ? 'rgba(0,0,0,' + (0.5 + r() * 0.5) + ')' : 'rgba(' + (r() < 0.45 ? '70,62,98' : '255,252,246') + ',' + (0.6 + r() * 0.4) + ')'; g.lineWidth = 1.0 + r() * 1.8;
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * Lq, y + Math.sin(a) * Lq); g.stroke(); }
    for (let i = 0; i < 14; i++) { g.fillStyle = bump ? 'rgba(0,0,0,.2)' : 'rgba(150,120,170,.16)'; g.beginPath(); g.ellipse(r() * w, r() * h, 4 + r() * 16, 3 + r() * 9, r() * 3, 0, 7); g.fill(); }
  };
  const steelFloor = new THREE.MeshPhysicalMaterial({ name: 'brushed-steel-floor', color: 0xf8ece2, metalness: 0.25, roughness: 0.42, envMapIntensity: 0.45, map: CH.canvasTex(THREE, 1024, 2048, scratch(false)), bumpMap: CH.canvasTex(THREE, 1024, 2048, scratch(true)), bumpScale: 1.4, clearcoat: 0.2 });
  steelFloor.userData.txSurface = false;
  [steelFloor.map, steelFloor.bumpMap].forEach((tx) => { tx.anisotropy = 16; tx.needsUpdate = true; });
  const plate = TXT.roundedBox(0.137, 0.0016, 0.35, 0.0006, steelFloor); plate.position.set(0, 0.0031, 0); plate.receiveShadow = true; plate.name = 'empty-floor'; empty.add(plate);
  const clipPts = []; const arc = (cx0, cz0, rr, a0, a1) => { for (let k = 0; k <= 8; k++) { const a = a0 + (a1 - a0) * k / 8; clipPts.push([cx0 + rr * Math.cos(a), cz0 + rr * Math.sin(a)]); } };
  clipPts.push([1, 24]); arc(3, 7, 2, PI, 2 * PI); clipPts.push([5, 28 - 3]); arc(2, 27, 3, 0, PI); clipPts.push([-1, 6]); arc(3, 4, 4, PI, 2 * PI); clipPts.push([7, 20]);
  /* arcs above run in the drawer's own x z plane; z grows toward the front */
  const clipMat = std('paperclip-steel-wire', { color: 0xe8edf4, metalness: 1, roughness: 0.2 }, 'metal');
  const clip = TXT.tube(clipPts.map((p) => [p[0] * 0.00105, 0.0047 + 0.0006, -p[1] * 0.00105]), 0.00055, clipMat, { segments: 120, radial: 8 });
  clip.position.set(0.018, 0, 0.07); clip.rotation.y = 0.55; clip.name = 'paperclip'; clip.castShadow = true; empty.add(clip);
  const dust = TXT.roundedBox(0.11, 0.0009, 0.0022, 0.0004, std('dust-line-felt', { color: 0xcabfd0, roughness: 1 }, 'fabric')); dust.position.set(0.004, 0.0044, -0.168); empty.add(dust);
  const dust2 = TXT.roundedBox(0.0022, 0.0008, 0.07, 0.0004, std('dust-line-felt-2', { color: 0xcabfd0, roughness: 1 }, 'fabric')); dust2.position.set(-0.066, 0.0043, -0.12); empty.add(dust2);

  /* ---- THE ROOM ---- */
  const R = CH.stage(TXT, gl, W, { fov: 40, near: 0.02, far: 60, fog: 0 });
  const WALLZ = -0.53;
  TXT.frame(R, { fov: 40, from: [0.02, 0.58, 0.9], look: [0, 0.035, 0.04] });
  TXT.studio(R, Object.assign(CH.studioOpts(), { w: 6, d: 3, h: 3, radius: 0.1, y: bot - 0.06, env: 0.85, hemi: 1.0, accentStrip: 0 }));
  const wallTex = CH.canvasTex(THREE, 1024, 512, (g, w, h) => {
    const gr = g.createRadialGradient(w * 0.4, h * 0.75, 20, w * 0.45, h * 0.6, w * 0.75);
    gr.addColorStop(0, '#4a92ec'); gr.addColorStop(0.55, '#2f74d8'); gr.addColorStop(1, '#2058c0'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const wallMat = new THREE.MeshStandardMaterial({ name: 'wall-plaster-paint', color: 0xffffff, map: wallTex, roughness: 0.92 });
  wallMat.userData.txSurface = false;
  const wall = TXT.roundedBox(4.0, 2.4, 0.02, 0.004, wallMat); wall.position.set(0, bot + 1.1, WALLZ); wall.receiveShadow = true; wall.name = 'wall';
  TXT.add(R, wall); TXT.add(R, cab); TXT.add(R, full); TXT.add(R, empty);

  /* ---- THE CAMERA, planned by pinhole arithmetic: the cabinet top and the wall above y 920 hold the type, the empty drawer's
   * front ends clear of the site line ---- */
  const FROM = [0.02, 0.58, 0.9], fov = 40, look = [0, 0.035, 0.04];
  TXT.frame(R, { fov, from: FROM, look });
  const eBR = CH.project(THREE, R, [XE + 0.079, -0.004, FZE + 0.002]), faceTop = CH.project(THREE, R, [0, top0, 0]);
  if (eBR[1] > 2400 || eBR[0] > 2100) throw new Error('the empty drawer front runs into the footer: ' + eBR.map((v) => v.toFixed(0)));
  const dE = Math.hypot(XE - FROM[0], 0.06 - FROM[1], FZE - FROM[2]), dF = Math.hypot(XF - FROM[0], 0.06 - FROM[1], FZF - FROM[2]);
  if (!(dE < dF)) throw new Error('the empty drawer is not nearer the lens than the full one');
  const wE = CH.project(THREE, R, [XE + 0.079, 0.11, FZE])[0] - CH.project(THREE, R, [XE - 0.079, 0.11, FZE])[0];
  const wF = CH.project(THREE, R, [XF + 0.079, 0.11, FZF])[0] - CH.project(THREE, R, [XF - 0.079, 0.11, FZF])[0];
  if (wE < wF) throw new Error('the empty drawer draws smaller than the full one');

  /* ---- THE LIGHT: the deck's hard morning key through a window, its cross bar laid across the empty floor ---- */
  TXT.deckRig(R, CH.rigSpec(W, 1.2, 4096), CH.rigOpts([0, 0.0, 0.1], { distance: 3.2, shadowFar: 8, normalBias: 0.0005 }));
  CH.unacne(R, 0.0005);
  const bounce = new THREE.DirectionalLight(0xffc89a, 0.5); bounce.position.set(0.8, 0.25, 0.9); R.scene.add(bounce);
  const sd = TXT.sunDir();
  const gobo = new THREE.MeshBasicMaterial({ name: 'window-gobo', colorWrite: false, depthWrite: false, side: THREE.DoubleSide }); gobo.userData.txSurface = false;
  const ax = new THREE.Vector3(sd.x, sd.y, sd.z).normalize();
  const win = new THREE.Group(); win.name = 'window-bars';
  [[0.016, 0.9], [0.9, 0.016]].forEach((s) => { const b = new THREE.Mesh(new THREE.BoxGeometry(s[0], s[1], 0.01), gobo); b.castShadow = true; b.userData.txBevel = false; win.add(b); });
  const C = new THREE.Vector3(XE + 0.012, 0.005, empty.position.z + 0.03), wp = C.clone().addScaledVector(ax, 0.75);
  win.position.copy(wp); win.lookAt(C); win.rotateZ(0.22); R.scene.add(win);

  /* ---- THE FILM: the empty drawer slides home and back out; a riffle runs through the 97 cards and they settle ---- */
  TXT.act(R, empty, 'fn', { name: 'drawer-empty-slide', fn: (t, obj, rest) => { obj.position.z = rest.position.z - 0.085 * (1 - Math.cos(2 * PI * t / 6.0)) / 2; } });
  TXT.act(R, full, 'fn', { name: 'cards-riffle', fn: (t) => {
    const ph = ((t / 3.2) % 1.5) - 0.25;
    cards.forEach((m) => { const u = m.userData.i / (cards.length - 1), d = ph - u; m.rotation.x = m.userData.rx + 0.32 * Math.exp(-(d * d) / 0.004); });
  } });

  window.__dbg09 = { from: FROM, fov, look, eBR, faceTop, wE, wF, sd: [sd.x, sd.y, sd.z] };
  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    ['.kick', '.count'].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.4, fade: 90 }); });
    TXLOOK.footWash(cx, { tone: 'explainer', w: CH.W, h: CH.H, height: 160, a: 0.4 });
    ['.tx-site', '.src'].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.5, fade: 80 }); });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.38, fade: 150 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
