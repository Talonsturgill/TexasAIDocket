import re
D='out/2026-12-29/slides/slide-0%d.html'
def ed(n,subs):
    s=open(D%n).read()
    for a,b in subs:
        assert s.count(a)==1,(n,s.count(a),a[:70]); s=s.replace(a,b)
    open(D%n,'w').write(s)
ed(1,[
 ("  deskG.position.set(-0.58, 0, -1.95);",
  """  /* the kit's thin rack bars stop short of the legs from this lens, so the giant desk goes without them */
  { const box = new THREE.Box3(), gone = []; desk.updateMatrixWorld(true); desk.traverse((m) => { if (!m.isMesh || !m.geometry) return; m.geometry.computeBoundingBox(); box.copy(m.geometry.boundingBox).applyMatrix4(m.matrixWorld); const hy = (box.max.y - box.min.y) / BIG, cy = (box.max.y + box.min.y) / 2 / BIG; if (hy < 0.02 && Math.abs(cy - (DH - 0.17)) < 0.02) gone.push(m); });
    if (gone.length !== 3) throw new Error('expected three rack bars, found ' + gone.length); gone.forEach((m) => m.parent.remove(m)); }
  /* a soft dark contact under each sled foot, painted on black so its alpha really fades */
  { const ct = CH.canvasTex(THREE, 128, 256, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.filter = 'blur(14px)'; g.fillStyle = '#fff'; g.fillRect(w * 0.36, h * 0.12, w * 0.28, h * 0.76); g.filter = 'none'; }); ct.colorSpace = THREE.NoColorSpace;
    const cm = new THREE.MeshBasicMaterial({ name: 'sled-contact', color: 0x1c0a26, alphaMap: ct, transparent: true, opacity: 0.8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }); cm.userData.txSurface = false;
    [-1, 1].forEach((s) => { const c = new THREE.Mesh(new THREE.PlaneGeometry(0.17, DD + 0.1), cm); c.rotation.x = -Math.PI / 2; c.position.set(s * (DW / 2 - 0.12) + 0.012, 0.004, 0); c.name = 'sled-contact'; c.userData.noCast = true; c.castShadow = false; c.userData.txBevel = false; desk.add(c); }); }
  deskG.position.set(-0.58, 0, -1.95);"""),
 ("(0.15 + 0.25 * r()) + ')'; g.lineWidth = 1 + r() * 3;","(0.06 + 0.1 * r()) + ')'; g.lineWidth = 0.8 + r() * 1.6;"),
])
ed(5,[
 ("emissiveIntensity: near ? 0.72 : 1.2 });","emissiveIntensity: near ? 0.5 : 1.2 });\n    if (near) backlight(faceMat);"),
 ("  const litSheet = (w, h, seed, curl, near) => {",
  """  /* the window stands behind the near sheet: its light comes through the stock as a warm bright field at the upper right,
   * a mullion's soft shadow crosses it, and the foot falls off into the hall's own violet */
  const backlight = (m) => { [['map', false], ['emissiveMap', true]].forEach(([slot, em]) => { const src = m[slot].image, c = document.createElement('canvas'); c.width = src.width; c.height = src.height; const g = c.getContext('2d'), w = c.width, h = c.height; g.drawImage(src, 0, 0);
      g.globalCompositeOperation = 'multiply'; const a = g.createLinearGradient(w, 0, w * 0.1, h); a.addColorStop(0, '#ffffff'); a.addColorStop(0.42, em ? '#c9c9c9' : '#eef3ee'); a.addColorStop(1, em ? '#4c4c5c' : '#b9a6cf'); g.fillStyle = a; g.fillRect(0, 0, w, h);
      g.filter = 'blur(' + Math.round(w * 0.014) + 'px)'; g.fillStyle = em ? 'rgba(70,70,90,0.55)' : 'rgba(150,130,180,0.4)'; g.save(); g.translate(w * 0.62, h * 0.4); g.rotate(0.32); g.fillRect(-w * 0.035, -h, w * 0.07, h * 2); g.fillRect(-w, -h * 0.02, w * 2, h * 0.04); g.restore(); g.filter = 'none';
      if (!em) { g.globalCompositeOperation = 'soft-light'; const b = g.createRadialGradient(w * 0.75, h * 0.2, 10, w * 0.75, h * 0.2, w * 0.8); b.addColorStop(0, 'rgba(255,226,170,0.9)'); b.addColorStop(1, 'rgba(255,226,170,0)'); g.fillStyle = b; g.fillRect(0, 0, w, h); }
      const t = new THREE.CanvasTexture(c); t.colorSpace = m[slot].colorSpace; t.anisotropy = 8; m[slot] = t; }); };
  const litSheet = (w, h, seed, curl, near) => {"""),
 ("g.fillRect(0.12 * w * 0, 0","g.fillRect(0.12 * w * 0, 0") if False else ("opacity: near ? 0.85 : 1, toneMapped","opacity: near ? 0.2 : 1, toneMapped"),
 ("for (let y = 0.1; y < 0.92; y += 0.034) { const bw = (0.6 + 0.16 * rc()) * w;","for (let y = 0.1; y < 0; y += 0.034) { const bw = (0.6 + 0.16 * rc()) * w;"),
 ("new THREE.PointLight(CH.ACCENT, 12, 6, 2)","new THREE.PointLight(CH.ACCENT, 4, 6, 2)"),
 ("transparent: true, opacity: 0.64, depthWrite","transparent: true, opacity: 0.34, depthWrite"),
 ("transparent: true, opacity: 0.38, depthWrite","transparent: true, opacity: 0.55, depthWrite"),
 ("g.filter = 'blur(14px)'; g.fillStyle = 'rgba(255,255,255,1)'; g.beginPath(); g.moveTo(w * 0.32","g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.filter = 'blur(14px)'; g.fillStyle = 'rgba(255,255,255,1)'; g.beginPath(); g.moveTo(w * 0.32"),
 ("new THREE.PointLight(CH.ACCENT, 3.5, 2.5, 2)","new THREE.PointLight(CH.ACCENT, 1.5, 2.5, 2)"),
 ("face.castShadow = back.castShadow = true; face.receiveShadow","face.castShadow = back.castShadow = !near; if (near) face.userData.noCast = back.userData.noCast = true; face.receiveShadow"),
 ("    pg.position.set(0, -PH - 0.012, 0);","    { const big = p.state === 'all' && p !== nearLit ? 1.4 : 1; pg.scale.setScalar(big); pg.position.set(0, -PH * big - 0.012, big > 1 ? 0.03 : 0); }"),
])
ed(9,[
 ("  const line = (L, k) => L ? { x: BX, z: B0 - k * PITCH }","  const line = (L, k) => L ? { x: BX, z: zB(k) }"),
 ("  table(0, 0.62,","  const zB = (k) => B0 - k * PITCHB - Math.floor(k / 7) * GAPB;   /* the far table seats its lamps in sevens, with a clear break between groups */\n  table(0, 0.62,"),
 ("B0 - (NB - 1) * PITCH - 0.9);","zB(NB - 1) - 0.9);"),
 ("const PITCH = 1.2; ","const PITCHB = 1.0, GAPB = 1.5;\nconst PITCH = 1.2; "),
 ("lamps.filter((lp) => /^lamp-A[1-4]$/.test(lp.name))","lamps.filter((lp) => /^lamp-A[2-4]$/.test(lp.name))"),
 ("opacity: 0.85 - i * 0.12, polygonOffset","opacity: 0.4 - i * 0.08, polygonOffset"),
 ("PLIFT = 0.009;","PLIFT = 0.0035;"),
 ("const RIM = 0.014;","const RIM = 0.0022;"),
 ("[[0.12, 0.082, 0.7, 0.06], [0.12, 0.395, 0.5, 0.042]]","[[0.12, 0.072, 0.76, 0.078], [0.12, 0.383, 0.56, 0.06]]"),
 ("  page.rotation.set(-Math.PI / 2, 0, -0.2);",
  """  /* the figure on this page is described in words, a rule and four indented lines, never a row of swatches */
  { const ft = CH.canvasTex(THREE, 768, 200, (g, w, h) => { const r = CH.rng(19); g.fillStyle = '#fbf1dc'; g.fillRect(0, 0, w, h); g.fillStyle = '#4a2a5e'; g.fillRect(6, 14, 8, h - 28);
      for (let n = 0; n < 4; n++) { let p = 50; const e = w * (n === 3 ? 0.6 : 0.97); while (p < e - 8) { const q = Math.min(e - p, 16 + r() * 64); g.beginPath(); g.roundRect(p, 22 + n * 45, q, 19, 8); g.fill(); p += q + 11; } } });
    const fm = new THREE.MeshPhysicalMaterial({ name: 'paper-page-described-figure', map: ft, roughness: 0.9 }); fm.userData.txSurface = false;
    const f = new THREE.Mesh(new THREE.PlaneGeometry(0.79 * PW, 0.165 * PH), fm); f.position.set(0, PH * (1 - 0.725), 0.0009 * Math.sqrt(PS) + 0.0003); f.userData.txBevel = false; f.userData.noCast = true; f.castShadow = null; f.name = 'described-figure'; page.add(f); }
  page.rotation.set(-Math.PI / 2, 0, -0.2);"""),
 ("  /* ---- THE PENCIL lying across it:",
  """  /* the near lamp's own shadow, dark and attached under its foot, falling a little away from the window side */
  { const m = new THREE.MeshBasicMaterial({ name: 'lamp-foot-contact', map: softTex(0.3, 0.3, [70, 20, 60, 0.85]), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }); m.userData.txSurface = false;
    const c = new THREE.Mesh(new THREE.PlaneGeometry(0.31 * S, 0.27 * S), m); c.rotation.x = -Math.PI / 2; c.position.set(0.02, TOP + 0.0012, 0.0); c.userData.txBevel = false; c.userData.noCast = true; c.name = 'lamp-foot-contact'; R.scene.add(c); }
  /* ---- THE PENCIL lying across it:"""),
])
