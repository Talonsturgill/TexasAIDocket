/* deck/2026-12-05-southpole-bespoke.js, the SPINE for the December 5th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Firefly Aerospace completed the critical design review for its Blue Ghost mission to the Moon's south pole, targeted to launch
 * no earlier than 2029, and moves the lander and its Elytra orbital vehicle into production in its newly expanded cleanroom. Its
 * vice president of spacecraft says the autonomous vision navigation and hazard avoidance system that landed the first mission at
 * sunrise in long shadows is being integrated across its spacecraft (tx-2026-0410). Every figure is Firefly's own.
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (wonder), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT. Set in N.ACCENT below, with its ONE meaning written in out/2026-12-05/accent.json and copied word for word into
 * every brief.
 *
 * THE MODELS the kit lacks, in the kit's conventions (metres, y up, origin on the ground, front on +z) so Phase 17 can queue
 * the lift: lunar_lander, lunar_rover, regolith_boulder. They are drawn to illustrate, to no maker's exact design, BASIC and
 * true size; a frame refines them in its own code and never edits this file. No legible text, no logo, no likeness of a real
 * person. Every count a frame draws is read from window.FIG in that frame's own code. The chassis types no figure.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("southpole.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "southpole", look: "v2", tone: "wonder", bespoke: true,
    light: { az: -62, el: 14 },
    sky: { preset: "v2wonder" },
    ground: "#c9b8a4",
    material: "#f4ead8",
    accent: "#FFCC00",
    grade: TXLOOK.grade("wonder")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261205; N.TONE = "wonder"; N.P = TXLOOK.palette("wonder"); N.INK = N.P.ink;
  N.ACCENT = 0xffcc00;        /* wonder lemon: the ground a machine has judged safe to set down on, and nothing else */
  N.FOIL = 0xd9a441; N.SILVERFOIL = 0xc9cdd6; N.CELL = 0x1f2f6b; N.REGOLITH = 0x9a958f; N.WHITEPAINT = 0xeef0f2; N.ALU = 0xc9ced6; N.STEEL = 0xd7dde3; N.PAPER = 0xf4ead8; N.INKLINE = 0x2a2540;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent, emissive so the grade can't mute it. Use it only for what accent.json says it means. */
  N.accentMat = function (K) { return K.mat("sp-accent", { color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: 1.4, roughness: 0.4 }, true); };
  N.foilMat = function (K) { var T = N.T; var tex = N.canvasTex(T, 256, 256, function (g, w, h) { g.fillStyle = "#d9a441"; g.fillRect(0, 0, w, h); var r = N.rng(7);
      for (var i = 0; i < 260; i++) { g.strokeStyle = "rgba(" + (r() < 0.5 ? "255,236,170" : "120,80,20") + "," + (0.12 + r() * 0.25) + ")"; g.lineWidth = 1 + r() * 3; g.beginPath(); var x = r() * w, y = r() * h; g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 80, y + (r() - 0.5) * 80); g.stroke(); } });
    return K.mat("sp-foil", { color: 0xffffff, map: tex, metalness: 0.9, roughness: 0.32, envMapIntensity: 1.3 }, true); };
  N.silverFoilMat = function (K) { return K.mat("sp-silverfoil", { color: N.SILVERFOIL, metalness: 0.95, roughness: 0.28 }, true); };
  N.cellMat = function (K) { return K.mat("sp-cell", { color: N.CELL, metalness: 0.4, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.08 }, true); };
  N.regolithMat = function (K) { return K.mat("sp-regolith", { color: N.REGOLITH, metalness: 0, roughness: 0.98 }, true); };
  N.whiteMat = function (K) { return K.mat("sp-white", { color: N.WHITEPAINT, metalness: 0.05, roughness: 0.5, clearcoat: 0.3 }, true); };
  N.aluMat = function (K) { return K.mat("sp-alu", { color: N.ALU, metalness: 1, roughness: 0.3 }, true); };
  N.steelMat = function (K) { return K.mat("sp-steel", { color: N.STEEL, metalness: 1, roughness: 0.22 }, true); };
  N.paperMat = function (K) { return K.mat("sp-paper", { color: N.PAPER, metalness: 0, roughness: 0.92 }, true); };
  N.inkMat = function (K) { return K.mat("sp-ink", { color: N.INKLINE, metalness: 0, roughness: 0.6 }, true); };
  N.panelMat = function (K) { return K.mat("sp-panel", { color: 0xe7e3ea, metalness: 0.2, roughness: 0.55 }, true); };
  N.lensMat = function (K) { return K.mat("sp-lens", { color: 0x101830, metalness: 0.2, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.02 }, true); };

  /* THE MODELS THE KIT LACKS. A frame calls nothing: CH.boot installs them. All in metres. Drawn to illustrate. */
  N.installKit = function (K, THREE, TXT) {
    if (K.registry && K.registry.lunar_lander) return;
    N.T = THREE;
    var shadowAll = function (g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; };
    var cyl = function (r0, r1, h, mat, seg) { var m = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg || 24), mat); return m; };
    var strut = function (a, b, r, mat) { var A = new THREE.Vector3(a[0], a[1], a[2]), B = new THREE.Vector3(b[0], b[1], b[2]); var len = A.distanceTo(B);
      var m = cyl(r, r, len, mat, 12); m.position.copy(A).add(B).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()); return m; };
    /* LUNAR LANDER. A squat robotic lander about 2 m tall and 3.5 m across the footpads: an octagonal body wrapped in gold and
     * silver insulation foil, a deck of solar cells on the top, four splayed legs with shock struts and dish footpads, an engine
     * bell under the body, two camera pods on the descent side (+z) for the vision navigation, and a payload deck. Options:
     * legs (default 4), deployed (legs out), rovers (0 to 2 small rover boxes stowed on the deck), lensGlow (accent on the camera
     * lenses). Drawn to illustrate, to no maker's exact design. Front on +z. */
    K.define("lunar_lander", { size: [3.5, 2.0, 3.5], options: { legs: 4, rovers: 0, lensGlow: false }, note: "Robotic lunar lander, foil body, four legs, camera pods. Illustrative.",
      make: function (o) { o = Object.assign({ legs: 4, rovers: 0, lensGlow: false }, o || {}); var g = new THREE.Group();
        var body = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 1.0, 0.95, 8), N.foilMat(K)); body.position.y = 1.05; body.rotation.y = Math.PI / 8; g.add(body);
        var band = new THREE.Mesh(new THREE.CylinderGeometry(1.02, 1.02, 0.12, 8), N.silverFoilMat(K)); band.position.y = 1.5; band.rotation.y = Math.PI / 8; g.add(band);
        var deck = TXT.roundedBox(1.7, 0.08, 1.7, 0.03, N.whiteMat(K)); deck.position.y = 1.58; g.add(deck);
        for (var i = 0; i < 3; i++) { var cell = TXT.roundedBox(0.5, 0.03, 1.5, 0.01, N.cellMat(K)); cell.position.set(-0.55 + i * 0.55, 1.64, 0); g.add(cell); }
        var bell = cyl(0.12, 0.3, 0.4, N.steelMat(K)); bell.position.y = 0.45; g.add(bell);
        var tankA = new THREE.Mesh(new THREE.SphereGeometry(0.28, 20, 14), N.silverFoilMat(K)); tankA.position.set(0.55, 1.05, -0.55); g.add(tankA);
        for (var l = 0; l < o.legs; l++) { var a = Math.PI / 4 + l * 2 * Math.PI / o.legs, ca = Math.cos(a), sa = Math.sin(a);
          var top = [ca * 0.85, 1.2, sa * 0.85], foot = [ca * 1.65, 0.08, sa * 1.65], knee = [ca * 1.25, 0.65, sa * 1.25];
          g.add(strut(top, foot, 0.05, N.aluMat(K))); g.add(strut([ca * 0.9, 0.62, sa * 0.9], knee, 0.035, N.aluMat(K)));
          var pad = cyl(0.26, 0.2, 0.08, N.aluMat(K)); pad.position.set(foot[0], 0.04, foot[2]); g.add(pad); }
        for (var c = -1; c <= 1; c += 2) { var pod = TXT.roundedBox(0.18, 0.16, 0.2, 0.02, N.whiteMat(K)); pod.position.set(c * 0.32, 0.72, 0.98); g.add(pod);
          var lens = cyl(0.05, 0.05, 0.04, o.lensGlow ? N.accentMat(K) : N.lensMat(K)); lens.rotation.x = Math.PI / 2; lens.position.set(c * 0.32, 0.72, 1.09); g.add(lens); }
        for (var r = 0; r < Math.min(2, o.rovers); r++) { var rb = TXT.roundedBox(0.45, 0.22, 0.32, 0.03, N.silverFoilMat(K)); rb.position.set(-0.4 + r * 0.8, 1.75, -0.4); g.add(rb); }
        return shadowAll(g); } });
    /* LUNAR ROVER. A small four wheeled robotic rover, 0.6 x 0.35 x 0.5 m: a foil wrapped chassis box, a solar lid, a mast with
     * a camera head and four mesh wheels. Drawn to illustrate. Front on +z. */
    K.define("lunar_rover", { size: [0.6, 0.45, 0.5], options: {}, note: "Small robotic lunar rover. Illustrative.",
      make: function () { var g = new THREE.Group();
        var b = TXT.roundedBox(0.5, 0.18, 0.4, 0.03, N.silverFoilMat(K)); b.position.y = 0.2; g.add(b);
        var lid = TXT.roundedBox(0.52, 0.02, 0.42, 0.01, N.cellMat(K)); lid.position.y = 0.3; g.add(lid);
        var mast = cyl(0.012, 0.012, 0.16, N.aluMat(K), 8); mast.position.set(0.15, 0.39, 0.12); g.add(mast);
        var head = TXT.roundedBox(0.08, 0.05, 0.06, 0.01, N.whiteMat(K)); head.position.set(0.15, 0.48, 0.13); g.add(head);
        [[-0.24, 0.17], [0.24, 0.17], [-0.24, -0.17], [0.24, -0.17]].forEach(function (p) { var w = cyl(0.09, 0.09, 0.06, N.aluMat(K), 18); w.rotation.z = Math.PI / 2; w.position.set(p[0], 0.09, p[1]); g.add(w); });
        return shadowAll(g); } });
    /* REGOLITH BOULDER. A lumpy grey rock, size s metres across, seeded. */
    K.define("regolith_boulder", { size: [1, 0.7, 1], options: { s: 1, seed: 1 }, note: "A seeded lunar boulder. Illustrative.",
      make: function (o) { o = Object.assign({ s: 1, seed: 1 }, o || {}); var geo = new THREE.IcosahedronGeometry(0.5, 2), p = geo.attributes.position, r = N.rng(o.seed * 977);
        for (var i = 0; i < p.count; i++) { var k = 0.75 + r() * 0.4; p.setXYZ(i, p.getX(i) * k, p.getY(i) * k * 0.7, p.getZ(i) * k); }
        geo.computeVertexNormals(); var m = new THREE.Mesh(geo, N.regolithMat(K)); m.scale.setScalar(o.s); m.position.y = 0.25 * o.s; var g = new THREE.Group(); g.add(m); return shadowAll(g); } });
  };
  N.studioOpts = function (o) { o = o || {}; return { tone: N.TONE, w: (o.w || 4.2) * 1.6, d: (o.d || 3.2) * 1.4, h: 3.2, radius: 0.9, env: 0.95, hemi: 0.7 }; };
  N.roomOpts = function (o) {
    o = o || {};
    return { w: o.w || 4.2, d: o.d || 3.2, h: 3.0, floor: "concrete", wall: o.wall || 0x16161b, window: null, ceiling: o.ceiling !== false, light: o.light == null ? 0.12 : o.light };
  };
  /* a parallel camera `span` metres wide, for a frame that compares lengths and must not foreshorten them */
  N.ortho = function (THREE, R, span) { var w = span / 2, h = w * N.H / N.W; R.camera = new THREE.OrthographicCamera(-w, w, h, -h, 0.01, 40); return R.camera; };
  /* an SVG leader from a label's anchor to a world point, registered for qa's leader check */
  N.leader = function (THREE, R, from, world, what) {
    var at = N.project(THREE, R, world), s = N.svg(), l = document.createElementNS("http://www.w3.org/2000/svg", "polyline");
    l.setAttribute("points", from[0] + "," + from[1] + " " + at[0] + "," + at[1]); l.setAttribute("fill", "none"); l.setAttribute("stroke", N.P.ink); l.setAttribute("stroke-width", "3"); l.setAttribute("stroke-linecap", "round");
    s.appendChild(l); (window.__txLeaders = window.__txLeaders || []).push({ target: what, at: at, to: at }); return at;
  };
  /* A CAMERA BEARING FROM THE SUN: the horizontal direction `deg` degrees clockwise (to the right) of the sun's own
   * bearing, so a frame can put the warm seam at its left edge by looking a little right of the sun. */
  N.bearing = function (TXT, deg) {
    var sd = TXT.sunDir(), hx = sd.x, hz = sd.z, n = Math.hypot(hx, hz) || 1; hx /= n; hz /= n;
    var a = -deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
    return [hx * c - hz * s, hz * c + hx * s];
  };
  N.dress = function (cx, o) { o = o || {}; if (TXLOOK.active()) { TXLOOK.footWash(cx, { a: 0.42, height: 230 }); N.typeDark(cx, o); return cx; } N.post(cx, { a: 0.3, veil: 0.35, veilH: 240 }); N.footWash(cx, { a: o.foot || 0.6 }); N.typeDark(cx, { fade: o.fade == null ? 120 : o.fade, pad: o.pad, a: 0.6 }); return cx; };
  /* the deck's rig, read from the chassis declaration, with its acne bias */
  N.rig = function (TXT, R, W, size, target, o) { o = o || {}; TXT.deckRig(R, N.rigSpec(W, size, o.map || 2048), N.rigOpts(target, o)); return N.unacne(R, o.normalBias == null ? 0.02 : o.normalBias); };

  /* THE KEY'S POOL: the declared low key, concentrated where the subject stands. A spot with no falloff, hung on the key's
   * own bearing far enough out that its casts run parallel to the sun's, so it never reads as a second light. */
  N.pool = function (THREE, TXT, R, at, o) {
    o = o || {};
    var r = o.radius || 6, d = r * 7, sd = TXT.sunDir();
    var sp = new THREE.SpotLight(o.color || 0xffc890, o.i == null ? 3 : o.i, 0, Math.atan(r / d), o.penumbra == null ? 0.65 : o.penumbra, 0);
    sp.position.set(at[0] + sd.x * d, at[1] + sd.y * d + (o.lift || 0), at[2] + sd.z * d); sp.target.position.set(at[0], at[1], at[2]);
    sp.castShadow = true; sp.shadow.mapSize.set(2048, 2048); sp.shadow.bias = -0.0005; sp.shadow.normalBias = o.normalBias == null ? 0.02 : o.normalBias;
    sp.shadow.camera.near = Math.max(0.1, d * 0.5); sp.shadow.camera.far = d * 1.6;
    R.scene.add(sp); R.scene.add(sp.target); return sp;
  };

  /* THE FLOOD ITSELF: a spot hung on the declared key's bearing, for a frame whose subject sits too low or too small for
   * the directional key to model it; it never comes from another side. */
  N.flood = function (THREE, R, from, at, o) {
    o = o || {};
    var sp = new THREE.SpotLight(o.color || 0xf0f3ff, o.i == null ? 40 : o.i, o.reach || 8, o.angle || 0.4, o.penumbra == null ? 0.55 : o.penumbra, 2);
    sp.position.set(from[0], from[1], from[2]); sp.target.position.set(at[0], at[1], at[2]);
    sp.castShadow = true; sp.shadow.mapSize.set(2048, 2048); sp.shadow.bias = -0.0006; sp.shadow.normalBias = 0.01;
    R.scene.add(sp); R.scene.add(sp.target); return sp;
  };
  /* THE LAB GOES DARK: the studio environment lifts the walls to grey, so a frame calls this after the rig. */
  N.darkRoom = function (R, o) {
    o = o || {};
    /* LOOK V2: no dark room. The studio keeps its environment; a frame's call trims the env a touch at most. */
    if (TXLOOK.active()) { if ('environmentIntensity' in R.scene) R.scene.environmentIntensity = Math.max(0.75, R.scene.environmentIntensity || 0.9); return R; }
    R.scene.environmentIntensity = o.env == null ? 0.12 : o.env;
    R.scene.traverse(function (l) { if (!l.isLight) return; if (l.isHemisphereLight || l.isAmbientLight) l.intensity *= (o.amb == null ? 0.35 : o.amb);
      else if (l.isDirectionalLight && !l.castShadow) l.intensity *= (o.fill == null ? 0.4 : o.fill); });
    return R;
  };

  /* THE TYPE BAND GOES TO THE DARK, darken only: a near black gradient from the top of the frame to just under the dek,
   * so the room's far edges behind the type sink rather than strike through it. */
  N.typeDark = function (cx, o) {
    o = o || {};
    if (TXLOOK.active()) return TXLOOK.typeWash(cx, { a: 0.5, fade: Math.max(200, o.fade || 0), pad: o.pad });
    var dek = document.querySelector(".dek"), b = dek ? dek.getBoundingClientRect() : { top: 400, height: 200 };
    var y1 = b.top + b.height + (o.pad == null ? 20 : o.pad), f = o.fade == null ? 90 : o.fade, a = o.a || 0.84;
    var g = cx.createLinearGradient(0, 0, 0, y1 + f); g.addColorStop(0, "rgba(4,5,8," + a + ")"); g.addColorStop(y1 / (y1 + f), "rgba(4,5,8," + (a * 0.9) + ")"); g.addColorStop(1, "rgba(4,5,8,0)");
    if (o.x1 == null) { cx.fillStyle = g; cx.fillRect(0, 0, N.W, y1 + f); return; }
    /* a column only, feathered on its right edge over `xf` px, so no seam is drawn down the frame */
    var c = document.createElement("canvas"); c.width = N.W * 2; c.height = N.H * 2; var k = c.getContext("2d"); k.scale(2, 2);
    k.fillStyle = g; k.fillRect(0, 0, N.W, y1 + f);
    var xf = o.xf || 220, m = k.createLinearGradient(o.x1 - xf, 0, o.x1, 0); m.addColorStop(0, "rgba(0,0,0,1)"); m.addColorStop(1, "rgba(0,0,0,0)");
    k.globalCompositeOperation = "destination-in"; k.fillStyle = m; k.fillRect(0, 0, N.W, N.H);
    cx.save(); cx.setTransform(1, 0, 0, 1, 0, 0); cx.drawImage(c, 0, 0); cx.restore();
  };

  /* a DOM label set beside a point in design px, so a leader's `at` and the label share one coordinate */
  N.pinLabel = function (id, at, off) { var el = document.getElementById(id); if (!el) return; el.style.left = Math.round(at[0] + (off ? off[0] : 0)) + "px"; el.style.top = Math.round(at[1] + (off ? off[1] : 0)) + "px"; return el; };

  /* a far lamp placed through the camera: the world point `dist` metres along the ray through screen (sx, sy) */
  N.lampAt = function (THREE, R, sx, sy, dist, size) {
    R.camera.updateMatrixWorld(true);
    var v = new THREE.Vector3(sx / N.W * 2 - 1, 1 - sy / N.H * 2, 0.5).unproject(R.camera).sub(R.camera.position).normalize().multiplyScalar(dist).add(R.camera.position);
    return N.lampGlow(THREE, R, [v.x, v.y, v.z], 0xeef2ff, size || 0.9, 0);
  };
  /* ---- frame helpers, carried from the 2026-11-13 and 2026-11-08 chassis ---------------------------------- */
  N.put = function (obj, contact) { N.TXT.add(N.R, obj); if (contact) N.TXT.contact(N.R, obj, contact === true ? undefined : contact); return obj; };
  N.project = function (THREE, R, p) { R.camera.updateMatrixWorld(true); var v = new THREE.Vector3(p[0], p[1], p[2]).project(R.camera); return [(v.x + 1) / 2 * N.W, (1 - v.y) / 2 * N.H]; };
  N.aim = function (THREE, R, TXT, from, point, sx, sy, fov) {
    var look = point.slice(), cam = R.camera;
    for (var it = 0; it < 40; it++) {
      TXT.frame(R, { fov: fov, from: from, look: look });
      var q = N.project(THREE, R, point), ex = q[0] - sx, ey = q[1] - sy;
      if (Math.abs(ex) < 0.5 && Math.abs(ey) < 0.5) break;
      cam.updateMatrixWorld(true);
      var right = new THREE.Vector3().setFromMatrixColumn(cam.matrixWorld, 0), up = new THREE.Vector3().setFromMatrixColumn(cam.matrixWorld, 1);
      var d = new THREE.Vector3(look[0] - from[0], look[1] - from[1], look[2] - from[2]).length(), k = 2 * d * Math.tan(fov * Math.PI / 360) / N.H;
      look = [look[0] + right.x * ex * k - up.x * ey * k, look[1] + right.y * ex * k - up.y * ey * k, look[2] + right.z * ex * k - up.z * ey * k];
    }
    return look;
  };
  N.rigSpec = function (W, size, map) {
    var rim = Object.assign({}, W.rig.rim, { i: (W.rig.rim.i || 0.8) * 0.6 });
    /* the flood is a 5000K LED, near neutral: the preset's faint lavender is warmed a step so white paint reads white */
    /* the key is the window's last light; a frame may scale it through N.KEY_SCALE */
    return Object.assign({}, W.rig, { rim: rim, key: Object.assign({}, W.rig.key, { i: (W.rig.key.i || 3) * (N.KEY_SCALE || 1), shadowSize: size || 14, mapSize: map || 2048 }) });
  };
  N.rigOpts = function (target, o) { o = o || {}; return { target: target, distance: o.distance || 40, shadowFar: o.shadowFar || 120, normalBias: o.normalBias == null ? 0.02 : o.normalBias }; };
  N.unacne = function (R, nb) { R.scene.traverse(function (l) { if (l.isDirectionalLight && l.castShadow) { l.shadow.normalBias = nb == null ? 0.04 : nb; l.shadow.bias = -0.0004; } }); return R; };
  N.BOUNCE = 0.5;
  N.warm = function (R, k) {
    R.scene.environmentIntensity = k == null ? 0.3 : k;
    if (!R._bounce) { R._bounce = new N.T.HemisphereLight(0x141a26, 0x3c3e42, N.BOUNCE); R.scene.add(R._bounce); }
    return R;
  };
  N.CSS = function () {
    var ink = N.INK, dek = "#D2D6DA", halo = "rgba(3,4,8,0.62)", halo2 = "rgba(3,4,8,0.46)";
    return [
      "* { margin:0; padding:0; box-sizing:border-box; }",
      "html, body { width:1080px; height:1350px; overflow:hidden; background:#06070B; }",
      'body { position:relative; font-family:"Manrope", sans-serif; -webkit-font-smoothing:antialiased; }',
      "canvas#art { position:absolute; left:0; top:0; width:1080px; height:1350px; }",
      '.hook { position:absolute; left:80px; top:150px; width:900px; font-family:"Fraunces", serif; font-weight:700; line-height:0.98; color:' + ink + '; font-variation-settings:"opsz" 144; z-index:10; }',
      ".dek { position:absolute; left:82px; width:820px; font-size:31px; font-weight:600; line-height:1.38; color:" + dek + "; z-index:10; }",
      '.tx-site { position:absolute; right:80px; bottom:80px; font-family:"JetBrains Mono", monospace; font-size:24px; letter-spacing:0.07em; line-height:1.5; color:' + ink + '; white-space:nowrap; z-index:20; }',
      '.lab { position:absolute; font-family:"JetBrains Mono", monospace; font-size:34px; font-weight:500; letter-spacing:0.04em; line-height:1.2; text-align:center; color:' + ink + '; white-space:nowrap; z-index:12; }',
      ".lab.gold { color:#E0956A; }",
      ".hook, .dek, .lab, .kick, .count, .src { font-feature-settings:\"calt\" 0; }",
      ".hook, .dek, .kick, .count, .lab { text-shadow:0 0 2px " + halo + ", 0 1px 14px " + halo2 + "; }",
      ".tx-site, .src { text-shadow:0 0 2px " + halo + ", 0 1px 4px " + halo2 + "; }"
    ].join("\n") + "\n" + TXLOOK.css(N.TONE);
  };
  /* the bespoke type seat: a soft tint in the tone's deep hue around wherever this frame put its type */
  N.seat = function (cx, o) { return TXLOOK.typeSeat(cx, Object.assign({ tone: N.TONE }, o || {})); };
  N.follow = function () {
    var h = document.getElementById("hook");
    Array.prototype.forEach.call(document.querySelectorAll(".dek[data-follow]"), function (d) { d.style.top = (h.offsetTop + h.getBoundingClientRect().height + (+d.dataset.follow)) + "px"; });
  };
  N.start = function (o) {
    var st = document.createElement("style"); st.textContent = N.CSS(); document.head.insertBefore(st, document.head.firstChild);
    TXLAYOUT.mount(document.body, { kicker: o.kicker, counter: o.counter, src: o.src, ink: N.P.dek });
    TX.fitText(document.getElementById("hook"), o.fit || { min: 80, max: 104, maxLines: 2 });
    N.follow();
  };
  N.glCanvas = function () { var c = document.createElement("canvas"); c.width = N.W * 2; c.height = N.H * 2; return c; };
  N.boot = async function (THREE, bench, initKit, o) {
    N.T = THREE; await document.fonts.ready; N.start(o);
    var TXT = typeof bench === "function" ? bench(THREE) : bench, K = initKit(THREE, TXT);
    N.K = K; N.TXT = TXT; N.installKit(K, THREE, TXT);
    return { TXT: TXT, K: K, gl: N.glCanvas(), W: TXT.deckWorld() };
  };
  N.bootFlat = async function (o) { await document.fonts.ready; N.start(o); return document.getElementById("art").getContext("2d"); };
  N.EXPOSURE = 1.0;
  N.stage = function (TXT, gl, W, o) {
    o = o || {};
    N.R = TXT.setup(gl, { w: N.W, h: N.H, fog: [W.haze, o.fog == null ? W.fogDensity : o.fog], exposure: W.exposure * N.EXPOSURE * (o.exposure || 1), tone: W.tone, fov: o.fov || 32, near: o.near || 0.05, far: o.far || 6000 });
    return N.R;
  };
  N.develop = function (shot, glCanvas) {
    if (!shot || !shot.ok) throw new Error("the GPU frame came back black: " + JSON.stringify(shot));
    var cx = document.getElementById("art").getContext("2d"); cx.scale(2, 2); cx.drawImage(glCanvas, 0, 0, N.W, N.H);
    /* THE FURNITURE SEAT, the same on every frame: a darken-only seat in the tone's own deep hue behind the kicker, counter, site line,
     * and claim ids, so the mono furniture clears the rubric's 4.5 contrast floor on whatever world a frame stands in. Never a plate. */
    [".kick", ".count", ".tx-site", ".src"].forEach(function (s) { if (document.querySelector(s)) N.seat(cx, { sel: s, a: 0.52, fade: 90 }); });   /* one seat per element: a seat spans the union of its selection */
    return cx;
  };
  N.pin = function (THREE, R, id, p, dx, dy) {
    var q = N.project(THREE, R, p), el = document.getElementById(id); if (!el) return q;
    el.style.left = Math.round(q[0] + (dx || 0)) + "px"; el.style.top = Math.round(q[1] + (dy || 0)) + "px"; return q;
  };
  N.glowTex = function (THREE) {
    if (N._glow) return N._glow;
    var c = document.createElement("canvas"); c.width = c.height = 64; var g = c.getContext("2d");
    var gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.18, "rgba(255,255,255,0.6)"); gr.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = gr; g.fillRect(0, 0, 64, 64); N._glow = new THREE.CanvasTexture(c); return N._glow;
  };
  /* a glow sprite and a small point light at a lamp, so a lit lens reads at feed size and lights what is near it */
  N.lampGlow = function (THREE, R, p, color, size, light) {
    var g = new THREE.Sprite(new THREE.SpriteMaterial({ map: N.glowTex(THREE), color: color, transparent: true, opacity: 0.9, depthWrite: false, fog: false }));
    g.scale.set(size || 0.9, size || 0.9, 1); g.position.set(p[0], p[1], p[2]); R.scene.add(g);
    if (light) { var pl = new THREE.PointLight(color, light, 8, 2); pl.position.set(p[0], p[1], p[2] + 0.3); R.scene.add(pl); }
    return g;
  };
  N.shade = function (cx, o) {
    o = o || {};
    var dek = document.querySelector(".dek"), bottom = o.to;
    if (bottom == null && dek) { var b = dek.getBoundingClientRect(); bottom = b.top + b.height; }
    if (bottom != null) bottom += o.pad == null ? 60 : o.pad;
    var a = Math.min(0.5, o.a == null ? 0.3 : o.a), c = N.lowRGB();
    if (bottom != null && a > 0) {
      var fade = o.fade || 180, gr = cx.createLinearGradient(0, 0, 0, bottom + fade);
      gr.addColorStop(0, "rgba(" + c + "," + a + ")"); gr.addColorStop(Math.max(0.05, bottom / (bottom + fade)), "rgba(" + c + "," + (a * 0.85) + ")"); gr.addColorStop(1, "rgba(" + c + ",0)");
      cx.fillStyle = gr; cx.fillRect(0, 0, N.W, bottom + fade);
    }
  };
  N.post = function (cx, o) {
    o = o || {};
    if (o.a !== 0) N.shade(cx, { a: o.a, to: o.to, fade: o.fade, pad: o.pad });
    var y0 = N.H - (o.veilH || 240), v = cx.createLinearGradient(0, y0, 0, N.H);
    for (var k = 0; k <= 8; k++) { var t = k / 8, e = t * t * (3 - 2 * t); v.addColorStop(t, "rgba(" + N.lowRGB() + "," + (Math.min(0.5, o.veil == null ? 0.3 : o.veil) * e).toFixed(4) + ")"); }
    cx.fillStyle = v; cx.fillRect(0, y0, N.W, N.H - y0);
  };
  /* a darken-only wash under the footer, so the site line and the claim ids sit on a dark field and no edge strikes them */
  N.footWash = function (cx, o) {
    o = o || {};
    [[o.x == null ? 850 : o.x, 1300, o.r || 460], [180, 1300, 300]].forEach(function (c) {
      var g = cx.createRadialGradient(c[0], c[1], 20, c[0], c[1], c[2]);
      var lc = N.lowRGB(), fa = (o.a || 0.72) * 0.6; g.addColorStop(0, "rgba(" + lc + "," + fa + ")"); g.addColorStop(0.55, "rgba(" + lc + "," + (fa * 0.6) + ")"); g.addColorStop(1, "rgba(" + lc + ",0)");
      cx.fillStyle = g; cx.fillRect(0, 0, N.W, N.H);
    });
  };
  N.lowRGB = function () { var h = N.P.low.replace("#", ""); return [0, 2, 4].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }).join(","); };
  N.svg = function () {
    var s = document.getElementById("over");
    if (!s) { s = document.createElementNS("http://www.w3.org/2000/svg", "svg"); s.id = "over"; s.setAttribute("width", N.W); s.setAttribute("height", N.H);
      s.setAttribute("style", "position:absolute;left:0;top:0;z-index:8;pointer-events:none"); document.body.appendChild(s); }
    return s;
  };
  N.rectOf = function (THREE, R, obj, m) {
    obj.updateMatrixWorld(true); var bb = new THREE.Box3().setFromObject(obj), xs = [], ys = [];
    [bb.min.x, bb.max.x].forEach(function (x) { [bb.min.y, bb.max.y].forEach(function (y) { [bb.min.z, bb.max.z].forEach(function (z) { var q = N.project(THREE, R, [x, y, z]); xs.push(q[0]); ys.push(q[1]); }); }); });
    m = m == null ? 18 : m;
    var x0 = Math.min.apply(null, xs) - m, y0 = Math.min.apply(null, ys) - m, x1 = Math.max.apply(null, xs) + m, y1 = Math.max.apply(null, ys) + m;
    return [x0, y0, x1 - x0, y1 - y0];
  };
  global.CH = N;
})(this);
