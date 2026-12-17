  /* the far side: curb and gutter pan, the parkway with its live oak, the walk's saw cut joints, broken by the cross street */
  const XS_V0 = -2.6, XS_V1 = -15.4;                       /* the cross street runs off along u between these */
  const GRASS = CH.canvasTex(THREE, 256, 256, (g, w, h) => { const r = CH.rng(4077); g.fillStyle = '#5f6a34'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) { g.strokeStyle = (r() < 0.5 ? 'rgba(130,140,70,' : 'rgba(44,52,30,') + (0.3 + r() * 0.4).toFixed(2) + ')'; g.lineWidth = 1;
      const x0 = r() * w, y0 = r() * h; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + (r() - 0.5) * 4, y0 - 3 - r() * 6); g.stroke(); } }, [6, 60]);
  const turfM = new THREE.MeshStandardMaterial({ name: 'turf-parkway', color: 0xffffff, map: GRASS, roughness: 0.95 }); turfM.userData.txSurface = 'fabric';
  const jointM = new THREE.MeshStandardMaterial({ name: 'conc-joint', color: 0x6a5a6e, roughness: 1 });
  [[XS_V1 - 40, XS_V1], [XS_V0, 45]].forEach((seg) => { const L = seg[1] - seg[0], vc = (seg[0] + seg[1]) / 2;
    const cb = TXT.roundedBox(0.3, 0.16, L, 0.03, conc); place(cb, ROAD_U + 0.15, 0.08, vc); TXT.add(R, cb);
    const pk = TXT.roundedBox(1.15, 0.13, L, 0.02, turfM); place(pk, ROAD_U + 0.88, 0.065, vc); TXT.add(R, pk);
    const w2 = TXT.roundedBox(1.8, 0.15, L, 0.02, walk); place(w2, ROAD_U + 2.4, 0.075, vc); TXT.add(R, w2);
    for (let v = seg[0] + 1.5; v < seg[1]; v += 1.5) { const j = TXT.roundedBox(1.78, 0.004, 0.012, 0.001, jointM); place(j, ROAD_U + 2.4, 0.151, v); TXT.add(R, j); } });
  const gut = TXT.roundedBox(0.45, 0.02, 90, 0.008, conc); place(gut, ROAD_U - 0.22, 0.01, 0); TXT.add(R, gut);
  /* the cross street: a dashed white lane line running away toward the horizon */
  for (let u = ROAD_U + 4; u < 140; u += 12) { const d = K.make('pavement_bar', { w: 0.12, l: 3.0, t: 0.004, color: 'white', wear: 'worn', seed: 70 + u | 0 });
    place(d, u, 0, (XS_V0 + XS_V1) / 2, Math.PI / 2); TXT.add(R, d); }
  /* the storefront row on both corners of the cross street, low stucco and limestone shops facing the crossing; the blank
     sign faces cooled to LED white so nothing here is dusk gold */
  const signCool = (m) => { if (m.material && m.material.name && m.material.name.indexOf('signface') === 0) { m.material = m.material.clone();
      m.material.color.setHex(0xb8c4e0); if (m.material.emissive) { m.material.emissive.setHex(CH.LED); m.material.emissiveIntensity = 0.18; } } };
  [[36, XS_V0 + 1.6 + 32.8, 10, 61], [36, XS_V1 - 1.6 - 19.7, 6, 62]].forEach((q) => {
    const sm = K.make('strip_mall', { units: q[2], parking: true, seed: q[3] }); sm.scale.setScalar(0.82);
    place(sm, q[0], 0, q[1], -Math.PI / 2); TXT.add(R, sm); sm.traverse((m) => { if (m.isMesh) { signCool(m); m.castShadow = false; } }); });
  /* the live oak on the far parkway, its crown over the walk beside the shops */
  { const tr = K.make('live_oak', { seed: 37, height: 7.0, spread: 9 }); place(tr, ROAD_U + 0.9, 0.13, 11.2, 0.6); TXT.add(R, tr); TXT.contact(R, tr); }
  /* a cool LED streetlight down the far walk */
  [34].forEach((v) => { const sl = K.make('streetlight', {}); place(sl, ROAD_U + 1.6, 0.15, v, -Math.PI / 2); TXT.add(R, sl);
    sl.traverse((m) => { if (m.isMesh) m.castShadow = false; }); });

