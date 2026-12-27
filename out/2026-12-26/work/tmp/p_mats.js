  /* ---- MATERIALS ---- */
  const paintRed = new THREE.MeshStandardMaterial({ name: 'steel-paint-boom-red', color: 0xd8432e, roughness: 0.42, metalness: 0.3 });
  const rope = new THREE.MeshStandardMaterial({ name: 'galv-steel-wire-rope', color: 0xa9b2bc, roughness: 0.38, metalness: 0.85 });
  const forged = new THREE.MeshStandardMaterial({ name: 'cast-steel-hook', color: 0x8d95a2, roughness: 0.32, metalness: 0.9 });
  const ropeTex = CH.canvasTex(THREE, 256, 64, (g, w, h) => {   /* three strand manila: twisted strands with a fibre tooth */
    g.fillStyle = '#c99b5c'; g.fillRect(0, 0, w, h); const r = CH.rng(77);
    for (let k = -4; k < 12; k++) { g.strokeStyle = 'rgba(90,58,28,0.55)'; g.lineWidth = 4; g.beginPath(); g.moveTo(k * 24, 0); g.lineTo(k * 24 + 40, h); g.stroke();
      g.strokeStyle = 'rgba(255,232,190,0.45)'; g.lineWidth = 3; g.beginPath(); g.moveTo(k * 24 + 9, 0); g.lineTo(k * 24 + 49, h); g.stroke(); }
    for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? 'rgba(80,50,20,0.25)' : 'rgba(255,240,210,0.25)'; g.fillRect(r() * w, r() * h, 3, 1); }
  }, [6, 1]);
  const manila = new THREE.MeshStandardMaterial({ name: 'manila-rope-fender', color: 0xffffff, map: ropeTex, roughness: 0.92 });
  manila.userData.txSurface = 'fabric';
  const rustTex = CH.canvasTex(THREE, 1024, 256, (g, w, h) => {
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); const r = CH.rng(909);
    for (let i = 0; i < 220; i++) { const x = r() * w, y0 = r() * h * 0.25, l = 30 + r() * h * 0.8, gr = g.createLinearGradient(0, y0, 0, y0 + l);
      gr.addColorStop(0, 'rgba(176,84,40,' + (0.25 + r() * 0.4) + ')'); gr.addColorStop(1, 'rgba(176,84,40,0)'); g.fillStyle = gr; g.fillRect(x, y0, 1 + r() * 5, l); }
    for (let i = 0; i < 50; i++) { g.fillStyle = 'rgba(255,255,255,' + (0.1 + r() * 0.2) + ')'; g.fillRect(r() * w, r() * h, 6 + r() * 30, 2 + r() * 8); }
    g.strokeStyle = 'rgba(20,30,70,0.55)'; g.lineWidth = 3; for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(k * w / 4, 0); g.lineTo(k * w / 4, h); g.stroke(); }
    g.beginPath(); g.moveTo(0, h * 0.5); g.lineTo(w, h * 0.5); g.stroke();
  }, [1 / 8, 1 / 2.6]);
  const hullMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-barge-hull', color: 0x2f56c4, map: rustTex, roughness: 0.6, metalness: 0.25 });
  const plateTex = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => {   /* deck plating: 1.5 x 6 m plates, weld seams, scuffs and rust bloom */
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); const r = CH.rng(311);
    for (let i = 0; i < 70; i++) { const x = r() * w, y = r() * h, q = 20 + r() * 90, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, 'rgba(170,90,50,' + (0.2 + r() * 0.3) + ')'); gr.addColorStop(1, 'rgba(170,90,50,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
    g.strokeStyle = 'rgba(40,40,60,0.6)'; g.lineWidth = 3;
    for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(0, k * h / 4); g.lineTo(w, k * h / 4); g.stroke(); }
    for (let k = 0; k <= 4; k++) { const o = (k % 2) * w / 2; for (let j = 0; j < 2; j++) { g.beginPath(); g.moveTo(o + j * w / 2 - 0.0, k * h / 4); g.lineTo(o + j * w / 2, (k + 1) * h / 4); g.stroke(); } }
    for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? 'rgba(50,50,70,0.18)' : 'rgba(255,255,255,0.2)'; g.fillRect(r() * w, r() * h, 2 + r() * 20, 1 + r() * 2); }
  }, [1 / 6, 1 / 6]);
  const deckMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-deck', color: 0x7f8db0, map: plateTex, roughness: 0.72, metalness: 0.2 });
  const strakeMat = new THREE.MeshStandardMaterial({ name: 'steel-paint-rubbing-strake', color: 0xf0e6d6, map: rustTex, roughness: 0.55, metalness: 0.25 });
