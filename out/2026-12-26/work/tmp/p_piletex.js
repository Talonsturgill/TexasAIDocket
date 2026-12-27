  /* ---- THE PILE'S FACE: board formed precast concrete, 1 m by the pile's whole length, canvas top is the pile's top ----
     0.15 m boards with fins and grain, bug holes, a wet darker foot that sheets water, a green brown tide band and barnacles at the toe */
  const PXM = 512, TEXH = PILE_L * PXM;
  const paintPile = (bump) => (g, w, h) => {
    const r = CH.rng(bump ? 4402 : 4401);
    g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    const bh = 0.15 * PXM;
    for (let y = 0, k = 0; y < h; y += bh, k++) {          /* each board its own tone and grain */
      if (!bump) { g.fillStyle = r() < 0.5 ? 'rgba(196,150,108,' + (0.04 + r() * 0.08) + ')' : 'rgba(255,248,236,' + (0.06 + r() * 0.1) + ')'; g.fillRect(0, y, w, bh); }
      for (let i = 0; i < 26; i++) { const yy = y + r() * bh; g.strokeStyle = bump ? 'rgba(60,60,60,0.35)' : 'rgba(150,110,78,0.10)'; g.lineWidth = 1 + r() * 1.5; g.beginPath(); g.moveTo(r() * w * 0.3, yy); g.bezierCurveTo(w * 0.4, yy + (r() - 0.5) * 8, w * 0.6, yy + (r() - 0.5) * 8, w, yy + (r() - 0.5) * 6); g.stroke(); }
      g.fillStyle = bump ? 'rgba(235,235,235,0.9)' : 'rgba(130,96,70,0.22)'; g.fillRect(0, y - 1.5, w, 3);   /* the board joint fin */
    }
    for (let i = 0; i < 1400; i++) { const s0 = 0.8 + Math.pow(r(), 3) * 4.5, x = r() * w, y = r() * h; g.fillStyle = bump ? 'rgba(10,10,10,0.9)' : 'rgba(110,80,60,0.6)'; g.beginPath(); g.ellipse(x, y, s0, s0 * 0.8, 0, 0, 7); g.fill(); }
    const wetTop = h - 1.7 * PXM, tideTop = h - 0.75 * PXM;
    if (!bump) {
      /* the wet foot: darker, with ragged tongues where the water sheets down */
      const gw = g.createLinearGradient(0, wetTop - 60, 0, h); gw.addColorStop(0, 'rgba(120,86,66,0)'); gw.addColorStop(0.12, 'rgba(120,86,66,0.32)'); gw.addColorStop(1, 'rgba(96,70,58,0.5)'); g.fillStyle = gw; g.fillRect(0, wetTop - 60, w, h - wetTop + 60);
      g.filter = 'blur(6px)'; for (let i = 0; i < 16; i++) { const x = r() * w, l = 60 + r() * 300; const gr = g.createLinearGradient(0, wetTop - l, 0, wetTop + 40); gr.addColorStop(0, 'rgba(120,86,66,0)'); gr.addColorStop(1, 'rgba(120,86,66,0.2)'); g.fillStyle = gr; g.fillRect(x, wetTop - l, 14 + r() * 30, l + 40); } g.filter = 'none';
      /* the tide band: green brown film, ragged top edge */
      g.fillStyle = 'rgba(96,112,70,0.34)'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += 16) g.lineTo(x, tideTop + Math.sin(x * 0.05) * 14 + (r() - 0.5) * 30); g.lineTo(w, h); g.closePath(); g.fill();
      g.fillStyle = 'rgba(70,84,56,0.22)'; g.fillRect(0, h - 0.25 * PXM, w, 0.25 * PXM);
      /* bright water films catching the light */
      for (let i = 0; i < 120; i++) { g.fillStyle = 'rgba(255,255,255,' + (0.1 + r() * 0.25) + ')'; g.fillRect(r() * w, wetTop + r() * (h - wetTop), 1.5 + r() * 2.5, 10 + r() * 50); }
    }
    for (let i = 0; i < 130; i++) {   /* barnacles: white cones below the tide line */
      const x = r() * w, y = tideTop + 30 + r() * (h - tideTop - 34), s0 = 2.5 + r() * 4.5;
      if (bump) { const gr = g.createRadialGradient(x, y, 0, x, y, s0); gr.addColorStop(0, '#202020'); gr.addColorStop(0.35, '#f8f8f8'); gr.addColorStop(1, 'rgba(128,128,128,0)'); g.fillStyle = gr; }
      else g.fillStyle = 'rgba(236,226,206,0.6)';
      g.beginPath(); g.arc(x, y, s0, 0, 7); g.fill();
    }
  };
  const pileMap = CH.canvasTex(THREE, PXM, TEXH, paintPile(false), [1, 1 / PILE_L]);
  const pileBump = CH.dataTex(THREE, PXM, TEXH, paintPile(true), [1, 1 / PILE_L]);
  pileMap.offset.set(0.5, 0.5); pileBump.offset.set(0.5, 0.5);
  const pileMat = new THREE.MeshStandardMaterial({ name: 'cast-concrete-precast-pile', color: 0xf2d4a8, map: pileMap, bumpMap: pileBump, bumpScale: 2.2, roughness: 0.82 });
  pileMat.userData.txSurface = 'concrete';
