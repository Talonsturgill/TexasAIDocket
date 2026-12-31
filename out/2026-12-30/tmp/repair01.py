import sys
p='/home/user/TexasAIDocket/out/2026-12-30/slides/slide-01.html'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a[:80]
    s=s.replace(a,b)
# 1 materials: matte cast iron, pitted, with burn wear in vertex colours
a=s[s.index("  const ironBump = tex(512"):s.index("  const sillMat")]
rep(a,'''  /* cast iron: a pitted sand-cast skin (bump), a dull blotchy roughness, matte, no clearcoat */
  const ironBump = tex(512, 512, (g, w, h) => { const r = CH.rng(5); g.fillStyle = '#808080'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 14000; i++) { const v = 60 + r() * 130; g.fillStyle = 'rgba(' + v + ',' + v + ',' + v + ',0.55)'; g.beginPath(); g.arc(r() * w, r() * h, 0.5 + r() * 2.6, 0, 7); g.fill(); }
    for (let i = 0; i < 420; i++) { g.fillStyle = 'rgba(20,20,20,0.5)'; g.beginPath(); g.arc(r() * w, r() * h, 0.8 + r() * 1.4, 0, 7); g.fill(); } }, [40, 40], true);
  const ironRough = tex(512, 512, (g, w, h) => { const r = CH.rng(6); g.fillStyle = '#d4d4d4'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 160; i++) { const x = r() * w, y = r() * h, R0 = 8 + r() * 40, v = 150 + r() * 100, gr = g.createRadialGradient(x, y, 0, x, y, R0); gr.addColorStop(0, 'rgba(' + v + ',' + v + ',' + v + ',0.6)'); gr.addColorStop(1, 'rgba(' + v + ',' + v + ',' + v + ',0)'); g.fillStyle = gr; g.fillRect(x - R0, y - R0, 2 * R0, 2 * R0); } }, [12, 12], true);
  const ironOpts = { color: 0x464c6e, metalness: 0.3, roughness: 0.86, roughnessMap: ironRough, bumpMap: ironBump, bumpScale: 2.2 };
  const iron = new THREE.MeshStandardMaterial(Object.assign({ name: 'cast-iron-grate-feet' }, ironOpts));
  const ironV = new THREE.MeshStandardMaterial(Object.assign({ name: 'cast-iron-grate', vertexColors: true }, ironOpts));
  /* burn wear: the crest where the flame and the pot sit goes a dull bronze and ash grey, blotchy, the rest stays iron */
  const burn = (geo, heat) => { const P = geo.attributes.position, C = new Float32Array(P.count * 3), c = new THREE.Color(), bz = new THREE.Color(0xc79a86), ash = new THREE.Color(0xa7a6c4), w = new THREE.Color(0xffffff);
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = Math.abs(Math.sin(x * 913.7 + y * 577.3 + z * 311.9) * 43758.5) % 1, t = Math.min(1, Math.max(0, heat(x, y, z)));
      c.copy(w).lerp(n < 0.5 ? bz : ash, t * (0.45 + 0.55 * n)); C[i * 3] = c.r; C[i * 3 + 1] = c.g; C[i * 3 + 2] = c.b; }
    geo.setAttribute('color', new THREE.BufferAttribute(C, 3)); return geo; };
  const burnerCapMat = new THREE.MeshStandardMaterial({ name: 'burner-cap-enamel', color: 0x2a3158, roughness: 0.62, metalness: 0.05 });
  const burnerHeadMat = new THREE.MeshStandardMaterial({ name: 'cast-aluminium-burner-head', color: 0x323a68, metalness: 0.45, roughness: 0.72, bumpMap: ironBump, bumpScale: 1.2 });
  const portMat = new THREE.MeshStandardMaterial({ name: 'burner-port-shadow', color: 0x141a3a, roughness: 0.95 }); portMat.userData.txSurface = false;
''')
# 2 grate: chamfered cast bars, modelled burner with ports
a=s[s.index("  /* ---- THE GRATE: cast iron"):s.index("  grate(0, 0, 1); grate(-0.43")]
rep(a,'''  /* ---- THE GRATE: sand-cast iron, a square frame of chamfered bar on four feet, four chamfered fingers arching to the pot ---- */
  const CHAMF = { bevelEnabled: true, bevelThickness: 0.0014, bevelSize: 0.0014, bevelSegments: 1, curveSegments: 10 };
  const grate = (x, z, s) => {
    const g = new THREE.Group(), half = 0.16 * s, bw = 0.0075;
    { /* the frame: one cast ring of bar, rounded outside corners, chamfered all round, top at 24 mm */
      const sh = new THREE.Shape(), o = half + bw, cr = 0.014, hole = new THREE.Path(), ii = half - bw, ir = 0.006;
      sh.moveTo(-o + cr, -o); sh.lineTo(o - cr, -o); sh.absarc(o - cr, -o + cr, cr, -PI / 2, 0); sh.lineTo(o, o - cr); sh.absarc(o - cr, o - cr, cr, 0, PI / 2); sh.lineTo(-o + cr, o); sh.absarc(-o + cr, o - cr, cr, PI / 2, PI); sh.lineTo(-o, -o + cr); sh.absarc(-o + cr, -o + cr, cr, PI, PI * 1.5);
      hole.moveTo(-ii + ir, -ii); hole.absarc(-ii + ir, -ii + ir, ir, -PI / 2, -PI, true); hole.lineTo(-ii, ii - ir); hole.absarc(-ii + ir, ii - ir, ir, PI, PI / 2, true); hole.lineTo(ii - ir, ii); hole.absarc(ii - ir, ii - ir, ir, PI / 2, 0, true); hole.lineTo(ii, -ii + ir); hole.absarc(ii - ir, -ii + ir, ir, 0, -PI / 2, true); hole.closePath();
      sh.holes.push(hole);
      const fg = burn(new THREE.ExtrudeGeometry(sh, Object.assign({ depth: 0.0096 }, CHAMF)), () => 0.12);
      const fr = new THREE.Mesh(fg, ironV); fr.rotation.x = -PI / 2; fr.position.y = 0.0128; fr.name = 'grate-frame'; g.add(fr); }
    /* the fingers: a cast bar 8 mm wide in side profile, rising off the frame to a flat crest at 34 mm where the pot sits */
    const fs = new THREE.Shape();
    [[half + 0.004, 0.0238], [0.13, 0.0252], [0.112, 0.0285], [0.096, 0.0326], [0.085, 0.0335], [0.058, 0.0335], [0.0545, 0.031], [0.0545, 0.0262], [0.064, 0.0236], [0.09, 0.022], [0.112, 0.0172], [0.13, 0.0138], [half + 0.004, 0.0128]].forEach((q, i) => i ? fs.lineTo(q[0], q[1]) : fs.moveTo(q[0], q[1]));
    fs.closePath();
    const fgeo = burn(new THREE.ExtrudeGeometry(fs, Object.assign({ depth: 0.0068 }, CHAMF)), (xx, yy) => (0.11 - xx) / 0.04 * 0.9 + (yy - 0.026) * 20);
    fgeo.translate(0, 0, -0.0034);
    for (let i = 0; i < 4; i++) { const f = new THREE.Mesh(fgeo, ironV); f.rotation.y = i * PI / 2; f.name = 'grate-finger'; g.add(f); }
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach((q) => { const ft = new THREE.Mesh(new THREE.CylinderGeometry(0.0075, 0.0095, 0.0135, 16), iron); ft.position.set(q[0] * half, 0.0068, q[1] * half); g.add(ft); });
    /* the burner beneath: a cast head with a ring of flame ports, and a domed enamel cap with a chamfered rim */
    const head = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [0.061, 0], [0.0618, 0.003], [0.057, 0.0065], [0.0545, 0.012], [0.0528, 0.0185], [0.047, 0.019], [0, 0.019]].map((q) => new THREE.Vector2(q[0], q[1])), 72), burnerHeadMat); head.name = 'burner-head'; g.add(head);
    const NPORT = 24, pg = new THREE.BoxGeometry(0.0042, 0.0034, 0.0034), ports = new THREE.InstancedMesh(pg, portMat, NPORT), M = new THREE.Matrix4(), q4 = new THREE.Quaternion();
    for (let i = 0; i < NPORT; i++) { const a = i / NPORT * PI * 2; q4.setFromAxisAngle(V3(0, 1, 0), -a); M.compose(V3(Math.cos(a) * 0.0525, 0.0162, Math.sin(a) * 0.0525), q4, V3(1, 1, 1)); ports.setMatrixAt(i, M); }
    ports.userData.txBevel = false; g.add(ports);
    const cap = new THREE.Mesh(new THREE.LatheGeometry([[0, 0.0262], [0.024, 0.0258], [0.04, 0.0247], [0.0465, 0.0236], [0.0492, 0.0222], [0.0496, 0.0204], [0.0478, 0.0192], [0.04, 0.019], [0, 0.019]].map((q) => new THREE.Vector2(q[0], q[1])), 72), burnerCapMat); cap.name = 'burner-cap'; g.add(cap);
    g.position.set(x, 0, z); g.rotation.y = 0.32; g.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); room.add(g); return g;
  };
''')
# 3 flames: discrete tongues from the ports, a blue outer and a pale core
a=s[s.index("  const NF = 30;"):s.index("  R.scene.add(flames);")]
rep(a,'''  const NF = 24;
  for (let i = 0; i < NF; i++) {
    const a = i / NF * PI * 2 - 0.32, ca = Math.cos(a), sa = Math.sin(a), at = (r, y) => [ca * r, y, -sa * r];
    const fl = taper([at(0.053, 0.0168), at(0.066, 0.0205), at(0.082, 0.0275), at(0.1, 0.0318), at(0.115, 0.0352), at(0.1245, 0.0415), at(0.1275, 0.0475)], 0.0036, 0.0009, soft(0x8fe6ff, 0x3348ff, 1.25, true), 28, 10);
    fl.material.uniforms.uSeed.value = i * 1.7; fl.userData.txBevel = false; fl.material.userData.txSurface = false; fl.renderOrder = 5; flames.add(fl);
    const core = taper([at(0.053, 0.0168), at(0.064, 0.0198), at(0.076, 0.0245), at(0.088, 0.0285)], 0.0018, 0.0007, soft(0xf2fdff, 0xa8ecff, 1.1, true), 16, 8);
    core.material.uniforms.uSeed.value = i * 2.3; core.userData.txBevel = false; core.material.userData.txSurface = false; core.renderOrder = 6; flames.add(core);
  }
''')
# 4 upper wall: crisper glazed tile with a glaze highlight
rep("g.filter = 'blur(' + (mode === 'col' ? 2.2 : 1.6) + 'px)';","g.filter = 'blur(' + (mode === 'col' ? 1.3 : 1.0) + 'px)';")
rep("      g.beginPath(); g.roundRect(x, y, cw - 3, ch - 3, 4); g.fill(); }",
"""      g.beginPath(); g.roundRect(x, y, cw - 3, ch - 3, 4); g.fill();
      if (mode === 'col') { const hg = g.createLinearGradient(x, y, x + cw * 0.6, y + ch * 0.6); hg.addColorStop(0, 'rgba(200,225,255,' + (0.1 + k * 0.08) + ')'); hg.addColorStop(1, 'rgba(200,225,255,0)'); g.fillStyle = hg; g.beginPath(); g.roundRect(x, y, cw - 3, ch - 3, 4); g.fill(); } }""")
