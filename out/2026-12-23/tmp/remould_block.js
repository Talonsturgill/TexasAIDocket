  /* A MOULDED BOX around the chassis slide_box: its straight walls and flat lid give way to one translucent polypropylene
     shell with rounded corners and a rolled rim, a hinged lid on three knuckles, and a latch tab. The floor, ribs and slides
     are the chassis's own. */
  const remould = (box, color, o) => {
    const L = box.userData.slots * box.userData.pitch + 0.012, D = 0.09, H = 0.032;
    const shellM = new THREE.MeshPhysicalMaterial({ color, roughness: o.rough == null ? 0.32 : o.rough, metalness: 0, transmission: o.transmission, thickness: 0.003, ior: 1.49,
      clearcoat: 0.5, clearcoatRoughness: 0.35, name: 'polypropylene-' + o.name });
    shellM.userData.txSurface = 'plastic';
    const ribM = new THREE.MeshStandardMaterial({ color: o.rib, roughness: 0.4, name: 'polypropylene-rib-' + o.name });
    ribM.userData.txSurface = 'plastic';
    const kids = box.children.slice();
    const lidOld = kids[kids.length - 1];
    kids.forEach((m) => {
      if (m === lidOld) { m.visible = false; return; }
      if (m.isMesh && m.geometry.type === 'BoxGeometry' && Math.abs(m.geometry.parameters.height - H) < 1e-6) m.visible = false;
      if (m.isInstancedMesh) m.material = ribM;
      else if (m.isMesh && m.geometry.type === 'ExtrudeGeometry') m.material = ribM;   /* the floor */
    });
    const ring = rr(L, D, 0.007); ring.holes.push(rr(L - 0.006, D - 0.006, 0.0045, new THREE.Path()));   /* 3 mm moulded walls */
    const wallG = new THREE.ExtrudeGeometry(ring, { depth: H - 0.004, bevelEnabled: true, bevelThickness: 0.0008, bevelSize: 0.0006, bevelSegments: 3, curveSegments: 10 });
    wallG.rotateX(-Math.PI / 2); wallG.translate(0, 0.0015, 0);
    const walls = new THREE.Mesh(wallG, shellM); walls.name = 'box-shell'; box.add(walls);
    const lip = rr(L + 0.003, D + 0.003, 0.008); lip.holes.push(rr(L - 0.003, D - 0.003, 0.005, new THREE.Path()));
    const lipG = new THREE.ExtrudeGeometry(lip, { depth: 0.0025, bevelEnabled: true, bevelThickness: 0.0007, bevelSize: 0.0007, bevelSegments: 3, curveSegments: 10 });
    lipG.rotateX(-Math.PI / 2); lipG.translate(0, H - 0.0032, 0);
    const lipM = shellM.clone(); lipM.transmission = o.transmission * 0.5; lipM.name = 'polypropylene-rim-' + o.name;
    if (o.rim) { lipM.color.setHex(o.rim); lipM.clearcoat = 1; lipM.clearcoatRoughness = 0.08; lipM.roughness = 0.2; }
    box.add(new THREE.Mesh(lipG, lipM));
    /* the hinge: three knuckles on the back rim, the lid on a pivot through them */
    const knM = lipM;
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.0012, 0.0012, L * 0.94, 10), new THREE.MeshStandardMaterial({ color: CH.STEEL, metalness: 1, roughness: 0.25, name: 'steel-hinge-pin' }));
    pin.rotation.z = Math.PI / 2; pin.position.set(0, H + 0.0005, -D / 2 - 0.0015); box.add(pin);
    [-0.36, 0, 0.36].forEach((f) => { const k = new THREE.Mesh(new THREE.CylinderGeometry(0.0042, 0.0042, L * 0.17, 20), knM); k.rotation.z = Math.PI / 2; k.position.set(f * L, H + 0.0005, -D / 2 - 0.0015); box.add(k); });
    const pivot = new THREE.Group(); pivot.position.set(0, H + 0.0005, -D / 2 - 0.0015); pivot.name = 'lid-pivot';
    const lidG = new THREE.ExtrudeGeometry(rr(L + 0.003, D + 0.003, 0.008), { depth: 0.003, bevelEnabled: true, bevelThickness: 0.0008, bevelSize: 0.0008, bevelSegments: 3, curveSegments: 10 });
    lidG.rotateX(-Math.PI / 2); lidG.translate(0, -0.0015, (D + 0.003) / 2);
    const lid = new THREE.Mesh(lidG, shellM); pivot.add(lid);
    const skirtRing = rr(L - 0.001, D - 0.001, 0.006); skirtRing.holes.push(rr(L - 0.004, D - 0.004, 0.005, new THREE.Path()));
    const skirtG = new THREE.ExtrudeGeometry(skirtRing, { depth: 0.004, bevelEnabled: false, curveSegments: 10 }); skirtG.rotateX(Math.PI / 2); skirtG.translate(0, -0.0015, (D + 0.003) / 2);
    pivot.add(new THREE.Mesh(skirtG, lipM));
    pivot.rotation.x = -(Math.PI / 2 + o.lean);
    box.add(pivot);
    const latch = TXT.roundedBox(0.016, 0.007, 0.003, 0.001, lipM); latch.position.set(0, H - 0.002, D / 2 + 0.0022); box.add(latch);
    if (o.wallRibs) {
      /* the slots proper: a full height rib comb moulded inside the front and back walls, one rib per slot edge */
      const n = box.userData.slots + 1, rh = H - 0.006, wr = new THREE.InstancedMesh(new THREE.BoxGeometry(0.0013, rh, 0.0024), o.wallRibs, n * 2), m4 = new THREE.Matrix4();
      for (let i = 0; i < n; i++) [-1, 1].forEach((sd, j) => { m4.makeTranslation(-L / 2 + 0.006 + i * box.userData.pitch, 0.003 + rh / 2, sd * (D / 2 - 0.0042)); wr.setMatrixAt(i * 2 + j, m4); });
      wr.instanceMatrix.needsUpdate = true; wr.name = 'slot-ribs'; box.add(wr);
      if (wr.count !== 2 * n) throw new Error('rib comb count');
    }
    /* a soft violet contact shadow, wider than the box, darkest at the foot */
    const shTex = CH.canvasTex(THREE, 256, 128, (g, w, h) => { g.clearRect(0, 0, w, h); g.filter = 'blur(9px)';
      g.fillStyle = 'rgba(44,22,120,0.42)'; g.fillRect(w * 0.12, h * 0.16, w * 0.76, h * 0.68); g.filter = 'blur(3px)'; g.fillStyle = 'rgba(30,14,96,0.5)'; g.fillRect(w * 0.16, h * 0.26, w * 0.68, h * 0.48); });
    const shM = new THREE.MeshBasicMaterial({ map: shTex, transparent: true, depthWrite: false, name: 'contact-shadow' }); shM.userData.txSurface = false;
    const shP = new THREE.Mesh(new THREE.PlaneGeometry(L * 1.32, D * 1.6), shM); shP.rotation.x = -Math.PI / 2; shP.position.y = 0.0007; shP.userData.txBevel = false; shP.renderOrder = 1; box.add(shP);
    box.traverse((m) => { if (m.isMesh && m !== shP) { m.castShadow = true; m.receiveShadow = true; } });
    return pivot;
  };

  /* each slide stands upright in its slot, frosted end up, its stained face toward the lens, so the row reads as
     FIG.aspirates_lymphoma separate leaves: a violet smear above the rim and a white frosted cap */
  const UPRIGHT = new THREE.Euler().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3(0, -1, 0), new THREE.Vector3(-1, 0, 0), new THREE.Vector3(0, 0, -1)));
  const standUp = (c) => { c.rotation.copy(UPRIGHT); c.position.y = 0.003 + 0.0375; c.position.z = 0; };
  /* clear glass, a bright polished edge on each long side, a matte frosted label end, a smooth feathered smear below it */
  const glassM = new THREE.MeshPhysicalMaterial({ color: 0xe8f6f4, metalness: 0, roughness: 0.04, clearcoat: 1, transparent: true, opacity: 0.12, depthWrite: false, name: 'slide-glass' });
  glassM.userData.txSurface = 'glass';
  const frostM = new THREE.MeshStandardMaterial({ color: 0xf3eef6, roughness: 0.96, name: 'frosted-glass-label' });
  frostM.userData.txSurface = 'paint';
  const edgeM = new THREE.MeshPhysicalMaterial({ color: 0xf2fffb, roughness: 0.05, clearcoat: 1, emissive: 0xbfeee4, emissiveIntensity: 0.8, name: 'slide-glass-edge' });
  edgeM.userData.txSurface = false;
  const edgeG = new THREE.BoxGeometry(0.0745, 0.0013, 0.0011);
  const hexA = (h, al) => 'rgba(' + ((h >> 16) & 255) + ',' + ((h >> 8) & 255) + ',' + (h & 255) + ',' + al + ')';
  const smearMats = [0, 1, 2, 3, 4, 5].map((v) => {
    const tex = CH.canvasTex(THREE, 512, 192, (g, w, h) => {
      const r = CH.rng(901 + v * 37); g.clearRect(0, 0, w, h);
      const x0 = w * 0.03, x1 = w * (0.86 + 0.1 * r());
      const tongue = () => { g.beginPath(); g.moveTo(x0 + 14, h * 0.08); g.quadraticCurveTo(x0, h * 0.08, x0, h * 0.28); g.lineTo(x0, h * 0.72); g.quadraticCurveTo(x0, h * 0.92, x0 + 14, h * 0.92);
        g.bezierCurveTo(w * 0.6, h * 0.94, x1 - 26, h * (0.86 - 0.05 * r()), x1, h * 0.5); g.bezierCurveTo(x1 - 26, h * (0.14 + 0.05 * r()), w * 0.6, h * 0.06, x0 + 14, h * 0.08); g.closePath(); };
      g.filter = 'blur(3px)'; tongue(); const body = g.createLinearGradient(x0, 0, x1, 0);
      body.addColorStop(0, hexA(CH.CYTO, 1)); body.addColorStop(0.55, hexA(CH.CYTO, 0.9)); body.addColorStop(1, hexA(CH.CYTO, 0.3));
      g.fillStyle = body; g.fill();
      g.filter = 'blur(6px)'; tongue(); const veil = g.createLinearGradient(x0, 0, x1, 0);
      veil.addColorStop(0, hexA(CH.NUCLEUS, 0.95)); veil.addColorStop(0.5, hexA(CH.NUCLEUS_HI, 0.6)); veil.addColorStop(1, hexA(CH.NUCLEUS_HI, 0.05));
      g.fillStyle = veil; g.fill();
      g.filter = 'blur(1.6px)';
      for (let i = 0; i < 300; i++) { const t = Math.pow(r(), 0.7), x = x0 + (x1 - x0) * t, sp = 0.4 * (1 - 0.5 * t), y = h * (0.5 + (r() - 0.5) * 2 * sp);
        g.fillStyle = hexA(r() < 0.7 ? CH.NUCLEUS : CH.NUCLEUS_HI, (0.4 + 0.4 * r()) * (1 - 0.5 * t)); g.beginPath(); g.arc(x, y, 1.6 + r() * 2.2, 0, 7); g.fill(); }
      g.filter = 'none';
    });
    const m = new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.55, depthWrite: false, side: THREE.DoubleSide, name: 'stained-smear' });
    m.userData.txSurface = false; return m;
  });
  let slideK = 0;
  const dressSlide = (c) => {
    let body = 0, tab = 0, smear = 0; const k = slideK++;
    c.traverse((m) => {
      if (m.name === 'bs-slide') { m.material = glassM; body++;
        [-1, 1].forEach((sd) => { const e = new THREE.Mesh(edgeG, edgeM); e.position.set(0, 0, sd * 0.0122); e.name = 'slide-edge'; e.userData.txBevel = false; c.add(e); }); }
      else if (m.name === 'bs-smear') { m.material = smearMats[k % smearMats.length]; m.renderOrder = 2; m.scale.set(0.8 * (0.94 + 0.12 * ((k * 7) % 5) / 4), 1.05, 1); m.position.x = 0.002 + 0.0025 * (((k * 3) % 4) / 3); smear++; }
      else if (m.isMesh && m.material && /frost/.test(m.material.name || '')) { m.scale.set(0.55, 11, 1); m.position.set(-0.0375 + 0.0055, 0.0005, 0); m.material = frostM; tab++; }   /* a short 11 mm frosted cap */
    });
    return [body, tab, smear];
  };

