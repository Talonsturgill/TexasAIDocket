  /* ---- A SMALL CLINIC: a one storey metal building, flat roof behind a capped parapet, ribbed cream siding, a blue band,
   * an aluminium storefront under an entry canopy on two posts, side windows and a rooftop unit with a fan. Never a house. */
  const ribs = (bump) => (g, w, h) => {
    g.fillStyle = bump ? '#808080' : '#f6ecd8'; g.fillRect(0, 0, w, h);
    const n = 40, p = w / n;
    for (let k = 0; k < n; k++) { const x = k * p, gr = g.createLinearGradient(x, 0, x + p, 0);
      if (bump) { gr.addColorStop(0, '#606060'); gr.addColorStop(0.2, '#ffffff'); gr.addColorStop(0.35, '#ffffff'); gr.addColorStop(0.5, '#606060'); gr.addColorStop(1, '#707070'); }
      else { gr.addColorStop(0, 'rgba(150,120,90,0.25)'); gr.addColorStop(0.25, 'rgba(255,255,255,0.35)'); gr.addColorStop(0.5, 'rgba(150,120,90,0.18)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); }
      g.fillStyle = gr; g.fillRect(x, 0, p, h); }
  };
  const sidingMat = new THREE.MeshStandardMaterial({ name: 'painted-metal-siding', map: tex(512, 256, ribs(false)), bumpMap: btex(512, 256, ribs(true)), bumpScale: 0.8, roughness: 0.5, metalness: 0.2 });
  const bandMat = new THREE.MeshStandardMaterial({ name: 'painted-metal-band', color: 0x2f6fa8, roughness: 0.4, metalness: 0.2 });
  const capMat = new THREE.MeshStandardMaterial({ name: 'galv-steel-downspout', color: 0xc9cdd2, roughness: 0.35, metalness: 0.75 });
  const copeMat = new THREE.MeshStandardMaterial({ name: 'painted-metal-coping', color: 0x2f6fa8, roughness: 0.38, metalness: 0.3 });
  const roofMat = new THREE.MeshStandardMaterial({ name: 'tpo-roof-membrane', color: 0xb9b0a4, roughness: 0.85 });
  const footMat = new THREE.MeshStandardMaterial({ name: 'conc-foundation', color: 0xbdb6aa, roughness: 0.9 });
  const glassMat = new THREE.MeshStandardMaterial({ name: 'storefront-glass', color: 0x1e4a72, roughness: 0.06, metalness: 0.7, envMapIntensity: 1.4 });
  const aluMat = new THREE.MeshStandardMaterial({ name: 'anodized-aluminium-mullion', color: 0xd8dde3, roughness: 0.3, metalness: 0.85 });
  const unitMat = new THREE.MeshStandardMaterial({ name: 'galv-steel-hvac', color: 0xb8bfc6, roughness: 0.4, metalness: 0.7 });
  const grilleMat = new THREE.MeshStandardMaterial({ name: 'black-rubber-fan-grille', color: 0x2c3442, roughness: 0.6 });
  const fanMat = new THREE.MeshStandardMaterial({ name: 'cast-aluminium-fan', color: 0x9aa4b0, roughness: 0.35, metalness: 0.8 });
  const fans = [];
  const CW = 16, CD = 10, CHT = 4.4;
  const clinic = () => {
    const g = new THREE.Group(), add = (m, x, y, z) => { m.position.set(x, y, z); g.add(m); return m; };
    add(TXT.roundedBox(CW + 0.2, 0.45, CD + 0.2, 0.08, footMat), 0, 0.22, 0);
    add(TXT.roundedBox(CW, CHT, CD, 0.22, sidingMat), 0, CHT / 2 + 0.2, 0);
    add(TXT.roundedBox(CW + 0.14, 0.55, CD + 0.14, 0.1, bandMat), 0, 3.35, 0);
    add(TXT.roundedBox(CW - 0.7, 0.12, CD - 0.7, 0.04, roofMat), 0, CHT + 0.24, 0);
    [CD / 2 - 0.12, -CD / 2 + 0.12].forEach((z) => add(TXT.roundedBox(CW + 0.3, 0.34, 0.32, 0.08, copeMat), 0, CHT + 0.45, z));
    [CW / 2 - 0.12, -CW / 2 + 0.12].forEach((x) => add(TXT.roundedBox(0.32, 0.34, CD + 0.3, 0.08, copeMat), x, CHT + 0.45, 0));
    const F = CD / 2;
    add(TXT.roundedBox(7.2, 2.7, 0.14, 0.04, glassMat), 0, 1.85, F + 0.02).userData.txBevel = false;
    [-3.6, -2.0, -0.75, 0.75, 2.0, 3.6].forEach((x) => add(TXT.roundedBox(0.16, 2.9, 0.24, 0.05, aluMat), x, 1.85, F + 0.08));
    [0.5, 3.2].forEach((y) => add(TXT.roundedBox(7.4, 0.16, 0.24, 0.05, aluMat), 0, y, F + 0.08));
    add(TXT.roundedBox(8.8, 0.32, 3.4, 0.1, copeMat), 0, 3.75, F + 1.7);
    add(TXT.roundedBox(8.9, 0.42, 0.18, 0.06, bandMat), 0, 3.72, F + 3.4);
    [-3.9, 3.9].forEach((x) => add(new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 3.6, 16), aluMat), x, 1.95, F + 3.1));
    add(TXT.roundedBox(3.2, 0.1, 5.0, 0.04, footMat), 0, 0.2, F + 2.4);
    [1, -1].forEach((s) => [-2.2, 2.2].forEach((z) => {
      add(TXT.roundedBox(0.2, 1.5, 2.6, 0.05, aluMat), s * (CW / 2 - 0.02), 2.0, z);
      add(TXT.roundedBox(0.16, 1.3, 2.4, 0.03, glassMat), s * (CW / 2 + 0.06), 2.0, z).userData.txBevel = false; }));
    [-6, 6].forEach((x) => { add(TXT.roundedBox(2.6, 1.4, 0.2, 0.05, aluMat), x, 2.1, F + 0.02); add(TXT.roundedBox(2.4, 1.2, 0.14, 0.03, glassMat), x, 2.1, F + 0.08).userData.txBevel = false; });
    [-CW / 2 + 0.3, CW / 2 - 0.3].forEach((x) => add(TXT.roundedBox(0.22, CHT, 0.22, 0.08, capMat), x, CHT / 2 + 0.2, F + 0.14));
    add(TXT.roundedBox(3.0, 1.3, 2.2, 0.14, unitMat), -3.2, CHT + 0.9, -1.4);
    add(new THREE.Mesh(new THREE.CylinderGeometry(0.78, 0.78, 0.08, 32), grilleMat), -3.6, CHT + 1.58, -1.4);
    const fan = new THREE.Group(); fan.position.set(-3.6, CHT + 1.66, -1.4); g.add(fan);
    for (let b = 0; b < 4; b++) { const bl = TXT.roundedBox(1.3, 0.05, 0.32, 0.03, fanMat); bl.rotation.y = b * Math.PI / 2; fan.add(bl); }
    fans.push(fan);
    add(TXT.roundedBox(1.2, 0.7, 1.2, 0.1, unitMat), 4.0, CHT + 0.6, -2.0);
    return g;
  };

