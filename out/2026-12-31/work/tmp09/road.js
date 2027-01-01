  /* ---------- the road: a crowned caliche ranch road to the right of the fence; past the last post it turns away over the crest ---------- */
  const roadPts = [];
  const fx0 = FENCE[0][0] + ROAD_OFF;
  for (let z = 4; z > FENCE[0][1]; z -= 1) roadPts.push([fx0, z]);
  for (let i = 0; i <= 240; i++) { const p = at(TOT * i / 240), n = Math.hypot(p[2], p[3]) || 1; roadPts.push([p[0] - p[3] / n * ROAD_OFF, p[1] + p[2] / n * ROAD_OFF]); }
  const roadEnd = at(TOT), eN = Math.hypot(roadEnd[2], roadEnd[3]), e0 = [roadEnd[2] / eN, roadEnd[3] / eN];
  const contPts = [];   /* past the fence: the road bends away from the camera and drops over the crest */
  { let last = roadPts[roadPts.length - 1], dir = e0.slice();
    for (let i = 1; i <= 70; i++) { const k = Math.min(1, i / 5), tx = e0[0] * (1 - k) + 0.12 * k, tz = e0[1] * (1 - k) - 1 * k, n = Math.hypot(tx, tz); dir = [tx / n, tz / n];
      last = [last[0] + dir[0] * 2, last[1] + dir[1] * 2]; roadPts.push(last); contPts.push([last[0], last[1], dir[0], dir[1]]); } }
  {
    /* the cross section, the way a ranch road is graded: a crowned bed, two packed wheel tracks pressed into it,
       a weedy crown between them, loose gravel berms at the edges that sink into the grass */
    const hw = ROAD_W / 2, track = 0.86, gauss = (x, w) => Math.exp(-(x * x) / (2 * w * w));
    const prof = [-hw - 0.6, -hw - 0.35, -hw - 0.12]; for (let k = 0; k <= 20; k++) prof.push(-hw + ROAD_W * k / 20); prof.push(hw + 0.12, hw + 0.35, hw + 0.6);
    const cBed = new THREE.Color(0xe4c68e), cTrack = new THREE.Color(0xf0dcae), cCrown = new THREE.Color(0xb3a466), cLoose = new THREE.Color(0xcfae78), cVerge = new THREE.Color(0xc2a24c);
    const H = [], C = [];
    prof.forEach((s) => { const a = Math.abs(s), c = new THREE.Color(); let h;
      if (a <= hw + 1e-6) { const tr = gauss(a - track, 0.19); h = 0.05 + 0.055 * (1 - Math.pow(a / hw, 2)) - 0.04 * tr;
        c.copy(cBed).lerp(cTrack, tr).lerp(cCrown, gauss(a, 0.22) * 0.55).lerp(cLoose, ss(hw - 0.45, hw, a) * 0.8); }
      else { const o = (a - hw) / 0.6; h = 0.05 + 0.03 * Math.sin(Math.min(1, o * 1.6) * Math.PI) - 0.09 * ss(0.55, 1, o); c.copy(cLoose).lerp(cVerge, ss(0.3, 1, o)); }
      H.push(h); C.push(c); });
    const NC = prof.length, pos = [], uv = [], col = [], idx = []; let v = 0;
    for (let i = 0; i < roadPts.length; i++) { const p = roadPts[i], q = roadPts[Math.min(i + 1, roadPts.length - 1)], o = roadPts[Math.max(i - 1, 0)]; let dx = q[0] - o[0], dz = q[1] - o[1]; const n = Math.hypot(dx, dz) || 1; dx /= n; dz /= n;
      if (i) v += Math.hypot(p[0] - o[0], p[1] - o[1]) / 2 / ROAD_W;
      const wob = 0.6 + 0.4 * TX.simplex2(i * 0.07, 3.1);   /* the berm is never even */
      for (let k = 0; k < NC; k++) { const s = prof[k] * (Math.abs(prof[k]) > hw ? 1 + 0.25 * (wob - 0.6) : 1); const x = p[0] - dz * s, z = p[1] + dx * s;
        pos.push(x, hAt(x, z) + H[k], z); uv.push((s + hw + 0.6) / (ROAD_W + 1.2), v); const c = C[k], m = 0.93 + 0.1 * TX.simplex2(x * 0.4, z * 0.4); col.push(c.r * m, c.g * m, c.b * m); } }
    for (let i = 0; i < roadPts.length - 1; i++) for (let k = 0; k < NC - 1; k++) { const a = i * NC + k, b = a + 1, c = a + NC, d = c + 1; idx.push(a, c, b, b, c, d); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); geo.setIndex(idx); geo.computeVertexNormals();
    if (geo.attributes.normal.getY(NC + 5) < 0) { geo.setIndex(idx.map((_, j) => idx[j - (j % 3) + [0, 2, 1][j % 3]])); geo.computeVertexNormals(); }
    const paintRoad = (bump) => (g, w, h) => { const r = CH.rng(bump ? 91 : 90); g.fillStyle = bump ? '#808080' : '#f7f1e6'; g.fillRect(0, 0, w, h);
      /* gravel: packed fines, loose chips, a few darker stones; denser on the berms and the crown */
      for (let i = 0; i < 16000; i++) { const u = r(), edge = Math.min(u, 1 - u) < 0.16 || Math.abs(u - 0.5) < 0.07; if (!edge && r() < 0.45) continue; const x = u * w, y = r() * h, q = 1 + r() * (edge ? 5 : 3); const vv = r();
        g.fillStyle = bump ? (vv > 0.5 ? 'rgba(235,235,235,0.55)' : 'rgba(25,25,25,0.5)') : (vv > 0.62 ? 'rgba(255,253,246,0.8)' : vv > 0.22 ? 'rgba(176,150,120,0.45)' : 'rgba(118,108,150,0.35)');
        g.beginPath(); g.ellipse(x, y, q, q * (0.6 + 0.4 * r()), r() * 3, 0, 6.3); g.fill(); }
      if (!bump) { for (let i = 0; i < 700; i++) { const x = (0.45 + r() * 0.1) * w, y = r() * h; g.fillStyle = `rgba(${120 + r() * 40 | 0},${130 + r() * 40 | 0},60,0.5)`; g.fillRect(x, y, 2, 5 + r() * 7); } } };
    const mp = tex(512, 1024, paintRoad(false), [1, 1]); mp.wrapT = THREE.RepeatWrapping; const bp = tex(512, 1024, paintRoad(true), [1, 1], true); bp.wrapT = THREE.RepeatWrapping;
    const road = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ name: 'caliche-road', map: mp, bumpMap: bp, bumpScale: 2.0, roughness: 0.96, vertexColors: true }));
    road.receiveShadow = true; road.userData.txBevel = false; R.scene.add(road);
  }
  /* the scatter keeps off the bed: one avoid box every few metres along the road */
  const roadAvoid = []; for (let i = 0; i < roadPts.length; i += 2) { const [x, z] = roadPts[i], r = ROAD_W / 2 + 0.15; roadAvoid.push([x - r, z - r, x + r, z + r]); }

