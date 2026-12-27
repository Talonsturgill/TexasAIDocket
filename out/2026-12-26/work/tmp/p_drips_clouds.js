  /* ---- DRIPS off the wet foot, falling through the gap into the water ---- */
  const dropM = new THREE.MeshPhysicalMaterial({ name: 'water-drop-glass', color: 0xf2fdff, roughness: 0.04, transmission: 0.4, transparent: true, opacity: 0.95, ior: 1.33, emissive: 0xfff0dc, emissiveIntensity: 0.35 });
  dropM.userData.txSurface = false;
  const footC = wp(PILE_D, PILE_R, 0), Y0 = FOOT - 0.03;
  for (let i = 0; i < 9; i++) {
    const d = new THREE.Mesh(new THREE.SphereGeometry(0.035, 12, 10), dropM); d.scale.y = 2.2; d.userData.txBevel = false;
    const ang = i * 2.1 + 0.4, rr = PILE_W * (0.2 + 0.07 * (i % 3));
    d.position.set(footC[0] + Math.cos(ang) * rr, Y0, footC[2] + Math.sin(ang) * rr); R.scene.add(d);
    const ph0 = i / 9, P = 0.8 + 0.13 * i;
    const dropPose = (t, o) => { const ph = ((t / P + ph0) % 1 + 1) % 1; o.position.y = Y0 * (1 - ph * ph); };
    dropPose(0, d); TXT.act(R, d, 'fn', { name: 'drip-' + i, fn: dropPose });
  }

  /* ---- RIPPLE RINGS where the foot dripped ---- */
  const foot = wp(PILE_D, PILE_R, 0.02), rings = [];
  for (let i = 0; i < 5; i++) {
    const g = new THREE.RingGeometry(0.9, 1.0, 128); g.rotateX(-Math.PI / 2);
    const m = new THREE.MeshBasicMaterial({ name: 'ripple-ring-light', color: 0xfff2dc, transparent: true, opacity: 0.6, depthWrite: false });
    m.userData.txSurface = false; const ring = new THREE.Mesh(g, m); ring.userData.txBevel = false; ring.position.set(foot[0], 0.03, foot[2]); R.scene.add(ring); rings.push(ring);
  }
  const RING_P = 3.2;
  const ringPose = (t, ring, i) => { const ph = ((t / RING_P + i / rings.length) % 1 + 1) % 1, s = 0.3 + ph * 1.6; ring.scale.set(s, 1, s); ring.material.opacity = 0.9 * Math.pow(1 - ph, 1.2); };
  rings.forEach((ring, i) => { ringPose(0, ring, i); TXT.act(R, ring, 'fn', { name: 'ripple-ring-' + i, fn: (t, o) => ringPose(t, o, i) }); });

  /* ---- A MACKEREL SKY: a high deck of altocumulus cloudlets catching the last light, fading toward the horizon ---- */
  { R.camera.far = 40000; R.camera.updateProjectionMatrix();
    const ctex = CH.canvasTex(THREE, 2048, 2048, (g, w, h) => {
      const r = CH.rng(2612), nz = (x, y) => Math.sin(x * 0.0061 + Math.sin(y * 0.0043) * 2.1) * 0.5 + Math.sin(y * 0.0057 + x * 0.0021) * 0.5;
      g.clearRect(0, 0, w, h);
      for (let i = 0; i < 5200; i++) { const x = r() * w, y = r() * h, band = nz(x, y); if (band < -0.15 + r() * 0.3) continue;
        const q = 10 + r() * 26 * (0.6 + band), a = 0.32 + 0.5 * r() * (0.5 + band * 0.5);
        [-w, 0, w].forEach((dx) => [-h, 0, h].forEach((dy) => { const cx0 = x + dx, cy0 = y + dy; if (cx0 < -60 || cx0 > w + 60 || cy0 < -60 || cy0 > h + 60) return;
          const gr = g.createRadialGradient(cx0, cy0, 0, cx0, cy0, q); gr.addColorStop(0, 'rgba(255,255,255,' + a.toFixed(3) + ')'); gr.addColorStop(0.55, 'rgba(255,255,255,' + (a * 0.55).toFixed(3) + ')'); gr.addColorStop(1, 'rgba(255,255,255,0)');
          g.fillStyle = gr; g.beginPath(); g.ellipse(cx0, cy0, q * 1.6, q, 0.3, 0, 7); g.fill(); })); }
    }, [7, 7]);
    const SZ = 36000, cg = new THREE.PlaneGeometry(SZ, SZ, 96, 96); cg.rotateX(Math.PI / 2);
    const cp = cg.attributes.position, col = [];
    for (let i = 0; i < cp.count; i++) { const dd = Math.hypot(cp.getX(i), cp.getZ(i)); const al = 1 - Math.min(1, Math.max(0, (dd - 6000) / 24000)); col.push(1, 1, 1, al); }
    cg.setAttribute('color', new THREE.Float32BufferAttribute(col, 4));
    const cm = new THREE.MeshBasicMaterial({ name: 'altocumulus-cloud-deck', color: 0xffe0cc, map: ctex, vertexColors: true, transparent: true, opacity: 1.0, depthWrite: false, fog: false, side: THREE.DoubleSide });
    cm.userData.txSurface = false;
    const deck = new THREE.Mesh(cg, cm); deck.userData.txBevel = false; deck.position.set(CAM[0], 1400, CAM[2]); deck.renderOrder = -1; R.scene.add(deck); }
