  /* THE GLASS EDGE: soda lime glass shows its thickness as a soft green side and a narrow polished chamfer, no glow */
  const sideMat = new THREE.MeshPhysicalMaterial({ name: 'glass-side', color: 0x8fd8bd, roughness: 0.14, metalness: 0, transmission: 0.45, thickness: 0.002, ior: 1.52, attenuationColor: new THREE.Color(0x58b894), attenuationDistance: 0.004, emissive: 0x1f6f58, emissiveIntensity: 0.1, clearcoat: 1, clearcoatRoughness: 0.05 });
  const bevelMat = new THREE.MeshPhysicalMaterial({ name: 'glass-chamfer', color: 0xcdeee2, roughness: 0.05, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03, transmission: 0.35, thickness: 0.0005, ior: 1.52 });
  [sideMat, bevelMat].forEach((m) => { m.userData.txSurface = false; });
  [-1, 1].forEach((sz) => {
    const e = new THREE.Mesh(new THREE.BoxGeometry(SLIDE_L - 0.0012, SLIDE_T * 0.94, 0.00026), sideMat); e.position.set(0, SLIDE_T * 0.47, sz * (SLIDE_W / 2 - 0.00013));
    const c = new THREE.Mesh(new THREE.BoxGeometry(SLIDE_L - 0.0014, 0.00006, 0.00034), bevelMat); c.rotation.x = sz * Math.PI / 4; c.position.set(0, SLIDE_T - 0.00008, sz * (SLIDE_W / 2 - 0.00016));
    [e, c].forEach((m) => { m.userData.txBevel = false; m.castShadow = false; base.add(m); });
  });
  { const e = new THREE.Mesh(new THREE.BoxGeometry(0.00026, SLIDE_T * 0.94, SLIDE_W - 0.0012), sideMat); e.position.set(SLIDE_L / 2 - 0.00013, SLIDE_T * 0.47, 0); e.userData.txBevel = false; e.castShadow = false; base.add(e); }