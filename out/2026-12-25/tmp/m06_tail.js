
  /* ---- THE PLINTHS: caliche (crusted, warm, pitted) and poured concrete (grey, form lines, a chamfered lip) ---- */
  const calicheTex = (bump, side) => (g, w, h) => {
    g.fillStyle = bump ? '#808080' : (side ? '#d9a26a' : '#efc48c'); g.fillRect(0, 0, w, h);
    const r2 = CH.rng(bump ? 11 : side ? 13 : 12);
    for (let i = 0; i < 70; i++) { const x = r2() * w, y = r2() * h, rr = 20 + r2() * 90, gr = g.createRadialGradient(x, y, 0, x, y, rr);
      gr.addColorStop(0, bump ? (r2() < 0.5 ? 'rgba(255,255,255,0.18)' : 'rgba(0,0,0,0.18)') : (r2() < 0.45 ? 'rgba(196,110,62,0.28)' : 'rgba(255,240,212,0.4)')); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
    if (side) for (let k = 0; k < 7; k++) { const y = (k + 0.3 + r2() * 0.4) * h / 7; g.fillStyle = bump ? 'rgba(0,0,0,0.35)' : 'rgba(150,86,52,0.28)'; g.fillRect(0, y, w, 3 + r2() * 6); }
    for (let i = 0; i < 16000; i++) { const x = r2() * w, y = r2() * h, k = r2();
      g.fillStyle = bump ? (k < 0.5 ? 'rgba(255,255,255,0.5)' : 'rgba(0,0,0,0.5)') : (k < 0.4 ? 'rgba(176,108,70,0.45)' : k < 0.8 ? 'rgba(255,246,226,0.6)' : 'rgba(126,86,66,0.4)');
      g.beginPath(); g.arc(x, y, 0.8 + r2() * 2, 0, 7); g.fill(); }
  };
  const concTex = (bump, side) => (g, w, h) => {
    g.fillStyle = bump ? '#808080' : (side ? '#a9afb6' : '#c3c8ce'); g.fillRect(0, 0, w, h);
    const r3 = CH.rng(bump ? 21 : side ? 23 : 22);
    for (let i = 0; i < 40; i++) { const x = r3() * w, y = r3() * h, rr = 30 + r3() * 110, gr = g.createRadialGradient(x, y, 0, x, y, rr);
      gr.addColorStop(0, bump ? 'rgba(255,255,255,0.08)' : (r3() < 0.5 ? 'rgba(120,126,138,0.25)' : 'rgba(240,244,248,0.3)')); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
    for (let i = 0; i < 11000; i++) { g.fillStyle = bump ? (r3() < 0.5 ? 'rgba(255,255,255,0.3)' : 'rgba(0,0,0,0.3)') : (r3() < 0.5 ? 'rgba(96,102,112,0.3)' : 'rgba(255,255,255,0.35)'); g.fillRect(r3() * w, r3() * h, 1.6, 1.6); }
    g.strokeStyle = bump ? 'rgba(0,0,0,0.9)' : 'rgba(96,100,108,0.5)'; g.lineWidth = 3;
    if (side) for (let k = 1; k < 16; k++) { g.beginPath(); g.moveTo(k * w / 16, 0); g.lineTo(k * w / 16, h); g.stroke(); }
    else for (let k = 1; k < 4; k++) { g.beginPath(); g.moveTo(k * w / 4, 0); g.lineTo(k * w / 4, h); g.stroke(); g.beginPath(); g.moveTo(0, k * h / 4); g.lineTo(w, k * h / 4); g.stroke(); }
  };
  const mk = (name, paint, rough, bs, rep) => new THREE.MeshStandardMaterial({ name, map: tex(1024, 1024, paint(false), rep), bumpMap: btex(1024, 1024, paint(true), rep), bumpScale: bs, roughness: rough });
  const calTop = mk('caliche-plinth-top', (b) => calicheTex(b, false), 0.96, 0.7);
  const calSide = mk('caliche-plinth-side', (b) => calicheTex(b, true), 0.97, 0.8, [3, 1]);
  const conTop = mk('conc-plinth-top', (b) => concTex(b, false), 0.84, 0.4);
  const conSide = mk('conc-plinth-side', (b) => concTex(b, true), 0.86, 0.4, [3, 1]);
  const plinth = (rural) => {
    const g = new THREE.Group();
    /* a lathe profile: a slight foot, a straight wall, a rounded (caliche) or chamfered (concrete) lip */
    const pts = rural
      ? [[0, 0], [PR + 0.5, 0], [PR + 0.4, 0.4], [PR, PH - 0.7], [PR - 0.25, PH - 0.2], [PR - 0.7, PH], [0, PH]]
      : [[0, 0], [PR + 0.2, 0], [PR + 0.2, PH - 0.45], [PR - 0.25, PH], [0, PH]];
    const side = new THREE.Mesh(new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(p[0], p[1])), 96), rural ? calSide : conSide);
    side.userData.txBevel = false; g.add(side);
    const top = new THREE.Mesh(new THREE.CircleGeometry(PR - 0.6, 96), rural ? calTop : conTop);
    top.rotation.x = -Math.PI / 2; top.position.y = PH + 0.02; top.userData.txBevel = false; g.add(top);
    g.userData.surface = rural ? 'caliche' : 'concrete';
    return g;
  };

  /* ---- THE TEN: a zigzag, front row and back row by turns, the rural six first, then a clear step, then the four ---- */
  const lots = [];
  for (let i = 0; i < UNITS; i++) {
    const rural = i < RURAL;
    lots.push({ i, rural, x: i * PITCH_X + (rural ? 0 : GAP), z: (i % 2) ? -ROW_Z : 0 });
  }
  const cx0 = (lots[0].x + lots[UNITS - 1].x) / 2;
  lots.forEach((l) => { l.x -= cx0; l.z += ROW_Z / 2 - 10; });
  const clinics = [], plinths = [], counted = { caliche: 0, concrete: 0 }, windmills = [];
  const put = (o, x, y, z, ry) => { o.position.set(x, y, z); if (ry) o.rotation.y = ry; R.scene.add(o); return o; };
  lots.forEach((l) => {
    const p = plinth(l.rural); put(p, l.x, 0, l.z); counted[p.userData.surface]++; plinths.push(p);
    const c = clinic(); c.name = 'clinic-' + l.i; put(c, l.x, PH, l.z - 1.2); clinics.push(c);
    const seed = 7 + l.i * 3;
    if (l.rural) {
      put(K.make('mesquite', { height: 4.6 + rnd() * 1.2, spread: 5.5 + rnd(), seed: seed + 40 }), l.x + 8.6, PH, l.z - 4.5, rnd() * 6);
      if (l.i === 0 || l.i === 3) { const wm = K.make('windmill', { tower: 9, wheel: 2.6, yaw: 0.5, seed }); put(wm, l.x - 8.2, PH, l.z - 6.0); windmills.push(wm); }
      else put(K.make('mesquite', { height: 3.6, spread: 4.4, seed: seed + 41 }), l.x - 8.6, PH, l.z - 5, rnd() * 6);
      if (l.i % 2 === 0) put(K.make('stock_tank', { d: 2.6, seed }), l.x - 7.2, PH, l.z + 5.4);
      if (l.i === 1 || l.i === 4) put(K.make('pickup', { color: l.i === 1 ? CH.BLUE : 0xc8553a, seed }), l.x + 7.0, PH, l.z + 6.4, 0.5);
    } else {
      put(K.make('crape_myrtle', { height: 4.2, spread: 3.8, bloom: 'pink', seed }), l.x - 8.6, PH, l.z - 3.5);
      put(K.make('crossover', { color: l.i % 2 ? 0xf4f1ea : 0xd2473a, seed }), l.x + 7.2, PH, l.z + 6.2, 0.4);
    }
  });
  if (clinics.length !== UNITS) throw new Error('drew ' + clinics.length + ' clinics for ' + UNITS + ' units');
  if (counted.caliche !== RURAL || counted.concrete !== UNITS - RURAL) throw new Error('plinth surfaces disagree with FIG: ' + JSON.stringify(counted));
  for (let a = 0; a < UNITS; a++) for (let b = a + 1; b < UNITS; b++) if (Math.hypot(lots[a].x - lots[b].x, lots[a].z - lots[b].z) < 2 * PR + 1) throw new Error('plinths ' + a + ' and ' + b + ' touch');

  /* ---- ONE BRAIDED CABLE: three twisted strands, plinth to plinth through all ten, trailing out toward the viewer ---- */
  const path = [[lots[0].x - 30, 0, lots[0].z + 70], [lots[0].x - 16, 0, lots[0].z + 22]].concat(lots.map((l) => [l.x, 0, l.z]))
    .concat([[lots[UNITS - 1].x + 18, 0, lots[UNITS - 1].z - 8], [lots[UNITS - 1].x + 40, 0, lots[UNITS - 1].z - 60]]);
  const curve = new THREE.CatmullRomCurve3(path.map((p) => new THREE.Vector3(p[0], p[1], p[2])), false, 'catmullrom', 0.5);
  const NS = 900, BR = 0.75, SR = 0.62, CY = 1.4, len = curve.getLength(), twist = 2 * Math.PI / 5.0;
  const strandCols = [0x2f6fa8, 0xf3e6cc, 0xc8553a];
  for (let k = 0; k < 3; k++) {
    const pts = [];
    for (let i = 0; i <= NS; i++) {
      const u = i / NS, p = curve.getPointAt(u), t = curve.getTangentAt(u), n = new THREE.Vector3(-t.z, 0, t.x).normalize(), ph = u * len * twist + k * 2 * Math.PI / 3;
      pts.push([p.x + n.x * BR * Math.cos(ph), CY + BR * Math.sin(ph), p.z + n.z * BR * Math.cos(ph)]);
    }
    const m = new THREE.MeshStandardMaterial({ name: 'braided-rubber-cable-strand-' + k, color: strandCols[k], roughness: 0.55 });
    m.userData.txSurface = 'rubber';
    const tube = TXT.tube(pts, SR, m, { segments: 2400, radial: 14 }); tube.castShadow = true; tube.receiveShadow = true; tube.userData.txBevel = false; R.scene.add(tube);
  }

  R.scene.traverse((m) => { if (m.isMesh && !(m.userData && m.userData.txStudio)) { m.castShadow = true; m.receiveShadow = true; } });

  /* ---- THE CAMERA: fitted so the ten plinths fill the width and their roofs start under the dek ---- */
  const box = new THREE.Box3(); plinths.forEach((p) => box.expandByObject(p));
  const P0 = box.getCenter(new THREE.Vector3()).toArray();
  const extent = (objs) => { const xs = [], ys = []; objs.forEach((o) => { const r = CH.rectOf(THREE, R, o, 0); xs.push(r[0], r[0] + r[2]); ys.push(r[1], r[1] + r[3]); }); return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; };
  const tall = clinics.concat(windmills);
  let D = 650, sy = 840, from, look;
  for (let it = 0; it < 40; it++) {
    from = [P0[0] + D * Math.cos(ELEV) * Math.sin(YAW), P0[1] + D * Math.sin(ELEV), P0[2] + D * Math.cos(ELEV) * Math.cos(YAW)];
    look = CH.aim(THREE, R, TXT, from, P0, CH.W / 2, sy, FOV);
    TXT.frame(R, { fov: FOV, from, look });
    const e = extent(plinths), t = extent(tall);
    D *= (e[2] - e[0]) / (CH.W * FIT_W);
    sy += 0.6 * ((TYPE_BOT + 46) - t[1]);
  }
  TXT.frame(R, { fov: FOV, from, look });
  const pe = extent(plinths), span = (Math.min(CH.W, pe[2]) - Math.max(0, pe[0])) / CH.W;
  window.__dbg06 = { D, sy, span, TYPE_BOT, pe };
  if (span < 0.8) throw new Error('the ten plinths span ' + span.toFixed(2) + ' of the frame width, under 0.80');
  if (pe[0] < 0 || pe[2] > CH.W) throw new Error('a plinth runs off the frame: ' + pe.map(Math.round));

  /* ---- THE LIGHT: the deck's key, soft contact under every plinth ---- */
  TXT.deckRig(R, CH.rigSpec(W, 130, 4096), CH.rigOpts(P0, { distance: 400, shadowFar: 900, normalBias: 0.04 }));
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) { l.shadow.bias = -0.0004; l.shadow.normalBias = 0.05; l.shadow.radius = 3; } });
  plinths.forEach((p) => TXT.contact(R, p));

  /* ---- THE LABELS: one under each group, on the floor in front of its middle ---- */
  const ruralP = plinths.filter((p, i) => lots[i].rural), otherP = plinths.filter((p, i) => !lots[i].rural);
  const placeLab = (id, sel) => { const e = extent(sel), el2 = document.getElementById(id);
    el2.style.left = Math.round(Math.max(70, Math.min(CH.W - 70 - el2.offsetWidth, (e[0] + e[2]) / 2 - el2.offsetWidth / 2))) + 'px'; el2.style.top = Math.round(e[3] + 22) + 'px'; };
  placeLab('lab-rural', ruralP); placeLab('lab-other', otherP);

  /* ---- THE FILM: windmill wheels and rooftop fans turn ---- */
  let spun = 0;
  windmills.forEach((wm, n) => {
    let wheel = null;
    wm.traverse((o) => { if (!wheel && o.isGroup && o.children.some(c => c.isMesh && c.geometry && c.geometry.type === 'TorusGeometry')) wheel = o; });
    if (wheel) { TXT.act(R, wheel, 'spin', { name: 'windmill-wheel-' + n, axis: 'z', speed: 3.0 + n * 0.5 }); spun++; }
  });
  if (!spun) throw new Error('no windmill wheel found to turn');
  fans.forEach((fn, n) => TXT.act(R, fn, 'spin', { name: 'rooftop-fan-' + n, axis: 'y', speed: 6 + (n % 3) }));

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    [".kick", ".count", ".tx-site", ".src"].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.32, fade: 110 }); });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.3, fade: 220 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
</script>
