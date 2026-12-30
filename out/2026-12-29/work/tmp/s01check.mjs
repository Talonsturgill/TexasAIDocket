
import * as THREE from '/x/js/three.module.min.js';
import { init } from '/x/js/txthree.js';
import { initKit } from '/x/js/txkit.js';

/* THE SCALE, stated: a student desk's writing surface stands at 0.756 m (the kit's student_desk). The giant desk is the
 * chassis's oversized_desk (top at 0.775 m at scale 1) scaled by BIG so its top stands at twice the student desk's. */
const STUDENT_TOP = 0.756, BIG = 2 * STUDENT_TOP / 0.776;
/* THE ROOM: 9 m wide, 10 m deep, walls 7 m tall so no ceiling line crosses the type, back wall at z = -5, the window wall at x = -4.5 */
const RW = 9, RD = 10, RH = 7.0, WX = -RW / 2;
/* THE SUN: low, through the left wall's windows, a touch from the front so the sheet's face is raked, never flat lit */
const SUN = { az: -50, el: 20 };

window.renderReady = (async () => {
  if (Object.keys(window.FIG).length) throw new Error('frame 1 carries no figures: ' + Object.keys(window.FIG).join(','));
  const TXT = init(THREE);
  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: 'A reading desk', counter: '01 / 09', src: 'c2 c10 c13', fit: { min: 84, max: 100, maxLines: 2 } });
  const R = CH.stage(TXT, gl, W, { fov: 48, fog: 0, near: 0.05, far: 200 });
  const rr = CH.rng(1229);

  /* ---- THE CAMERA: low, eye 1.0 m, three quarter from the front right ---- */
  const CAM = [0.6, 1.0, 3.4], LOOK = [-0.6, 1.3, -1.6], FOV = 48;
  TXT.frame(R, { fov: FOV, from: CAM, look: LOOK });

  /* ---- THE LIGHT AND THE ROOM ---- */
  const W2 = Object.assign({}, W, { clouds: 0.2, sunDisc: 0, horizonGlow: 1.2 });
  TXT.sky(R, W2);
  TXT.interior(R, { w: RW, d: RD, h: RH, floor: 'concrete', wall: 0xf4a868, trim: 0x6b3a3e, window: null, ceiling: false, light: 0.5 });
  /* the room's own left wall is replaced by the window wall below, which casts */
  R.room.children.slice().forEach((m) => { if (m.position && Math.abs(m.position.x - WX) < 0.01) R.room.remove(m); });
  /* THE BACK WALL'S PLASTER: lime plaster with a fine sand grain and soft trowel sweeps, its relief in the bump, so the
   * raking sun shows the tooth; no mottle, so the quiet the type sits in is a wall and not a blotch */
  { const plPaint = (kind) => (g, w, h) => {
      const r = CH.rng(kind === 'col' ? 301 : 302); g.fillStyle = kind === 'col' ? '#f4a868' : '#808080'; g.fillRect(0, 0, w, h);
      for (let n = 0; n < 60; n++) { const x = r() * w, y = r() * h, rad = 80 + r() * 220; g.strokeStyle = kind === 'col' ? 'rgba(255,214,170,0.05)' : 'rgba(255,255,255,0.10)'; g.lineWidth = 18 + r() * 30; g.beginPath(); g.arc(x, y, rad, r() * 6, r() * 6 + 0.6 + r() * 0.8); g.stroke(); }
      for (let n = 0; n < 90000; n++) { const lt = r() > 0.5; g.fillStyle = kind === 'col' ? (lt ? 'rgba(255,226,196,0.10)' : 'rgba(150,70,60,0.08)') : (lt ? 'rgba(255,255,255,0.32)' : 'rgba(0,0,0,0.32)'); g.fillRect(r() * w, r() * h, 1 + r() * 2.2, 1 + r() * 2.2); }
      if (kind !== 'col') for (let n = 0; n < 14; n++) { g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 1.2; let x = r() * w, y = r() * h; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (r() - 0.5) * 40; y += 10 + r() * 30; g.lineTo(x, y); } g.stroke(); }   /* a few hairline settling cracks */
    };
    const pC = CH.canvasTex(THREE, 1024, 1024, plPaint('col'), [5, 4]), pB = CH.canvasTex(THREE, 1024, 1024, plPaint('bump'), [5, 4]); pB.colorSpace = THREE.NoColorSpace;
    const backM = new THREE.MeshStandardMaterial({ name: 'lime-plaster-wall', color: 0xffffff, map: pC, bumpMap: pB, bumpScale: 2.2, roughness: 0.94 });
    backM.userData.txSurface = false;
    R.room.children.forEach((m) => { if (m.isMesh && m.position && Math.abs(m.position.z + RD / 2) < 0.01 && m.geometry && Math.abs(m.position.y - RH / 2) < 0.01) m.material = backM; }); }
  R.scene.environmentIntensity = 0.26;
  /* the sun's bounce off the waxed oak: a low warm fill from below, so the shade stays apricot and violet, never black */
  R.scene.add(new THREE.HemisphereLight(0xffc49a, 0xff8a52, 0.4));

  /* THE OAK FLOOR: 90 mm boards running toward the board, random lengths, dark seams, a waxed sheen worn matte in a lane */
  const FLOOR_M = 3.6;
  const floorPaint = (kind) => (g, w, h) => {
    const r = CH.rng(77), pw = w / (FLOOR_M / 0.09);
    g.fillStyle = kind === 'bump' ? '#a0a0a0' : kind === 'rough' ? '#6a6a6a' : '#c98a4c'; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += pw) {
      let y = -r() * 400;
      while (y < h) {
        const L = (0.5 + r() * 1.9) / FLOOR_M * h, tone = r();
        if (kind === 'col') {
          const c = [[214, 146, 86], [196, 124, 70], [226, 160, 98], [184, 112, 64], [205, 136, 80]][Math.floor(tone * 5)];
          g.fillStyle = 'rgb(' + c.join(',') + ')'; g.fillRect(x, y, pw, L);
          for (let k = 0; k < 9; k++) { g.strokeStyle = 'rgba(120,58,40,' + (0.06 + 0.1 * r()) + ')'; g.lineWidth = 0.8 + r() * 1.6; const gx = x + r() * pw; g.beginPath(); g.moveTo(gx, y); g.bezierCurveTo(gx + (r() - 0.5) * 8, y + L * 0.3, gx + (r() - 0.5) * 8, y + L * 0.7, gx + (r() - 0.5) * 6, y + L); g.stroke(); }
          g.fillStyle = 'rgba(70,30,40,0.55)'; g.fillRect(x, y, pw, 2.2); g.fillRect(x, y, 2, L);
        } else if (kind === 'bump') {
          g.fillStyle = 'rgba(0,0,0,0.85)'; g.fillRect(x, y, pw, 3); g.fillRect(x, y, 2.5, L);
          for (let k = 0; k < 4; k++) { g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x + r() * pw, y + r() * L, 1, L * 0.3 * r()); }
        } else {
          g.fillStyle = 'rgba(' + (r() > 0.5 ? '255,255,255' : '0,0,0') + ',' + (0.05 + 0.08 * r()) + ')'; g.fillRect(x, y, pw, L);
        }
        y += L;
      }
    }
    if (kind !== 'bump') {
      /* the scuffed lane, scattered scuffs and a few heel marks */
      for (let n = 0; n < 2600; n++) { g.fillStyle = kind === 'rough' ? 'rgba(255,255,255,0.10)' : 'rgba(255,226,190,0.07)'; const x = r() * w, y = r() * h; g.fillRect(x, y, 2 + r() * 30, 1 + r() * 2); }
      for (let n = 0; n < 60; n++) { g.strokeStyle = kind === 'rough' ? 'rgba(255,255,255,0.2)' : 'rgba(60,24,40,0.12)'; g.lineWidth = 1.5 + r() * 2; g.beginPath(); const x = r() * w, y = r() * h; g.arc(x, y, 6 + r() * 30, r() * 6, r() * 6 + 1.4); g.stroke(); }
    }
  };
  const rep = 14 / FLOOR_M;
  const fMap = CH.canvasTex(THREE, 2048, 2048, floorPaint('col'), [rep, rep]);
  const fBump = CH.canvasTex(THREE, 2048, 2048, floorPaint('bump'), [rep, rep]); fBump.colorSpace = THREE.NoColorSpace;
  const fRough = CH.canvasTex(THREE, 2048, 2048, floorPaint('rough'), [rep, rep]); fRough.colorSpace = THREE.NoColorSpace;
  const floorMat = new THREE.MeshPhysicalMaterial({ name: 'oak-floor-boards', map: fMap, bumpMap: fBump, bumpScale: 1.6, roughnessMap: fRough, roughness: 0.62, clearcoat: 0.35, clearcoatRoughness: 0.32 });
  floorMat.userData.txSurface = 'wood';
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), floorMat); floor.rotation.x = -Math.PI / 2; floor.position.y = 0.002; floor.receiveShadow = true; floor.name = 'oak-floor'; R.room.add(floor);

  /* THE WINDOW WALL: three tall wood sash windows with deep plaster reveals, built as solid pieces so the sun casts their shape */
  const plaster = new THREE.MeshStandardMaterial({ name: 'plaster-wall', color: 0xf4a868, roughness: 0.92 });
  const sashPaint = new THREE.MeshPhysicalMaterial({ name: 'sash-paint', color: 0xf4e3c6, roughness: 0.45, clearcoat: 0.3 });
  const glassM = new THREE.MeshPhysicalMaterial({ name: 'window-glass', color: 0xfff3e0, roughness: 0.03, transparent: true, opacity: 0.12, clearcoat: 1, depthWrite: false });
  glassM.userData.txSurface = false;
  const WT = 0.32, WIN = [{ z: -3.35 }, { z: -1.45 }, { z: 0.45 }, { z: 2.35 }], WW = 1.22, SILL = 0.82, HEAD = 3.62;
  const wallG = new THREE.Group(); wallG.name = 'window-wall';
  const piece = (y0, y1, z0, z1) => { const b = TXT.roundedBox(WT, y1 - y0, z1 - z0, 0.012, plaster); b.position.set(WX - WT / 2 + 0.1, (y0 + y1) / 2, (z0 + z1) / 2); wallG.add(b); };
  piece(0, SILL, -RD / 2 - 1, RD / 2 + 3); piece(HEAD, 14, -RD / 2 - 1, RD / 2 + 3);   /* tall, so no sun spills over the top onto the back wall behind the type */
  let zc = -RD / 2 - 1; WIN.forEach((w) => { piece(SILL, HEAD, zc, w.z - WW / 2); zc = w.z + WW / 2; }); piece(SILL, HEAD, zc, RD / 2 + 3);
  const FX = WX + 0.06;   /* the sash plane, set into the reveal */
  const shadeRings = [];
  WIN.forEach((w, i) => {
    const g = new THREE.Group(); g.position.set(FX, 0, w.z);
    const fr = (y, h, z, d) => { const b = TXT.roundedBox(0.07, h, d, 0.008, sashPaint); b.position.set(0, y, z); g.add(b); };
    fr(SILL + 0.04, 0.08, 0, WW); fr(HEAD - 0.04, 0.08, 0, WW);
    fr((SILL + HEAD) / 2, HEAD - SILL, -WW / 2 + 0.04, 0.08); fr((SILL + HEAD) / 2, HEAD - SILL, WW / 2 - 0.04, 0.08);
    const mid = SILL + (HEAD - SILL) * 0.5; fr(mid, 0.09, 0, WW);           /* the meeting rail */
    for (const yy of [SILL + (HEAD - SILL) * 0.25, SILL + (HEAD - SILL) * 0.75]) { const b = TXT.roundedBox(0.04, 0.03, WW - 0.1, 0.006, sashPaint); b.position.set(0.01, yy, 0); g.add(b); }
    { const b = TXT.roundedBox(0.04, HEAD - SILL - 0.1, 0.03, 0.006, sashPaint); b.position.set(0.01, (SILL + HEAD) / 2, 0); g.add(b); }
    const gl1 = new THREE.Mesh(new THREE.PlaneGeometry(WW - 0.1, HEAD - SILL - 0.1), glassM); gl1.rotation.y = Math.PI / 2; gl1.position.set(0.0, (SILL + HEAD) / 2, 0); gl1.castShadow = false; gl1.userData.noCast = true; g.add(gl1);
    /* the stool and apron */
    const st = TXT.roundedBox(0.2, 0.045, WW + 0.16, 0.01, sashPaint); st.position.set(0.12, SILL - 0.01, 0); g.add(st);
    /* a canvas roller shade, rolled up at the head, with its pull ring on a cord */
    const roll = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, WW - 0.06, 24), new THREE.MeshStandardMaterial({ name: 'shade-canvas', color: 0xf0d7a8, roughness: 0.9 }));
    roll.rotation.x = Math.PI / 2; roll.position.set(0.11, HEAD - 0.1, 0); g.add(roll);
    const pull = new THREE.Group(); pull.position.set(0.11, HEAD - 0.14, 0.0);
    const cord = new THREE.Mesh(new THREE.CylinderGeometry(0.003, 0.003, 0.42, 8), new THREE.MeshStandardMaterial({ name: 'cotton-cord', color: 0xf2e4c8, roughness: 0.9 })); cord.position.y = -0.21; pull.add(cord);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.025, 0.006, 10, 28), new THREE.MeshStandardMaterial({ name: 'brass-ring', color: CH.BRASS, metalness: 0.9, roughness: 0.3 })); ring.position.y = -0.445; ring.rotation.y = Math.PI / 2; pull.add(ring);
    g.add(pull); shadeRings.push(pull);
    wallG.add(g);
  });
  wallG.traverse((m) => { if (m.isMesh && !m.userData.noCast) { m.castShadow = true; m.receiveShadow = true; } });
  R.room.add(wallG);

  /* THE VIEW OUT: late sun over a schoolyard, painted soft and held under white, past the wall */
  const outT = CH.canvasTex(THREE, 1024, 512, (g, w, h) => {
    const sk = g.createLinearGradient(0, 0, 0, h); sk.addColorStop(0, '#8fa2f2'); sk.addColorStop(0.45, '#f6c7a0'); sk.addColorStop(0.62, '#ffd9a4'); sk.addColorStop(0.63, '#c98b5a'); sk.addColorStop(1, '#a86a48');
    g.fillStyle = sk; g.fillRect(0, 0, w, h);
    const r = CH.rng(5); g.filter = 'blur(10px)';
    for (let i = 0; i < 26; i++) { const x = r() * w, y = h * 0.6 - r() * 30, s = 30 + r() * 70; g.fillStyle = 'rgba(' + (120 + r() * 40) + ',' + (98 + r() * 30) + ',' + (80 + r() * 30) + ',0.85)'; g.beginPath(); g.ellipse(x, y - s * 0.4, s, s * 0.7, 0, 0, 7); g.fill(); }
    g.filter = 'none';
  });
  const outM = new THREE.MeshBasicMaterial({ map: outT, fog: false }); outM.color.setScalar(1.25); outM.userData.txSurface = false;
  const view = new THREE.Mesh(new THREE.PlaneGeometry(30, 12), outM); view.rotation.y = Math.PI / 2; view.position.set(WX - 6, 3.2, 0); view.userData.noCast = true; R.scene.add(view);

  /* A LIVE OAK BRANCH just outside the rearmost window, its leaves in the sun's path, so the patches dapple and stir */
  const leafT = CH.canvasTex(THREE, 512, 512, (g, w, h) => {
    const r = CH.rng(31); g.clearRect(0, 0, w, h);
    g.strokeStyle = 'rgba(60,40,30,1)'; g.lineWidth = 14; g.beginPath(); g.moveTo(0, h * 0.9); g.bezierCurveTo(w * 0.3, h * 0.7, w * 0.5, h * 0.55, w * 0.95, h * 0.3); g.stroke();
    for (let i = 0; i < 520; i++) { const t = r(), x = t * w * 0.95 + (r() - 0.5) * 160, y = h * (0.9 - 0.6 * t) + (r() - 0.5) * 190; g.fillStyle = 'rgba(70,90,40,1)'; g.beginPath(); g.ellipse(x, y, 7 + r() * 8, 4 + r() * 4, r() * 3, 0, 7); g.fill(); }
  });
  const leafM = new THREE.MeshStandardMaterial({ name: 'live-oak-leaves', map: leafT, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.8 }); leafM.userData.txSurface = false;
  const branch = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.6), leafM); branch.rotation.y = Math.PI / 2; branch.position.set(WX - 1.4, 2.9, -2.2); branch.castShadow = true; branch.name = 'oak-branch'; R.scene.add(branch);

  /* THE CHALKBOARD: slate green, wiped clean with the ghost of the wipe in it, an oak frame and a tray with chalk and a felt eraser */
  const BZ = -RD / 2 + 0.1, BX0 = -3.6, BX1 = 3.2, BY0 = 0.95, BY1 = 2.08;
  const boardT = CH.canvasTex(THREE, 2048, 512, (g, w, h) => {
    g.fillStyle = '#2f5b3a'; g.fillRect(0, 0, w, h);
    const r = CH.rng(9);
    for (let i = 0; i < 6000; i++) { g.fillStyle = r() > 0.5 ? 'rgba(255,255,255,0.025)' : 'rgba(0,20,10,0.05)'; g.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 3); }
    g.filter = 'blur(6px)';
    for (let i = 0; i < 46; i++) { const x = r() * w, y = r() * h, rad = 60 + r() * 160; g.strokeStyle = 'rgba(230,240,225,' + (0.035 + 0.045 * r()) + ')'; g.lineWidth = 30 + r() * 40; g.beginPath(); g.arc(x, y, rad, r() * 6, r() * 6 + 1.2 + r()); g.stroke(); }
    g.filter = 'none';
    g.fillStyle = 'rgba(240,240,230,0.06)'; g.fillRect(0, h - 40, w, 40);   /* dust settled toward the tray */
  });
  const board = new THREE.Mesh(new THREE.PlaneGeometry(BX1 - BX0, BY1 - BY0), new THREE.MeshStandardMaterial({ name: 'slate-chalkboard', map: boardT, roughness: 0.88 }));
  board.material.userData.txSurface = false; board.position.set((BX0 + BX1) / 2, (BY0 + BY1) / 2, BZ + 0.012); board.receiveShadow = true; R.room.add(board);
  const oak = CH.woodMat(THREE, 0xb56a35, [2, 1], 12, { roughness: 0.5, clearcoat: 0.3 }); oak.name = 'oak-trim';
  const bf = (w, h, x, y) => { const b = TXT.roundedBox(w, h, 0.05, 0.012, oak); b.position.set(x, y, BZ + 0.025); b.castShadow = true; b.receiveShadow = true; R.room.add(b); };
  bf(BX1 - BX0 + 0.16, 0.08, (BX0 + BX1) / 2, BY1 + 0.04); bf(0.08, BY1 - BY0 + 0.16, BX0 - 0.04, (BY0 + BY1) / 2); bf(0.08, BY1 - BY0 + 0.16, BX1 + 0.04, (BY0 + BY1) / 2);
  { const t = TXT.roundedBox(BX1 - BX0 + 0.16, 0.035, 0.11, 0.01, oak); t.position.set((BX0 + BX1) / 2, BY0 - 0.02, BZ + 0.055); t.castShadow = t.receiveShadow = true; R.room.add(t);
    const chalkM = new THREE.MeshStandardMaterial({ name: 'chalk-stick', color: 0xfbf4e6, roughness: 0.95 });
    for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.0055, 0.0055, 0.05 + rr() * 0.04, 12), chalkM); c.rotation.z = Math.PI / 2; c.rotation.y = (rr() - 0.5) * 0.6; c.position.set(-1.6 + i * 0.12 + rr() * 0.05, BY0 + 0.004, BZ + 0.06); c.castShadow = true; R.room.add(c); }
    const er = new THREE.Group(); er.position.set(1.2, BY0 + 0.0, BZ + 0.06);
    const eb = TXT.roundedBox(0.13, 0.025, 0.05, 0.006, oak); eb.position.y = 0.032; er.add(eb);
    const ef = TXT.roundedBox(0.13, 0.02, 0.05, 0.008, new THREE.MeshStandardMaterial({ name: 'felt-eraser', color: 0x9aa0a8, roughness: 1 })); ef.position.y = 0.01; er.add(ef); er.traverse((m) => { if (m.isMesh) m.castShadow = true; }); R.room.add(er); }

  /* THE MAP CASE over the board: an oak strip with three rolled pull down maps, their canvas edges and pull rings */
  { const MY = BY1 + 0.16, mc = TXT.roundedBox(4.2, 0.16, 0.16, 0.02, oak); mc.position.set(-0.6, MY, BZ + 0.08); mc.castShadow = mc.receiveShadow = true; R.room.add(mc);
    const canvasM = new THREE.MeshStandardMaterial({ name: 'map-canvas', color: 0xf4dfb4, roughness: 0.85 });
    [-1.9, -0.6, 0.7].forEach((x) => { const lip = TXT.roundedBox(1.2, 0.05, 0.02, 0.008, canvasM); lip.position.set(x, MY - 0.1, BZ + 0.15); R.room.add(lip);
      const rg = new THREE.Mesh(new THREE.TorusGeometry(0.022, 0.006, 10, 24), new THREE.MeshStandardMaterial({ name: 'brass-ring', color: CH.BRASS, metalness: 0.9, roughness: 0.3 })); rg.position.set(x, MY - 0.15, BZ + 0.16); R.room.add(rg); }); }
  /* THE TYPE'S QUIET: the board and its map case stand wholly under the dek */
  { const dk = document.getElementById('dek').getBoundingClientRect(), yb = Math.min(CH.project(THREE, R, [BX0, BY1 + 0.26, BZ])[1], CH.project(THREE, R, [1.6, BY1 + 0.26, BZ])[1]);
    if (yb < dk.bottom + 24) throw new Error('the board top at y ' + yb.toFixed(0) + ' crosses the dek, which ends at ' + dk.bottom.toFixed(0)); }

  /* THE WAINSCOT: painted beadboard to the chair rail along the back wall, a deep terracotta */
  { const bbT = CH.canvasTex(THREE, 1024, 256, (g, w, h) => { g.fillStyle = '#c8603f'; g.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 18) { g.fillStyle = 'rgba(60,20,40,0.35)'; g.fillRect(x, 0, 2, h); g.fillStyle = 'rgba(255,200,170,0.16)'; g.fillRect(x + 3, 0, 2, h); } }, [6, 1]);
    const bb = new THREE.Mesh(new THREE.PlaneGeometry(RW, 0.88), new THREE.MeshStandardMaterial({ name: 'beadboard-paint', map: bbT, roughness: 0.6 })); bb.position.set(0, 0.44 + 0.12, BZ + 0.004); bb.receiveShadow = true; R.room.add(bb);
    const rail = TXT.roundedBox(RW, 0.05, 0.04, 0.01, oak); rail.position.set(0, 1.02, BZ + 0.02); rail.receiveShadow = true; R.room.add(rail); }
  /* THE PICTURE RAIL: an oak moulding high on the back wall, set where it projects above the kicker, never through the type */
  { const kk = document.querySelector('.kick'), kt = kk ? kk.getBoundingClientRect().top : 80, target = Math.max(18, kt - 26);
    let PY = 3.0; for (let y = 3.0; y < RH - 0.1; y += 0.02) { const a = CH.project(THREE, R, [-3.5, y, BZ])[1], b = CH.project(THREE, R, [3.5, y, BZ])[1]; if (Math.max(a, b) < target) { PY = y; break; } PY = y; }
    const hk = document.getElementById('hook').getBoundingClientRect();
    if (Math.max(CH.project(THREE, R, [-3.5, PY - 0.06, BZ])[1], CH.project(THREE, R, [3.5, PY - 0.06, BZ])[1]) > hk.top - 10) throw new Error('the picture rail crosses the headline');
    const pr = TXT.roundedBox(RW, 0.07, 0.05, 0.014, oak); pr.position.set(0, PY, BZ + 0.03); pr.castShadow = pr.receiveShadow = true; pr.name = 'picture-rail'; R.room.add(pr);
    const lip = TXT.roundedBox(RW, 0.02, 0.07, 0.008, oak); lip.position.set(0, PY + 0.035, BZ + 0.04); lip.castShadow = true; R.room.add(lip);
    /* two brass hooks with their picture wires hanging empty, a classroom between terms */
    const brassM = new THREE.MeshStandardMaterial({ name: 'brass-hook', color: CH.BRASS, metalness: 0.9, roughness: 0.32 });
    [-2.4, 1.9].forEach((x) => { const hkm = new THREE.Mesh(new THREE.TorusGeometry(0.02, 0.005, 8, 18, Math.PI), brassM); hkm.position.set(x, PY + 0.03, BZ + 0.07); hkm.rotation.z = Math.PI; hkm.castShadow = true; R.room.add(hkm);
      const wire = new THREE.Mesh(new THREE.CylinderGeometry(0.0018, 0.0018, 0.5, 6), brassM); wire.position.set(x, PY - 0.22, BZ + 0.06); wire.castShadow = true; R.room.add(wire); }); }

  /* ---- THE GIANT DESK: the chassis's oversized_desk at twice size, given a thick worn walnut slab under its laminate ---- */
  const DW = 1.2, DD = 0.9, DH = 0.775;
  const deskG = new THREE.Group(); deskG.name = 'giant-desk-group';
  const desk = K.make('oversized_desk', { w: DW }); desk.scale.setScalar(BIG); deskG.add(desk);
  /* the edge: dark walnut, its grain running along the edge, worn pale on the front arris where forearms rest */
  const edgeT = CH.canvasTex(THREE, 2048, 256, (g, w, h) => {
    const r = CH.rng(61); g.fillStyle = '#4c2232'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) { g.strokeStyle = 'rgba(' + (r() > 0.5 ? '120,62,58' : '36,14,30') + ',' + (0.15 + 0.25 * r()) + ')'; g.lineWidth = 1 + r() * 3; const y = r() * h; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * 0.3, y + (r() - 0.5) * 30, w * 0.7, y + (r() - 0.5) * 30, w, y + (r() - 0.5) * 20); g.stroke(); }
    for (let i = 0; i < 1400; i++) { const x = r() * w, y = r() * h * 0.28; g.fillStyle = 'rgba(206,150,110,' + (0.05 + 0.18 * r() * (1 - y / (h * 0.28))) + ')'; g.fillRect(x, y, 4 + r() * 60, 1 + r() * 2); }
    for (let i = 0; i < 90; i++) { g.strokeStyle = 'rgba(230,180,140,0.22)'; g.lineWidth = 1; const x = r() * w, y = r() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 8 + r() * 40, y + (r() - 0.5) * 6); g.stroke(); }
  }, [1, 1]);
  const edgeMat = new THREE.MeshPhysicalMaterial({ name: 'walnut-edge-worn', map: edgeT, roughness: 0.5, clearcoat: 0.35, clearcoatRoughness: 0.4 });
  edgeMat.userData.txSurface = 'wood';
  desk.traverse((m) => { if (m.isMesh && m.material && /rr-edge/.test(m.material.name || '')) m.material = edgeMat; });
  { const slab = TXT.roundedBox(DW, 0.056, DD, 0.02, edgeMat); slab.position.set(0, DH - 0.06, 0); slab.castShadow = slab.receiveShadow = true; slab.name = 'walnut-slab'; desk.add(slab); }
  deskG.position.set(-0.58, 0, -1.95); deskG.rotation.y = -0.2;   /* the desk turned about thirty degrees off the lens, toward the windows */

  /* ---- THE SHEET: one sheet of heavy paper, built here with real thickness. It lies on the top, rolls over the
   * walnut lip, falls in a soft J to the floor, lies flat on the boards and ends in a loose roll. Desk units, scaled by BIG. ---- */
  const SW = 0.74, TH = 0.0026, YT = DH + 0.0015 + TH / 2;
  const PROF = [[-0.30, YT], [0.05, YT], [0.38, YT], [0.44, YT - 0.002], [0.462, YT - 0.012], [0.474, YT - 0.035], [0.481, 0.70], [0.492, 0.60],
    [0.507, 0.48], [0.525, 0.36], [0.55, 0.24], [0.59, 0.135], [0.65, 0.058], [0.73, 0.016], [0.83, 0.0036], [0.96, 0.0036], [1.04, 0.0055],
    [1.10, 0.02], [1.137, 0.052], [1.143, 0.088], [1.122, 0.115], [1.088, 0.122], [1.062, 0.105], [1.058, 0.08]];
  const curve = new THREE.CatmullRomCurve3(PROF.map((p) => new THREE.Vector3(0, p[1], p[0])), false, 'centripetal');
  const SL = curve.getLength(), NU = 56, NV = 300;
  /* where along the sheet each part starts, measured on the curve, for the ripple and the act */
  const sAt = (zq) => { let best = 0, bd = 1e9; for (let j = 0; j <= 400; j++) { const p = curve.getPointAt(j / 400); const d = Math.abs(p.z - zq) + (p.y > 0.05 && zq > 0.8 ? 1 : 0); if (d < bd) { bd = d; best = j / 400; } } return best; };
  const S_LIP = sAt(0.44), S_FLOOR = sAt(0.96);
  const sm = (a, b, x) => { const q = Math.max(0, Math.min(1, (x - a) / (b - a))); return q * q * (3 - 2 * q); };
  const C = new Float32Array((NU + 1) * (NV + 1) * 3);
  function centre(t) {
    const lift = 0.5 * (1 - Math.cos(2 * Math.PI * t / 3.6));   /* zero at rest */
    for (let j = 0; j <= NV; j++) {
      const s = j / NV, p = curve.getPointAt(s), tg = curve.getTangentAt(s), ny = tg.z, nz = -tg.y;
      const hang = sm(S_LIP, S_LIP + 0.08, s) * sm(0.012, 0.07, p.y), roll = sm(S_FLOOR, 1, s);
      for (let i = 0; i <= NU; i++) {
        const u = i / NU, x = (u - 0.5) * SW, k = (j * (NU + 1) + i) * 3;
        /* the drop bellies and ripples across its width, its corners turn toward the room; flat where it lies */
        const off = hang * (0.011 * Math.sin(u * Math.PI * 3.1 + 0.7) + 0.018 * (u - 0.5) + 0.016 * Math.pow(Math.abs(2 * u - 1), 3));
        let y = p.y + ny * off, z = p.z + nz * off;
        /* the roll is a little tighter on one side, as a real roll lies */
        z += roll * (u - 0.5) * 0.035;
        y += 0.045 * lift * roll * roll * (0.75 + 0.25 * Math.sin(u * 5.3 + 1.1));
        C[k] = x; C[k + 1] = y; C[k + 2] = z;
      }
    }
  }
  const mkGrid = () => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array((NU + 1) * (NV + 1) * 3), 3)); const uv = []; for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) uv.push(i / NU, 1 - j / NV); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); return g; };
  const gF = mkGrid(), gB = mkGrid(), IF = [], IB = [];
  for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const k = j * (NU + 1) + i, a = k, b = k + NU + 1, c = k + 1, d = k + NU + 2; IF.push(a, c, b, c, d, b); IB.push(a, b, c, c, b, d); }
  gF.setIndex(IB); gB.setIndex(IF);   /* front faces +n, the printed side */
  /* the edge strip: both long sides and both ends, joining front to back */
  const ring = []; for (let j = 0; j <= NV; j++) ring.push([j, 0]); for (let i = 1; i <= NU; i++) ring.push([NV, i]); for (let j = NV - 1; j >= 0; j--) ring.push([j, NU]); for (let i = NU - 1; i >= 0; i--) ring.push([0, i]);
  const gE = new THREE.BufferGeometry(); gE.setAttribute('position', new THREE.BufferAttribute(new Float32Array(ring.length * 2 * 3), 3));
  { const I = []; for (let n = 0; n < ring.length - 1; n++) { const a = n * 2, b = a + 1, c = a + 2, d = a + 3; I.push(a, c, b, b, c, d); } gE.setIndex(I); }
  const NRM = new Float32Array(C.length);
  function build(t) {
    centre(t);
    const v = (j, i) => (j * (NU + 1) + i) * 3;
    for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) {
      const j0 = Math.max(0, j - 1), j1 = Math.min(NV, j + 1), i0 = Math.max(0, i - 1), i1 = Math.min(NU, i + 1);
      const du = [C[v(j, i1)] - C[v(j, i0)], C[v(j, i1) + 1] - C[v(j, i0) + 1], C[v(j, i1) + 2] - C[v(j, i0) + 2]];
      const dv = [C[v(j1, i)] - C[v(j0, i)], C[v(j1, i) + 1] - C[v(j0, i) + 1], C[v(j1, i) + 2] - C[v(j0, i) + 2]];
      let n = [du[1] * dv[2] - du[2] * dv[1], du[2] * dv[0] - du[0] * dv[2], du[0] * dv[1] - du[1] * dv[0]];
      const L = Math.hypot(n[0], n[1], n[2]) || 1; const k = v(j, i); NRM[k] = n[0] / L; NRM[k + 1] = n[1] / L; NRM[k + 2] = n[2] / L;
    }
    const pf = gF.attributes.position.array, pb = gB.attributes.position.array, pe = gE.attributes.position.array;
    for (let k = 0; k < C.length; k++) { pf[k] = C[k] + NRM[k] * TH / 2; pb[k] = C[k] - NRM[k] * TH / 2; }
    ring.forEach(([j, i], n) => { const k = v(j, i); for (let q = 0; q < 3; q++) { pe[n * 6 + q] = pf[k + q]; pe[n * 6 + 3 + q] = pb[k + q]; } });
    [gF, gB, gE].forEach((g) => { g.attributes.position.needsUpdate = true; g.computeVertexNormals(); });
  }
  build(0);
  /* the print: a page of heavy bars at enlargement, ink that has bled into the fibre at its edges, a little dropout where the paper's tooth took none */
  const TW = 1024, THt = Math.round(TW * SL / SW);
  const ink = (g, w, h, a) => {
    const r = CH.rng(41), bars = [];
    bars.push([96, 110, w * 0.58, 58]); bars.push([96, 196, w * 0.36, 30]);
    let y = 290, line = 0;
    while (y < h - 120) {
      const last = line % 8 === 7; let p = 96 + (line % 8 === 0 ? 46 : 0); const end = last ? 96 + (w - 192) * (0.3 + 0.35 * r()) : w - 96;
      while (p < end - 40) { const q = Math.min(end - p, 46 + r() * 190); bars.push([p, y, q, 34]); p += q + 30; }
      y += last ? 128 : 80; line++;
    }
    g.save(); g.filter = 'blur(5px)'; g.fillStyle = 'rgba(92,52,118,' + (0.28 * a) + ')'; bars.forEach((b) => { g.beginPath(); g.roundRect(b[0] - 4, b[1] - 4, b[2] + 8, b[3] + 8, 18); g.fill(); }); g.restore();
    g.fillStyle = 'rgba(50,22,78,' + a + ')'; bars.forEach((b) => { g.beginPath(); g.roundRect(b[0], b[1], b[2], b[3], b[3] * 0.42); g.fill(); });
    if (a > 0.5) { for (let n = 0; n < 9000; n++) { const b = bars[Math.floor(r() * bars.length)]; g.fillStyle = 'rgba(70,40,98,' + (0.18 + 0.3 * r()) + ')'; g.fillRect(b[0] + r() * b[2], b[1] + r() * b[3], 2 + r() * 10, 1 + r() * 2); }
      for (let n = 0; n < 5000; n++) { const b = bars[Math.floor(r() * bars.length)]; g.fillStyle = 'rgba(255,240,215,' + (0.25 + 0.4 * r()) + ')'; g.fillRect(b[0] + r() * b[2], b[1] + (r() > 0.5 ? r() * 4 : b[3] - r() * 4), 1 + r() * 3, 1 + r() * 2); } }
  };
  const paperBase = (g, w, h) => { const r = CH.rng(43); g.fillStyle = '#f2dfc0'; g.fillRect(0, 0, w, h); for (let n = 0; n < 7000; n++) { g.fillStyle = r() > 0.5 ? 'rgba(255,255,255,0.35)' : 'rgba(150,96,60,0.07)'; g.fillRect(r() * w, r() * h, 2 + r() * 34, 1.2); } };
  const frontT = CH.canvasTex(THREE, TW, THt, (g, w, h) => { paperBase(g, w, h); ink(g, w, h, 1); });
  const backT = CH.canvasTex(THREE, TW, THt, (g, w, h) => { paperBase(g, w, h); ink(g, w, h, 0.07); });
  const toothT = CH.canvasTex(THREE, 1024, 1024, (g, w, h) => { const r = CH.rng(47); g.fillStyle = '#808080'; g.fillRect(0, 0, w, h); for (let n = 0; n < 26000; n++) { g.fillStyle = 'rgba(' + (r() > 0.5 ? '255,255,255' : '0,0,0') + ',' + (0.06 + 0.1 * r()) + ')'; g.fillRect(r() * w, r() * h, 1 + r() * 9, 1 + r() * 1.5); } }, [2, 6]);
  toothT.colorSpace = THREE.NoColorSpace;
  const paperM = (map, nm) => { const m = new THREE.MeshPhysicalMaterial({ name: nm, map, bumpMap: toothT, bumpScale: 0.6, roughness: 0.86, sheen: 0.15, sheenColor: new THREE.Color(0xfff0dc), sheenRoughness: 0.6 }); m.userData.txSurface = false; return m; };
  const sheet = new THREE.Group(); sheet.name = 'enlarged-sheet';
  const sF = new THREE.Mesh(gF, paperM(frontT, 'paper-sheet-printed')), sB = new THREE.Mesh(gB, paperM(backT, 'paper-sheet-back')), sE = new THREE.Mesh(gE, paperM(null, 'paper-sheet-edge'));
  sE.material.color.set(0xeadcc0);
  [sF, sB, sE].forEach((m) => { m.castShadow = true; m.receiveShadow = true; m.userData.txBevel = false; sheet.add(m); });
  sheet.scale.setScalar(BIG); deskG.add(sheet);
  /* its contact on the boards: a soft violet occlusion just round the flat run and under the roll */
  { const cT = CH.canvasTex(THREE, 512, 512, (g, w, h) => { g.clearRect(0, 0, w, h); g.filter = 'blur(22px)'; g.fillStyle = 'rgba(40,14,60,0.55)'; g.fillRect(70, 60, w - 140, h - 140); g.fillStyle = 'rgba(40,14,60,0.5)'; g.fillRect(60, h - 150, w - 120, 90); });
    const cM = new THREE.MeshBasicMaterial({ map: cT, transparent: true, depthWrite: false }); cM.userData.txSurface = false;
    const cp = new THREE.Mesh(new THREE.PlaneGeometry(SW + 0.08, 0.56), cM); cp.rotation.x = -Math.PI / 2; cp.position.set(0, 0.0012, 0.86); cp.userData.noCast = true; cp.renderOrder = 1; sheet.add(cp); }
  TXT.add(R, deskG); TXT.contact(R, desk);
  /* the giant's top must stand at twice the student desk's, measured off the built model */
  deskG.updateMatrixWorld(true);
  { const bb = new THREE.Box3().setFromObject(desk); const top = bb.max.y; if (Math.abs(top - 2 * STUDENT_TOP) > 0.06) throw new Error('giant desk top at ' + top.toFixed(3) + ' m, not twice ' + STUDENT_TOP); }
  /* the sheet never passes through the desk's front face or the floor */
  { const fz = DD / 2 + 0.001; for (let k = 0; k < C.length; k += 3) { if (C[k + 1] < 0.0022) throw new Error('the sheet dips through the floor'); if (C[k + 1] < DH - 0.09 && C[k + 1] > 0.02 && C[k + 2] < fz && Math.abs(C[k]) < DW / 2) throw new Error('the sheet passes into the desk at z ' + C[k + 2].toFixed(3)); } }

  /* THE STUDENT DESK, at its true size, on the same floor line as the giant's front leg, cropped by the right edge */
  const small = K.make('student_desk', { seed: 4 }); small.position.set(0.98, 0, -1.2); small.rotation.y = 2.5; TXT.add(R, small); TXT.contact(R, small);
  /* its top must stand below the giant's book rack, so the gag reads at a glance */
  { small.updateMatrixWorld(true); const a = small.userData.laptopAt; if (!a || a[1] > (DH - 0.17) * BIG) throw new Error('student desk top not under the giant desk rack');
    /* and it stands at the giant's own depth, so the lens does not flatter it: within 0.35 m of the giant's front right foot */
    const foot = new THREE.Vector3((DW / 2 - 0.12) * BIG, 0, (DD / 2 - 0.08) * BIG).applyMatrix4(deskG.matrixWorld);
    if (Math.abs(small.position.z - foot.z) > 0.35) throw new Error('student desk at z ' + small.position.z + ' is not at the giant foot depth ' + foot.z.toFixed(2)); }
  /* on it, one ordinary letter page at its true size, the page the giant sheet is an enlargement of */
  { const a = small.userData.laptopAt;
    const pg = K.make('research_page', { layout: 'two', seed: 8, curl: 0.004 }); pg.rotation.set(-Math.PI / 2, 0, 0.25); pg.position.set(a[0] - 0.02, a[1] + 0.002, a[2] + 0.12); small.add(pg); }

  /* ---- THE KEY: the low sun through the windows ---- */
  CH.KEY_SCALE = 1.7;
  TXT.deckRig(R, CH.rigSpec(W, 8, 2048), Object.assign(CH.rigOpts([-0.8, 0.8, -1.0], { distance: 22, shadowFar: 60 }), { light: SUN }));
  CH.unacne(R, 0.02);

  /* ---- DUST in the shafts ---- */
  const NM = 260, mp = new Float32Array(NM * 3), base = [];
  for (let i = 0; i < NM; i++) { const t = rr(), y = 0.4 + rr() * 2.6, x = WX + 0.3 + (y < 2 ? (3.6 - y) : 1.4) * 0.9 * rr() + 0.6, z = -3.5 + rr() * 5.5; base.push([x, y, z, rr() * 6.28]); mp.set([x, y, z], i * 3); }
  const moteT = CH.canvasTex(THREE, 64, 64, (g, w, h) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,236,200,1)'); gr.addColorStop(1, 'rgba(255,236,200,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const mg = new THREE.BufferGeometry(); mg.setAttribute('position', new THREE.BufferAttribute(mp, 3));
  const motes = new THREE.Points(mg, new THREE.PointsMaterial({ map: moteT, size: 0.018, transparent: true, opacity: 0.7, depthWrite: false, blending: THREE.AdditiveBlending, color: 0xffd6a0 }));
  motes.material.userData.txSurface = false; motes.name = 'dust-motes'; R.scene.add(motes);

  /* ---- THE ACTS: the sheet's tail lifts in the draught, the branch stirs its dapple, the pull rings sway, dust drifts ---- */
  /* the sheet's roll lifts in the draught from the open sash and settles, rebuilt front, back and edge each frame */
  TXT.act(R, sheet, 'fn', { name: 'sheet-roll-lift', fn: (t) => build(t) });
  TXT.act(R, branch, 'swing', { name: 'oak-branch-stir', axis: 'x', amp: 0.09, period: 4.2 });
  shadeRings.forEach((p, i) => TXT.act(R, p, 'swing', { name: 'pull-ring-' + i, axis: 'z', amp: 0.12, period: 2.6 + i * 0.35 }));
  TXT.act(R, motes, 'fn', { name: 'dust-drift', fn: (t) => { const a = mg.attributes.position.array; base.forEach((b, i) => { a[i * 3] = b[0] + 0.06 * (Math.sin(t * 0.7 + b[3]) - Math.sin(b[3])); a[i * 3 + 1] = b[1] + 0.03 * t * 0.3 * Math.sin(b[3]) + 0.04 * (Math.sin(t * 0.5 + b[3] * 2) - Math.sin(b[3] * 2)); a[i * 3 + 2] = b[2] + 0.05 * (Math.cos(t * 0.6 + b[3]) - Math.cos(b[3])); }); mg.attributes.position.needsUpdate = true; } });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    ['.kick', '.tx-site', '.src'].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.5, fade: 90 }); });
    CH.seat(cx, { sel: '.count', a: 0.66, fade: 110 });   /* a sun patch edge runs behind the counter */
    TXLOOK.footWash(cx, { tone: 'people', w: CH.W, h: CH.H, height: 190, a: 0.42 });
    CH.seat(cx, { sel: ".hook, .dek", a: 0.56, fade: 150 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
