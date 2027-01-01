import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

/* THE BOARD: the state's outline (Albers, TXGeo's projection) cut from a golden plywood board BOARD_W metres across */
const BOARD_W = 2.4, BOARD_T = 0.045, EDGE = 0.016;     /* width, thickness, the clear margin inside the edge */
/* THE PARKING: nose to tail pitch and row pitch as multiples of the toy's length L (the toy is L long, 0.42 L wide) */
const KX = 1.12, KZ = 0.66, TW = 0.42;
/* THE CAMERA: a lens EL degrees above the board, YAW degrees round from due south toward the east, fitted so the board
 * spans screen x X0 to X1 with its highest point at y YT */
const EL = 37, YAW = 38, FOV = 24, X0 = 30, X1 = 1050, YT = 150;
const SUN = { az: YAW - 98, el: 27 };
const FOOT = 1168;                                      /* the foot of the type block, clear of the claim ids */

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  const keys = Object.keys(FIG).join(',');
  if (keys !== 'providers,dispatch_seconds') throw new Error('FIG must carry exactly providers, dispatch_seconds: ' + keys);
  if (!Number.isInteger(FIG.providers) || FIG.providers <= 0) throw new Error('providers must be a positive whole number');
  const NTOY = FIG.providers;

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "How big this is", counter: "06 / 09", src: "c32 c34", fit: { min: 64, max: 84, maxLines: 3 } });

  /* THE TYPE: one block low left, its foot clear of the claim ids */
  const hook = document.getElementById('hook'), dek = document.getElementById('dek');
  hook.style.top = '0px'; CH.follow();
  const blockH = dek.getBoundingClientRect().bottom - hook.getBoundingClientRect().top;
  hook.style.top = Math.round(FOOT - blockH) + 'px'; CH.follow();

  /* ---- THE OUTLINE: the committed county TopoJSON, projected and cut to the mainland ring ---- */
  const topo = await new Promise((res, rej) => { const x = new XMLHttpRequest(); x.open('GET', '@@ASSETS@@/geo/tx-counties.topo.json'); x.onload = () => { try { res(JSON.parse(x.responseText)); } catch (e) { rej(e); } }; x.onerror = () => rej(new Error('county topojson did not load')); x.send(); });
  const state = TXGeo.outline(topo);
  const proj = TXGeo.texasProjection(state, [[0, 0], [1000, 1000]]);
  const polys = state.type === 'MultiPolygon' ? state.coordinates : [state.coordinates];
  let ring = null, best = 0;
  polys.forEach((p) => { const r = p[0].map((c) => proj(c)); let a = 0; for (let i = 0; i < r.length; i++) { const q = r[i], s = r[(i + 1) % r.length]; a += q[0] * s[1] - s[0] * q[1]; } if (Math.abs(a) > best) { best = Math.abs(a); ring = r; } });
  let bx0 = 1e9, bx1 = -1e9, by0 = 1e9, by1 = -1e9; ring.forEach((q) => { bx0 = Math.min(bx0, q[0]); bx1 = Math.max(bx1, q[0]); by0 = Math.min(by0, q[1]); by1 = Math.max(by1, q[1]); });
  const S = BOARD_W / (bx1 - bx0), mcx = (bx0 + bx1) / 2, mcy = (by0 + by1) / 2;
  let P = []; ring.forEach((q) => { const p = [(q[0] - mcx) * S, (q[1] - mcy) * S]; if (!P.length || Math.hypot(p[0] - P[P.length - 1][0], p[1] - P[P.length - 1][1]) > 0.004) P.push(p); });
  if (Math.hypot(P[0][0] - P[P.length - 1][0], P[0][1] - P[P.length - 1][1]) < 1e-6) P.pop();
  /* P: [x east, z south] in metres */

  /* ---- THE PACKING: each row is a band of the board; inside it, the runs where the whole band is land take as many
   * toys as fit, centred in the run. The toy length L is searched down until the board holds exactly NTOY ---- */
  const crossings = (z) => { const xs = []; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; if ((a[1] <= z) !== (b[1] <= z)) xs.push(a[0] + (z - a[1]) / (b[1] - a[1]) * (b[0] - a[0])); } xs.sort((u, v) => u - v); const iv = []; for (let i = 0; i + 1 < xs.length; i += 2) iv.push([xs[i], xs[i + 1]]); return iv; };
  const andIv = (A, B) => { const o = []; A.forEach((a) => B.forEach((b) => { const l = Math.max(a[0], b[0]), r = Math.min(a[1], b[1]); if (r > l) o.push([l, r]); })); return o; };
  let zmin = 1e9, zmax = -1e9; P.forEach((p) => { zmin = Math.min(zmin, p[1]); zmax = Math.max(zmax, p[1]); });
  const pack = (L, phase) => {
    const px = KX * L, pz = KZ * L, hw = TW * L / 2 + EDGE, out = [];
    let row = 0;
    for (let z = zmin + hw + phase * pz; z < zmax - hw; z += pz, row++) {
      let iv = crossings(z - hw); [z - hw * 0.5, z, z + hw * 0.5, z + hw].forEach((zz) => { iv = andIv(iv, crossings(zz)); });
      iv.forEach((q) => { const len = q[1] - q[0] - 2 * EDGE - (L - px); const n = Math.floor((len + 1e-9) / px); if (n < 1) return;
        const x0 = (q[0] + q[1]) / 2 - (n - 1) * px / 2; for (let k = 0; k < n; k++) out.push({ x: x0 + k * px, z, row }); });
    }
    return out;
  };
  let spots = null, Lbest = 0;
  search: for (let L = 0.095; L > 0.03; L -= 0.00005) { for (const ph of [0.5, 0.3, 0.7, 0.1, 0.9, 0.2, 0.8, 0.4, 0.6, 0]) { const s = pack(L, ph); if (s.length === NTOY) { spots = s; Lbest = L; break search; } } }
  if (!spots) throw new Error('no toy size packs the board with exactly ' + NTOY + ' toys');
  const L = Lbest;

  /* ---- THE STAGE: a studio tabletop, the sweep running far past the frame, the lens low in the south east ---- */
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.05, far: 60, fog: 0 });
  const cam = R.camera; cam.fov = FOV; cam.aspect = CH.W / CH.H; cam.near = 0.5; cam.far = 60; cam.updateProjectionMatrix();
  const e = EL * Math.PI / 180, yw = YAW * Math.PI / 180;
  const dir = new THREE.Vector3(Math.cos(e) * Math.sin(yw), Math.sin(e), Math.cos(e) * Math.cos(yw));
  const rim = []; P.forEach((p) => { rim.push(new THREE.Vector3(p[0], 0, p[1])); rim.push(new THREE.Vector3(p[0], BOARD_T + 0.045, p[1])); });
  const T = new THREE.Vector3(0, 0, 0); let D = 8;
  const bounds = () => { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; const v = new THREE.Vector3(); rim.forEach((q) => { v.copy(q).project(cam); const sx = (v.x + 1) / 2 * CH.W, sy = (1 - v.y) / 2 * CH.H; x0 = Math.min(x0, sx); x1 = Math.max(x1, sx); y0 = Math.min(y0, sy); y1 = Math.max(y1, sy); }); return [x0, x1, y0, y1]; };
  for (let it = 0; it < 30; it++) {
    cam.position.copy(T).addScaledVector(dir, D); cam.up.set(0, 1, 0); cam.lookAt(T); cam.updateMatrixWorld(true);
    const b = bounds(); D *= (b[1] - b[0]) / (X1 - X0);
    cam.position.copy(T).addScaledVector(dir, D); cam.lookAt(T); cam.updateMatrixWorld(true);
    const c = bounds(), wpp = 2 * D * Math.tan(FOV * Math.PI / 360) / CH.H;
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(cam.quaternion), up = new THREE.Vector3(0, 1, 0).applyQuaternion(cam.quaternion);
    T.addScaledVector(right, ((c[0] + c[1]) / 2 - (X0 + X1) / 2) * wpp).addScaledVector(up, -(c[2] - YT) * wpp);
  }
  cam.position.copy(T).addScaledVector(dir, D); cam.lookAt(T); cam.updateMatrixWorld(true);
  const fitB = bounds(); if (Math.abs(fitB[0] - X0) > 4 || Math.abs(fitB[1] - X1) > 4 || Math.abs(fitB[2] - YT) > 4) throw new Error('the lens did not fit the board: ' + fitB.map(Math.round));

  /* the studio is the tabletop's room: a sweep far larger than the frame, its wall out of shot behind */
  TXT.studio(R, Object.assign(CH.studioOpts({ w: 9, d: 9 }), { env: 0.5, hemi: 0.3, softbox: 3.2 }));
  R.scene.fog = null;

  /* ---- THE FELT: a cobalt wool felt play mat over the sweep's floor ---- */
  const feltPaint = (bump) => (g, w, h) => { const r = CH.rng(23); g.fillStyle = bump ? '#808080' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 22; i++) { const x = r() * w, yy = r() * h, rr = 80 + r() * 200, a = 0.025 + 0.03 * r(); [-w, 0, w].forEach((dx) => [-h, 0, h].forEach((dy) => { const gr = g.createRadialGradient(x + dx, yy + dy, 0, x + dx, yy + dy, rr); gr.addColorStop(0, bump ? 'rgba(0,0,0,' + a + ')' : 'rgba(60,80,200,' + a + ')'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x + dx - rr, yy + dy - rr, 2 * rr, 2 * rr); })); }
    for (let i = 0; i < 90000; i++) { const x = r() * w, yy = r() * h, s = 0.8 + r() * 1.6, lt = r() < 0.5; g.fillStyle = lt ? (bump ? 'rgba(255,255,255,.30)' : 'rgba(225,235,255,.10)') : (bump ? 'rgba(0,0,0,.30)' : 'rgba(10,20,90,.10)'); g.fillRect(x, yy, s, s); }
    for (let i = 0; i < 2500; i++) { const x = r() * w, yy = r() * h, a = r() * 6.28, l = 3 + r() * 5; g.strokeStyle = bump ? 'rgba(255,255,255,.35)' : 'rgba(225,235,255,.12)'; g.lineWidth = 0.7; g.beginPath(); g.moveTo(x, yy); g.quadraticCurveTo(x + Math.cos(a + 1) * l, yy + Math.sin(a + 1) * l, x + Math.cos(a) * l * 1.6, yy + Math.sin(a) * l * 1.6); g.stroke(); } };
  const feltMap = CH.canvasTex(THREE, 1024, 1024, feltPaint(false), [8, 8]);
  const feltBump = CH.canvasTex(THREE, 1024, 1024, feltPaint(true), [8, 8]); feltBump.colorSpace = THREE.NoColorSpace;
  const feltMat = new THREE.MeshPhysicalMaterial({ name: 'cobalt-wool-felt', color: 0x2656c8, map: feltMap, bumpMap: feltBump, bumpScale: 0.7, roughness: 0.95, sheen: 0.6, sheenRoughness: 0.55, sheenColor: new THREE.Color(0x9cc2ff) });
  feltMat.userData.txSurface = 'fabric';
  const felt = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), feltMat); felt.rotation.x = -Math.PI / 2; felt.position.y = 0.002; felt.userData.txBevel = false; felt.name = 'felt-mat';

  /* ---- THE BOARD: the outline extruded BOARD_T thick with a rounded routed edge, golden plywood on top ---- */
  const shp = new THREE.Shape(); P.forEach((p, i) => i ? shp.lineTo(p[0], -p[1]) : shp.moveTo(p[0], -p[1])); shp.closePath();
  const bev = 0.006;
  const bg = new THREE.ExtrudeGeometry(shp, { depth: BOARD_T - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev * 0.9, bevelSegments: 4, curveSegments: 1 });
  bg.rotateX(-Math.PI / 2); bg.translate(0, bev, 0); bg.computeVertexNormals();
  const woodMat = CH.woodMat(THREE, 0xf3b560, [0.42, 0.9], 31, { roughness: 0.5, clearcoat: 0.35, clearcoatRoughness: 0.35, bumpScale: 0.8 }); woodMat.name = 'birch-plywood-board';
  const boardMesh = new THREE.Mesh(bg, woodMat); boardMesh.name = 'texas-board';
  const board = new THREE.Group(); board.name = 'board'; board.add(felt); board.add(boardMesh);
  TXT.add(R, board); felt.castShadow = false;
  const topY = BOARD_T;

  /* ---- THE TOY: a 1:64 style die cast box ambulance, L = 1 in its own units, front at +x. A rounded box module with a
   * step down to the cab, the cab cut from its side profile and extruded with a bevel, a raked glazed windscreen, side
   * glass, one cobalt stripe, a clear roof light bar, bumpers, a grille, headlamps, rear door glass, a roof unit, and four
   * black tyres with chrome hubs standing out past the body ---- */
  const M = {
    white: new THREE.MeshPhysicalMaterial({ name: 'diecast-enamel-white', color: 0xeee8de, roughness: 0.24, clearcoat: 1, clearcoatRoughness: 0.06 }),
    stripe: new THREE.MeshPhysicalMaterial({ name: 'diecast-enamel-cobalt', color: 0x1d4fc0, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.06 }),
    glass: new THREE.MeshPhysicalMaterial({ name: 'toy-window-glass', color: 0x17254c, roughness: 0.05, clearcoat: 1, metalness: 0.35 }),
    black: new THREE.MeshStandardMaterial({ name: 'toy-chassis-plastic', color: 0x262a3c, roughness: 0.55 }),
    rubber: new THREE.MeshStandardMaterial({ name: 'toy-tyre-rubber', color: 0x1a1c28, roughness: 0.8 }),
    chrome: new THREE.MeshStandardMaterial({ name: 'toy-chrome-hub', color: 0xe2e6f0, roughness: 0.18, metalness: 1 }),
    lens: new THREE.MeshPhysicalMaterial({ name: 'toy-lamp-clear-lens', color: 0xdbe6f7, roughness: 0.1, clearcoat: 1 }),
    lampOn: new THREE.MeshBasicMaterial({ name: 'toy-lamp-lit', color: 0xff2e52, toneMapped: false }),
    white2: new THREE.MeshStandardMaterial({ name: 'toy-lamp-clear', color: 0xfdf6e6, emissive: 0xfff4dd, emissiveIntensity: 0.5, roughness: 0.2 }),
    head: new THREE.MeshStandardMaterial({ name: 'toy-headlamp', color: 0xfff3d8, emissive: 0xfff0d0, emissiveIntensity: 0.25, roughness: 0.2 })
  };
  M.lampOn.userData.txSurface = false;
  const parts = {}; Object.keys(M).forEach((k) => { parts[k] = []; });
  const add = (k, geo, x, yy, z, rx, ry, rz) => { const m = new THREE.Mesh(geo, M[k]); m.position.set(x, yy, z); m.rotation.set(rx || 0, ry || 0, rz || 0); parts[k].push(m); return m; };
  const rb = (k, w, h, d, r, x, yy, z, seg, rz) => add(k, TXT.roundedBox(w, h, d, Math.min(r, w / 2.05, h / 2.05, d / 2.05), M[k], { segments: seg || 2 }).geometry, x, yy, z, 0, 0, rz);
  /* the body module, well rounded, and the lower cab in front of it */
  rb('white', 0.62, 0.35, 0.42, 0.075, -0.19, 0.295, 0, 4);
  { const s = new THREE.Shape(); [[0.1, 0.12], [0.48, 0.12], [0.5, 0.24], [0.44, 0.272], [0.33, 0.372], [0.1, 0.382]].forEach((p, i) => i ? s.lineTo(p[0], p[1]) : s.moveTo(p[0], p[1])); s.closePath();
    const g = new THREE.ExtrudeGeometry(s, { depth: 0.37, bevelEnabled: true, bevelThickness: 0.022, bevelSize: 0.022, bevelSegments: 4, curveSegments: 1 }); g.translate(0, 0, -0.185); g.computeVertexNormals(); add('white', g, 0, 0, 0); }
  /* the windscreen, raked along the cab's slope and standing just proud of it */
  { const ang = Math.atan2(0.1, 0.11), n = [Math.sin(ang), Math.cos(ang)];
    add('glass', TXT.roundedBox(0.15, 0.012, 0.35, 0.005, M.glass, { segments: 1 }).geometry, 0.385 + n[0] * 0.026, 0.322 + n[1] * 0.026, 0, 0, 0, -ang); }
  [-1, 1].forEach((sd) => {
    rb('glass', 0.17, 0.085, 0.01, 0.01, 0.235, 0.318, sd * 0.209, 1);
    /* one cobalt stripe along box and cab */
    rb('stripe', 0.6, 0.075, 0.01, 0.004, -0.19, 0.25, sd * 0.212, 1);
    rb('stripe', 0.37, 0.06, 0.01, 0.004, 0.29, 0.205, sd * 0.209, 1);
    /* wheels that stand out past the body, with hubs */
    [0.31, -0.33].forEach((x) => { add('rubber', new THREE.CylinderGeometry(0.086, 0.086, 0.078, 22), x, 0.086, sd * 0.19, Math.PI / 2, 0, 0);
      add('chrome', new THREE.CylinderGeometry(0.042, 0.042, 0.01, 16), x, 0.086, sd * 0.231, Math.PI / 2, 0, 0); });
    rb('head', 0.012, 0.035, 0.06, 0.008, 0.512, 0.205, sd * 0.13, 1);
    rb('glass', 0.012, 0.12, 0.14, 0.012, -0.502, 0.345, sd * 0.093, 1);
  });
  /* the stripe across the rear doors, under tray, bumpers, grille, rear door seam, roof unit, the light bar over the cab */
  rb('stripe', 0.01, 0.075, 0.4, 0.004, -0.503, 0.25, 0, 1);
  rb('black', 0.92, 0.07, 0.34, 0.025, 0, 0.125, 0, 2);
  rb('chrome', 0.04, 0.045, 0.42, 0.015, 0.518, 0.15, 0, 2);
  rb('black', 0.04, 0.05, 0.42, 0.015, -0.515, 0.15, 0, 2);
  rb('black', 0.01, 0.045, 0.2, 0.006, 0.51, 0.2, 0, 1);
  rb('black', 0.006, 0.28, 0.008, 0.002, -0.502, 0.3, 0, 1);
  rb('white', 0.17, 0.04, 0.2, 0.014, -0.27, 0.488, 0, 2);
  rb('black', 0.08, 0.025, 0.33, 0.01, 0.22, 0.395, 0, 2);
  [[-0.11, 'lens'], [0, 'white2'], [0.11, 'lens']].forEach(([z, k]) => rb(k, 0.06, 0.03, 0.09, 0.012, 0.22, 0.417, z, 1));
  /* the lit lamps: the two outer lenses, a hair larger, only ever seen when a toy is answering */
  rb('lampOn', 0.066, 0.034, 0.096, 0.014, 0.22, 0.417, -0.11, 1); rb('lampOn', 0.066, 0.034, 0.096, 0.014, 0.22, 0.417, 0.11, 1);
  const geoms = {}; Object.keys(parts).forEach((k) => { if (parts[k].length) geoms[k] = K.merge(parts[k], M[k]).geometry; });
  let toyH = 0; Object.values(geoms).forEach((g) => { g.computeBoundingBox(); toyH = Math.max(toyH, g.boundingBox.max.y); });

  /* ---- THE FLEET: one InstancedMesh per material, one instance per toy, NTOY of each ---- */
  const jr = CH.rng(745);
  const mats = spots.map((s) => { const flip = s.row % 2 ? Math.PI : 0, q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, flip + (jr() - 0.5) * 0.05, 0));
    return new THREE.Matrix4().compose(new THREE.Vector3(s.x + (jr() - 0.5) * 0.03 * L, topY, s.z + (jr() - 0.5) * 0.04 * L), q, new THREE.Vector3(L, L, L)); });
  const main = new THREE.Group(); main.name = 'main';
  const fleet = {};
  Object.keys(geoms).forEach((k) => { const im = new THREE.InstancedMesh(geoms[k], M[k], NTOY); im.name = 'toy-fleet-' + k;
    mats.forEach((m, i) => im.setMatrixAt(i, m)); im.instanceMatrix.needsUpdate = true; im.frustumCulled = false; im.userData.txBevel = false;
    main.add(im); fleet[k] = im; });
  /* a tight soft contact shadow pressed under every toy */
  const aoTex = CH.canvasTex(THREE, 128, 64, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.filter = 'blur(9px)'; g.fillStyle = '#fff'; g.fillRect(18, 16, w - 36, h - 32); g.filter = 'none'; });
  aoTex.colorSpace = THREE.NoColorSpace;
  const aoMat = new THREE.MeshBasicMaterial({ name: 'toy-contact-shadow', color: 0x1a1850, alphaMap: aoTex, transparent: true, opacity: 0.7, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }); aoMat.userData.txSurface = false;
  const aoGeo = new THREE.PlaneGeometry(1, 1); aoGeo.rotateX(-Math.PI / 2);
  const ao = new THREE.InstancedMesh(aoGeo, aoMat, NTOY); ao.name = 'toy-contact'; ao.frustumCulled = false; ao.userData.txBevel = false;
  mats.forEach((m, i) => { const p = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3(); m.decompose(p, q, sc); p.y += 0.0008; ao.setMatrixAt(i, new THREE.Matrix4().compose(p, q, new THREE.Vector3(1.2 * L, 1, 0.62 * L))); });
  ao.instanceMatrix.needsUpdate = true; main.add(ao);
  TXT.add(R, main);
  fleet.lampOn.castShadow = false; ao.castShadow = false; ao.receiveShadow = false;
  /* at rest no toy is answering: the lit lamps are folded to nothing */
  const zero = new THREE.Matrix4().makeScale(0, 0, 0); for (let i = 0; i < NTOY; i++) fleet.lampOn.setMatrixAt(i, zero); fleet.lampOn.instanceMatrix.needsUpdate = true;

  /* ---- THE CHECKS ---- */
  Object.keys(fleet).forEach((k) => { if (fleet[k].count !== NTOY) throw new Error(k + ' fleet holds ' + fleet[k].count + ' toys, FIG.providers says ' + NTOY); });
  if (ao.count !== NTOY) throw new Error('contact shadows ' + ao.count + ' for ' + NTOY + ' toys');
  if (spots.length !== NTOY || mats.length !== NTOY) throw new Error('drew ' + spots.length + ' toys for ' + NTOY + ' providers');
  /* no two toys touch: nose to tail gap and row gap stay open */
  const pxg = (KX - 1) * L, pzg = (KZ - TW) * L; if (pxg < 0.08 * L || pzg < 0.2 * L) throw new Error('the parking leaves no gap between toys');
  /* every toy lies wholly on the board */
  const inside = (x, z) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > z) !== (b[1] > z) && x < (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
  spots.forEach((s, i) => { [[-0.55, -0.24], [0.55, -0.24], [-0.55, 0.24], [0.55, 0.24]].forEach((c) => { if (!inside(s.x + c[0] * L, s.z + c[1] * L)) throw new Error('toy ' + i + ' hangs off the board'); }); });
  /* every toy inside the frame's safe margin, none in the type or the furniture */
  const furn = ['.kick', '.count'].map((q) => document.querySelector(q)).filter(Boolean);
  const boxes = [hook, dek].concat(furn).map((el) => { const r = el.getBoundingClientRect(); return [r.left - 12, r.top - 12, r.right + 12, r.bottom + 12]; });
  let clash = 0, out = 0, sy0 = 1e9, sy1 = -1e9;
  spots.forEach((s) => { [[0.55, 0.24], [0.55, -0.24], [-0.55, 0.24], [-0.55, -0.24]].forEach((c) => [0, toyH].forEach((h) => { const q = CH.project(THREE, R, [s.x + c[0] * L, topY + h * L, s.z + c[1] * L]); sy0 = Math.min(sy0, q[1]); sy1 = Math.max(sy1, q[1]);
    if (q[0] < 64 || q[0] > CH.W - 64 || q[1] < 64 || q[1] > CH.H - 64) out++; boxes.forEach((t) => { if (q[0] > t[0] && q[0] < t[2] && q[1] > t[1] && q[1] < t[3]) clash++; }); })); });
  if (out) throw new Error(out + ' toy corners fall outside the frame: all ' + NTOY + ' must show');
  if (clash) throw new Error(clash + ' toy points sit in the type or furniture boxes ' + JSON.stringify(boxes.map((t) => t.map(Math.round))));
  if ((sy1 - sy0) / CH.H < 0.34) throw new Error('the fleet owns only ' + ((sy1 - sy0) / CH.H).toFixed(2) + ' of the frame height');
  { const rb2 = boardMesh; rb2.geometry.computeBoundingBox(); }

  /* ---- THE LIGHT: a low clear morning key from the west, long casts across the board to the east ---- */
  CH.KEY_SCALE = 1.0;
  TXT.deckRig(R, CH.rigSpec(W, 3.6, 4096), Object.assign(CH.rigOpts([0, 0, 0], { distance: 8, shadowFar: 20, normalBias: 0.0015 }), { light: SUN }));
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) { l.shadow.normalBias = 0.0012; l.shadow.bias = -0.00008; l.shadow.radius = 2; } });
  /* the morning's pool: the same window light, warm on the board and falling off across the felt */
  { const sp = new THREE.SpotLight(0xfff1dc, 1.6, 0, 0.5, 1, 0); const sa = SUN.az * Math.PI / 180, se = (SUN.el + 14) * Math.PI / 180; sp.position.set(6 * Math.sin(sa) * Math.cos(se), 6 * Math.sin(se), 6 * Math.cos(sa) * Math.cos(se)); sp.target.position.set(0.1, 0, 0.1); sp.castShadow = false; sp.name = 'window-pool'; R.scene.add(sp); R.scene.add(sp.target); }

  window.__dbg06 = { L, spots: spots.length, rows: spots[spots.length - 1].row + 1, fy: [Math.round(sy0), Math.round(sy1)], D, fit: fitB.map(Math.round) };
  console.error('FRAME06 ' + JSON.stringify(window.__dbg06));

  /* ---- THE FILM: toys answer calls. A travelling set of light bars switches on across the state (each toy lit for a
   * spell, in a seeded order, never by city), and every clear centre lamp flashes its own beat ---- */
  const order = Array.from({ length: NTOY }, (_, i) => i); { const r = CH.rng(84); for (let i = NTOY - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; } }
  const start = new Float32Array(NTOY); order.forEach((id, k) => { start[id] = 0.3 + (k % 120) * 0.024 + Math.floor(k / 120) * 0.37; });
  const haloTex = CH.canvasTex(THREE, 128, 128, (g, w, h) => { const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,90,120,1)'); gr.addColorStop(0.35, 'rgba(255,40,80,.45)'); gr.addColorStop(1, 'rgba(255,20,60,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const haloMat = new THREE.MeshBasicMaterial({ name: 'lamp-halo', map: haloTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }); haloMat.userData.txSurface = false;
  const haloGeo = new THREE.PlaneGeometry(1, 1); haloGeo.rotateX(-Math.PI / 2);
  const halo = new THREE.InstancedMesh(haloGeo, haloMat, NTOY); halo.name = 'answering-halos'; halo.frustumCulled = false; halo.userData.txBevel = false; halo.renderOrder = 5;
  const haloM = mats.map((m) => { const p = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3(); m.decompose(p, q, sc); const off = new THREE.Vector3(0.22 * L, 0.45 * L, 0).applyQuaternion(q); return new THREE.Matrix4().compose(p.add(off), q, new THREE.Vector3(0.9 * L, 1, 0.9 * L)); });
  for (let i = 0; i < NTOY; i++) halo.setMatrixAt(i, zero); halo.instanceMatrix.needsUpdate = true; R.scene.add(halo);
  TXT.act(R, fleet.lampOn, 'fn', { name: 'answering-light-bars', fn: (t, obj) => {
    for (let i = 0; i < NTOY; i++) { const u = t - start[i]; const on = u > 0 && (u % 4.4) < 1.5 && Math.floor(u * 6) % 2 === 0; obj.setMatrixAt(i, on ? mats[i] : zero); halo.setMatrixAt(i, on ? haloM[i] : zero); }
    obj.instanceMatrix.needsUpdate = true; halo.instanceMatrix.needsUpdate = true; } });
  TXT.act(R, fleet.white2, 'blink', { name: 'clear-lamps', period: 0.7, duty: 0.5, low: 0.1 });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    [".kick", ".count", ".src", ".tx-site"].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.5, fade: 90 }); });
    TXLOOK.footWash(cx, { tone: "explainer", w: CH.W, h: CH.H, height: 190, a: 0.5 });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.42, fade: 130 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