# 5 the upper cabinet: real doors, a visible underside and a strip light, placed after the camera
a=s[s.index("  const CAB_Y = SILL_Y"):s.index("  room.traverse((m) => { if (m.isMesh) { m.receiveShadow = true; m.castShadow = true; } });")]
rep(a,'''  const doorMat = new THREE.MeshPhysicalMaterial({ name: 'coral-cabinet-door-paint', color: 0xff7a5e, roughness: 0.34, clearcoat: 0.55, clearcoatRoughness: 0.18 });
  const knobMat = new THREE.MeshPhysicalMaterial({ name: 'brass-cabinet-knob', color: 0xffd08a, metalness: 1, roughness: 0.25 });
  const cabG = new THREE.Group(); cabG.name = 'upper-cabinet'; room.add(cabG);
  { const CD = 0.34, FZ = WALL_Z + CD;
    const cab = TXT.roundedBox(UW, 0.5, CD, 0.012, cabMat); cab.position.set(0, 0.25, WALL_Z + CD / 2); cabG.add(cab);
    for (let i = 0; i < 6; i++) { const dx = -UW / 2 + 0.2 + i * 0.4;
      const d = TXT.roundedBox(0.386, 0.47, 0.018, 0.005, doorMat); d.position.set(dx, 0.255, FZ + 0.009); cabG.add(d);
      const pn = TXT.roundedBox(0.29, 0.37, 0.008, 0.004, cabMat); pn.position.set(dx, 0.26, FZ + 0.021); cabG.add(pn);
      const kn = new THREE.Mesh(new THREE.SphereGeometry(0.0085, 20, 14), knobMat); kn.position.set(dx + (i % 2 ? -0.16 : 0.16), 0.05, FZ + 0.03); cabG.add(kn); }
    const strip = new THREE.Mesh(new THREE.BoxGeometry(UW, 0.008, 0.02), new THREE.MeshBasicMaterial({ name: 'under-cabinet-strip', color: new THREE.Color(0xffe6b0).multiplyScalar(1.4) }));
    strip.material.userData.txSurface = false; strip.userData.txBevel = false; strip.position.set(0, -0.004, WALL_Z + 0.06); cabG.add(strip);
    const stripL = new THREE.SpotLight(0xffd79a, 3.0, 1.6, 1.3, 0.8, 1.5); stripL.position.set(0.1, -0.02, WALL_Z + 0.08); stripL.target.position.set(0.1, -0.6, WALL_Z); cabG.add(stripL); cabG.add(stripL.target); }
''')
# 6 after the camera: seat the cabinet so the wall junction sits just above the kicker
rep("  TXT.frame(R, { fov: FOV, from: FROM, look });\n",
"""  TXT.frame(R, { fov: FOV, from: FROM, look });
  { let lo = SILL_Y + 0.2, hi = 2.0; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (CH.project(THREE, R, [0, m, WALL_Z])[1] > 80) lo = m; else hi = m; }
    cabG.position.y = (lo + hi) / 2; cabG.updateMatrixWorld(true);
    const fe = CH.project(THREE, R, [0, cabG.position.y, WALL_Z + 0.36])[1];
    if (fe < 0 || fe > 80) throw new Error('the cabinet front edge sits at y ' + fe.toFixed(0) + ', not in the top band'); }
""")
open(p,'w').write(s)
print('ok')
