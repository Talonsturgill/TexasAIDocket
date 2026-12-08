/* deck/2026-12-08-longmemory-bespoke.js, the SPINE for the December 8th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * RoboTTT, a robot model from NVIDIA, Stanford and UT Austin co-advised by UT Austin's Yuke Zhu, was one of six Best Paper
 * finalists at the Conference on Robot Learning, held in Austin for the first time in 2026. It carries 8K timesteps of what its
 * cameras saw and its arms did, about five minutes at 30 Hz by the paper's account, and on the authors' two armed tabletop robot
 * it fully completed a five minute, ten stage toy robot assembly no baseline finished (tx-2026-0417). Every result is the
 * authors' own, in a lab.
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE, bespoke:true, the tone's grade and the accent. Each frame
 * picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, with its ONE meaning written in out/2026-12-08/accent.json and copied word for word into every
 * brief.
 *
 * THE MODELS. Seven the kit lacks are built below (depth_camera, desk_arm, bimanual_cell, gear_bot, memory_tape, tape_reel,
 * snap_board). Everything else is a kit
 * model in ARSENAL.md. No legible text, no logo, no likeness of a real person, no humanoid face, no maker's exact design.
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("longmemory.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "longmemory", look: "v2", tone: "win", bespoke: true,
    light: { az: -55, el: 38 },
    sky: { preset: "v2win" },
    ground: "#d9cbb4",
    material: "#e9e6df",
    accent: "#A3E635",
    grade: TXLOOK.grade("win")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261208; N.TONE = "win"; N.P = TXLOOK.palette("win"); N.INK = N.P.ink;
  N.ACCENT = 0xa3e635;        /* the win tone's lime: RoboTTT's own remembered history, and nothing else */
  N.ALU = 0xb9c0c8; N.PAINT = 0xe9e6df; N.MAT = 0x3b4a66; N.TOY_Y = 0xf2c14e; N.TOY_B = 0x2f8fd8; N.TOY_R = 0xe8553f; N.TOY_G = 0x3fae7a; N.INKLINE = 0x1e2240; N.PAPER = 0xf4ead8; N.OAK = 0xb98a5c;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent, emissive so the grade can't mute it. Use it only for what accent.json says it means. */
  N.accentMat = function (K) { return K.mat("lm-accent", { color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: 0.35, metalness: 0.1, roughness: 0.4, clearcoat: 0.6 }, true); };
  N.aluMat = function (K) { return K.mat("lm-alu", { color: N.ALU, metalness: 1, roughness: 0.32 }, true); };
  N.paintMat = function (K) { return K.mat("lm-paint", { color: N.PAINT, metalness: 0.05, roughness: 0.38, clearcoat: 0.5 }, true); };
  N.matMat = function (K) { return K.mat("lm-mat", { color: N.MAT, metalness: 0, roughness: 0.92 }, true); };
  N.oakMat = function (K) { return K.mat("lm-oak", { color: N.OAK, metalness: 0, roughness: 0.55, clearcoat: 0.4 }, true); };
  N.paperMat = function (K) { return K.mat("lm-paper", { color: N.PAPER, metalness: 0, roughness: 0.9 }, true); };
  N.inkMat = function (K) { return K.mat("lm-ink", { color: N.INKLINE, metalness: 0, roughness: 0.6 }, true); };

  /* THE MODELS the kit lacks, built here once under txkit.js conventions (metres, y up, origin on the ground at the
   * footprint's centre, front on +z, K.box with bevels, K.mat materials) so Phase 17 can lift them into assets/js/kit/
   * unchanged. Every one is drawn to illustrate, to no maker's exact design, with no legible text or logo.
   *   desk_arm        a small six axis tabletop arm, about 0.62 m reach, with a parallel gripper and a wrist camera
   *   depth_camera    a small stereo depth camera body, two lenses and an emitter window, on a ball mount
   *   bimanual_cell   two desk_arms on an aluminium extrusion table frame, a top camera on a mast, a bottom camera
   *                   looking up through a clear panel, a work mat. userData.tipL / tipR are the grippers' centres
   *   gear_bot        a toy robot kit in `stages` of 10: base plate, wheels, gears, chassis, shell, head, built to `stage`
   *   part_tray       a moulded tray of loose kit parts, the parts that remain at a given stage */
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var M = {
      paint: K.mat("rb-paint", { color: 0xe9e6df, metalness: 0.05, roughness: 0.38, clearcoat: 0.5, clearcoatRoughness: 0.3 }, true),
      joint: K.mat("rb-joint", { color: 0x2b2d3a, metalness: 0.25, roughness: 0.45 }, true),
      alu: K.mat("rb-alu", { color: 0xb9c0c8, metalness: 1, roughness: 0.32 }, true),
      aluDark: K.mat("rb-aludark", { color: 0x6f7782, metalness: 1, roughness: 0.4 }, true),
      glass: K.mat("rb-glass", { color: 0x1a1d2a, metalness: 0.2, roughness: 0.05, clearcoat: 1 }, true),
      lens: K.mat("rb-lens", { color: 0x0b0c14, metalness: 0.6, roughness: 0.08, clearcoat: 1 }, true),
      mat: K.mat("rb-mat", { color: 0x3b4a66, metalness: 0, roughness: 0.92 }, true),
      rubber: K.mat("rb-rubber", { color: 0x232530, metalness: 0, roughness: 0.85 }, true),
      clear: K.mat("rb-clear", { color: 0xdfe8f2, metalness: 0, roughness: 0.04, transmission: 0.85, thickness: 0.01, transparent: true, opacity: 0.35 }, true)
    };
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function toy(hex) { return K.mat("rb-toy-" + hex.toString(16), { color: hex, metalness: 0, roughness: 0.42, clearcoat: 0.6, clearcoatRoughness: 0.2 }, true); }

    K.define("depth_camera", {
      size: [0.09, 0.025, 0.025],
      options: { mount: true, color: 0x2b2d3a },
      note: "A small stereo depth camera body with two lenses and an emitter window, on an optional ball mount. Front on +z.",
      make: function (o) {
        var g = new THREE.Group(), body = TXT.roundedBox(0.09, 0.025, 0.023, 0.008, K.mat("rb-cam-" + o.color.toString(16), { color: o.color, metalness: 0.5, roughness: 0.35 }, true));
        body.position.y = 0.0125; g.add(body);
        var face = TXT.roundedBox(0.082, 0.018, 0.002, 0.004, M.glass); face.position.set(0, 0.0125, 0.0116); g.add(face);
        [-0.03, 0.03].forEach(function (x) { var l = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.0045, 0.002, 24), M.lens); l.rotation.x = Math.PI / 2; l.position.set(x, 0.0125, 0.0128); g.add(l); });
        var em = TXT.roundedBox(0.012, 0.006, 0.001, 0.001, M.lens); em.position.set(0.008, 0.0125, 0.0128); g.add(em);
        if (o.mount) { var b = new THREE.Mesh(new THREE.SphereGeometry(0.007, 16, 12), M.aluDark); b.position.y = -0.004; g.add(b); }
        g.userData.keepOrigin = true; return shade(g);
      }
    });

    K.define("desk_arm", {
      size: [0.16, 0.7, 0.16],
      options: { pose: [0.3, -0.35, 1.5, 0.7, 0], upper: 0.27, fore: 0.25, grip: 0.6, camera: true },
      note: "An illustrative small six axis tabletop arm with a parallel gripper and a wrist camera, to no maker's design. pose [turret, shoulder, elbow, wrist, roll] radians; grip 0 closed to 1 open.",
      make: function (o) {
        var g = new THREE.Group(), P = o.pose;
        var base = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.072, 0.03, 40), M.joint); base.position.y = 0.015; g.add(base);
        var turret = new THREE.Group(); turret.position.y = 0.03; turret.rotation.y = P[0]; g.add(turret);
        var tb = TXT.roundedBox(0.09, 0.08, 0.1, 0.025, M.paint); tb.position.y = 0.04; turret.add(tb);
        var shoulder = new THREE.Group(); shoulder.position.set(0, 0.09, 0); shoulder.rotation.x = P[1]; turret.add(shoulder);
        var sj = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.11, 32), M.joint); sj.rotation.z = Math.PI / 2; shoulder.add(sj);
        var ua = TXT.roundedBox(0.06, o.upper, 0.065, 0.022, M.paint); ua.position.y = o.upper / 2; shoulder.add(ua);
        var elbow = new THREE.Group(); elbow.position.y = o.upper; elbow.rotation.x = P[2]; shoulder.add(elbow);
        var ej = new THREE.Mesh(new THREE.CylinderGeometry(0.032, 0.032, 0.085, 28), M.joint); ej.rotation.z = Math.PI / 2; elbow.add(ej);
        var fa = TXT.roundedBox(0.045, o.fore, 0.05, 0.016, M.paint); fa.position.y = o.fore / 2; elbow.add(fa);
        var wrist = new THREE.Group(); wrist.position.y = o.fore; wrist.rotation.x = P[3]; elbow.add(wrist);
        var wj = new THREE.Mesh(new THREE.CylinderGeometry(0.024, 0.024, 0.055, 24), M.joint); wj.rotation.z = Math.PI / 2; wrist.add(wj);
        var roll = new THREE.Group(); roll.rotation.y = P[4] || 0; wrist.add(roll);
        var fl = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.022, 0.03, 24), M.alu); fl.position.y = 0.028; roll.add(fl);
        var gb = TXT.roundedBox(0.07, 0.028, 0.034, 0.008, M.joint); gb.position.y = 0.056; roll.add(gb);
        var open = 0.008 + 0.022 * o.grip;
        [-1, 1].forEach(function (s) { var f = TXT.roundedBox(0.009, 0.045, 0.022, 0.003, M.alu); f.position.set(s * open, 0.09, 0); roll.add(f);
          var pad = TXT.roundedBox(0.003, 0.03, 0.02, 0.001, M.rubber); pad.position.set(s * (open - 0.006), 0.095, 0); roll.add(pad); });
        if (o.camera) { var cam = K.make("depth_camera", { mount: false }); cam.scale.setScalar(0.6); cam.position.set(0, 0.05, 0.03); cam.rotation.x = -0.3; roll.add(cam); g.userData.wristCam = cam; }
        var tip = new THREE.Object3D(); tip.position.y = 0.1; roll.add(tip);
        g.userData.tip = tip; g.userData.keepOrigin = true;
        return shade(g);
      }
    });

    K.define("bimanual_cell", {
      size: [1.2, 1.25, 0.8],
      options: { w: 1.2, d: 0.8, tableH: 0.74, poseL: [0.55, 0.75, 1.35, 0.85, 0], poseR: [-0.55, 0.75, 1.35, 0.85, 0], gripL: 0.6, gripR: 0.6, mast: true, bottomCam: true, legs: true },
      note: "Two desk_arms on an aluminium extrusion table frame, a top camera on a mast, a bottom camera under a clear panel, a work mat. userData.tipL, tipR, topCam, bottomCam, wristL, wristR, top (the work surface height).",
      make: function (o) {
        var g = new THREE.Group(), H = o.legs ? o.tableH : 0.04, ex = 0.04;
        if (o.legs) [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (c) { var leg = K.box(ex, H - 0.03, ex, M.alu, c[0] * (o.w / 2 - ex / 2), 0, c[1] * (o.d / 2 - ex / 2), 0.004, g);
          var foot = K.cyl(0.025, 0.03, 0.012, M.rubber, c[0] * (o.w / 2 - ex / 2), 0, c[1] * (o.d / 2 - ex / 2), 20, g); });
        if (o.legs) [-1, 1].forEach(function (s) { K.box(o.w - 2 * ex, ex, ex, M.alu, 0, 0.12, s * (o.d / 2 - ex / 2), 0.004, g); });
        var top = TXT.roundedBox(o.w, 0.03, o.d, 0.006, M.aluDark); top.position.y = H - 0.015; g.add(top);
        var mat = TXT.roundedBox(o.w * 0.62, 0.004, o.d * 0.6, 0.002, M.mat); mat.position.set(0, H + 0.002, 0.04); g.add(mat);
        if (o.bottomCam) { var win = TXT.roundedBox(0.16, 0.006, 0.12, 0.002, M.clear); win.position.set(0, H + 0.005, 0.04); g.add(win); }
        var arms = {};
        [["L", -1, o.poseL, o.gripL], ["R", 1, o.poseR, o.gripR]].forEach(function (a) { var arm = K.make("desk_arm", { pose: a[2], grip: a[3] }); arm.position.set(a[1] * o.w * 0.3, H, -o.d * 0.22); g.add(arm); arms[a[0]] = arm; });
        g.userData.tipL = arms.L.userData.tip; g.userData.tipR = arms.R.userData.tip; g.userData.wristL = arms.L.userData.wristCam; g.userData.wristR = arms.R.userData.wristCam;
        if (o.mast) { var mh = 0.5; K.box(0.03, mh, 0.03, M.alu, 0, H, -o.d / 2 + 0.03, 0.003, g); var boom = K.box(0.03, 0.03, o.d * 0.5, M.alu, 0, H + mh, -o.d / 2 + 0.03 + o.d * 0.25, 0.003, g);
          var tc = K.make("depth_camera", {}); tc.position.set(0, H + mh - 0.03, -o.d / 2 + o.d * 0.52); tc.rotation.x = Math.PI / 2 * 0.95; g.add(tc); g.userData.topCam = tc; }
        if (o.bottomCam) { var bc = K.make("depth_camera", { mount: false }); bc.position.set(0, H - 0.05, 0.04); bc.rotation.x = -Math.PI / 2; g.add(bc); g.userData.bottomCam = bc; }
        g.userData.top = H + 0.004; g.userData.keepOrigin = true;
        return shade(g);
      }
    });

    /* A TOY ROBOT KIT in ten stages, drawn to no maker's design: 1 base plate, 2 and 3 the wheels, 4 the motor block,
     * 5 and 6 the gear train, 7 the chassis rails, 8 the shell, 9 the head, 10 the antenna and eyes (lamps, never a face).
     * stage n shows parts 1 to n assembled; userData.parts lists each stage's group so a frame can lift or colour one. */
    K.define("gear_bot", {
      size: [0.16, 0.18, 0.12],
      options: { stage: 10, stages: 10, colors: [0xf2c14e, 0x2f8fd8, 0xe8553f, 0xff8a6b], accentStage: 0, accentMat: null },
      note: "A toy robot kit built to `stage` of `stages`. userData.parts[i] is stage i+1's group. accentStage paints that stage with accentMat.",
      make: function (o) {
        var g = new THREE.Group(), C = o.colors, parts = [];
        function part(i) { var p = new THREE.Group(); p.visible = i < o.stage; g.add(p); parts.push(p); return p; }
        var y0 = 0.012;
        var p1 = part(0); var plate = TXT.roundedBox(0.15, 0.01, 0.1, 0.004, toy(C[1])); plate.position.y = y0; p1.add(plate);
        for (var hx = -2; hx <= 2; hx++) for (var hz = -1; hz <= 1; hz++) { var h = new THREE.Mesh(new THREE.CylinderGeometry(0.0035, 0.0035, 0.011, 10), M.joint); h.position.set(hx * 0.026, y0, hz * 0.03); p1.add(h); }
        [1, 2].forEach(function (k) { var p = part(k); [-1, 1].forEach(function (s) { var wh = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.014, 28), M.rubber); wh.rotation.z = Math.PI / 2; wh.position.set(s * 0.082, 0.022, k === 1 ? 0.03 : -0.03); p.add(wh);
          var hub = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.016, 16), toy(C[0])); hub.rotation.z = Math.PI / 2; hub.position.copy(wh.position); p.add(hub); }); });
        var p4 = part(3); var mot = TXT.roundedBox(0.05, 0.03, 0.04, 0.006, toy(C[3])); mot.position.set(0, y0 + 0.02, -0.015); p4.add(mot);
        [4, 5].forEach(function (k) { var p = part(k), r = k === 4 ? 0.02 : 0.013, gear = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.006, 24), toy(C[0])); gear.rotation.x = Math.PI / 2; gear.position.set(k === 4 ? -0.035 : -0.005, y0 + 0.04, 0.03); p.add(gear);
          var n = k === 4 ? 16 : 10; for (var t = 0; t < n; t++) { var a = t / n * Math.PI * 2, tooth = new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.005, 0.006), toy(C[0])); tooth.position.set(gear.position.x + Math.cos(a) * (r + 0.002), gear.position.y + Math.sin(a) * (r + 0.002), 0.03); tooth.rotation.z = a; p.add(tooth); } });
        var p7 = part(6); [-1, 1].forEach(function (s) { var rail = TXT.roundedBox(0.008, 0.04, 0.09, 0.003, toy(C[1])); rail.position.set(s * 0.06, y0 + 0.03, 0); p7.add(rail); });
        var p8 = part(7); var shell = TXT.roundedBox(0.13, 0.05, 0.09, 0.02, toy(C[2])); shell.position.y = y0 + 0.075; p8.add(shell);
        var p9 = part(8); var head = TXT.roundedBox(0.07, 0.045, 0.06, 0.016, toy(C[0])); head.position.y = y0 + 0.125; p9.add(head);
        var p10 = part(9); var ant = new THREE.Mesh(new THREE.CylinderGeometry(0.002, 0.002, 0.03, 8), M.joint); ant.position.y = y0 + 0.162; p10.add(ant);
        var bulb = new THREE.Mesh(new THREE.SphereGeometry(0.006, 16, 12), toy(C[3])); bulb.position.y = y0 + 0.18; p10.add(bulb);
        [-1, 1].forEach(function (s) { var lamp = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.007, 0.004, 20), M.lens); lamp.rotation.x = Math.PI / 2; lamp.position.set(s * 0.016, y0 + 0.128, 0.031); p10.add(lamp); });
        if (o.accentStage && o.accentMat) parts[o.accentStage - 1].traverse(function (m) { if (m.isMesh) m.material = o.accentMat; });
        if (o.stages !== parts.length) throw new Error("gear_bot stages " + o.stages + " but built " + parts.length);
        g.userData.parts = parts; g.userData.keepOrigin = true;
        return shade(g);
      }
    });
  };
  /* MORE MODELS, installed after the first set. Same conventions. */
  N.installMore = function (K, THREE, TXT) {
    var M = {
      joint: K.mat("rb-joint", { color: 0x2b2d3a, metalness: 0.25, roughness: 0.45 }, true),
      alu: K.mat("rb-alu", { color: 0xb9c0c8, metalness: 1, roughness: 0.32 }, true),
      paint: K.mat("rb-paint", { color: 0xe9e6df, metalness: 0.05, roughness: 0.38, clearcoat: 0.5, clearcoatRoughness: 0.3 }, true),
      clear: K.mat("rb-clear", { color: 0xdfe8f2, metalness: 0, roughness: 0.04, transmission: 0.85, thickness: 0.01, transparent: true, opacity: 0.35 }, true)
    };
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function toy(hex) { return K.mat("rb-toy-" + hex.toString(16), { color: hex, metalness: 0, roughness: 0.42, clearcoat: 0.6, clearcoatRoughness: 0.2 }, true); }

    /* THE MEMORY TAPE: a ribbon `width` wide and `thick` thick with one cell per timestep at `pitch`, each cell a slightly
     * proud pane between two sprocket rows. layout 'reel' winds `frames` cells on a hub and the outer radius is COMPUTED from
     * the length (area of the wound annulus = frames x pitch x thick); 'switchback' lays them flat in `folds` equal runs;
     * 'run' is one straight run; 'single' is one cell cut free. mat overrides the grey film stock (pass CH.accentMat(K) for
     * the remembered history only). userData.radius (reel), userData.runLength, userData.cells, userData.runs. */
    K.define("memory_tape", {
      size: [0.3, 0.035, 0.3],
      options: { frames: 1000, pitch: 0.012, width: 0.035, thick: 0.0005, hub: 0.05, layout: "reel", folds: 8, gapFold: 0.05, mat: null },
      note: "A memory tape of `frames` cells: layout reel | switchback | run | single. Reel radius is computed from the length. mat overrides the grey stock.",
      make: function (o) {
        var g = new THREE.Group(), stockMat = o.mat || K.mat("lm-film", { color: 0xb9c2bd, metalness: 0.05, roughness: 0.5, clearcoat: 0.3 }, true);
        var holeMat = M.joint, L = o.frames * o.pitch;
        if (o.layout === "reel") {
          var R0 = o.hub, R1 = Math.sqrt(L * o.thick / Math.PI + R0 * R0);
          var ring = new THREE.Mesh(new THREE.CylinderGeometry(R1, R1, o.width, 96, 1, false), stockMat); ring.position.y = o.width / 2; g.add(ring);
          var turns = Math.max(1, Math.round((R1 - R0) / o.thick)), step = Math.max(1, Math.round(turns / 24));
          for (var t = step; t < turns; t += step) { var rr = R0 + t * o.thick; [0, o.width].forEach(function (yy) { var tor = new THREE.Mesh(new THREE.TorusGeometry(rr, 0.0004, 4, 96), holeMat); tor.rotation.x = Math.PI / 2; tor.position.y = yy + (yy ? 0.0002 : -0.0002); g.add(tor); }); }
          var hubM = new THREE.Mesh(new THREE.CylinderGeometry(R0 * 0.98, R0 * 0.98, o.width * 1.15, 48), M.alu); hubM.position.y = o.width / 2; g.add(hubM);
          var bore = new THREE.Mesh(new THREE.CylinderGeometry(R0 * 0.3, R0 * 0.3, o.width * 1.2, 24), holeMat); bore.position.y = o.width / 2; g.add(bore);
          g.userData.radius = R1; g.userData.runLength = L; g.userData.cells = o.frames;
        } else {
          var runs = o.layout === "switchback" ? o.folds : 1, per = o.layout === "single" ? 1 : Math.round(o.frames / runs);
          if (o.layout !== "single" && per * runs !== o.frames) throw new Error("memory_tape: " + o.frames + " frames don't split into " + runs + " equal runs");
          var runL = per * o.pitch, cellG = new THREE.BoxGeometry(o.pitch * 0.86, o.thick, o.width * 0.62), holeG = new THREE.BoxGeometry(o.pitch * 0.28, o.thick * 1.6, o.width * 0.09);
          var cells = new THREE.InstancedMesh(cellG, stockMat, per * runs), holes = new THREE.InstancedMesh(holeG, holeMat, per * runs * 2), m4 = new THREE.Matrix4(), k = 0, h = 0;
          for (var r = 0; r < runs; r++) {
            var z = r * (o.width + o.gapFold);
            var strip = new THREE.Mesh(new THREE.BoxGeometry(runL, o.thick * 0.7, o.width), stockMat); strip.position.set(0, o.thick * 0.35, z); g.add(strip);
            for (var i = 0; i < per; i++) { var x = -runL / 2 + (i + 0.5) * o.pitch;
              m4.makeTranslation(x, o.thick * 0.9, z); cells.setMatrixAt(k++, m4);
              m4.makeTranslation(x, o.thick * 0.6, z - o.width * 0.4); holes.setMatrixAt(h++, m4); m4.makeTranslation(x, o.thick * 0.6, z + o.width * 0.4); holes.setMatrixAt(h++, m4); }
            if (o.layout === "switchback" && r < runs - 1) { var side = r % 2 ? -1 : 1, rad = (o.width + o.gapFold) / 2;
              var bend = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, o.width * 0.0 + 0.0008, 24, 1, true, 0, Math.PI), stockMat);
              bend.material.side = THREE.DoubleSide; bend.position.set(side * runL / 2, 0.0004, z + rad); bend.rotation.y = side > 0 ? 0 : Math.PI; bend.scale.set(1, 1, 1); g.add(bend); }
          }
          g.add(cells); g.add(holes); g.userData.cells = k; g.userData.runLength = runL; g.userData.runs = runs;
          if (k !== (o.layout === "single" ? 1 : o.frames)) throw new Error("memory_tape drew " + k + " cells for " + o.frames + " frames");
        }
        g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* A RECORDING TAPE REEL standing on edge: two clear flanges, a hub, dark wound tape whose AREA is proportional to
     * `hours` at `areaPerHour` square metres per hour (the radius is computed, never typed). */
    K.define("tape_reel", {
      size: [0.24, 0.24, 0.04],
      options: { hours: 1, areaPerHour: 0.0055, hub: 0.025, width: 0.03 },
      note: "A reel standing on edge whose wound tape area is hours x areaPerHour. userData.radius, userData.flange.",
      make: function (o) {
        var g = new THREE.Group(), r = Math.sqrt(o.hours * o.areaPerHour / Math.PI + o.hub * o.hub), F = Math.max(r * 1.08, r + 0.01);
        var tape = new THREE.Mesh(new THREE.CylinderGeometry(r, r, o.width * 0.9, 96), K.mat("lm-reeltape", { color: 0x2a2a38, metalness: 0.2, roughness: 0.5 }, true)); tape.rotation.x = Math.PI / 2; tape.position.y = F; g.add(tape);
        [-1, 1].forEach(function (s) { var fl = new THREE.Mesh(new THREE.CylinderGeometry(F, F, 0.003, 96), M.clear); fl.rotation.x = Math.PI / 2; fl.position.set(0, F, s * o.width / 2); g.add(fl); });
        var hub = new THREE.Mesh(new THREE.CylinderGeometry(o.hub, o.hub, o.width * 1.1, 32), M.paint); hub.rotation.x = Math.PI / 2; hub.position.y = F; g.add(hub);
        g.userData.radius = r; g.userData.flange = F; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* A TOY SNAP CIRCUIT BOARD: a pegged baseboard with `n` modules. seated: modules on their studs, the lamp lit;
     * otherwise they lie loose beside the board, tipped. */
    K.define("snap_board", {
      size: [0.25, 0.04, 0.18],
      options: { seated: true, lit: true, n: 6, seed: 1 },
      note: "A toy snap circuit board, modules seated (lamp lit) or lying loose beside it.",
      make: function (o) {
        var g = new THREE.Group(), r = N.rng(o.seed * 97 + 3), base = TXT.roundedBox(0.25, 0.008, 0.18, 0.004, toy(0xede6d6)); base.position.y = 0.004; g.add(base);
        for (var i = 0; i < 9; i++) for (var j = 0; j < 7; j++) { var p = new THREE.Mesh(new THREE.CylinderGeometry(0.003, 0.003, 0.004, 10), M.alu); p.position.set(-0.1 + i * 0.025, 0.009, -0.075 + j * 0.025); g.add(p); }
        var cols = [0x2fa58a, 0xffd36a, 0x2f97df, 0xe8553f];
        for (var k = 0; k < o.n; k++) {
          var w = 0.05 + (k % 2) * 0.025, m = TXT.roundedBox(w, 0.012, 0.022, 0.004, toy(cols[k % cols.length]));
          if (o.seated) m.position.set(-0.075 + (k % 3) * 0.075, 0.017, -0.05 + Math.floor(k / 3) * 0.05);
          else { m.position.set(0.15 + r() * 0.06, 0.006, -0.08 + k * 0.03 + r() * 0.01); m.rotation.set(0, r() * 1.4, (r() - 0.5) * 0.3); }
          g.add(m);
        }
        var dome = new THREE.Mesh(new THREE.SphereGeometry(0.012, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), o.seated && o.lit ? K.mat("lm-lamp", { color: 0xfff3b8, emissive: 0xfff3b8, emissiveIntensity: 1.2 }, true) : M.clear);
        if (o.seated) dome.position.set(0.075, 0.023, 0.05); else dome.position.set(0.19, 0.004, 0.1); g.add(dome);
        g.userData.keepOrigin = true; return shade(g);
      }
    });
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
      ".lab.gold { color:#F7B83C; }",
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
    N.K = K; N.TXT = TXT; N.installKit(K, THREE, TXT); N.installMore(K, THREE, TXT);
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
