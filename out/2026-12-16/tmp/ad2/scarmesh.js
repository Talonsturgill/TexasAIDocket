  /* the kit's flat ghost and scar are hidden; each removed bar becomes a matte, ragged grinder scar of its own */
  cw.traverse((m) => { if (!m.isMesh) return; const hx = m.material && m.material.color ? m.material.color.getHexString() : '';
    if (hx === '4b4a47' || hx === '161617') m.visible = false; });
  const SCAR_W = 0.68, SCAR_L = 3.16, scars = [];
  BARE.forEach((i, k) => {
    const sm = new THREE.MeshStandardMaterial({ name: 'grind-scar-' + i, map: scarTex(4100 + i * 7), alphaTest: 0.5, roughness: 1.0, metalness: 0,
      polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    sm.userData.txSurface = 'concrete';
    const sg = new THREE.PlaneGeometry(SCAR_W, SCAR_L); sg.rotateX(-Math.PI / 2);
    const mesh = new THREE.Mesh(sg, sm); mesh.userData.txBevel = false; mesh.receiveShadow = true;
    mesh.position.set(cw.userData.bars[i][0] + (k % 2 ? 0.012 : -0.01), 0.0015, (k % 3 - 1) * 0.04); mesh.rotation.y = (k % 2 ? 1 : -1) * 0.004;
    cw.add(mesh); scars.push(mesh); });
