  /* THE UNDERPAD: a quilted absorbent bench pad, cerulean, its diamond emboss a bump map at true scale (12 mm cells) */
  const padPaint = (g, w, h, bump) => {
    if (!bump) { g.fillStyle = '#3a8fe4'; g.fillRect(0, 0, w, h); }
    else { g.fillStyle = '#808080'; g.fillRect(0, 0, w, h); }
    const r2 = CH.rng(bump ? 7 : 8);
    for (let i = 0; i < 9000; i++) {   /* paper fibre */
      const x = r2() * w, y = r2() * h, a = r2() * Math.PI, l = 3 + r2() * 9;
      g.strokeStyle = bump ? `rgba(${r2() < 0.5 ? 255 : 0},${r2() < 0.5 ? 255 : 0},${r2() < 0.5 ? 255 : 0},0.10)` : (r2() < 0.5 ? 'rgba(160,210,255,0.16)' : 'rgba(20,60,150,0.14)');
      g.lineWidth = 1; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
    }
    /* the quilting: pressed diamond lines, dark in the bump, a deeper blue in colour */
    g.lineWidth = bump ? 7 : 4; g.strokeStyle = bump ? 'rgba(0,0,0,0.85)' : 'rgba(18,52,140,0.35)';
    for (let k = -2; k <= 2; k++) {
      g.beginPath(); g.moveTo(k * w, 0); g.lineTo(k * w + w, h); g.stroke();
      g.beginPath(); g.moveTo(k * w + w, 0); g.lineTo(k * w, h); g.stroke();
    }
    if (bump) { const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w * 0.5); gr.addColorStop(0, 'rgba(255,255,255,0.35)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }
  };
  const PAD = 0.9, CELL = 0.012;
  const padCol = CH.canvasTex(THREE, 512, 512, (g, w, h) => padPaint(g, w, h, false), [PAD / CELL, PAD / CELL]);
  const padBump = CH.canvasTex(THREE, 512, 512, (g, w, h) => padPaint(g, w, h, true), [PAD / CELL, PAD / CELL]);
  padBump.colorSpace = THREE.NoColorSpace;
  const padMat = new THREE.MeshStandardMaterial({ name: 'paper-pad', map: padCol, bumpMap: padBump, bumpScale: 0.00004, roughness: 0.92, metalness: 0 });
  padMat.userData.txSurface = false;   /* the pass's relief is sized for metre objects; at 30 cm the paper's own emboss is the relief */
  const pad = new THREE.Mesh(new THREE.PlaneGeometry(PAD, PAD), padMat);
  pad.rotation.x = -Math.PI / 2; pad.rotation.z = 0.785; pad.receiveShadow = true; pad.userData.txBevel = false; R.scene.add(pad);