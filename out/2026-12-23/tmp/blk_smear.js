  const SM_L = 0.04, SM_W = 0.021;
  const half = (u) => { const b0 = 0.47 - 0.03 * u; if (u < 0.035) return b0 * (0.8 + 0.2 * Math.sqrt(u / 0.035)); if (u < 0.72) return b0; const q = (u - 0.72) / 0.28; return b0 * Math.sqrt(Math.max(0, 1 - q * q * 0.92)); };
  const dens = (u) => u < 0.05 ? 1 : u < 0.6 ? 0.82 - 0.2 * u : u < 0.86 ? 0.7 - 0.9 * (u - 0.6) : 0.46 - 1.2 * (u - 0.86);
  const nz = (u, k) => (TX.simplex2 ? TX.simplex2(u * 14, k) : 0) * 0.02;
  const outline = (g, w, h, k, grow) => {
    g.beginPath();
    for (let i = 0; i <= 200; i++) { const u = i / 200; g.lineTo(u * w, h * (0.5 - half(u) * grow - nz(u, 1 + k))); }
    for (let i = 200; i >= 0; i--) { const u = i / 200; g.lineTo(u * w, h * (0.5 + half(u) * grow + nz(u, 5 + k))); }
    g.closePath();
  };
  const smearTex = CH.canvasTex(THREE, 2048, 1200, (g, w, h) => {
    const rs = CH.rng(4402);
    g.clearRect(0, 0, w, h);
    for (let pass = 0; pass < 2; pass++) {
      outline(g, w, h, pass, 1);
      const lg = g.createLinearGradient(0, 0, w, 0);
      if (pass === 0) { lg.addColorStop(0, 'rgba(91,42,140,0.95)'); lg.addColorStop(0.1, 'rgba(112,50,160,0.8)'); lg.addColorStop(0.5, 'rgba(168,80,168,0.62)'); lg.addColorStop(0.85, 'rgba(214,120,176,0.4)'); lg.addColorStop(1, 'rgba(232,150,190,0.1)'); }
      else { lg.addColorStop(0, 'rgba(250,200,230,0.0)'); lg.addColorStop(0.3, 'rgba(250,190,225,0.12)'); lg.addColorStop(1, 'rgba(250,200,230,0)'); }
      g.fillStyle = lg; g.fill();
    }
    for (let i = 0; i < 70000; i++) {   /* violet nuclei, rose cytoplasm, pale red cells, densest at the head */
      const u = rs(), v = (rs() - 0.5) * 2; if (Math.abs(v) > half(u) * 2) continue;
      if (rs() > dens(u)) continue;
      const x = u * w, y = h * (0.5 + v / 2), k = rs(), a = 0.3 + 0.35 * rs();
      g.fillStyle = k < 0.55 ? `rgba(84,36,140,${a})` : k < 0.84 ? `rgba(214,110,168,${a * 0.9})` : `rgba(246,178,176,${a * 0.8})`;
      g.beginPath(); g.arc(x, y, (k < 0.55 ? 1.4 : 1.8) + rs() * 1.8, 0, 7); g.fill();
    }
    for (let i = 0; i < 900; i++) {   /* the feathered edge: streaks running with the push */
      const u = 0.62 + rs() * 0.36, v = (rs() - 0.5) * 2 * half(u) * 1.02, x = u * w, y = h * (0.5 + v), l = 20 + rs() * 90;
      g.strokeStyle = rs() < 0.6 ? 'rgba(98,40,154,0.32)' : 'rgba(214,108,168,0.34)'; g.lineWidth = 1 + rs() * 2.2;
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + (rs() - 0.5) * 6); g.stroke();
    }
    /* the rim: cells pile up along the feathered edge, a denser violet line just inside the outline */
    g.save(); outline(g, w, h, 0, 1); g.clip();
    g.lineWidth = 10; g.strokeStyle = 'rgba(96,38,150,0.5)'; g.filter = 'blur(3px)'; outline(g, w, h, 0, 0.995); g.stroke();
    g.lineWidth = 3; g.strokeStyle = 'rgba(255,220,240,0.35)'; g.filter = 'blur(1px)'; outline(g, w, h, 0, 0.985); g.stroke();
    g.restore(); g.filter = 'none';
    g.fillStyle = 'rgba(80,28,136,0.88)';   /* the ridge where the drop sat */
    for (let i = 0; i < 260; i++) { const y = h * (0.5 + (rs() - 0.5) * 0.92), x = rs() * w * 0.022; g.beginPath(); g.arc(x, y, 2 + rs() * 4, 0, 7); g.fill(); }
  });
  /* the smear's relief: a dried film a few microns proud, its rim and the head ridge higher still */
  const smearBump = CH.canvasTex(THREE, 1024, 600, (g, w, h) => {
    const rb = CH.rng(4403);
    g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
    outline(g, w, h, 0, 1); g.fillStyle = '#5a5a5a'; g.fill();
    g.save(); outline(g, w, h, 0, 1); g.clip();
    g.filter = 'blur(4px)'; g.lineWidth = 12; g.strokeStyle = '#d8d8d8'; outline(g, w, h, 0, 0.99); g.stroke(); g.filter = 'none';
    for (let i = 0; i < 26000; i++) { const x = rb() * w, y = rb() * h; g.fillStyle = rb() < 0.5 ? 'rgba(255,255,255,0.35)' : 'rgba(0,0,0,0.3)'; g.beginPath(); g.arc(x, y, 0.8 + rb() * 1.2, 0, 7); g.fill(); }
    const hg = g.createLinearGradient(0, 0, w * 0.05, 0); hg.addColorStop(0, 'rgba(255,255,255,0.9)'); hg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = hg; g.fillRect(0, 0, w * 0.05, h);
    g.restore();
  });
  smearBump.colorSpace = THREE.NoColorSpace;
  const smearMat = new THREE.MeshStandardMaterial({ name: 'stain-smear', map: smearTex, bumpMap: smearBump, bumpScale: 0.00003, alphaHash: true, transparent: false, roughness: 0.5, metalness: 0, polygonOffset: true, polygonOffsetFactor: -2 });
  smearMat.userData.txSurface = false;