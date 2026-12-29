import re
p='out/2026-12-28/slides/slide-07.html'; s=open(p).read()
s5=open('out/2026-12-28/slides/slide-05.html').read()
a=s5.index("  /* THE HOPPER, rebuilt for the profile"); b=s5.index("  TXT.add(R, sw); TXT.contact(R, sw);")
hop=s5[a:b]
i=s.index("  /* the embankments and the verge:"); j=s.index("  /* THE GUARDRAIL on the near side")
world='''  /* THE INTERCHANGE: no meadow. The ramp stands on pale slope paving on its near side; inside its curve lies the dark paved apron under
   * the freeway, cut off from the lane by a concrete barrier; a precast retaining wall follows the outside of the curve; and the freeway
   * itself crosses behind on columns, its long morning shade falling over the apron, which is the quiet ground the type stands on. */
  const groundY = (off) => (off > SHL ? -0.06 - Math.min(1, (off - SHL) / 6) * 0.5 : -0.05);
  const paveMap = CH.canvasTex(THREE, 1024, 1024, (c, w, h) => { const r = CH.rng(611); c.fillStyle = 'rgb(232,212,180)'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 24; i++) { const x = r() * w, y = r() * h, rr = 60 + r() * 180, g = c.createRadialGradient(x, y, 0, x, y, rr); g.addColorStop(0, 'rgba(140,104,92,' + (0.06 + 0.08 * r()) + ')'); g.addColorStop(1, 'rgba(140,104,92,0)'); c.fillStyle = g; c.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
    for (let i = 0; i < 40000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(130,96,80,.2)' : 'rgba(255,250,238,.3)'; c.fillRect(r() * w, r() * h, 1.6, 1.6); }
    c.fillStyle = 'rgba(96,70,80,.6)'; c.fillRect(0, 0, w, 6); c.fillRect(0, h / 2, w, 6); c.fillRect(0, 0, 6, h); }, [1, 1]);
  const paveM = new THREE.MeshStandardMaterial({ name: 'conc-slope-paving', map: paveMap, roughness: 0.92 });
  TXT.add(R, sweep([[SHL, 0], [SHL + 0.3, -0.06], [SHL + 3, -0.32], [SHL + 6, -0.56], [SHL + 14, -0.9]], paveM, { tile: 6 }));
  /* the apron inside the curve: old navy asphalt with aggregate, seal lines and oil, one flat field out to the freeway */
  { const apT = CH.canvasTex(THREE, 1024, 1024, (c, w, h) => { const r = CH.rng(612); c.fillStyle = 'rgb(92,96,128)'; c.fillRect(0, 0, w, h);
      for (let i = 0; i < 60; i++) { const x = r() * w, y = r() * h, rr = 40 + r() * 170, g = c.createRadialGradient(x, y, 0, x, y, rr); g.addColorStop(0, r() < 0.5 ? 'rgba(130,134,176,.16)' : 'rgba(44,46,84,.18)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
      for (let i = 0; i < 60000; i++) { const v = r(); c.fillStyle = v < 0.5 ? 'rgba(50,52,86,.45)' : 'rgba(170,176,208,.4)'; c.fillRect(r() * w, r() * h, 1.6, 1.6); } }, [30, 30]);
    const apM = new THREE.MeshStandardMaterial({ name: 'rw-asphalt-apron', map: apT, roughness: 0.94 });
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(420, 420), apM); fl.rotation.x = -PI / 2; fl.position.set(0, -0.07, -120); fl.userData.txBevel = false; fl.receiveShadow = true; TXT.add(R, fl, { cast: false });
    const nr = new THREE.Mesh(new THREE.PlaneGeometry(200, 60), paveM); nr.rotation.x = -PI / 2; nr.position.set(0, -0.95, 34); nr.userData.txBevel = false; nr.receiveShadow = true; TXT.add(R, nr, { cast: false }); }
  /* the concrete barrier along the inside of the curve, its safety shape swept with the ramp */
  const barM = new THREE.MeshStandardMaterial({ name: 'conc-barrier', color: 0xffffff, map: concTex, roughness: 0.88 });
  { const c = -CONC - 0.36; TXT.add(R, sweep([[c - 0.3, -0.06], [c - 0.3, 0.06], [c - 0.16, 0.28], [c - 0.09, 0.78], [c - 0.05, 0.82], [c + 0.05, 0.82], [c + 0.09, 0.78], [c + 0.16, 0.28], [c + 0.3, 0.06], [c + 0.3, -0.06]], barM, { cast: true, uAcross: true, tile: 6 })); }
  /* the retaining wall outside the curve: precast panels, a coping, a pipe rail, and turf on the high ground behind */
  const WO = SHL + 1.5, WH = 4.4, WS0 = 47;
  const wallTex = CH.canvasTex(THREE, 1024, 1024, (c, w, h) => { const r = CH.rng(23), pw = w / 4, ph = h / 4; c.fillStyle = 'rgb(236,214,182)'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 50000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(140,110,84,.18)' : 'rgba(255,250,240,.25)'; c.fillRect(r() * w, r() * h, 1.6, 1.6); }
    for (let i = 0; i < 24; i++) { const x = r() * w, y = r() * h * 0.4, L = 60 + r() * 220, g = c.createLinearGradient(0, y, 0, y + L); g.addColorStop(0, 'rgba(110,80,80,.16)'); g.addColorStop(1, 'rgba(110,80,80,0)'); c.fillStyle = g; c.fillRect(x, y, 6 + r() * 16, L); }
    c.fillStyle = 'rgba(112,86,80,.6)'; for (let k = 0; k <= 4; k++) c.fillRect(0, k * ph - 2, w, 5); for (let k = 0; k < 4; k++) for (let q = -1; q < 6; q++) c.fillRect(q * pw + (k % 2) * pw / 2 - 2, k * ph, 5, ph); }, [1, 1]);
  { const wm = new THREE.MeshStandardMaterial({ name: 'conc-wall-panel', color: 0xffffff, map: wallTex, roughness: 0.9, side: THREE.DoubleSide });
    const pos = [], uv = [], idx = [], pts = RAMP.filter((q) => q.s >= WS0); pts.forEach((q) => [0, 1].forEach((k) => { pos.push(q.p.x + q.n.x * WO, -0.4 + k * (WH + 0.4), q.p.z + q.n.z * WO); uv.push(q.s / 6, k * 0.8); }));
    for (let i = 0; i < pts.length - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const m = new THREE.Mesh(g, wm); m.castShadow = m.receiveShadow = true; m.userData.txBevel = false; TXT.add(R, m);
    const cope = new THREE.MeshStandardMaterial({ name: 'conc-coping', color: 0xf3e4ca, roughness: 0.85 });
    TXT.add(R, sweep([[WO - 0.1, WH - 0.02], [WO - 0.1, WH + 0.16], [WO - 0.05, WH + 0.22], [WO + 0.5, WH + 0.22], [WO + 0.55, WH + 0.16], [WO + 0.55, WH]], cope, { cast: true, s0: WS0, uAcross: true }));
    for (let s = WS0 + 0.3; s < LEN - 1; s += 2.2) { const q = onRamp(s, WO + 0.22); TXT.add(R, K.bar([q.p.x, WH + 0.2, q.p.z], [q.p.x, WH + 1.25, q.p.z], 0.032, M.galv, 12)); }
    [0.75, 1.25].forEach((hh) => { const L = []; for (let s = WS0 + 0.3; s < LEN - 1; s += 1.1) { const q = onRamp(s, WO + 0.22); L.push([q.p.x, WH + hh, q.p.z]); } TXT.add(R, TXT.tube(L, 0.028, M.galv, { segments: 160, radial: 10 })); });
    const tm = new THREE.MeshStandardMaterial({ name: 'grass-turf', color: 0xffffff, roughness: 0.95, map: CH.canvasTex(THREE, 512, 512, (c, w, h) => { const r = CH.rng(5); c.fillStyle = 'rgb(92,160,62)'; c.fillRect(0, 0, w, h); for (let i = 0; i < 40000; i++) { const v = r(); c.fillStyle = v < 0.4 ? 'rgba(36,96,44,.4)' : v < 0.8 ? 'rgba(170,214,90,.3)' : 'rgba(210,180,110,.3)'; c.fillRect(r() * w, r() * h, 1 + r() * 2, 2 + r() * 4); } }, [1, 1]) });
    TXT.add(R, sweep([[WO + 0.5, WH + 0.1], [WO + 60, WH + 1.5]], tm, { s0: WS0, tile: 3 })); 
    [[-29, -27, 6.5, 3], [-33, -44, 7.5, 5]].forEach(([x, z, hh, seed]) => { const t = K.make('live_oak', { height: hh, seed }); t.position.set(x, WH + 0.2, z); TXT.add(R, t); }); }
  /* the freeway: a deck on hammerhead columns crossing behind, its girders, its barrier and its signs' gantry lights */
  { const FZ = -46, FY = 5.3, conM = new THREE.MeshStandardMaterial({ name: 'conc-freeway', color: 0xead6b8, roughness: 0.88 }); const f = new THREE.Group(); f.name = 'freeway';
    const part = (w, h, d, x, y, z, r0) => { const m = TXT.roundedBox(w, h, d, r0 || 0.06, conM); m.position.set(x, y, z); f.add(m); return m; };
    part(190, 0.35, 13, 40, FY + 1.5, FZ); [-5.4, -2.7, 0, 2.7, 5.4].forEach((dz) => part(190, 1.2, 0.5, 40, FY + 0.75, FZ + dz));
    part(190, 0.95, 0.3, 40, FY + 2.1, FZ + 6.35); part(190, 0.12, 0.42, 40, FY + 2.6, FZ + 6.35, 0.05);
    for (let x = -8; x < 110; x += 17) { part(2.2, 1.0, 12, x, FY - 0.35, FZ, 0.2); const c = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.75, FY, 40), conM); c.position.set(x, FY / 2 - 0.2, FZ + 3.4); f.add(c); const c2 = c.clone(); c2.position.z = FZ - 3.4; f.add(c2); }
    for (let x = -4; x < 100; x += 21) { f.add(K.bar([x, FY + 2.5, FZ + 6], [x, FY + 9.5, FZ + 6], 0.09, M.galv, 16)); f.add(K.bar([x, FY + 9.5, FZ + 6], [x + 2.2, FY + 9.8, FZ + 6], 0.06, M.galv, 12)); const l = TXT.roundedBox(0.9, 0.16, 0.36, 0.05, M.galv); l.position.set(x + 2.5, FY + 9.8, FZ + 6); f.add(l); }
    f.traverse((m) => { if (m.isMesh) m.castShadow = m.receiveShadow = true; }); TXT.add(R, f); }
  /* the ramp's own WRONG WAY sign on the inside shoulder up the curve, facing whoever comes at us */
  { const q = onRamp(47.5, -CONC - 1.3), sg = K.make('wrong_way_sign', { lit: 0, leds: 0, bottom: 1.6, solar: false }); sg.scale.setScalar(1.7); sg.position.set(q.p.x, -0.06, q.p.z); sg.rotation.y = Math.atan2(6.6 - q.p.x + 0, 0.3 - q.p.z) ; TXT.add(R, sg); window.__sg = sg; }

'''
s=s[:i]+world+s[j:]
s=s.replace("  placeSweeper(SW_S); TXT.add(R, sw);", hop+"  placeSweeper(SW_S); TXT.add(R, sw);")
s=s.replace("Type at the top right over the mown verge outside the curve.","Type at the top right over the shaded paved apron under the freeway, inside the curve.")
open(p,'w').write(s)
