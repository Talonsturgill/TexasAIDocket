T='out/2026-12-23/tmp/'
pad=open(T+'blk_pad.js').read(); frost=open(T+'blk_frost.js').read(); soft=open(T+'blk_soft.js').read(); edge=open(T+'blk_edge.js').read()
frost=frost.replace("base.traverse","base.traverse")
head='''<!doctype html>
<!-- BESPOKE, 2026-12-23, frame 2 of 9, THE SAMPLE (c1 c11). LOOK V2 explainer. Round 3 rebuild, concept 3 (THE DROP).
     An extreme macro at needle height, the lens about 9 cm off the glass: a fine needle on its translucent blue hub has
     just set one rose bead of aspirate on bare glass beside the frosted end. The bead is a lens: it throws a rose caustic
     inside its own soft shadow on the slide. Behind it, out of focus, the finished smears lie violet to rose on the pad,
     what every such drop becomes. The headline and dek sit high over the far, soft pad. No figure is drawn. -->
<html>
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css">
</head>
<body>
<canvas id="art" width="2160" height="2700"></canvas>
<div class="tx-site" id="site">texasaidocket.com</div>
<h1 class="hook" id="hook" style="left:72px; top:178px; width:900px; text-align:left">Each smear came from a dog's lymph node.</h1>
<p class="dek" id="dek" data-follow="24" style="left:74px; width:720px">The slides hold aspirates from the peripheral lymph nodes of dogs. Cytologic interpretation confirmed each diagnosis.</p>
<script>window.FIG = {};</script>
<script src="@@ASSETS@@/js/noise.js"></script>
<script src="@@ASSETS@@/js/txtype.js"></script>
<script src="@@ASSETS@@/js/txcolor.js"></script>
<script src="@@ASSETS@@/js/txpost.js"></script>
<script src="@@ASSETS@@/js/txdeck.js"></script>
<script src="@@ASSETS@@/js/txlook.js"></script>
<script src="@@ASSETS@@/js/deck/2026-12-23-bluestain-bespoke.js"></script>
<script src="@@ASSETS@@/js/txlayout.js"></script>
<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

const FOV = 26;
const KEY = { az: -150, el: 34 };            /* behind and left of the drop: the bead takes a rim and throws its caustic toward the lens */
const SLIDE_RY = 0.42;                       /* the slide rakes from the frosted end near left to the far right */
const SLIDE_L = 0.075, SLIDE_W = 0.025, SLIDE_T = 0.001;
const BX = -0.0085, BZ = 0.0062;             /* the drop sits on bare glass just past the frosted end, where a smear begins */
const RD = 0.0017, HD = 0.00135;             /* the bead: 3.4 mm across, about 1.1 mm tall */
const BEAD_SX = 500, BEAD_SY = 900;          /* where the bead sits on screen (css px) */

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  if (Object.keys(FIG).length !== 0) throw new Error('frame 2 carries no figure; FIG must be empty');

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "The sample", counter: "02 / 09", src: "c1 c11", fit: { min: 70, max: 100, maxLines: 2 } });
  CH.follow();
  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 0.003, far: 20, fog: 0 });

  /* the slide first, so the camera can be aimed at the bead */
  const base = K.make('glass_slide', { smear: false, frost: true, seed: 2 });
  base.rotation.y = SLIDE_RY; R.scene.add(base); base.updateMatrixWorld(true);
  const Bv = base.localToWorld(new THREE.Vector3(BX, SLIDE_T, BZ)), B = [Bv.x, Bv.y, Bv.z];
  const CAM = [B[0] + 0.012, B[1] + 0.023, B[2] + 0.05];   /* about 5.6 cm, 24 degrees above the glass */
  const LOOK = CH.aim(THREE, R, TXT, CAM, [B[0], B[1] + HD * 0.5, B[2]], BEAD_SX, BEAD_SY, FOV);
  TXT.frame(R, { fov: FOV, from: CAM, look: LOOK });
  TXT.studio(R, Object.assign(CH.studioOpts(), { y: -0.002 }));
  R.scene.traverse((m) => { if (m.isMesh) m.castShadow = false; });   /* the sweep's walls never shade a bench this small */
  CH.KEY_SCALE = 1.1;
  TXT.deckRig(R, CH.rigSpec(W, 0.16, 4096), Object.assign(CH.rigOpts(B, { distance: 1.0, shadowFar: 3, normalBias: 0.0001 }), { light: KEY }));
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) { l.shadow.bias = -0.00008; l.shadow.normalBias = 0.0002; l.shadow.radius = 2; } });
  /* where the key's light lands past a thing h above the glass: away from the key, toward the lens */
  const az = KEY.az * Math.PI / 180, el = KEY.el * Math.PI / 180;
  const SH = [-Math.sin(az) / Math.tan(el), -Math.cos(az) / Math.tan(el)];   /* world xz offset per metre of height */

''' 
smear=open(T+'blk_smear.js').read()
mid=r'''
  /* glass casts no opaque shadow: a soft contact under each slide stands in for it */
  const glassNoShadow = (g) => g.traverse((m) => { if (m.isMesh && m.material && m.material.transmission) m.castShadow = false; });
  glassNoShadow(base);
''' + frost + '\n' + soft + r'''
  const softW = (w, d, x, z, a, ry) => { const q = soft(R.scene, w, d, x, 0.00006, z, a); q.rotation.z = ry || 0; return q; };
  softW(SLIDE_L * 1.05, SLIDE_W * 1.14, Bv.x - BX * Math.cos(SLIDE_RY) + SH[0] * 0.0006, Bv.z + BX * Math.sin(SLIDE_RY) + SH[1] * 0.0006, 0.34, SLIDE_RY);

''' + edge + r'''

  /* THE ONE SPECULAR: the studio's key as a soft streak on the clear glass beyond the bead */
  const glintTex = CH.canvasTex(THREE, 512, 256, (g, w, h) => { g.clearRect(0, 0, w, h); const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,255,255,0.95)'); gr.addColorStop(0.25, 'rgba(235,250,255,0.45)'); gr.addColorStop(1, 'rgba(235,250,255,0)'); g.save(); g.translate(w / 2, h / 2); g.scale(1, 0.4); g.translate(-w / 2, -h / 2); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.restore(); });
  const glintMat = new THREE.MeshBasicMaterial({ name: 'glass-glint', map: glintTex, transparent: true, opacity: 0.2, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
  glintMat.userData.txSurface = false;
  const glint = new THREE.Mesh(new THREE.PlaneGeometry(0.022, 0.01), glintMat); glint.name = 'glint';
  glint.rotation.set(-Math.PI / 2, 0, 0.1); glint.position.set(0.004, SLIDE_T + 0.0001, 0.004); glint.userData.txBevel = false; glint.renderOrder = 3; base.add(glint);

  /* THE DROP: one bead of aspirate on bare glass, a lens with a concave meniscus foot where it wets the slide */
  const fluidMat = new THREE.MeshPhysicalMaterial({ name: 'aspirate-fluid', color: 0xf0809e, roughness: 0.03, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.02, transmission: 0.42, thickness: 0.0018, ior: 1.36, attenuationColor: new THREE.Color(0xe0466e), attenuationDistance: 0.0022, sheen: 0.2, sheenColor: new THREE.Color(0xffc8e6) });
  fluidMat.userData.txSurface = false;
  const prof = [[RD * 1.02, 0], [RD * 0.995, 0.00003], [RD * 0.975, 0.00012], [RD * 0.94, 0.00028], [RD * 0.87, 0.0005], [RD * 0.76, 0.00076], [RD * 0.6, 0.001], [RD * 0.4, 0.00119], [RD * 0.18, 0.0013], [0, HD]];
  /* the aspirate is turbid: cells hang in it, violet nuclei and rose cytoplasm, the same stain the smear will wear */
  fluidMat.map = CH.canvasTex(THREE, 1024, 512, (g, w, h) => {
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); const rc = CH.rng(4471);
    g.filter = 'blur(3px)';   /* the cells hang inside the drop, below its skin, so they read soft */
    for (let i = 0; i < 3200; i++) { const x = rc() * w, y = h * (0.12 + 0.88 * rc()), k = rc(); g.fillStyle = k < 0.45 ? 'rgba(130,60,175,0.26)' : k < 0.8 ? 'rgba(236,140,180,0.24)' : 'rgba(255,235,240,0.3)'; g.beginPath(); g.ellipse(x, y, 2.5 + rc() * 3, 2 + rc() * 2.5, rc() * 3, 0, 7); g.fill(); }
    g.filter = 'none';
  });
  const bead = TXT.lathe(prof, fluidMat, { segments: 72 });
  bead.name = 'aspirate-bead'; bead.userData.txBevel = false; bead.castShadow = false;
  bead.scale.set(1.08, 1, 0.94);   /* a bead set from a needle is never quite round */
  bead.position.set(BX, SLIDE_T, BZ); base.add(bead);

  /* ITS SHADOW AND ITS CAUSTIC on the glass: a soft violet rose shade pushed away from the key, a bright rose focus inside it */
  const toLocal = (wx, wz) => { const c = Math.cos(SLIDE_RY), s = Math.sin(SLIDE_RY); return [wx * c - wz * s, wx * s + wz * c]; };   /* world xz offset to slide axes */
  const off = toLocal(SH[0] * HD * 0.75, SH[1] * HD * 0.75);
  const shadeTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,255,255,0.9)'); gr.addColorStop(0.55, 'rgba(255,255,255,0.75)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const shadeMat = new THREE.MeshBasicMaterial({ name: 'bead-shade', map: shadeTex, color: 0x3c1a74, transparent: true, opacity: 0.7, depthWrite: false });
  shadeMat.userData.txSurface = false;
  const shLen = Math.hypot(SH[0], SH[1]) * HD;
  const shade = new THREE.Mesh(new THREE.PlaneGeometry(RD * 2.2 + shLen * 1.2, RD * 2.05), shadeMat); shade.rotation.x = -Math.PI / 2;
  shade.rotation.z = Math.atan2(-off[1], off[0]); shade.position.set(BX + off[0], SLIDE_T + 0.00002, BZ + off[1]); shade.userData.txBevel = false; shade.renderOrder = 1; base.add(shade);
  const causTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,236,240,0.95)'); gr.addColorStop(0.2, 'rgba(255,170,190,0.7)'); gr.addColorStop(0.55, 'rgba(240,110,150,0.28)'); gr.addColorStop(1, 'rgba(240,110,150,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const causMat = new THREE.MeshBasicMaterial({ name: 'bead-caustic', map: causTex, transparent: true, opacity: 0.6, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
  causMat.userData.txSurface = false;
  const off2 = toLocal(SH[0] * HD * 0.95, SH[1] * HD * 0.95);
  const caustic = new THREE.Mesh(new THREE.PlaneGeometry(RD * 1.9, RD * 1.1), causMat); caustic.name = 'caustic'; caustic.rotation.x = -Math.PI / 2;
  caustic.rotation.z = Math.atan2(-off2[1], off2[0]); caustic.position.set(BX + off2[0], SLIDE_T + 0.00003, BZ + off2[1]); caustic.userData.txBevel = false; caustic.renderOrder = 2; base.add(caustic);

  /* FINISHED SMEARS behind, lying on the pad out of focus: what every drop becomes. The chassis slide, its smear painted
   * here at macro resolution (violet head, rose body, feathered edge) so it reads through the lens blur */
'''+smear+'''
  [[-0.014, -0.02, 0.2], [0.018, -0.03, 0.46], [-0.032, -0.04, -0.12]].forEach(([dx, dz, ry]) => {
    const s = K.make('glass_slide', { smear: false, frost: false, seed: 5 }); glassNoShadow(s);
    const sm = new THREE.Mesh(new THREE.PlaneGeometry(SM_L, SM_W).rotateX(-Math.PI / 2).translate(SM_L / 2, 0, 0), smearMat);
    sm.position.set(-0.0165, SLIDE_T + 0.00003, 0); sm.userData.txBevel = false; sm.renderOrder = 2; s.add(sm);
    s.position.set(B[0] + dx, 0, B[2] + dz); s.rotation.y = ry; TXT.add(R, s);
    soft(s, SLIDE_L * 1.05, SLIDE_W * 1.14, SH[0] * 0.0006, 0.00006, SH[1] * 0.0006, 0.3);
  });

  /* THE NEEDLE: a fine needle ground to a bevel with its open lumen, on a translucent blue hub with luer lugs and the steel
   * cannula seen through it, lifted a hair off the bead it just set, a last small bead still clinging to the bevel */
  const syr = new THREE.Group(); syr.name = 'needle';
  const hubMat = new THREE.MeshPhysicalMaterial({ name: 'blue-plastic-hub', color: 0x6aa8ff, roughness: 0.14, transmission: 0.7, thickness: 0.003, ior: 1.49, attenuationColor: new THREE.Color(0x2a6fe0), attenuationDistance: 0.003, clearcoat: 0.8, clearcoatRoughness: 0.1 });
  const clear = new THREE.MeshPhysicalMaterial({ name: 'clear-polypropylene', color: 0xf4f8ff, roughness: 0.18, metalness: 0, transmission: 0.82, thickness: 0.001, ior: 1.49, clearcoat: 0.6 });
  const steel = new THREE.MeshStandardMaterial({ name: 'needle-steel-brushed', color: 0xc4d2ee, metalness: 0.9, roughness: 0.38 });
  const lumenMat = new THREE.MeshStandardMaterial({ name: 'needle-lumen', color: 0x3a1d5a, roughness: 0.5 });
  lumenMat.userData.txSurface = false;
  const NR = 0.00036, NL = 0.025, BEV = 2.6;   /* 22 gauge, 25 mm, the bevel's slope */
  /* the needle runs along +x with its tip at x = 0: a tube whose tip end is cut on a slant */
  const nGeo = new THREE.CylinderGeometry(NR, NR, NL, 40, 8, false), np = nGeo.attributes.position;
  for (let i = 0; i < np.count; i++) { const y = np.getY(i); if (y < -NL / 2 + 1e-6) np.setY(i, -NL / 2 + (np.getX(i) + NR) * BEV); }
  nGeo.computeVertexNormals();
  const lumenTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => { const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, '#2a1240'); gr.addColorStop(0.58, '#3a1d5a'); gr.addColorStop(0.62, '#f4f7fc'); gr.addColorStop(0.8, '#b8c4dc'); gr.addColorStop(1, '#e8eef8'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const lumenFace = new THREE.MeshStandardMaterial({ name: 'needle-bevel-ground', map: lumenTex, metalness: 0.7, roughness: 0.22 }); lumenFace.userData.txSurface = false;
  const needle = new THREE.Mesh(nGeo, [steel, steel, lumenFace]); needle.rotation.z = -Math.PI / 2; needle.position.set(NL / 2, 0, 0); needle.userData.txBevel = false; syr.add(needle);
  const cannula = new THREE.Mesh(new THREE.CylinderGeometry(NR * 1.05, NR * 1.05, 0.011, 20), steel); cannula.rotation.z = Math.PI / 2; cannula.position.set(NL + 0.004, 0, 0); cannula.userData.txBevel = false; syr.add(cannula);
  const hub = TXT.lathe([[0, 0], [0.0011, 0], [0.0016, 0.0015], [0.0026, 0.0085], [0.0034, 0.0105], [0.0032, 0.0125], [0, 0.0125]], hubMat, { segments: 48 });
  hub.rotation.z = -Math.PI / 2; hub.position.set(NL - 0.001, 0, 0); syr.add(hub);
  [0, Math.PI].forEach((a) => { const w = TXT.roundedBox(0.0016, 0.0012, 0.0026, 0.0004, hubMat); w.position.set(NL + 0.0105, Math.cos(a) * 0.0036, 0); syr.add(w); });
  const tipBarrel = new THREE.Mesh(new THREE.CylinderGeometry(0.0013, 0.0018, 0.008, 24), clear); tipBarrel.rotation.z = Math.PI / 2; tipBarrel.position.set(NL + 0.0145, 0, 0); syr.add(tipBarrel);
  const clingMat = fluidMat.clone(); clingMat.map = null; clingMat.userData.txSurface = false;
  const cling = TXT.lathe([[0.0003, 0], [0.00034, 0.0002], [0.0003, 0.0004], [0.00016, 0.00056], [0, 0.0006]], clingMat, { segments: 32 });
  cling.name = 'bevel-bead'; cling.position.set(0.00025, NR * 0.75, 0); cling.userData.txBevel = false; syr.add(cling);
  /* point it: the tip just above the bead's crown, the hub climbing up and right toward the lens side */
  const up = new THREE.Vector3(0.74, 0.5, -0.12).normalize();
  syr.quaternion.setFromUnitVectors(new THREE.Vector3(1, 0, 0), up);
  syr.rotateX(Math.PI - 0.35);   /* roll the bevel so its open face turns up toward the lens, the point down at the bead */
  syr.position.set(B[0] + 0.0002, B[1] + HD + 0.0009, B[2] + 0.0001);
  syr.traverse((m) => { if (m.isMesh) { m.castShadow = !(m.material && m.material.transmission > 0.5); m.receiveShadow = true; } });
  R.scene.add(syr);

  /* THE FILM: the bead trembles on the glass, its caustic shimmers with it, the bevel bead swells, the glint travels */
  TXT.act(R, bead, 'fn', { name: 'bead-trembles', fn: (t, o, rest) => { const k = Math.sin(Math.PI * 2 * t / 1.7); o.scale.set(rest.scale.x * (1 + 0.035 * k), rest.scale.y * (1 - 0.1 * k), rest.scale.z * (1 + 0.035 * k)); } });
  TXT.act(R, caustic, 'fn', { name: 'caustic-shimmers', fn: (t, o) => { const k = Math.sin(Math.PI * 2 * t / 1.7); o.material.opacity = 0.6 * (0.7 + 0.3 * k); o.scale.set(1 - 0.12 * k, 1 - 0.12 * k, 1); } });
  TXT.act(R, cling, 'pulse', { name: 'bevel-bead', amp: 0.35, period: 2.4 });
  TXT.act(R, glint, 'fn', { name: 'glint-travels', fn: (t, o, rest) => { o.position.x = rest.position.x - 0.01 * Math.sin(Math.PI * 2 * t / 9.5); o.material.opacity = 0.2 * (0.55 + 0.45 * Math.cos(Math.PI * 2 * t / 3.1)); } });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  /* acceptance: the slide spans at least 70 percent of the frame width */
  base.updateMatrixWorld(true);
  const Wp = (x, z) => { const v = base.localToWorld(new THREE.Vector3(x, SLIDE_T, z)); return [v.x, v.y, v.z]; };
  const ends = [[-SLIDE_L / 2, SLIDE_W / 2], [SLIDE_L / 2, SLIDE_W / 2], [-SLIDE_L / 2, -SLIDE_W / 2], [SLIDE_L / 2, -SLIDE_W / 2]].map(p => CH.project(THREE, R, Wp(p[0], p[1])));
  const xs = ends.map(q => Math.max(0, Math.min(CH.W, q[0])));
  const span = (Math.max(...xs) - Math.min(...xs)) / CH.W;
  if (span < 0.7) throw new Error('the slide spans ' + span.toFixed(2) + ' of the frame width, under 0.70');
  const by = CH.project(THREE, R, B)[1];

  const mk = () => { const c = document.createElement('canvas'); c.width = CH.W * 2; c.height = CH.H * 2; return [c, c.getContext('2d')]; };
  const [midC, mg] = mk(), [shC, sg] = mk();
  const band = (g, half, feather, up) => {
    const y0 = (by - half - feather - (up || 0)) * 2, y1 = (by + half + feather) * 2, m = g.createLinearGradient(0, y0, 0, y1), f = feather / (2 * (half + feather) + (up || 0));
    m.addColorStop(0, 'rgba(0,0,0,0)'); m.addColorStop(f, 'rgba(0,0,0,1)'); m.addColorStop(1 - f, 'rgba(0,0,0,1)'); m.addColorStop(1, 'rgba(0,0,0,0)');
    g.globalCompositeOperation = 'destination-in'; g.fillStyle = m; g.fillRect(0, 0, CH.W * 2, CH.H * 2); g.globalCompositeOperation = 'source-over';
  };
  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    /* THE LENS: a macro's thin plane of focus through the bead, the far pad and the near frost falling off in two steps */
    cx.filter = 'blur(12px)'; cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2); cx.filter = 'none';
    mg.setTransform(1, 0, 0, 1, 0, 0); mg.clearRect(0, 0, midC.width, midC.height); mg.filter = 'blur(6px)'; mg.drawImage(gl, 0, 0, midC.width, midC.height); mg.filter = 'none'; band(mg, 170, 170, 260);
    cx.drawImage(midC, 0, 0);
    sg.setTransform(1, 0, 0, 1, 0, 0); sg.clearRect(0, 0, shC.width, shC.height); sg.drawImage(gl, 0, 0, shC.width, shC.height); band(sg, 70, 120);
    cx.drawImage(shC, 0, 0);
    cx.scale(2, 2);
    [".kick", ".count", ".tx-site", ".src"].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: s === '.kick' || s === '.count' ? 0.6 : 0.5, fade: 90 }); });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.52, fade: 200 });
    CH.seat(cx, { sel: '.dek', a: 0.3, fade: 60 });
    TXLOOK.footWash(cx, { tone: CH.TONE, a: 0.3, height: 170 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
</script>
</body>
</html>
'''
open('out/2026-12-23/slides/slide-02.html','w').write(head+pad+mid)
