  /* THE FROSTED END: ground glass, a matte grain at true scale (no mark, no text) */
  const grain = (bump) => (g, w, h) => {
    g.fillStyle = bump ? '#808080' : '#dfe6f2'; g.fillRect(0, 0, w, h);
    const r3 = CH.rng(bump ? 31 : 32);
    for (let i = 0; i < 60000; i++) {
      const x = r3() * w, y = r3() * h, k = r3();
      g.fillStyle = bump ? (k < 0.5 ? 'rgba(255,255,255,0.5)' : 'rgba(0,0,0,0.5)') : (k < 0.5 ? 'rgba(255,255,255,0.55)' : 'rgba(120,140,190,0.22)');
      g.fillRect(x, y, 1 + (r3() < 0.2 ? 1 : 0), 1);
    }
    for (let i = 0; i < 40; i++) {   /* a soft mottle where the grinding grit sat */
      const x = r3() * w, y = r3() * h, rr = 20 + r3() * 60, gr = g.createRadialGradient(x, y, 0, x, y, rr);
      gr.addColorStop(0, bump ? 'rgba(255,255,255,0.12)' : 'rgba(150,165,210,0.10)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2);
    }
  };
  const frostCol = CH.canvasTex(THREE, 512, 512, grain(false), [2, 2.5]);
  const frostBump = CH.canvasTex(THREE, 512, 512, grain(true), [2, 2.5]); frostBump.colorSpace = THREE.NoColorSpace;
  const frostMat = new THREE.MeshStandardMaterial({ name: 'ground-glass-frost', map: frostCol, bumpMap: frostBump, bumpScale: 0.00002, roughness: 0.97, metalness: 0 });
  frostMat.userData.txSurface = false;
  let frosted = 0;
  base.traverse((m) => { if (m.isMesh && m.geometry && m.geometry.parameters && m.geometry.parameters.width === 0.02) { m.material = frostMat; frosted++; } });
  if (frosted !== 1) throw new Error('expected one frosted end on the base slide, found ' + frosted);