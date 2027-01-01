  /* ---------- the ambulance, on the road where it turns away past the last post and drops over the crest ---------- */
  const amb = K.make('ambulance', { lights: true, doors: 0 }); amb.name = 'ambulance';
  const AMB_S = 9;   /* metres past the fence's end, along the road */
  const roadAt = (s) => { const f = Math.max(0, Math.min(contPts.length - 1.001, s / 2 - 1)), i = Math.floor(f), k = f - i, a = contPts[i], b = contPts[i + 1];
    return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, a[3] + (b[3] - a[3]) * k]; };
  const placeAmb = (s) => { const [x, z, dx, dz] = roadAt(s); amb.position.set(x, hAt(x, z) + 0.06, z); amb.rotation.y = Math.atan2(dx, dz);
    const ahead = roadAt(s + 3); amb.rotation.x = -Math.atan2(hAt(ahead[0], ahead[1]) - hAt(x, z), 3) * Math.cos(0); };
  placeAmb(AMB_S); shadeAll(amb); R.scene.add(amb);
  /* its lamps glow at feed size */
  const glowMat = new THREE.SpriteMaterial({ map: CH.glowTex(THREE), color: 0xff2a3a, transparent: true, opacity: 0.95, depthWrite: false, fog: false });
  const glows = [-1, 1].map((s) => { const g = new THREE.Sprite(glowMat.clone()); g.scale.set(1.3, 1.3, 1); g.position.set(s * 1.07, 2.64, -4.05); amb.add(g); return g; });

  /* ---------- grass in the verges, bluebonnets, live oaks and mesquite over the crest ---------- */
  TXT.scatter(R, { kind: 'grass', count: 1500, area: [-16, -60, 14, -2.2], avoid: roadAvoid, seed: 11, scale: [0.5, 1.0], clumping: 0.5, colors: [0xd8b04a, 0xe2c25e, 0xb89a3c, 0x9fae48] });
  /* the road edges: thick clumps rooted right at the berm on both sides */
  { const edge = []; for (let i = 0; i < roadPts.length && roadPts[i][1] > -34; i++) { const p = roadPts[i], q = roadPts[Math.min(i + 1, roadPts.length - 1)]; let dx = q[0] - p[0], dz = q[1] - p[1]; const n = Math.hypot(dx, dz) || 1; dx /= n; dz /= n;
      for (const sd of [-1, 1]) { const o = ROAD_W / 2 + 0.55; edge.push([p[0] - dz * o * sd, p[1] + dx * o * sd]); } }
    for (let j = 0; j < edge.length; j += 2) { const [x, z] = edge[j]; if (Math.hypot(x - MB.x, z - MB.z) < 0.5) continue;
      TXT.scatter(R, { kind: 'grass', count: 7, area: [x - 0.35, z - 0.6, x + 0.35, z + 0.6], seed: 300 + j, scale: [0.35, 0.8], near: false, clumping: 0, colors: [0xd2a944, 0xc49a3a, 0xa9a946, 0xe0c060] }); } }
  TXT.scatter(R, { kind: 'grass', count: 40, area: [MB.x - 0.45, MB.z - 0.35, MB.x + 0.5, MB.z + 0.3], seed: 12, scale: [0.55, 0.95], near: false, colors: [0xd8b04a, 0xc9a23e, 0xa8b04a] });
  /* loose gravel on the near bed, thicker toward the berms */
  TXT.scatter(R, { kind: 'rock', count: 520, area: [fx0 - ROAD_W / 2 - 0.3, -14, fx0 + ROAD_W / 2 + 0.3, -1.5], seed: 21, scale: [0.01, 0.032], colors: [0xdcc59c, 0xc2a880, 0xa49488, 0xeadcc0] });
  const bb = K.make('pasture', { width: 9, depth: 18, height: 0.5, density: 0.9, flowers: 'bluebonnet', season: 'spring', seed: 3 }); bb.position.set(-9.8, 0, -22); R.scene.add(bb);
  const bb2 = K.make('pasture', { width: 6, depth: 16, height: 0.5, density: 0.9, flowers: 'bluebonnet', season: 'spring', seed: 4 }); bb2.position.set(5.4, 0, -19); R.scene.add(bb2);
  /* trees stand behind the crest at the left and far right, never behind the crest posts, so those read against the sky */
  [[-24, -125, 5, 9, 17], [-44, -150, 8, 8, 15], [40, -135, 9, 8, 14]].forEach(([x, z, sd, h, sp]) => { const o = K.make('live_oak', { height: h, spread: sp, seed: sd }); o.position.set(x, hAt(x, z), z); shadeAll(o); R.scene.add(o); });
  [[-12, -112, 11], [-33, -118, 12]].forEach(([x, z, sd]) => { const m = K.make('mesquite', { height: 4 + (sd % 3), spread: 6, seed: sd }); m.position.set(x, hAt(x, z), z); shadeAll(m); R.scene.add(m); });

  /* ---------- checks: 31 posts, every one in frame, separate from its neighbour, and hidden by nothing in front ---------- */
  R.camera.updateMatrixWorld(true);
  const proj = (p) => CH.project(THREE, R, p);
  const overlap = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];
  const boxR = CH.rectOf(THREE, R, (() => { const g = new THREE.Group(); return g; })(), 0);
  const mbTop = (() => { const b = new THREE.Box3(); MBG.updateMatrixWorld(true); [MBG.getObjectByName('mailbox-body'), door, flag].forEach((o) => b.expandByObject(o)); const xs = [], ys = [];
    [b.min.x, b.max.x].forEach((x) => [b.min.y, b.max.y].forEach((y) => [b.min.z, b.max.z].forEach((z) => { const q = proj([x, y, z]); xs.push(q[0]); ys.push(q[1]); })));
    return [Math.min(...xs), Math.min(...ys), Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)]; })();
  const mbPost = CH.rectOf(THREE, R, mpost, 4), ambR = CH.rectOf(THREE, R, amb, 2);
  let prevX = null; const postRects = [];
  postTops.forEach(([x, y, z, H], k) => { const f = proj([x, y, z]), t = proj([x, y + H, z]); if (f[0] < 10 || f[0] > 1070 || t[1] < 140 || f[1] > 1210) throw new Error('fence post ' + (k + 1) + ' falls out of frame at ' + f.map(Math.round));
    const wpx = 0.19 * (f[1] - t[1]) / H; if (prevX != null && Math.abs(f[0] - prevX) < 1.8 * wpx) throw new Error('fence post ' + (k + 1) + ' overlaps its neighbour'); prevX = f[0];
    const r = [f[0] - wpx / 2, t[1], wpx, f[1] - t[1]]; postRects.push(r);
    [['the mailbox', mbTop], ['the mailbox post', mbPost], ['the ambulance', ambR]].forEach(([nm, rr]) => { if (overlap(r, rr)) throw new Error('fence post ' + (k + 1) + ' is hidden behind ' + nm); }); });
  if (postRects.length !== FIG.window_days) throw new Error('counted ' + postRects.length + ' posts in frame, FIG.window_days is ' + FIG.window_days);
  { const top = proj([MB.x, Y0 + BS + BR, MB.z]), foot = proj([MB.x, 0, MB.z]); if ((foot[1] - top[1]) / CH.H < 1 / 3) throw new Error('the mailbox is under a third of the frame height'); }
  /* the dek's last line sits on clear sky: nothing in the art rises into the type's box */
  { const dk = document.getElementById('dek').getBoundingClientRect(); const sky = proj([0, hAt(0, -85), -85]);
    console.log('S09 dek bottom ' + Math.round(dk.bottom) + ' crest ' + Math.round(sky[1]) + ' ambulance ' + ambR.map(Math.round) + ' mailbox ' + mbTop.map(Math.round) + ' post ' + mbPost.map(Math.round));
    if (dk.bottom > sky[1] - 40) throw new Error('the dek runs down onto the crest'); if (overlap([dk.left, dk.top, dk.width, dk.height], mbTop)) throw new Error('the dek runs into the mailbox'); }
  /* ---------- the acts: the flag rocks in the breeze, the door knocks, the ambulance drives on over the crest with its lamps flashing ---------- */
  TXT.act(R, flag, 'swing', { name: 'flag', axis: 'x', amp: 0.07, period: 2.3 });
  TXT.act(R, door, 'swing', { name: 'door', axis: 'x', amp: 0.04, period: 3.1 });
  TXT.act(R, amb, 'fn', { name: 'ambulance', fn: (t) => placeAmb(AMB_S + 1.4 * t) });
  glows.forEach((g, i) => TXT.act(R, g, 'blink', { name: 'lamp-' + i, period: 0.8, duty: 0.55, low: 0, }));
  { let lamp = null; amb.traverse((m) => { if (!lamp && m.isMesh && m.material === CH.M.lampOn) lamp = m; }); if (lamp) TXT.act(R, lamp, 'blink', { name: 'lamp-lens', period: 0.8, duty: 0.55, low: 0.2 }); }
