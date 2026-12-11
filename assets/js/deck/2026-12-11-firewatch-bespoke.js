/* deck/2026-12-11-firewatch-bespoke.js, the SPINE for the December 11th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * On Tuesday, December 8th, 2026 the Texas A&M University System flew drones, fixed wing aircraft, an autonomous helicopter (Near
 * Earth Autonomy's RUC-60, an optionally piloted UH-60L Black Hawk) and ground vehicles against a simulated wildfire at
 * Texas A&M-RELLIS in Bryan, capping the first phase of the $59.8 million SAFER Texas program (tx-2026-0420).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (wonder), bespoke:true, the tone's grade and the accent. Each
 * frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, rotor tip mint, with its ONE meaning written in out/2026-12-11/accent.json and copied word for word
 * into every brief: the path the autonomy flies. A drawn flight line or route, never fire, land, water, money, a label or a light.
 *
 * THE MODELS. Four the kit lacks are built below (utility_helicopter, survey_drone, brush_engine, fire_line). Everything else is a
 * kit model in ARSENAL.md. No legible text, no logo, no agency insignia or seal, no likeness of a real person. Every count a frame
 * draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("firewatch.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "firewatch", look: "v2", tone: "wonder", bespoke: true,
    light: { az: -55, el: 24 },
    sky: { preset: "v2wonder" },
    ground: "#8a5a3a",
    material: "#d9b872",
    accent: "#36F1CD",
    grade: TXLOOK.grade("wonder")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261211; N.TONE = "wonder"; N.P = TXLOOK.palette("wonder"); N.INK = N.P.ink;
  N.ACCENT = 0x36f1cd;        /* rotor tip mint: the path the autonomy flies, and nothing else */
  N.STRAW = 0xd9b872; N.CALICHE = 0xe4d8c3; N.SOIL = 0x8a5a3a; N.CHAR = 0x3a2438; N.PRIMER = 0x9a3b26; N.AIRFRAME = 0xb8342a; N.OAK = 0x5d6b3a; N.CONCRETE = 0xcdbfa8;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent, a touch emissive so the grade can't mute it. Use it only for the path the autonomy flies. */
  /* unlit since 2026-12-11's repair pass: the thin path ribbons rendered pale and under layout_check's presence floor when lit,
   * so the accent is a basic material outside the tone map, which holds one colour through the grade on every frame. */
  N.accentMat = function (K) { if (!N._accent) { var T = N.T; N._accent = new T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "fw-accent"; } return N._accent; };
  /* a flight path as a tube through world points, in the accent. pts [[x,y,z],...], r tube radius in metres */
  N.path = function (THREE, R, pts, r, o) {
    o = o || {}; var curve = new THREE.CatmullRomCurve3(pts.map(function (p) { return new THREE.Vector3(p[0], p[1], p[2]); }));
    var m = new THREE.Mesh(new THREE.TubeGeometry(curve, o.seg || 120, r || 0.12, 10, false), N.accentMat(N.K)); m.castShadow = false;
    R.scene.add(m); return m;
  };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function lathe(prof, seg, sx, sy, mat) {
      /* a body of revolution along +z: prof is [[z, r], ...] from tail to nose; the cross section is scaled sx wide and sy tall */
      var pts = prof.map(function (p) { return new THREE.Vector2(Math.max(0.0001, p[1]), p[0]); });
      var geo = new THREE.LatheGeometry(pts, seg || 40); geo.rotateX(Math.PI / 2); geo.scale(sx || 1, sy || 1, 1); geo.rotateZ(0); geo.computeVertexNormals();
      var m = new THREE.Mesh(geo, mat); return m;
    }
    var M = {
      paint: function (hex, name) { return K.mat("fw-paint-" + name, { color: hex, metalness: 0.35, roughness: 0.42, clearcoat: 0.6, clearcoatRoughness: 0.3 }, true); },
      dark: K.mat("fw-dark", { color: 0x23262c, metalness: 0.4, roughness: 0.55 }, true),
      rubber: K.mat("fw-rubber", { color: 0x1a1a1c, metalness: 0, roughness: 0.85 }, true),
      steel: K.mat("fw-steel", { color: 0xb9bfc8, metalness: 1, roughness: 0.3 }, true),
      blade: K.mat("fw-blade", { color: 0x2c2f35, metalness: 0.3, roughness: 0.45 }, true),
      tip: K.mat("fw-tip", { color: 0xf2c94c, metalness: 0.2, roughness: 0.5 }, true),
      glass: K.mat("fw-glass", { color: 0x1c2c3c, metalness: 0.6, roughness: 0.06, clearcoat: 1, envMapIntensity: 1.6 }, true),
      canvas: K.mat("fw-canvas", { color: 0xd9682b, metalness: 0, roughness: 0.8 }, true),
      water: K.mat("fw-water", { color: 0xcfe8f5, metalness: 0, roughness: 0.1, transparent: true, opacity: 0.55, emissive: 0x6fa8c8, emissiveIntensity: 0.15 }, true),
      blur: K.mat("fw-blur", { color: 0x50545c, metalness: 0, roughness: 0.6, transparent: true, opacity: 0.08, depthWrite: false, side: THREE.DoubleSide }, true),
      lamp: K.mat("fw-lamp", { color: 0xffffff, emissive: 0xfff2d6, emissiveIntensity: 2.0 }, true),
      red: K.mat("fw-navred", { color: 0xff3b30, emissive: 0xff3b30, emissiveIntensity: 1.6 }, true),
      green: K.mat("fw-navgreen", { color: 0x34c759, emissive: 0x34c759, emissiveIntensity: 1.6 }, true)
    };
    N.M = M;

    /* UTILITY HELICOPTER, a medium twin engine utility helicopter of the UH-60 class (the RUC-60 is an optionally piloted UH-60L),
     * drawn to no maker's markings. Metres, y up, nose on +z. Fuselage about 15.3 m nose to tail, main rotor 16.4 m across, about 5.1 m
     * tall to the rotor head. Options: color (body hex), rotor 0..1 (0 still blades, 1 a motion disc), rotorAng (deg), bucket (a slung
     * water bucket on a long line, metres of line, 0 for none), spill (0..1 water leaving the bucket), lights, doors (0 closed, 1 open),
     * crew (seated pilot heads visible in the cockpit; false for an empty cockpit). */
    K.define("utility_helicopter", {
      size: [16.4, 5.1, 19.8],
      options: ["color", "rotor", "rotorAng", "bucket", "spill", "lights", "doors", "crew", "seed"],
      note: "UH-60 class utility helicopter, illustrative, no maker's markings. Optional slung water bucket on a long line.",
      make: function (o) {
        o = Object.assign({ color: 0xb8342a, rotor: 0, rotorAng: 18, bucket: 0, spill: 0, lights: true, doors: 0, crew: false }, o || {});
        var g = new THREE.Group(), body = M.paint(o.color, (o.color >>> 0).toString(16)), band = M.paint(0xf1efe8, "band");
        var Y = 1.75;                                   /* fuselage centreline height above the ground on its gear */
        /* fuselage: tail boom to nose, a body of revolution with a flattened belly */
        var prof = [[-9.6, 0.2], [-8.6, 0.32], [-6.0, 0.46], [-3.6, 0.66], [-2.2, 1.05], [-1.0, 1.28], [1.6, 1.3], [2.8, 1.26], [3.7, 1.12], [4.5, 0.88], [5.1, 0.55], [5.45, 0.08]];
        var fus = lathe(prof, 56, 0.98, 1.12, body); fus.position.y = Y; g.add(fus);
        /* the flattened belly fairing that makes the cabin read as a cabin rather than a tube */
        var belly = TXT.roundedBox(2.3, 1.2, 6.2, 0.4, body); belly.position.set(0, Y - 0.55, 0.7); g.add(belly);
        /* a pale cheat line along each side, the livery band */
        [-1, 1].forEach(function (s) { var b = TXT.roundedBox(0.04, 0.22, 9.2, 0.02, band); b.position.set(s * 1.19, Y + 0.05, -0.4); g.add(b); });
        /* the cockpit glazing: a wraparound windscreen and side windows */
        var ws = lathe([[3.0, 1.05], [3.8, 1.02], [4.5, 0.8], [5.0, 0.5]], 40, 1.0, 1.0, M.glass); ws.position.y = Y + 0.22; ws.scale.set(1.06, 1.0, 1.01);
        ws.geometry.computeBoundingBox(); g.add(ws);
        [-1, 1].forEach(function (s) {
          var cw = TXT.roundedBox(0.05, 0.9, 1.25, 0.12, M.glass); cw.position.set(s * 1.12, Y + 0.28, 3.25); g.add(cw);
          /* cabin door, slid aft when doors = 1, with its window */
          var door = TXT.roundedBox(0.06, 1.35, 1.75, 0.08, body); door.position.set(s * 1.24, Y - 0.05, 1.25 - o.doors * 1.6); g.add(door);
          var dw = TXT.roundedBox(0.03, 0.55, 0.75, 0.08, M.glass); dw.position.set(s * 1.28, Y + 0.25, 1.25 - o.doors * 1.6); g.add(dw);
          var gw = TXT.roundedBox(0.04, 0.45, 0.45, 0.08, M.glass); gw.position.set(s * 1.24, Y + 0.3, -0.55); g.add(gw);
        });
        if (o.crew) [-0.48, 0.48].forEach(function (x) { var h = new THREE.Mesh(new THREE.SphereGeometry(0.17, 18, 14), M.dark); h.position.set(x, Y + 0.45, 3.55); g.add(h); });
        /* engine nacelles and the transmission fairing on the roof */
        var dog = TXT.roundedBox(1.7, 0.8, 4.6, 0.34, body); dog.position.set(0, Y + 1.5, -0.2); g.add(dog);
        [-1, 1].forEach(function (s) {
          var nac = lathe([[-1.7, 0.2], [-1.4, 0.36], [0.9, 0.38], [1.5, 0.3]], 28, 1, 1, body); nac.position.set(s * 0.92, Y + 1.28, 0.1); g.add(nac);
          var ex = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.45, 20), M.dark); ex.rotation.z = Math.PI / 2; ex.position.set(s * 1.16, Y + 1.1, -1.55); g.add(ex);
        });
        /* main rotor: mast, hub, four blades of 7.6 m with yellow tips, or a motion disc */
        var mast = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.22, 0.7, 20), M.steel); mast.position.set(0, Y + 2.15, 0.2); g.add(mast);
        var hub = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.42, 0.32, 24), M.dark); hub.position.set(0, Y + 2.52, 0.2); g.add(hub);
        var rotor = new THREE.Group(); rotor.position.set(0, Y + 2.58, 0.2); g.add(rotor);
        for (var i = 0; i < 4; i++) {
          var a = (o.rotorAng + i * 90) * Math.PI / 180, bl = new THREE.Group(); bl.rotation.y = a;
          var blade = TXT.roundedBox(7.6, 0.07, 0.53, 0.03, M.blade); blade.position.x = 4.2; blade.rotation.x = 0.05; bl.add(blade);
          var tip = TXT.roundedBox(0.45, 0.075, 0.535, 0.03, M.tip); tip.position.x = 7.8; bl.add(tip);
          if (o.rotor < 0.95) { if (o.rotor > 0) bl.traverse(function (m) { if (m.isMesh) { m.material = m.material.clone(); m.material.transparent = true; m.material.opacity = 1 - 0.6 * o.rotor; } }); rotor.add(bl); }
        }
        if (o.rotor > 0) {
          var disc = new THREE.Mesh(new THREE.RingGeometry(0.6, 8.2, 72, 1), M.blur); disc.rotation.x = -Math.PI / 2; disc.material = disc.material.clone(); disc.material.opacity = 0.04 + 0.07 * o.rotor; rotor.add(disc);
        }
        /* tail: the swept vertical fin, the stabilator, and a canted four blade tail rotor on the left */
        var fin = new THREE.Shape(); fin.moveTo(0, 0); fin.lineTo(-1.1, 2.25); fin.lineTo(-1.85, 2.3); fin.lineTo(-1.05, 0); fin.lineTo(0, 0);
        var finG = new THREE.ExtrudeGeometry(fin, { depth: 0.16, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04, bevelSegments: 2 }); finG.rotateY(Math.PI / 2); finG.translate(-0.08, 0, 0);
        var finM = new THREE.Mesh(finG, body); finM.position.set(0, Y + 0.05, -8.5); g.add(finM);
        var stab = TXT.roundedBox(4.4, 0.08, 0.95, 0.04, body); stab.position.set(0, Y + 0.1, -9.0); g.add(stab);
        var trotor = new THREE.Group(); trotor.position.set(-0.32, Y + 2.0, -9.55); trotor.rotation.z = 0.35; g.add(trotor);
        for (var j = 0; j < 4; j++) { var tb = TXT.roundedBox(0.04, 1.5, 0.22, 0.015, M.blade); tb.rotation.x = j * Math.PI / 2 + 0.3; tb.position.y = 0; var tg = new THREE.Group(); tg.add(tb); tb.position.y = 0.75; tg.rotation.x = j * Math.PI / 2 + o.rotorAng * 0.02; trotor.add(tg); }
        if (o.rotor > 0) { var tdisc = new THREE.Mesh(new THREE.CircleGeometry(1.6, 40), M.blur); tdisc.rotation.y = Math.PI / 2; trotor.add(tdisc); }
        /* landing gear: two main wheels on struts and a tail wheel */
        [-1, 1].forEach(function (s) {
          var st = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.09, 1.3, 12), M.steel); st.rotation.z = s * 0.55; st.position.set(s * 1.25, 0.85, 2.6); g.add(st);
          var wh = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.26, 24), M.rubber); wh.rotation.z = Math.PI / 2; wh.position.set(s * 1.55, 0.36, 2.6); g.add(wh);
        });
        var tw = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.16, 18), M.rubber); tw.rotation.z = Math.PI / 2; tw.position.set(0, 0.2, -7.6); g.add(tw);
        var tws = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.3, 10), M.steel); tws.position.set(0, 0.85, -7.55); g.add(tws);
        /* nav and landing lights */
        if (o.lights) {
          var ll = new THREE.Mesh(new THREE.SphereGeometry(0.12, 14, 10), M.lamp); ll.position.set(0, Y - 0.9, 3.6); g.add(ll);
          var nr = new THREE.Mesh(new THREE.SphereGeometry(0.08, 12, 10), M.red); nr.position.set(-2.2, Y + 0.1, -9.0); g.add(nr);
          var ng = new THREE.Mesh(new THREE.SphereGeometry(0.08, 12, 10), M.green); ng.position.set(2.2, Y + 0.1, -9.0); g.add(ng);
        }
        /* the slung water bucket on its long line, hanging from the belly hook */
        if (o.bucket > 0) {
          var L = o.bucket, line = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, L, 8), M.dark); line.position.set(0, Y - 0.9 - L / 2, 0.6); g.add(line);
          var bk = lathe([[0, 0.55], [0.3, 0.75], [1.6, 0.95], [1.75, 0.9]], 32, 1, 1, M.canvas); bk.rotation.x = -Math.PI / 2; bk.position.set(0, Y - 0.9 - L - 1.75, 0.6); g.add(bk);
          var rim = new THREE.Mesh(new THREE.TorusGeometry(0.93, 0.05, 10, 40), M.dark); rim.rotation.x = Math.PI / 2; rim.position.set(0, Y - 0.9 - L, 0.6); g.add(rim);
          if (o.spill > 0) {
            var sp = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 2.6 * o.spill + 0.6, 6 * o.spill + 0.5, 28, 1, true), M.water); sp.position.set(0, Y - 0.9 - L - 1.75 - (6 * o.spill + 0.5) / 2, 0.6); g.add(sp);
          }
          g.userData.bucketY = Y - 0.9 - L - 1.75;
        }
        g.userData.kit = "utility_helicopter"; g.userData.keepOrigin = true; g.userData.rotorY = Y + 2.48;
        return shade(g);
      }
    });

    /* QUADCOPTER, a survey drone with a gimballed camera, illustrative, drawn to no maker's design. About 0.9 m across the rotors.
     * Options: color, arms (4 or 6), blur (0..1 rotor discs), gimbal (deg of camera pitch), lights. Front +z. */
    K.define("survey_drone", {
      size: [0.95, 0.32, 0.95],
      options: ["color", "arms", "blur", "gimbal", "lights"],
      note: "Multirotor survey drone with a gimballed camera, illustrative.",
      make: function (o) {
        o = Object.assign({ color: 0x2b2e34, arms: 4, blur: 0.8, gimbal: 45, lights: true }, o || {});
        var g = new THREE.Group(), body = M.paint(o.color, "drone" + (o.color >>> 0).toString(16)), Y = 0.18;
        var core = TXT.roundedBox(0.28, 0.1, 0.36, 0.04, body); core.position.y = Y; g.add(core);
        var top = TXT.roundedBox(0.2, 0.05, 0.24, 0.025, M.dark); top.position.y = Y + 0.07; g.add(top);
        for (var i = 0; i < o.arms; i++) {
          var a = (45 + i * 360 / o.arms) * Math.PI / 180, ax = Math.sin(a) * 0.33, az = Math.cos(a) * 0.33;
          var arm = TXT.roundedBox(0.035, 0.03, 0.34, 0.012, M.dark); arm.position.set(ax / 2, Y + 0.02, az / 2); arm.rotation.y = a; g.add(arm);
          var mot = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.05, 16), M.steel); mot.position.set(ax, Y + 0.05, az); g.add(mot);
          if (o.blur > 0) { var d = new THREE.Mesh(new THREE.CircleGeometry(0.17, 30), M.blur); d.rotation.x = -Math.PI / 2; d.position.set(ax, Y + 0.085, az); g.add(d); }
          else { var p = TXT.roundedBox(0.32, 0.008, 0.04, 0.004, M.blade); p.position.set(ax, Y + 0.085, az); p.rotation.y = a * 2; g.add(p); }
          var leg = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.16, 6), M.dark); leg.position.set(ax * 0.55, Y - 0.08, az * 0.55); g.add(leg);
          if (o.lights) { var l = new THREE.Mesh(new THREE.SphereGeometry(0.012, 8, 6), i < o.arms / 2 ? M.green : M.red); l.position.set(ax, Y + 0.0, az); g.add(l); }
        }
        var gim = new THREE.Group(); gim.position.set(0, Y - 0.07, 0.12); gim.rotation.x = o.gimbal * Math.PI / 180; g.add(gim);
        var cam = TXT.roundedBox(0.08, 0.07, 0.08, 0.02, M.dark); gim.add(cam);
        var lens = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.03, 16), M.glass); lens.rotation.x = Math.PI / 2; lens.position.z = 0.05; gim.add(lens);
        g.userData.kit = "survey_drone";
        return shade(g);
      }
    });

    /* BRUSH ENGINE, a wildland fire pickup: the kit's crew cab pickup with a skid unit (water tank, pump and hose reel) on its bed
     * and a roof light bar. Options: color (body), tank (hex), lights. Front +z. */
    K.define("brush_engine", {
      size: [2.4, 2.4, 5.9],
      options: ["color", "tank", "lights", "seed"],
      note: "Wildland brush engine: crew cab pickup with a skid unit, illustrative.",
      make: function (o) {
        o = Object.assign({ color: 0xc8c4bc, tank: 0xb8342a, lights: true }, o || {});
        var g = new THREE.Group(), pu = K.make("pickup", { color: o.color, seed: o.seed });
        g.add(pu); pu.updateMatrixWorld(true);
        var bb = new THREE.Box3().setFromObject(pu), tank = M.paint(o.tank, "tank" + (o.tank >>> 0).toString(16));
        var t = TXT.roundedBox(1.55, 0.75, 1.55, 0.12, tank); t.position.set(0, bb.max.y - 0.75 + 0.45, bb.min.z + 1.05); g.add(t);
        var reel = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.5, 24), M.dark); reel.rotation.z = Math.PI / 2; reel.position.set(0, bb.max.y - 0.2 + 0.45, bb.min.z + 0.3); g.add(reel);
        var pump = TXT.roundedBox(0.5, 0.35, 0.4, 0.06, M.steel); pump.position.set(0.5, bb.max.y - 0.85 + 0.45, bb.min.z + 0.35); g.add(pump);
        if (o.lights) { var lb = TXT.roundedBox(1.2, 0.09, 0.25, 0.04, M.red); lb.position.set(0, bb.max.y + 0.06, bb.max.z - 2.5); g.add(lb); }
        g.userData.kit = "brush_engine";
        return shade(g);
      }
    });

    /* FIRE LINE, a band of low grass flame and its smoke, built from instanced flame cards and a column of soft smoke puffs.
     * Runs along x for `length` m. Options: length, height (flame m), depth (band m), smoke (0..1), seed, burnt (depth of black ground
     * behind the line, m). Origin at the centre of the line on the ground. The flame cards are emissive so they read in any world. */
    K.define("fire_line", {
      size: [30, 2, 4],
      options: ["length", "height", "depth", "smoke", "seed", "burnt", "wind"],
      note: "A grass fire front: emissive flame cards, a burnt band behind it and a leaning smoke column.",
      make: function (o) {
        o = Object.assign({ length: 30, height: 1.6, depth: 3, smoke: 0.8, seed: 7, burnt: 18, wind: 0.35 }, o || {});
        var g = new THREE.Group(), r = N.rng(o.seed);
        var fl = N.canvasTex(THREE, 128, 256, function (c, w, h) {
          var gr = c.createRadialGradient(w / 2, h * 0.8, 4, w / 2, h * 0.62, h * 0.62);
          gr.addColorStop(0, "rgba(255,250,215,1)"); gr.addColorStop(0.25, "rgba(255,196,64,0.95)"); gr.addColorStop(0.55, "rgba(255,96,24,0.75)"); gr.addColorStop(1, "rgba(160,30,10,0)");
          c.fillStyle = gr; c.beginPath(); c.moveTo(w / 2, 0); c.bezierCurveTo(w * 0.95, h * 0.45, w, h * 0.95, w / 2, h); c.bezierCurveTo(0, h * 0.95, w * 0.05, h * 0.45, w / 2, 0); c.fill();
        });
        var fm = new THREE.MeshBasicMaterial({ map: fl, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false, toneMapped: false });
        var n = Math.round(o.length * 3);
        for (var i = 0; i < n; i++) {
          var hgt = o.height * (0.5 + r() * 0.9), q = new THREE.Mesh(new THREE.PlaneGeometry(hgt * 0.55, hgt), fm);
          q.position.set((r() - 0.5) * o.length, hgt / 2, (r() - 0.5) * o.depth); q.rotation.y = r() * Math.PI; q.rotation.z = -o.wind * 0.6;
          g.add(q); var q2 = q.clone(); q2.rotation.y += Math.PI / 2; g.add(q2);
        }
        var burnt = new THREE.Mesh(new THREE.PlaneGeometry(o.length, o.burnt), K.mat("fw-burnt", { color: 0x1d1a18, roughness: 1, metalness: 0 }, true));
        burnt.rotation.x = -Math.PI / 2; burnt.position.set(0, 0.02, -o.depth / 2 - o.burnt / 2); burnt.receiveShadow = true; g.add(burnt);
        var em = new THREE.Mesh(new THREE.PlaneGeometry(o.length, o.depth + 1), new THREE.MeshBasicMaterial({ color: 0xff5a1a, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, toneMapped: false }));
        em.rotation.x = -Math.PI / 2; em.position.y = 0.04; g.add(em);
        if (o.smoke > 0) {
          var st = N.canvasTex(THREE, 128, 128, function (c, w, h) { var gr = c.createRadialGradient(w / 2, h / 2, 2, w / 2, h / 2, w / 2); gr.addColorStop(0, "rgba(255,255,255,0.9)"); gr.addColorStop(0.6, "rgba(255,255,255,0.35)"); gr.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = gr; c.fillRect(0, 0, w, h); });
          var pm = Math.round(40 * o.smoke * o.length / 30);
          for (var k = 0; k < pm; k++) {
            var t = r(), s = new THREE.Sprite(new THREE.SpriteMaterial({ map: st, color: new THREE.Color().setHSL(0.07, 0.12, 0.42 + 0.35 * t), transparent: true, opacity: 0.55 * (1 - t * 0.6), depthWrite: false }));
            var sz = 3 + t * 18; s.scale.set(sz, sz, 1);
            s.position.set((r() - 0.5) * o.length * (0.6 + t), 2 + t * 34, -t * 30 * o.wind - r() * 3); g.add(s);
          }
        }
        g.userData.kit = "fire_line"; g.userData.keepOrigin = true;
        return g;
      }
    });
  };
  N.installMore = function () {};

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
