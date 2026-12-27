
  const capMat = new THREE.MeshPhysicalMaterial({ name: 'pile-cap-paint', color: 0xffcc00, roughness: 0.34, clearcoat: 0.6, clearcoatRoughness: 0.25, emissive: 0xffb000, emissiveIntensity: 0.3 });
  capMat.userData.txSurface = 'paint';

  /* ---- THE PILE IN THE AIR: hook line, block, hook, two leg bridle, cast in lift loops, the chamfered pile ---- */
  function chamferedShaft(w, l, c, mat) {
    const h = w / 2, S = new THREE.Shape();
    S.moveTo(-h + c, -h); S.lineTo(h - c, -h); S.lineTo(h, -h + c); S.lineTo(h, h - c); S.lineTo(h - c, h); S.lineTo(-h + c, h); S.lineTo(-h, h - c); S.lineTo(-h, -h + c); S.closePath();
    const g = new THREE.ExtrudeGeometry(S, { depth: l, bevelEnabled: false, curveSegments: 1 }); g.rotateX(-Math.PI / 2); g.translate(0, -l / 2, 0);
    K.uvBox(g, 1); g.computeVertexNormals();
    const m = new THREE.Mesh(g, mat); m.userData.txBevel = false; return m;
  }
  function hanging() {
    const H = new THREE.Group(); H.name = 'hanging-pile';
    const base = FOOT - TIP_Y;                       /* the pile's foot, in the group's frame (origin at the boom tip) */
    const shaft = chamferedShaft(PILE_W, PILE_L, 0.07, pileMat); shaft.position.y = base + PILE_L / 2; shaft.name = 'precast-pile'; H.add(shaft);
    const cap = chamferedShaft(PILE_W + 0.016, CAP_H, 0.075, capMat); cap.position.y = base + PILE_L - CAP_H / 2 + 0.006; cap.name = 'pile-cap-required'; H.add(cap);
    const lip = chamferedShaft(PILE_W + 0.03, 0.03, 0.08, capMat); lip.position.y = base + PILE_L - CAP_H + 0.012; lip.name = 'pile-cap-paint-edge'; H.add(lip);
    /* paint drips run a hand down two faces from the cap's edge */
    [[0.2, 0.16, 'z'], [-0.24, 0.1, 'z'], [0.12, 0.13, 'x'], [-0.3, 0.07, 'x']].forEach(([o, l, f]) => {
      const d = new THREE.Mesh(new THREE.CapsuleGeometry(0.016, l, 4, 10), capMat); const y = base + PILE_L - CAP_H - l / 2 - 0.005;
      if (f === 'z') d.position.set(o, y, PILE_W / 2 + 0.006); else d.position.set(PILE_W / 2 + 0.006, y, o); d.scale.set(1, 1, 0.45); H.add(d); });
    /* cast in lifting inserts on the faces, a metre and a bit below the top */
    [[0, 'z'], [0, 'x']].forEach(([o, f]) => { const ins = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.02, 20), darkSteel); const y = base + PILE_L - 1.4;
      if (f === 'z') { ins.rotation.x = Math.PI / 2; ins.position.set(o, y, PILE_W / 2 + 0.004); } else { ins.rotation.z = Math.PI / 2; ins.position.set(PILE_W / 2 + 0.004, y, o); } H.add(ins); });
    const top = base + PILE_L, hookY = top + 1.75, blockY = hookY + 1.0;
    [1, -1].forEach((s) => {
      const loop = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.022, 10, 26, Math.PI), rope); loop.position.set(s * PILE_W * 0.27, top + 0.005, 0); H.add(loop);
      const bow = new THREE.Mesh(new THREE.TorusGeometry(0.075, 0.02, 10, 22, Math.PI * 1.3), forged); bow.position.set(s * PILE_W * 0.27, top + 0.16, 0); bow.rotation.set(0, Math.PI / 2, -Math.PI * 0.15); H.add(bow);
      K.bar([s * PILE_W * 0.27, top + 0.23, 0], [s * 0.05, hookY - 0.06, 0], 0.026, rope, 8, H);
      K.bar([s * PILE_W * 0.27 + s * 0.02, top + 0.23, 0.03], [s * 0.065, hookY - 0.07, 0.03], 0.017, rope, 6, H);
      const ferrule = K.cyl(0.04, 0.04, 0.12, forged, s * PILE_W * 0.24, top + 0.32, 0, 12, H); ferrule.rotation.z = s * 0.25;
    });
    const hook = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.06, 14, 40, Math.PI * 1.45), forged); hook.rotation.z = Math.PI * 0.78; hook.position.set(0.04, hookY + 0.02, 0); H.add(hook);
    K.bar([0.2, hookY + 0.1, 0], [0.02, hookY + 0.26, 0], 0.018, forged, 8, H);
    K.cyl(0.07, 0.07, 0.5, forged, 0, hookY + 0.2, 0, 16, H);
    K.cyl(0.12, 0.12, 0.12, forged, 0, hookY + 0.62, 0, 20, H);
    const block = TXT.roundedBox(0.6, 1.0, 0.44, 0.09, boomRed); block.position.set(0, blockY + 0.3, 0); H.add(block);
    [0.24, -0.24].forEach((z) => { const ch = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.05, 32), boomRed); ch.rotation.x = Math.PI / 2; ch.position.set(0, blockY + 0.42, z); H.add(ch);
      const boss = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.08, 16), forged); boss.rotation.x = Math.PI / 2; boss.position.set(0, blockY + 0.42, z * 1.2); H.add(boss); });
    [0.17, -0.17].forEach((x) => K.bar([x, blockY + 0.8, 0], [x * 0.3, 0, 0], 0.028, rope, 8, H));
    H.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    return H;
  }
  const piles = [];
  for (let i = 0; i < PAYMENTS_DUE; i++) { const H = hanging(); H.position.set(...T); H.rotation.y = FACE - 0.5; R.scene.add(H); piles.push(H); }
  if (piles.length !== PAYMENTS_DUE || piles.length !== 1) throw new Error('drew ' + piles.length + ' piles in the air for ' + PAYMENTS_DUE + ' payment due');
  if (Math.abs(FOOT - PILE_L / 10) > 1e-9 || FOOT <= 0) throw new Error('the pile must hang clear of the water by a tenth of its length');

  /* ---- REFLECTIONS in the calm water ---- */
  const pileMirror = CH.mirror(THREE, R, piles[0], { a: 0.45 });
  const bargeMirror = CH.mirror(THREE, R, barge, { a: 0.5 });
  const fadeMirror = (root, depth, key) => root.traverse((m) => { if (!m.isMesh) return; const mt = m.material;
    mt.onBeforeCompile = (sh) => {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vMY;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvMY = (modelMatrix * vec4(transformed, 1.0)).y;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vMY;').replace('#include <dithering_fragment>', '#include <dithering_fragment>\ngl_FragColor.a *= smoothstep(-' + depth.toFixed(1) + ', -0.2, vMY);');
    };
    mt.customProgramCacheKey = () => 'mirrorfade-' + key + '-' + mt.name; mt.needsUpdate = true; });
  fadeMirror(pileMirror, 6.5, 'pile'); fadeMirror(bargeMirror, 2.6, 'barge');
