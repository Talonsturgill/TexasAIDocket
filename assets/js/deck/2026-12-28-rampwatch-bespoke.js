/* deck/2026-12-28-rampwatch-bespoke.js, the SPINE for the December 28th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * TxDOT's San Antonio wrong-way driver sensors flagged street sweepers, and AI now sorts the alerts (tx-2026-0447).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (explainer), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world), TXT.studio, TXT.interior or TXBENCH.relief), turns its own key
 * (CH.rig(..., { light })) and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT, detector lime, with its ONE meaning written in accent.json and copied word for word into every brief:
 * a thing the ramp sensor flagged as a wrong-way driver. Never a label, never the type, never anything else.
 *
 * THE MODELS. Metres, y up, front +z, origin on the ground, none to any maker's design, no logo, no likeness:
 *   wrong_way_sign   the MUTCD R5-1a on two posts with a lit LED border (the legend is the federal standard sign's own two words)
 *   ramp_detector    a galvanized pole with a camera housing, a radar puck and a cabinet
 *   exit_ramp        one lane of navy asphalt climbing away along -z, edge lines, shoulders, verge, userData.at(x, z) gives its height
 *   street_sweeper   a cab forward mechanical broom sweeper, gutter brooms, hopper, beacon
 *   patrol_car       the kit sedan with a light bar and a two tone body, no badge and no lettering
 *   bicycle          a steel town bike
 *   grackle          a great-tailed grackle, the bird of every Texas parking lot
 *   wall_clock       a plain dial, hands posed from { hour, minute }
 *   lineup_wall      a painted block wall ruled in equal steps
 *   index_drawer     a steel card drawer with a counted block of upright cards
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("rampwatch.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "rampwatch", look: "v2", tone: "explainer", bespoke: true,
    light: { az: -48, el: 34 },
    sky: { preset: "v2explainer" },
    ground: "#4a5f96",
    material: "#efe6d2",
    accent: "#C8F22B",
    grade: TXLOOK.grade("explainer")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261228; N.TONE = "explainer"; N.P = TXLOOK.palette("explainer"); N.INK = N.P.ink;
  N.ACCENT = 0xc8f22b;        /* detector lime: a thing the ramp sensor flagged as a wrong-way driver, and nothing else */
  /* colour names for the ramp: asphalt is tinted navy so it never reads grey, the verge is mesquite green, the concrete is warm caliche */
  N.ASPHALT = 0x686c82; N.VERGE = 0x5fa04a; N.CALICHE = 0xefdcb4; N.PAINT = 0xf6f4ec; N.SIGN_RED = 0xd3202f; N.BLUEBONNET = 0x3f5fd0; N.SWEEPER = 0xf7f6f0; N.AMBER = 0xffa21f; N.TEAL = 0x1ba7a4; N.CORAL = 0xff6f59; N.MANILA = 0xf0c56e; N.ENAMEL = 0x2f6fb5;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as a glowing material: ONLY for a thing the ramp sensor flagged */
  N.accentMat = function () { if (!N._accent) { var T = N.T; N._accent = new T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "rw-accent"; } return N._accent; };
  /* THE FLAG: a flat ring painted in light on the ground round a flagged thing. CH.flag(THREE, { rx, rz, w }) returns a mesh at y 0.02. */
  N.flag = function (THREE, o) {
    o = Object.assign({ rx: 2, rz: 2, w: 0.24, y: 0.02 }, o || {});
    var s = new THREE.Shape(); s.absellipse(0, 0, o.rx, o.rz, 0, Math.PI * 2, false, 0); var h = new THREE.Path(); h.absellipse(0, 0, o.rx - o.w, o.rz - o.w, 0, Math.PI * 2, true, 0); s.holes.push(h);
    var m = new THREE.Mesh(new THREE.ShapeGeometry(s, 120), N.accentMat()); m.rotation.x = -Math.PI / 2; m.position.y = o.y; m.castShadow = false; m.userData.txBevel = false; m.userData.txSurface = false; m.name = "accent-flag"; return m;
  };
  /* the WRONG WAY face, drawn once: white on sign red with a white inset border (the federal standard legend) */
  N.wrongWayTex = function (THREE) {
    if (N._ww) return N._ww;
    N._ww = N.canvasTex(THREE, 1680, 1200, function (g, w, h) {
      g.fillStyle = "#d3202f"; g.fillRect(0, 0, w, h);
      g.strokeStyle = "#fbfaf4"; g.lineWidth = 34; g.lineJoin = "round"; g.beginPath(); g.roundRect(48, 48, w - 96, h - 96, 70); g.stroke();
      g.fillStyle = "#fbfaf4"; g.textAlign = "center"; g.textBaseline = "alphabetic"; g.font = "800 400px Manrope, sans-serif";
      [["WRONG", 545], ["WAY", 985]].forEach(function (t) { var m = g.measureText(t[0]).width, k = Math.min(1.12, 1300 / m); g.save(); g.translate(w / 2, t[1]); g.scale(k, 1.06); g.fillText(t[0], 0, 0); g.restore(); });
      /* the retroreflective sheeting's faint cell grid */
      g.globalAlpha = 0.05; g.fillStyle = "#fff"; for (var y = 0; y < h; y += 12) for (var x = (y / 12 % 2) * 6; x < w; x += 12) g.fillRect(x, y, 5, 5); g.globalAlpha = 1;
    });
    return N._ww;
  };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var PI = Math.PI;
    function shade(g) { g.traverse(function (m) { if (m.isMesh && m.castShadow !== null && !m.userData.noCast) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function V(x, y, z) { return new THREE.Vector3(x, y, z); }
    var M = N.M = {
      white: K.mat("rw-white-enamel", { color: N.SWEEPER, roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.12 }, true),
      blue: K.mat("rw-blue-enamel", { color: N.BLUEBONNET, roughness: 0.32, clearcoat: 0.7, clearcoatRoughness: 0.15 }, true),
      galv: K.mat("rw-galv", { color: 0xc3cedb, metalness: 0.75, roughness: 0.38 }),
      alu: K.mat("rw-alu", { color: 0xd8dfe8, metalness: 0.8, roughness: 0.34 }),
      navy: K.mat("rw-navy", { color: 0x26305c, roughness: 0.6 }),
      rubber: K.mat("rw-rubber", { color: 0x2b3050, roughness: 0.8 }),
      glass: K.mat("rw-glass", { color: 0x1d3f63, roughness: 0.05, metalness: 0.2, clearcoat: 1, clearcoatRoughness: 0.03, envMapIntensity: 1.8 }, true),
      chrome: K.mat("rw-chrome", { color: 0xe6ecf2, metalness: 1, roughness: 0.14 }),
      bristle: K.mat("rw-bristle", { color: 0xf2a63a, roughness: 0.85 }),
      bristle2: K.mat("rw-bristle2", { color: 0xd97b22, roughness: 0.9 }),
      amber: new THREE.MeshPhysicalMaterial({ color: N.AMBER, emissive: 0xff8a00, emissiveIntensity: 1.5, roughness: 0.2, clearcoat: 1 }),
      head: new THREE.MeshPhysicalMaterial({ color: 0xffffff, emissive: 0xfff1cf, emissiveIntensity: 1.1, roughness: 0.12, clearcoat: 1 }),
      tail: new THREE.MeshPhysicalMaterial({ color: 0xd3202f, emissive: 0xb00d1c, emissiveIntensity: 0.7, roughness: 0.25, clearcoat: 1 })
    };
    function rb(w, h, d, r, m, x, y, z, p) { var b = TXT.roundedBox(w, h, d, Math.min(r, w / 2.05, h / 2.05, d / 2.05), m); b.position.set(x, y, z); if (p) p.add(b); return b; }
    function cylX(r, w, m, x, y, z, p, seg) { var c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, w, seg || 40), m); c.rotation.z = PI / 2; c.position.set(x, y, z); if (p) p.add(c); return c; }
    /* a truck wheel: a lathe tyre with a shoulder, a dished rim, ten lugs. Axle along x, outer face toward +x when s is 1 */
    function wheel(R, w, s, x, z, p) {
      var g = new THREE.Group(), h = w / 2, rr = R * 0.6;
      var ty = new THREE.Mesh(new THREE.LatheGeometry([[rr, -h], [R - 0.05, -h - 0.008], [R - 0.012, -h + 0.02], [R, -h + 0.05], [R, -0.03], [R - 0.014, -0.022], [R - 0.014, 0.022], [R, 0.03], [R, h - 0.05], [R - 0.012, h - 0.02], [R - 0.05, h + 0.008], [rr, h]].map(function (q) { return new THREE.Vector2(q[0], q[1]); }), 56), M.rubber); ty.rotation.z = -PI / 2; g.add(ty);
      var rim = new THREE.Mesh(new THREE.LatheGeometry([[0.001, h - 0.03], [rr * 0.3, h - 0.03], [rr * 0.36, h - 0.07], [rr * 0.7, h - 0.085], [rr * 0.92, h - 0.03], [rr + 0.012, h - 0.004], [rr + 0.012, h - 0.03]].map(function (q) { return new THREE.Vector2(q[0], q[1]); }).reverse(), 56), M.alu); rim.rotation.z = -PI / 2; rim.material.side = THREE.DoubleSide; g.add(rim);
      for (var i = 0; i < 10; i++) { var a = i / 10 * PI * 2, n = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.014, 0.03, 6), M.chrome); n.rotation.z = PI / 2; n.position.set(h - 0.055, Math.cos(a) * rr * 0.5, Math.sin(a) * rr * 0.5); g.add(n);
        var ho = new THREE.Mesh(new THREE.CylinderGeometry(rr * 0.085, rr * 0.085, 0.012, 16), M.navy); ho.rotation.z = PI / 2; ho.position.set(h - 0.074, Math.cos(a + 0.3) * rr * 0.72, Math.sin(a + 0.3) * rr * 0.72); g.add(ho); }
      if (s < 0) g.rotation.y = PI; g.position.set(x, R, z); p.add(g); return g;
    }
    N.wheel = wheel;

    /* WRONG WAY SIGN. MUTCD R5-1a, 42 x 30 in in its freeway size (1.067 x 0.762 m), bottom at `bottom` on two U channel posts, a
     * raised LED border of `leds` lamps, a small solar panel and battery box. Options: lit (0..1), bottom, leds, solar. userData.face is the face mesh, userData.led the lamp material. */
    K.define("wrong_way_sign", {
      size: [1.13, 2.9, 0.2], options: ["lit", "bottom", "leds", "solar"], note: "MUTCD R5-1a WRONG WAY sign with an LED border on two posts.",
      make: function (o) {
        o = Object.assign({ lit: 1, bottom: 1.35, leds: 44, solar: true }, o || {});
        var g = new THREE.Group(), w = 1.067, h = 0.762, cy = o.bottom + h / 2, top = o.bottom + h;
        [-0.34, 0.34].forEach(function (x) { var u = new THREE.Shape(); [[-0.035, -0.012], [-0.022, -0.012], [-0.014, 0.018], [0.014, 0.018], [0.022, -0.012], [0.035, -0.012], [0.02, 0.026], [-0.02, 0.026]].forEach(function (q, i) { i ? u.lineTo(q[0], q[1]) : u.moveTo(q[0], q[1]); });
          var H = top + (o.solar && x > 0 ? 0.5 : 0.04), po = new THREE.Mesh(new THREE.ExtrudeGeometry(u, { depth: H, bevelEnabled: false }), M.galv); po.rotation.x = -PI / 2; po.position.set(x, 0, -0.045); g.add(po);
          for (var k = 1; k < H / 0.12; k++) { var hl = new THREE.Mesh(new THREE.CylinderGeometry(0.0055, 0.0055, 0.004, 8), M.navy); hl.rotation.x = PI / 2; hl.position.set(x, k * 0.12, -0.0255); g.add(hl); } });
        var sh = new THREE.Shape(), a = w / 2, b = h / 2, r = 0.05; sh.moveTo(-a + r, -b); sh.lineTo(a - r, -b); sh.quadraticCurveTo(a, -b, a, -b + r); sh.lineTo(a, b - r); sh.quadraticCurveTo(a, b, a - r, b); sh.lineTo(-a + r, b); sh.quadraticCurveTo(-a, b, -a, b - r); sh.lineTo(-a, -b + r); sh.quadraticCurveTo(-a, -b, -a + r, -b);
        var blank = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 0.006, bevelEnabled: false }), M.alu); blank.position.set(0, cy, -0.016); g.add(blank);
        [-0.2, 0.2].forEach(function (y) { rb(w * 0.9, 0.04, 0.02, 0.006, M.alu, 0, cy + y, -0.028, g); });
        var fg = new THREE.ShapeGeometry(sh, 12), p = fg.attributes.position, uv = fg.attributes.uv; for (var i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
        var t = N.wrongWayTex(THREE), fm = new THREE.MeshPhysicalMaterial({ name: "rw-sheeting", map: t, roughness: 0.34, clearcoat: 0.5, clearcoatRoughness: 0.2, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.16 + 0.24 * o.lit });
        var face = new THREE.Mesh(fg, fm); face.position.set(0, cy, -0.0092); face.userData.txBevel = false; face.userData.txSurface = false; g.add(face); g.userData.face = face;
        /* the LED border: a black gasket strip carrying evenly spaced lamps, each a dome in a bezel */
        var led = new THREE.MeshBasicMaterial({ color: o.lit ? 0xffd9d2 : 0x7a1f28, toneMapped: false }), halo = new THREE.MeshBasicMaterial({ color: 0xff2a3c, toneMapped: false, transparent: true, opacity: 0.85 * o.lit }); g.userData.led = led;
        var iw = w - 0.05, ih = h - 0.05, per = 2 * (iw + ih), dg = new THREE.SphereGeometry(0.0105, 16, 10), bg = new THREE.CylinderGeometry(0.0165, 0.0165, 0.008, 20); bg.rotateX(PI / 2);
        for (i = 0; i < o.leds; i++) { var s = (i + 0.5) / o.leds * per, x, y; if (s < iw) { x = -iw / 2 + s; y = ih / 2; } else if (s < iw + ih) { x = iw / 2; y = ih / 2 - (s - iw); } else if (s < 2 * iw + ih) { x = iw / 2 - (s - iw - ih); y = -ih / 2; } else { x = -iw / 2; y = -ih / 2 + (s - 2 * iw - ih); }
          var be = new THREE.Mesh(bg, o.lit ? halo : M.navy); be.position.set(x, cy + y, -0.004); be.userData.noCast = true; be.userData.txBevel = false; g.add(be); var d = new THREE.Mesh(dg, led); d.position.set(x, cy + y, 0.001); d.userData.noCast = true; d.userData.txBevel = false; g.add(d); }
        [[-0.34, 0.27], [0.34, 0.27], [-0.34, -0.27], [0.34, -0.27]].forEach(function (q) { var bo = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.014, 0.01, 6), M.chrome); bo.rotation.x = PI / 2; bo.position.set(q[0], cy + q[1], -0.004); g.add(bo); });
        if (o.solar) { var sp = new THREE.Group(); rb(0.42, 0.02, 0.32, 0.006, M.alu, 0, 0, 0, sp); rb(0.4, 0.012, 0.3, 0.003, K.mat("rw-pv", { color: 0x16296b, roughness: 0.12, metalness: 0.3, clearcoat: 1 }, true), 0, 0.01, 0, sp); sp.position.set(0.34, top + 0.55, -0.03); sp.rotation.x = 0.6; g.add(sp); rb(0.2, 0.3, 0.12, 0.02, M.alu, 0.34, top + 0.24, -0.12, g); }
        g.userData.kit = "wrong_way_sign"; g.userData.keepOrigin = true; g.userData.faceCentre = [0, cy, 0]; return shade(g);
      }
    });

    /* RAMP DETECTOR. A galvanized pole on a bolted base, a crossarm, a thermal camera in a sunshield, a flat radar unit, a cabinet, conduit.
     * Everything looks along +z. Options: height (4.2), tilt (radians down), cabinet. userData.eye is the lens, in its own metres. */
    K.define("ramp_detector", {
      size: [0.95, 4.5, 0.9], options: ["height", "tilt", "cabinet"], note: "Roadside wrong-way detector: camera, radar, pole and cabinet.",
      make: function (o) {
        o = Object.assign({ height: 4.2, tilt: 0.24, cabinet: true }, o || {}); var g = new THREE.Group(), H = o.height;
        var po = new THREE.Mesh(new THREE.CylinderGeometry(0.057, 0.07, H, 36), M.galv); po.position.y = H / 2; g.add(po);
        var cap = new THREE.Mesh(new THREE.SphereGeometry(0.06, 24, 12, 0, PI * 2, 0, PI / 2), M.galv); cap.position.y = H; g.add(cap);
        rb(0.34, 0.035, 0.34, 0.01, M.galv, 0, 0.05, 0, g); var ft = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.32, 0.1, 36), K.mat("rw-conc", { color: N.CALICHE, roughness: 0.9 })); ft.position.y = 0; g.add(ft);
        [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(function (q) { var b = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.09, 6), M.chrome); b.position.set(q[0] * 0.125, 0.09, q[1] * 0.125); g.add(b); });
        var arm = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.86, 24), M.galv); arm.rotation.z = PI / 2; arm.position.set(0, H - 0.28, 0.06); g.add(arm); rb(0.16, 0.13, 0.17, 0.015, M.alu, 0, H - 0.28, 0.03, g);
        /* the camera head: a rounded housing under a curved sunshield, a glass window in a bezel */
        var c = new THREE.Group(); rb(0.15, 0.15, 0.36, 0.035, M.white, 0, 0, 0, c); var ss = new THREE.Mesh(new THREE.CylinderGeometry(0.112, 0.112, 0.46, 40, 1, true, -PI * 0.36, PI * 0.72), M.white.clone()); ss.material.side = THREE.DoubleSide; ss.rotation.x = -PI / 2; ss.rotation.order = "YXZ"; ss.position.set(0, 0.0, 0.05); ss.rotation.y = 0; ss.rotation.z = PI; c.add(ss);
        var bz = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.012, 16, 40), M.navy); bz.position.z = 0.183; c.add(bz); var le = new THREE.Mesh(new THREE.SphereGeometry(0.05, 32, 16, 0, PI * 2, 0, PI / 2), M.glass); le.rotation.x = PI / 2; le.scale.set(1, 0.35, 1); le.position.z = 0.182; c.add(le);
        for (var i = 0; i < 4; i++) rb(0.154, 0.006, 0.02, 0.002, M.navy, 0, -0.045 + i * 0.03, -0.17, c);
        c.position.set(-0.32, H - 0.13, 0.1); c.rotation.x = o.tilt; g.add(c); rb(0.05, 0.12, 0.06, 0.01, M.galv, -0.32, H - 0.22, 0.07, g);
        var r = new THREE.Group(); rb(0.27, 0.27, 0.075, 0.03, M.white, 0, 0, 0, r); rb(0.22, 0.22, 0.01, 0.02, K.mat("rw-radome", { color: 0xe2ebf5, roughness: 0.45 }), 0, 0, 0.038, r); r.position.set(0.3, H - 0.12, 0.13); r.rotation.x = o.tilt; g.add(r); rb(0.05, 0.12, 0.06, 0.01, M.galv, 0.3, H - 0.24, 0.07, g);
        [[-0.3, -0.2], [0.28, -0.24]].forEach(function (q) { g.add(TXT.tube([[q[0], H + q[1] + 0.04, -0.02], [q[0] * 0.8, H + q[1] - 0.12, -0.03], [q[0] * 0.25, H + q[1] - 0.2, -0.05], [0.0, H + q[1] - 0.42, -0.075]], 0.011, M.navy, { segments: 40, radial: 10 })); });
        if (o.cabinet) { rb(0.46, 0.66, 0.3, 0.02, M.alu, 0, 1.25, 0.2, g); rb(0.41, 0.61, 0.012, 0.012, M.alu, 0, 1.25, 0.353, g); rb(0.03, 0.12, 0.03, 0.01, M.chrome, 0.15, 1.25, 0.37, g); for (i = 0; i < 5; i++) rb(0.2, 0.008, 0.008, 0.002, M.navy, 0, 1.42 + i * 0.022, 0.361, g); [1.02, 1.48].forEach(function (y) { rb(0.2, 0.035, 0.12, 0.006, M.galv, 0, y, 0.02, g); });
          g.add(TXT.tube([[0.08, 0.92, 0.2], [0.08, 0.6, 0.18], [0.06, 0.1, 0.12]], 0.018, M.galv, { segments: 30, radial: 12 })); }
        g.userData.kit = "ramp_detector"; g.userData.keepOrigin = true; g.userData.eye = [-0.32, H - 0.13, 0.3]; return shade(g);
      }
    });

    /* EXIT RAMP: one lane of navy tinted asphalt along z, `length` m, `grade` (rise per metre toward -z, so it climbs away from a camera at +z), with real
     * aggregate, tar snakes and wheel tracks in its maps, raised painted edge lines (yellow on the driver's left, white on the right),
     * two lane arrows, concrete shoulders with joints, and a mown verge that falls away. Origin at the foot, centre line, y 0. Options: length, grade, lane, verge, arrows.
     * userData.at(x, z) returns the surface height, so a frame seats every object on it. 
     * flow is the LAWFUL direction: 1 runs toward +z (a camera at +z looking up the ramp stands where a wrong-way driver would, and sees the sign's face), -1 runs
     * toward -z (a vehicle facing +z is then the one going the wrong way, and the sign's face is turned away from the camera). */
    K.define("exit_ramp", {
      size: [40, 4, 90], options: ["length", "grade", "lane", "verge", "arrows", "flow"], note: "One lane freeway exit ramp with shoulders and verge.",
      make: function (o) {
        o = Object.assign({ length: 90, grade: 0.045, lane: 4.6, verge: 34, arrows: true, flow: 1 }, o || {}); var g = new THREE.Group(), L = o.length, w = o.lane, sh = 1.7, tilt = new THREE.Group();
        function asph(bump) { return function (c, W, H) { var r = N.rng(44); c.fillStyle = bump ? "#808080" : "#ffffff"; c.fillRect(0, 0, W, H);
          for (var i = 0; i < 26000; i++) { var v = r(); c.fillStyle = bump ? (v < 0.5 ? "rgba(0,0,0,.35)" : "rgba(255,255,255,.35)") : (v < 0.55 ? "rgba(40,50,110,.28)" : "rgba(190,205,255,.55)"); var q = 0.7 + r() * 1.9; c.fillRect(r() * W, r() * H, q, q); }
          if (!bump) [0.27, 0.73].forEach(function (x) { var gr = c.createLinearGradient((x - 0.11) * W, 0, (x + 0.11) * W, 0); gr.addColorStop(0, "rgba(30,38,96,0)"); gr.addColorStop(0.5, "rgba(30,38,96,.26)"); gr.addColorStop(1, "rgba(30,38,96,0)"); c.fillStyle = gr; c.fillRect(0, 0, W, H); });
          c.lineCap = "round"; for (i = 0; i < 3; i++) { c.strokeStyle = bump ? "rgba(255,255,255,.5)" : "rgba(24,30,84,.72)"; c.lineWidth = 2.5 + r() * 2; c.beginPath(); var x = (0.15 + 0.7 * r()) * W, y = r() * H * 0.6, dr = (r() - 0.5) * 0.5; c.moveTo(x, y); for (var k = 0; k < 60; k++) { dr += (r() - 0.5) * 0.22; dr *= 0.94; x += dr * 5; y += H * 0.006; c.lineTo(x, y); } c.stroke(); } }; }
        var rep = [1, L / 9], am = new THREE.MeshPhysicalMaterial({ name: "rw-asphalt", color: N.ASPHALT, map: N.canvasTex(THREE, 512, 1024, asph(false), rep), bumpMap: N.canvasTex(THREE, 512, 1024, asph(true), rep), bumpScale: 1.6, roughness: 0.82 });
        function strip(x0, x1, y, mat, y1) { var geo = new THREE.PlaneGeometry(x1 - x0, L, 1, 60); geo.rotateX(-PI / 2); var m = new THREE.Mesh(geo, mat); m.position.set((x0 + x1) / 2, y, -L / 2); m.userData.txBevel = false; tilt.add(m); return m; }
        strip(-w / 2, w / 2, 0, am);
        var cm = new THREE.MeshStandardMaterial({ name: "rw-shoulder-concrete", color: N.CALICHE, map: N.canvasTex(THREE, 256, 1024, function (c, W, H) { var r = N.rng(8); c.fillStyle = "#fff"; c.fillRect(0, 0, W, H); for (var i = 0; i < 9000; i++) { c.fillStyle = r() < 0.5 ? "rgba(160,110,70,.14)" : "rgba(255,255,255,.4)"; c.fillRect(r() * W, r() * H, 2, 2); } for (i = 0; i < 4; i++) { c.fillStyle = "rgba(110,80,90,.6)"; c.fillRect(0, i * H / 4, W, 5); } }, [1, L / 12]), roughness: 0.88 });
        [1, -1].forEach(function (s) { rb(sh, 0.16, L, 0.03, cm, s * (w / 2 + sh / 2), -0.075, -L / 2, tilt).userData.txBevel = false; });
        [[-1, 0xffc62b], [1, N.PAINT]].forEach(function (q) { rb(0.12, 0.012, L, 0.004, K.mat("rw-line-" + q[1], { color: q[1], roughness: 0.5 }), q[0] * -(w / 2 - 0.22) * o.flow, 0.007, -L / 2, tilt); });
        if (o.arrows) [-9, -34].forEach(function (z) { var a = new THREE.Shape(); [[-0.09, 0], [0.09, 0], [0.09, 1.7], [0.36, 1.7], [0, 2.7], [-0.36, 1.7], [-0.09, 1.7]].forEach(function (q, i) { i ? a.lineTo(q[0], q[1]) : a.moveTo(q[0], q[1]); }); var m = new THREE.Mesh(new THREE.ExtrudeGeometry(a, { depth: 0.01, bevelEnabled: false }), K.mat("rw-line-" + N.PAINT, { color: N.PAINT, roughness: 0.5 })); m.rotation.x = PI / 2 * o.flow; m.position.set(0, o.flow > 0 ? 0.016 : 0.006, z); tilt.add(m); });
        for (var i = 0; i < L / 6; i++) [-1, 1].forEach(function (s) { rb(0.1, 0.02, 0.1, 0.006, K.mat("rw-marker" + s, { color: s < 0 ? N.PAINT : 0xffb01f, roughness: 0.25 }), s * (w / 2 - 0.06), 0.012, -i * 6 - 2, tilt); });
        /* the verge: rolling, mown, falling away from the shoulder */
        [1, -1].forEach(function (s) { var x0 = w / 2 + sh, geo = new THREE.PlaneGeometry(o.verge, L + 60, 40, 90); geo.rotateX(-PI / 2); var P = geo.attributes.position, C = [], c = new THREE.Color(), r = N.rng(s + 5); for (var i = 0; i < P.count; i++) { var d = s > 0 ? P.getX(i) + o.verge / 2 : o.verge / 2 - P.getX(i), z = P.getZ(i); P.setY(i, -0.03 - Math.min(1, d / 7) * (0.5 + 0.03 * d) + (Math.sin(z * 0.21 + d * 0.3) + Math.sin(z * 0.07 - d * 0.19)) * 0.1 * Math.min(1, d / 5)); c.setHex(N.VERGE).offsetHSL((r() - 0.5) * 0.03 + 0.012 * Math.sin(d * 1.8), 0.05, (r() - 0.5) * 0.05 + 0.02 * Math.sin(z * 0.6)); C.push(c.r, c.g, c.b); } geo.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); geo.computeVertexNormals();
          var m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ name: "rw-verge-grass", vertexColors: true, roughness: 0.95 })); m.position.set(s * (x0 + o.verge / 2), 0, -L / 2); m.userData.txBevel = false; tilt.add(m);
          /* blades near the shoulder, where a low camera meets them */
          var n = 9000, bg = new THREE.ConeGeometry(0.012, 0.16, 3), im = new THREE.InstancedMesh(bg, K.mat("rw-blade", { color: 0xffffff, roughness: 0.9 }), n), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); for (i = 0; i < n; i++) { var dd = Math.pow(r(), 1.7) * 7, zz = -r() * Math.min(L, 60), k = 0.6 + r() * 0.9; E.set((r() - 0.5) * 0.7, r() * 6, (r() - 0.5) * 0.7); Q.setFromEuler(E); M4.compose(V(s * (x0 + dd), 0.03 - Math.min(1, dd / 7) * (0.5 + 0.03 * dd), zz), Q, V(k, k, k)); im.setMatrixAt(i, M4); c.setHex(N.VERGE).offsetHSL((r() - 0.5) * 0.06, 0.08, (r() - 0.35) * 0.16); im.setColorAt(i, c); } im.userData.txBevel = false; tilt.add(im); });
        tilt.rotation.x = Math.atan(o.grade); g.add(tilt); g.userData.kit = "exit_ramp"; g.userData.keepOrigin = true; g.userData.at = function (x, z) { return -z * o.grade; }; g.userData.pitch = Math.atan(o.grade); return shade(g);
      }
    });

    /* A GUTTER BROOM: a steel disc of splayed bristles, wide at the ground. Axis up. */
    function broom(R, p, x, z) {
      var g = new THREE.Group(), r = N.rng(77 + Math.round(x * 10)), n = 460, geo = new THREE.CylinderGeometry(0.006, 0.009, 1, 5), im = new THREE.InstancedMesh(geo, M.bristle, n), i2 = new THREE.InstancedMesh(geo, M.bristle2, n), Q = new THREE.Quaternion(), m = new THREE.Matrix4();
      [im, i2].forEach(function (I) { for (var i = 0; i < n; i++) { var a = r() * PI * 2, k = 0.55 + 0.45 * Math.sqrt(r()), t = V(Math.cos(a) * R * 0.5 * k, 0.33, Math.sin(a) * R * 0.5 * k), b = V(Math.cos(a + 0.16) * R * k * (0.94 + r() * 0.08), 0.012, Math.sin(a + 0.16) * R * k * (0.94 + r() * 0.08)), L = t.distanceTo(b); Q.setFromUnitVectors(V(0, 1, 0), t.clone().sub(b).normalize()); m.compose(t.clone().add(b).multiplyScalar(0.5), Q, V(1, L, 1)); I.setMatrixAt(i, m); } g.add(I); });
      var d = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.5, R * 0.56, 0.05, 48), M.blue); d.position.y = 0.35; g.add(d); var hb = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.16, 28), M.navy); hb.position.y = 0.45; g.add(hb);
      for (var i = 0; i < 6; i++) { var a = i / 6 * PI * 2, bo = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.02, 6), M.chrome); bo.position.set(Math.cos(a) * R * 0.36, 0.385, Math.sin(a) * R * 0.36); g.add(bo); }
      g.position.set(x, 0, z); g.name = "gutter-broom"; p.add(g); return g;
    }
    /* STREET SWEEPER, 2.5 x 3.05 x 6.2 m. Cab forward with a tall curved windshield, two gutter brooms on arms ahead of the doors, a wide main
     * broom under the belly, a high dump hopper behind, a water tank, amber beacons, blue stripe. Front +z. Options: driver (a kit person at
     * the wheel, default true), beacon. userData.size gives its real size. */
    K.define("street_sweeper", {
      size: [2.9, 3.05, 6.3], options: ["driver", "beacon"], note: "Municipal mechanical broom street sweeper, to no maker's design.",
      make: function (o) {
        o = Object.assign({ driver: true, beacon: true }, o || {}); var g = new THREE.Group(), i, s;
        /* chassis */
        rb(1.0, 0.22, 5.6, 0.05, M.navy, 0, 0.62, -0.15, g); [1, -1].forEach(function (s) { wheel(0.46, 0.27, s, s * 1.02, 1.55, g); wheel(0.46, 0.27, s, s * 1.02, -1.95, g); wheel(0.46, 0.27, s, s * 0.72, -1.95, g); });
        cylX(0.07, 1.9, M.navy, 0, 0.46, 1.55, g, 20); cylX(0.09, 1.9, M.navy, 0, 0.46, -1.95, g, 20);
        /* the cab: a side profile extruded across the width, big glass, a proud bumper */
        var cz0 = 0.95, prof = [[cz0, 0.62], [cz0, 2.5], [cz0 + 0.12, 2.68], [2.12, 2.7], [2.32, 2.6], [2.62, 1.55], [2.7, 1.28], [2.7, 0.62], [2.1, 0.62], [2.02, 0.86], [1.8, 1.02], [1.3, 1.02], [1.08, 0.86], [1.02, 0.62]];
        var S = new THREE.Shape(); prof.forEach(function (q, k) { k ? S.lineTo(q[0], q[1]) : S.moveTo(q[0], q[1]); }); S.closePath();
        var win = new THREE.Path(); [[1.18, 1.52], [2.36, 1.52], [2.14, 2.44], [1.18, 2.44]].forEach(function (q, k) { k ? win.lineTo(q[0], q[1]) : win.moveTo(q[0], q[1]); }); win.closePath(); S.holes.push(win);
        [1, -1].forEach(function (s) { var e = new THREE.Mesh(new THREE.ExtrudeGeometry(S, { depth: 0.09, bevelEnabled: true, bevelThickness: 0.055, bevelSize: 0.05, bevelSegments: 8 }), M.white); e.rotation.y = -PI / 2; e.position.x = s * 1.12 + 0.045; g.add(e);
          var gl = new THREE.Shape(); [[1.16, 1.5], [2.38, 1.5], [2.15, 2.46], [1.16, 2.46]].forEach(function (q, k) { k ? gl.lineTo(q[0], q[1]) : gl.moveTo(q[0], q[1]); }); var gm = new THREE.Mesh(new THREE.ShapeGeometry(gl), N.clearGlass(THREE)); gm.rotation.y = -PI / 2; gm.position.x = s * 1.135; g.add(gm);
          rb(0.02, 0.07, 0.2, 0.01, M.chrome, s * 1.2, 1.4, 1.32, g); });
        rb(2.26, 0.2, 1.5, 0.095, M.white, 0, 2.7, 1.62, g); rb(1.0, 0.16, 0.62, 0.06, M.white, 0, 2.86, 1.42, g); for (i = 0; i < 6; i++) rb(0.8, 0.02, 0.03, 0.008, M.navy, 0, 2.945, 1.22 + i * 0.08, g); rb(2.2, 1.95, 0.08, 0.03, M.white, 0, 1.72, cz0, g); rb(2.16, 0.1, 1.6, 0.03, M.navy, 0, 0.98, 1.72, g); rb(2.1, 1.7, 0.03, 0.01, K.mat("rw-cab-liner", { color: 0x3f6fc4, roughness: 0.7 }), 0, 1.78, cz0 + 0.06, g);
        rb(2.26, 0.78, 0.2, 0.095, M.white, 0, 1.18, 2.66, g); var bl = rb(2.24, 0.26, 0.16, 0.05, M.blue, 0, 1.18, 2.7, g); rb(2.34, 0.3, 0.3, 0.09, M.navy, 0, 0.72, 2.72, g);
        /* windshield: raked glass between two posts, wipers, a sun visor */
        var ws = new THREE.Mesh(new THREE.PlaneGeometry(2.06, 1.1), N.clearGlass(THREE)); ws.position.set(0, 2.06, 2.495); ws.rotation.x = -0.275; g.add(ws); [1, -1].forEach(function (s) { var ps = rb(0.09, 1.14, 0.09, 0.03, M.white, s * 1.06, 2.06, 2.49, g); ps.rotation.x = -0.275; });
        rb(2.2, 0.1, 0.1, 0.035, M.white, 0, 1.53, 2.66, g); var vi = rb(2.1, 0.05, 0.3, 0.02, M.blue, 0, 2.64, 2.44, g); vi.rotation.x = 0.25; [-0.45, 0.5].forEach(function (x) { g.add(K.bar([x, 1.6, 2.7], [x + 0.42, 2.12, 2.555], 0.012, M.navy, 8)); });
        /* lamps, grille, mirrors */
        [1, -1].forEach(function (s) { var hs = rb(0.36, 0.34, 0.06, 0.028, M.navy, s * 0.86, 1.2, 2.752, g); var bz = new THREE.Mesh(new THREE.TorusGeometry(0.128, 0.026, 18, 48), M.chrome); bz.position.set(s * 0.86, 1.18, 2.79); g.add(bz); var h = new THREE.Mesh(new THREE.SphereGeometry(0.11, 32, 16, 0, PI * 2, 0, PI / 2), M.head); h.rotation.x = PI / 2; h.scale.y = 0.4; h.position.set(s * 0.86, 1.18, 2.775); g.add(h);
          rb(0.16, 0.06, 0.03, 0.012, M.amber, s * 0.86, 1.4, 2.755, g); g.add(TXT.tube([[s * 1.14, 2.35, 2.36], [s * 1.36, 2.4, 2.6], [s * 1.42, 2.24, 2.66]], 0.016, M.navy, { segments: 24, radial: 10 })); rb(0.2, 0.42, 0.08, 0.035, M.navy, s * 1.42, 2.04, 2.66, g); });
        for (i = 0; i < 5; i++) rb(1.1, 0.022, 0.02, 0.006, M.chrome, 0, 1.08 + i * 0.05, 2.786, g);
        /* the driver and a wheel to hold */
        var sw = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.018, 12, 40), M.navy); sw.position.set(0.5, 1.68, 2.2); sw.rotation.x = -1.0; g.add(sw); rb(0.52, 0.62, 0.14, 0.05, M.navy, 0.5, 1.62, 1.28, g); rb(0.52, 0.14, 0.5, 0.05, M.navy, 0.5, 1.32, 1.5, g);
        if (o.driver) { var pr = K.make("person", { role: "worker", pose: "sit_drive", seed: 4, hands: true }); pr.updateMatrixWorld(true); var bb = new THREE.Box3().setFromObject(pr); pr.position.set(0.5, 2.42 - bb.max.y, 1.38);
          var AH = pr.userData.attach && pr.userData.attach.hands; if (AH && AH[0] && AH[1]) { var q0 = AH[0].point || AH[0].grip || AH[0], q1 = AH[1].point || AH[1].grip || AH[1]; if (q0 && q0.length === 3 && q1 && q1.length === 3) sw.position.set(0.5, pr.position.y + (q0[1] + q1[1]) / 2 - 0.07, pr.position.z + (q0[2] + q1[2]) / 2 - 0.02); } g.add(pr); }
        /* hopper: a tall tapered steel box with ribs, a lid, a hinged tail door */
        var hp = [[-2.98, 1.02], [-3.1, 1.5], [-3.02, 2.62], [-2.86, 2.76], [-1.1, 2.76], [-0.92, 2.6], [-0.86, 1.55], [-1.16, 1.02]], HS = new THREE.Shape(); hp.forEach(function (q, k) { k ? HS.lineTo(q[0], q[1]) : HS.moveTo(q[0], q[1]); }); HS.closePath();
        var he = new THREE.Mesh(new THREE.ExtrudeGeometry(HS, { depth: 2.06, bevelEnabled: true, bevelThickness: 0.1, bevelSize: 0.1, bevelSegments: 10 }), M.white); he.rotation.y = -PI / 2; he.position.x = 1.03; g.add(he);
        [1, -1].forEach(function (s) { [-2.7, -2.2, -1.7, -1.2].forEach(function (z) { rb(0.05, 1.32, 0.09, 0.02, M.white, s * 1.13, 1.98, z, g); }); rb(0.035, 0.24, 2.06, 0.012, M.blue, s * 1.145, 1.5, -1.98, g); var ram = K.bar([s * 1.2, 0.95, -0.95], [s * 1.2, 1.95, -1.35], 0.045, M.navy, 16); g.add(ram); g.add(K.bar([s * 1.2, 1.6, -1.21], [s * 1.2, 2.2, -1.45], 0.026, M.chrome, 16)); });
        /* the lid sits proud of the hopper's crown: a white pan with pressed ribs, hinges and a lifting eye, so it reads closed from above */
        rb(1.92, 0.09, 1.56, 0.035, M.white, 0, 2.9, -1.98, g); for (i = 0; i < 6; i++) rb(1.72, 0.05, 0.09, 0.022, M.blue, 0, 2.955, -2.58 + i * 0.24, g); [-0.7, 0.7].forEach(function (x) { cylX(0.03, 0.22, M.chrome, x, 2.93, -1.17, g, 18); }); var ey = new THREE.Mesh(new THREE.TorusGeometry(0.06, 0.014, 10, 28), M.chrome); ey.position.set(0, 3.0, -1.98); g.add(ey);
        /* wheel arches over every tyre, a side skirt with a rub rail, hub and cheek on the belly broom */
        [1, -1].forEach(function (s) { [1.55, -1.95].forEach(function (z) { var ar = new THREE.Mesh(new THREE.TorusGeometry(0.56, 0.045, 14, 40, PI), M.navy); ar.rotation.y = PI / 2; ar.position.set(s * 1.17, 0.46, z); g.add(ar); }); rb(0.05, 0.16, 1.0, 0.02, M.white, s * 1.06, 0.74, -0.75, g); rb(0.03, 0.04, 1.0, 0.012, M.chrome, s * 1.095, 0.74, -0.75, g);
          var ch = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.03, 12, 44), M.bristle2); ch.rotation.y = PI / 2; ch.position.set(s * 0.835, 0.37, -0.75); g.add(ch); cylX(0.13, 0.08, M.navy, s * 0.86, 0.37, -0.75, g, 32); cylX(0.045, 0.12, M.chrome, s * 0.88, 0.37, -0.75, g, 20); });
        /* pressed steel detail: door seams, handles, grab rails, steps, hatches with hinges, bolts, louvres, marker lamps, a ladder */
        [1, -1].forEach(function (s) { var X = s * 1.232; [[0.012, 1.42, 1.13, 1.72], [0.012, 1.42, 2.3, 1.62]].forEach(function (q) { rb(0.012, q[1], 0.014, 0.004, M.navy, X, q[3] - 0.05, q[2], g); }); rb(0.012, 0.014, 1.18, 0.004, M.navy, X, 1.02, 1.72, g);
          rb(0.03, 0.34, 1.12, 0.012, M.blue, X, 1.24, 1.72, g); g.add(TXT.tube([[X, 1.1, 1.06], [X + s * 0.07, 1.16, 1.05], [X + s * 0.07, 2.2, 1.05], [X, 2.26, 1.06]], 0.016, M.chrome, { segments: 30, radial: 12 }));
          rb(0.26, 0.04, 0.62, 0.015, M.alu, s * 1.1, 0.56, 1.02, g); for (i = 0; i < 7; i++) rb(0.24, 0.012, 0.02, 0.004, M.navy, s * 1.1, 0.584, 0.78 + i * 0.08, g);
          [[-2.45], [-1.45]].forEach(function (q) { rb(0.03, 0.62, 0.72, 0.014, M.white, s * 1.15, 2.2, q[0], g); [-0.22, 0.22].forEach(function (d) { var hi = new THREE.Mesh(new THREE.CylinderGeometry(0.024, 0.024, 0.13, 16), M.chrome); hi.position.set(s * 1.175, 2.2 + d, q[0] - 0.36); g.add(hi); }); rb(0.03, 0.05, 0.14, 0.012, M.chrome, s * 1.18, 2.2, q[0] + 0.27, g); });
          for (i = 0; i < 12; i++) [1.3, 2.62].forEach(function (y) { var bo = new THREE.Mesh(new THREE.SphereGeometry(0.014, 12, 8), M.chrome); bo.position.set(s * 1.135, y, -2.85 + i * 0.158); g.add(bo); });
          [-2.75, -1.0, 0.75].forEach(function (z) { rb(0.03, 0.05, 0.1, 0.014, M.amber, s * 1.165, 1.12, z, g); }); for (i = 0; i < 7; i++) rb(0.02, 0.022, 0.62, 0.006, M.navy, s * 1.01, 1.5 + i * 0.055, -0.36, g); });
        g.add(K.bar([1.21, 1.1, -2.9], [1.21, 2.86, -2.9], 0.014, M.chrome, 12)); g.add(K.bar([1.21, 1.1, -2.66], [1.21, 2.86, -2.66], 0.014, M.chrome, 12)); for (i = 0; i < 6; i++) g.add(K.bar([1.21, 1.2 + i * 0.28, -2.9], [1.21, 1.2 + i * 0.28, -2.66], 0.012, M.chrome, 10));
        /* water tank and engine deck between cab and hopper */
        var tk = cylX(0.42, 1.98, M.blue, 0, 1.5, 0.35, g, 56); [-0.7, 0, 0.7].forEach(function (x) { var st = new THREE.Mesh(new THREE.TorusGeometry(0.425, 0.014, 10, 56), M.chrome); st.rotation.y = PI / 2; st.position.set(x, 1.5, 0.35); g.add(st); }); rb(2.0, 0.24, 1.6, 0.05, M.white, 0, 0.92, -0.02, g); var fl = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.08, 28), M.chrome); fl.position.set(0.4, 1.95, 0.35); g.add(fl);
        g.add(K.bar([-0.88, 1.0, -0.42], [-0.88, 2.98, -0.42], 0.055, M.chrome, 24)); rb(0.03, 0.5, 0.95, 0.012, M.navy, 1.02, 0.96, -0.02, g); rb(0.03, 0.5, 0.95, 0.012, M.navy, -1.02, 0.96, -0.02, g);
        /* main broom, belly wide, under its hood */
        var mb = cylX(0.36, 1.66, M.bristle, 0, 0.37, -0.75, g, 64); var br = N.rng(9), bn = 900, bi = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.006, 0.006, 0.1, 4), M.bristle2, bn), mm = new THREE.Matrix4(), qq = new THREE.Quaternion(); for (i = 0; i < bn; i++) { var a = br() * PI * 2, n = V(0, Math.cos(a), Math.sin(a)); qq.setFromUnitVectors(V(0, 1, 0), n); mm.compose(V((br() - 0.5) * 1.64, 0.4 + n.y * 0.34, -0.75 + n.z * 0.34), qq, V(1, 1, 1)); bi.setMatrixAt(i, mm); } g.add(bi);
        rb(2.0, 0.08, 0.95, 0.03, M.navy, 0, 0.82, -0.75, g);
        /* gutter brooms on their arms, one each side, wider than the truck */
        [1, -1].forEach(function (s) { broom(0.56, g, s * 1.02, 2.98 + 0.12); g.add(K.bar([s * 0.55, 0.74, 2.6], [s * 1.02, 0.5, 3.1], 0.05, M.blue, 20)); g.add(K.bar([s * 0.4, 0.92, 2.7], [s * 0.96, 0.56, 3.02], 0.022, M.chrome, 14)); g.add(TXT.tube([[s * 0.5, 0.86, 2.75], [s * 0.86, 0.98, 2.98], [s * 1.02, 0.54, 3.1]], 0.013, M.navy, { segments: 24, radial: 8 })); });
        /* beacons, arrow board, tail lamps, mudflaps */
        if (o.beacon) [[-0.82, 2.795, 1.7], [0.82, 2.795, 1.7]].forEach(function (q) { var b0 = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.12, 0.05, 32), M.navy); b0.position.set(q[0], q[1] + 0.025, q[2]); g.add(b0); var b1 = new THREE.Mesh(new THREE.CapsuleGeometry(0.082, 0.1, 10, 28), M.amber); b1.position.set(q[0], q[1] + 0.13, q[2]); g.add(b1); });
        [1, -1].forEach(function (s) { rb(0.14, 0.3, 0.05, 0.02, M.tail, s * 0.98, 1.16, -3.06, g); rb(0.5, 0.42, 0.03, 0.01, M.rubber, s * 0.86, 0.44, -2.52, g); }); rb(1.5, 0.42, 0.06, 0.02, M.navy, 0, 2.2, -3.13, g); for (i = 0; i < 9; i++) { var dd = new THREE.Mesh(new THREE.SphereGeometry(0.035, 14, 10), M.amber); dd.position.set(-0.6 + i * 0.15, 2.2, -3.165); g.add(dd); }
        g.userData.kit = "street_sweeper"; g.userData.keepOrigin = true; g.userData.size = [2.9, 3.0, 6.7]; return shade(g);
      }
    });
    /* clear cab glass: see the driver through it, catch the sky on it */
    N.clearGlass = N.clearGlass || function (T) { if (!N._cg) {
      /* a painted sky reflection: pale at the top, clear below, two raking bands, so a pane reads as glass from any side */
      var tx = N.canvasTex(T, 512, 512, function (c, w, h) { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); var gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#9fd4ff"); gr.addColorStop(0.55, "#2b5f96"); gr.addColorStop(1, "#0a1c38"); c.fillStyle = gr; c.fillRect(0, 0, w, h);
        c.fillStyle = "rgba(235,248,255,0.75)"; [[60, 95], [205, 34]].forEach(function (q) { c.beginPath(); c.moveTo(q[0] + 170, 0); c.lineTo(q[0] + 170 + q[1], 0); c.lineTo(q[0] + q[1] - 60, h); c.lineTo(q[0] - 60, h); c.fill(); }); }, [1, 1]);
      N._cg = new T.MeshPhysicalMaterial({ name: "rw-cab-glass", color: 0x5fa3d8, transparent: true, opacity: 0.46, roughness: 0.03, metalness: 0.1, clearcoat: 1, envMapIntensity: 1.6, side: T.DoubleSide, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: 0.42 }); N._cg.depthWrite = false; } return N._cg; };

    /* PATROL CAR: the kit sedan, white with bluebonnet doors, a push bumper and a light bar. No badge, no lettering, no plate text. */
    K.define("patrol_car", {
      size: [2.05, 1.62, 5.0], options: ["lit"], note: "The kit sedan as an unmarked generic patrol car with a light bar.",
      make: function (o) {
        o = Object.assign({ lit: 1 }, o || {}); var g = new THREE.Group(), s = K.make("sedan", { color: 0xf7f6f0, seed: 3 }); g.add(s); s.updateMatrixWorld(true);
        var b = new THREE.Box3().setFromObject(s), top = b.max.y, bar = new THREE.Group(); rb(1.16, 0.05, 0.3, 0.02, M.navy, 0, 0.025, 0, bar);
        [[-0.42, 0x2f6bff], [-0.2, 0x2f6bff], [0.2, 0xe5263a], [0.42, 0xe5263a]].forEach(function (q) { rb(0.2, 0.1, 0.26, 0.035, new THREE.MeshPhysicalMaterial({ color: q[1], emissive: q[1], emissiveIntensity: 0.25 + 1.3 * o.lit, roughness: 0.12, clearcoat: 1, transparent: true, opacity: 0.94 }), q[0], 0.1, 0, bar); }); rb(0.18, 0.08, 0.24, 0.03, M.alu, 0, 0.09, 0, bar);
        bar.position.set(0, top - 0.012, -0.12); g.add(bar);
        [-0.36, 0.36].forEach(function (x) { rb(0.06, 0.5, 0.07, 0.02, M.navy, x, 0.55, b.max.z + 0.05, g); }); [0.42, 0.66].forEach(function (y) { g.add(K.bar([-0.5, y, b.max.z + 0.07], [0.5, y, b.max.z + 0.07], 0.03, M.navy, 16)); });
        g.userData.kit = "patrol_car"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* BICYCLE, a steel town bike in teal: 0.70 m wheels of 28 spokes, a diamond frame, fenders, a leather saddle, swept bars, a front basket. Along z, front +z. */
    K.define("bicycle", {
      size: [0.6, 1.08, 1.78], options: ["color", "basket"], note: "Steel town bicycle with spoked wheels and a wire basket.",
      make: function (o) {
        o = Object.assign({ color: N.TEAL, basket: true }, o || {}); var g = new THREE.Group(), R = 0.345, zf = 0.54, zr = -0.52, m = K.mat("rw-bike", { color: o.color, roughness: 0.3, clearcoat: 0.9 }, true), tan = K.mat("rw-saddle", { color: 0xb8632c, roughness: 0.55 });
        [zf, zr].forEach(function (z) { var t = new THREE.Mesh(new THREE.TorusGeometry(R - 0.018, 0.02, 16, 90), M.rubber); t.rotation.y = PI / 2; t.position.set(0, R, z); g.add(t); var r = new THREE.Mesh(new THREE.TorusGeometry(R - 0.045, 0.01, 10, 90), M.chrome); r.rotation.y = PI / 2; r.position.set(0, R, z); g.add(r);
          for (var i = 0; i < 28; i++) { var a = i / 28 * PI * 2; g.add(K.bar([i % 2 ? 0.022 : -0.022, R + Math.cos(a + 0.25) * 0.018, z + Math.sin(a + 0.25) * 0.018], [0, R + Math.cos(a) * (R - 0.05), z + Math.sin(a) * (R - 0.05)], 0.0016, M.chrome, 5)); } cylX(0.02, 0.07, M.chrome, 0, R, z, g, 20);
          var f = new THREE.Mesh(new THREE.TorusGeometry(R + 0.028, 0.012, 8, 50, PI * 0.72), m); f.rotation.y = -PI / 2; f.rotation.order = "YXZ"; f.rotation.z = PI * 0.14; f.position.set(0, R, z); f.scale.z = 2.0; g.add(f); });
        var bbk = [0, 0.29, -0.08], st = [0, 0.78, -0.24], ht = [0, 0.83, 0.36], hb = [0, 0.7, 0.4];
        [[bbk, st], [bbk, hb], [[0, 0.73, -0.22], [0, 0.8, 0.37]], [ht, hb]].forEach(function (q) { g.add(K.bar(q[0], q[1], 0.017, m, 18)); }); [0.045, -0.045].forEach(function (x) { g.add(K.bar([x, 0.29, -0.08], [x, R, zr], 0.009, m, 12)); g.add(K.bar([x * 0.6, 0.72, -0.22], [x, R, zr], 0.008, m, 12)); g.add(TXT.tube([[x * 0.8, 0.7, 0.4], [x, 0.52, 0.47], [x, R, zf]], 0.011, m, { segments: 20, radial: 12 })); });
        g.add(K.bar(st, [0, 0.9, -0.28], 0.013, M.chrome, 16)); var sd = new THREE.Mesh(new THREE.SphereGeometry(0.12, 32, 20), tan); sd.scale.set(0.72, 0.3, 1.15); sd.position.set(0, 0.925, -0.26); g.add(sd); var nz = new THREE.Mesh(new THREE.CapsuleGeometry(0.028, 0.12, 8, 20), tan); nz.rotation.x = PI / 2; nz.position.set(0, 0.93, -0.13); g.add(nz);
        g.add(K.bar(ht, [0, 0.98, 0.34], 0.013, M.chrome, 16)); g.add(TXT.tube([[-0.29, 1.0, 0.12], [-0.27, 1.02, 0.26], [-0.1, 0.99, 0.36], [0, 0.98, 0.35], [0.1, 0.99, 0.36], [0.27, 1.02, 0.26], [0.29, 1.0, 0.12]], 0.011, M.chrome, { segments: 60, radial: 12 })); [1, -1].forEach(function (s) { g.add(K.bar([s * 0.29, 1.0, 0.2], [s * 0.292, 0.998, 0.08], 0.017, tan, 16)); });
        var cr = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.008, 8, 44), M.chrome); cr.rotation.y = PI / 2; cr.position.set(0.05, 0.29, -0.08); g.add(cr); g.add(K.bar([0.07, 0.29, -0.08], [0.07, 0.14, 0.0], 0.009, M.chrome, 10)); g.add(K.bar([-0.07, 0.29, -0.08], [-0.07, 0.44, -0.16], 0.009, M.chrome, 10)); rb(0.09, 0.02, 0.08, 0.008, M.navy, 0.12, 0.135, 0.0, g); rb(0.09, 0.02, 0.08, 0.008, M.navy, -0.12, 0.445, -0.16, g);
        if (o.basket) { var y0 = 0.74, y1 = 0.96, z0 = 0.44, z1 = 0.68; for (var i = 0; i < 4; i++) { var y = y0 + (y1 - y0) * i / 3, k = 0.82 + 0.18 * i / 3; [[[-0.17 * k, y, z0], [0.17 * k, y, z0]], [[-0.17 * k, y, z1 * 1], [0.17 * k, y, z1]], [[-0.17 * k, y, z0], [-0.17 * k, y, z1]], [[0.17 * k, y, z0], [0.17 * k, y, z1]]].forEach(function (q) { g.add(K.bar(q[0], q[1], i === 3 ? 0.006 : 0.003, M.chrome, 6)); }); } for (i = 0; i <= 8; i++) { var x = -0.17 + 0.34 * i / 8; g.add(K.bar([x * 0.82, y0, z1], [x, y1, z1], 0.0025, M.chrome, 5)); g.add(K.bar([x * 0.82, y0, z0], [x, y1, z0], 0.0025, M.chrome, 5)); g.add(K.bar([x * 0.82, y0, z0], [x * 0.82, y0, z1], 0.0025, M.chrome, 5)); } }
        g.add(K.bar([-0.05, 0.27, -0.1], [-0.2, 0.0, -0.18], 0.009, M.chrome, 10));
        g.userData.kit = "bicycle"; g.userData.keepOrigin = true; g.userData.saddle = [0, 0.965, -0.26]; return shade(g);
      }
    });

    /* GRACKLE, a great-tailed grackle standing: 0.42 m long with its keeled tail, glossy blue black with a violet and teal sheen, a yellow eye, long
     * dark legs with toes. Lofted along a spine. Front +z, feet at y 0. Options: scale, headYaw, beakOpen. */
    K.define("grackle", {
      size: [0.12, 0.27, 0.44], options: ["headYaw", "beakOpen", "color"], note: "Great-tailed grackle, standing, for a macro.",
      make: function (o) {
        o = Object.assign({ headYaw: 0, beakOpen: 0.16, color: 0x1d2a86 }, o || {}); var g = new THREE.Group(), r = N.rng(31);
        var fm = new THREE.MeshPhysicalMaterial({ name: "rw-plumage", color: o.color, roughness: 0.36, metalness: 0.25, iridescence: 1, iridescenceIOR: 1.8, iridescenceThicknessRange: [180, 420], sheen: 0.8, sheenColor: new THREE.Color(0x7a4bff), clearcoat: 0.35 }), dk = new THREE.MeshPhysicalMaterial({ name: "rw-beak", color: 0x252a4c, roughness: 0.32, clearcoat: 0.7 });
        /* loft of ellipses: [z, y, halfWidth, halfHeight] */
        function loft(rings, mat, seg) { seg = seg || 40; var P = [], I = []; rings.forEach(function (q) { for (var i = 0; i < seg; i++) { var a = i / seg * PI * 2; P.push(Math.cos(a) * q[2], q[1] + Math.sin(a) * q[3], q[0]); } }); for (var j = 0; j < rings.length - 1; j++) for (var i = 0; i < seg; i++) { var a = j * seg + i, b = j * seg + (i + 1) % seg, c = a + seg, d = b + seg; I.push(a, b, c, b, d, c); } var G = new THREE.BufferGeometry(); G.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); G.setIndex(I); G.computeVertexNormals(); var m = new THREE.Mesh(G, mat); m.material.side = THREE.DoubleSide; return m; }
        function smooth(keys, n) { var out = []; var cs = [0, 1, 2, 3].map(function (d) { return new THREE.CatmullRomCurve3(keys.map(function (k, i) { return V(i, k[d], 0); }), false, "catmullrom", 0.5); }); for (var i = 0; i <= n; i++) { var t = i / n; out.push(cs.map(function (c) { return c.getPoint(t).y; })); } return out; }
        var body = loft(smooth([[-0.125, 0.112, 0.004, 0.004], [-0.1, 0.116, 0.022, 0.018], [-0.055, 0.124, 0.038, 0.035], [0, 0.138, 0.046, 0.045], [0.04, 0.156, 0.043, 0.045], [0.066, 0.178, 0.033, 0.037], [0.078, 0.198, 0.025, 0.029], [0.085, 0.212, 0.018, 0.02]], 60), fm, 48); g.add(body);
        /* the keeled tail: long feathers in a V, each its own blade */
        for (var i = -3; i <= 3; i++) { var fs = new THREE.Shape(); fs.moveTo(-0.006, 0); fs.bezierCurveTo(-0.016, 0.09, -0.019, 0.16, -0.008, 0.215 - Math.abs(i) * 0.012); fs.quadraticCurveTo(0, 0.226 - Math.abs(i) * 0.012, 0.008, 0.215 - Math.abs(i) * 0.012); fs.bezierCurveTo(0.019, 0.16, 0.016, 0.09, 0.006, 0); var ft = new THREE.Mesh(new THREE.ExtrudeGeometry(fs, { depth: 0.0016, bevelEnabled: true, bevelSize: 0.0008, bevelThickness: 0.0008, bevelSegments: 2 }), fm); var h = new THREE.Group(); ft.rotation.x = -PI / 2; h.add(ft); h.position.set(i * 0.0035, 0.112 + Math.abs(i) * 0.003, -0.095); h.rotation.order = "YXZ"; h.rotation.y = -i * 0.05; h.rotation.x = -0.1; ft.rotation.y = i * 0.22; g.add(h); }
        /* folded wings: overlapping coverts and long primaries laid down each side */
        [1, -1].forEach(function (s) { for (var row = 0; row < 5; row++) for (var k = 0; k < 7; k++) { var L = 0.036 + row * 0.014 + (row === 4 ? 0.03 : 0), wv = new THREE.Shape(); wv.moveTo(0, 0); wv.bezierCurveTo(0.011, L * 0.3, 0.011, L * 0.8, 0, L); wv.bezierCurveTo(-0.011, L * 0.8, -0.011, L * 0.3, 0, 0); var fe = new THREE.Mesh(new THREE.ExtrudeGeometry(wv, { depth: 0.001, bevelEnabled: true, bevelSize: 0.0006, bevelThickness: 0.0006, bevelSegments: 1 }), fm); var z = 0.052 - row * 0.021 - k * 0.0035, t = k / 6, y = 0.176 - row * 0.008 - t * 0.05, hw = 0.0462 * Math.sqrt(Math.max(0.05, 1 - Math.pow((y - 0.142) / 0.052, 2))) * (1 - Math.max(0, -z - 0.01) * 4.2) + 0.0035 + row * 0.0004; var fy = V(-s * 0.1, -0.2 - t * 0.08, -1).normalize(), fz = V(s, 0.62 - t * 0.9, 0.12).normalize(), fx = new THREE.Vector3().crossVectors(fy, fz).normalize(); fz.crossVectors(fx, fy); fe.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(fx, fy, fz)); fe.position.set(s * hw, y, z); g.add(fe); } });
        /* head, beak, eye */
        var hd = new THREE.Group(); var sk = new THREE.Mesh(new THREE.SphereGeometry(0.0245, 40, 28), fm); sk.scale.set(0.86, 0.92, 1.18); hd.add(sk); var up = loft(smooth([[0.02, 0.003, 0.0105, 0.0085], [0.035, 0.002, 0.0075, 0.0066], [0.052, -0.001, 0.0042, 0.0042], [0.068, -0.007, 0.0008, 0.0012]], 20), dk, 24); up.rotation.x = -o.beakOpen * 0.35; hd.add(up); var lo = loft(smooth([[0.02, -0.007, 0.009, 0.004], [0.036, -0.008, 0.006, 0.0034], [0.052, -0.0095, 0.0032, 0.0022], [0.061, -0.011, 0.0008, 0.0008]], 20), dk, 24); lo.rotation.x = o.beakOpen; hd.add(lo);
        [1, -1].forEach(function (s) { var e = new THREE.Mesh(new THREE.SphereGeometry(0.0058, 28, 20), new THREE.MeshPhysicalMaterial({ color: 0xffe14a, emissive: 0xffc400, emissiveIntensity: 0.35, roughness: 0.08, clearcoat: 1 })); e.position.set(s * 0.0178, 0.0055, 0.0135); hd.add(e); var pu = new THREE.Mesh(new THREE.SphereGeometry(0.0031, 20, 14), new THREE.MeshPhysicalMaterial({ color: 0x0c0f2a, roughness: 0.05, clearcoat: 1 })); pu.position.set(s * 0.0217, 0.0057, 0.0148); hd.add(pu); });
        hd.position.set(0, 0.226, 0.093); hd.rotation.y = o.headYaw; g.add(hd);
        /* legs and toes */
        [1, -1].forEach(function (s) { var th = new THREE.Mesh(new THREE.CapsuleGeometry(0.012, 0.022, 8, 18), fm); th.position.set(s * 0.02, 0.1, 0.002); th.rotation.x = 0.35; g.add(th); g.add(TXT.tube([[s * 0.021, 0.094, 0.0], [s * 0.022, 0.06, -0.014], [s * 0.023, 0.006, 0.006]], 0.0032, dk, { segments: 26, radial: 10 })); [[-0.4, 0.034], [0, 0.04], [0.4, 0.034], [PI, 0.028]].forEach(function (q) { var dx = Math.sin(q[0]) * q[1], dz = Math.cos(q[0]) * q[1]; g.add(TXT.tube([[s * 0.023, 0.006, 0.006], [s * 0.023 + dx * 0.55, 0.0068, 0.006 + dz * 0.55], [s * 0.023 + dx, 0.0022, 0.006 + dz]], 0.0024, dk, { segments: 14, radial: 8 })); }); });
        g.userData.kit = "grackle"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* WALL CLOCK, 0.36 m, a plain dial with twelve bars and no numerals. Hands posed from { hour, minute }, a second hand in coral. Faces +z, centre at the origin. */
    K.define("wall_clock", {
      size: [0.36, 0.36, 0.06], options: ["hour", "minute"], note: "Office wall clock, hands posed by code, no numerals.",
      make: function (o) {
        o = Object.assign({ hour: 2, minute: 0 }, o || {}); var g = new THREE.Group(), i;
        var rim = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.016, 24, 90), M.navy); g.add(rim); var ba = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.03, 72), M.navy); ba.rotation.x = PI / 2; ba.position.z = -0.018; g.add(ba); var di = new THREE.Mesh(new THREE.CircleGeometry(0.162, 72), K.mat("rw-dial", { color: 0xfdfaf0, roughness: 0.5, emissive: 0xfdfaf0, emissiveIntensity: 0.12 })); di.position.z = -0.001; g.add(di);
        for (i = 0; i < 60; i++) { var a = i / 60 * PI * 2, big = i % 5 === 0, b = rb(big ? 0.009 : 0.003, big ? 0.028 : 0.01, 0.003, 0.001, M.navy, Math.sin(a) * (big ? 0.138 : 0.147), Math.cos(a) * (big ? 0.138 : 0.147), 0.002, g); b.rotation.z = -a; }
        function hand(L, w, ang, m, z) { var h = new THREE.Group(); rb(w, L, 0.004, 0.0018, m, 0, L / 2 - L * 0.12, 0, h); h.rotation.z = -ang; h.position.z = z; g.add(h); } hand(0.095, 0.012, (o.hour % 12 + o.minute / 60) / 12 * PI * 2, M.navy, 0.008); hand(0.135, 0.008, o.minute / 60 * PI * 2, M.navy, 0.013); hand(0.145, 0.003, 2.2, K.mat("rw-second", { color: N.CORAL, roughness: 0.4 }), 0.017);
        var pn = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.012, 20), M.chrome); pn.rotation.x = PI / 2; pn.position.z = 0.018; g.add(pn); var gl = new THREE.Mesh(new THREE.SphereGeometry(0.5, 48, 16, 0, PI * 2, 0, 0.33), new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.1, roughness: 0.02, clearcoat: 1 })); gl.rotation.x = PI / 2; gl.position.z = -0.448; gl.userData.noCast = true; gl.castShadow = false; gl.material.depthWrite = false; g.add(gl);
        g.userData.kit = "wall_clock"; g.userData.keepOrigin = true; shade(g); gl.castShadow = false; return g;
      }
    });

    /* LINEUP WALL: painted concrete block, `w` x `h` m, real courses with raked joints as geometry, and `steps` horizontal rules at `pitch` m from
     * the floor, each a raised white line. Front face at z 0, base at y 0. Options: w, h, pitch, steps, color, rule. userData.pitch. */
    K.define("lineup_wall", {
      size: [14, 4, 0.25], options: ["w", "h", "pitch", "steps", "color", "rule"], note: "Painted block wall with level height rules.",
      make: function (o) {
        o = Object.assign({ w: 14, h: 4, pitch: 0.6, steps: 6, color: 0x4d8fe0, rule: 0.035 }, o || {}); var g = new THREE.Group(), r = N.rng(12), bw = 0.397, bh = 0.194, j = 0.01, rows = Math.ceil(o.h / (bh + j)), cols = Math.ceil(o.w / (bw + j)) + 1, bm = K.mat("rw-block", { color: 0xffffff, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.5 }, true), im = new THREE.InstancedMesh(TXT.roundedBox(bw, bh, 0.12, 0.008, bm).geometry, bm, rows * cols), m = new THREE.Matrix4(), c = new THREE.Color(), n = 0;
        for (var y = 0; y < rows; y++) for (var x = 0; x < cols; x++) { m.makeTranslation(-o.w / 2 + (x + (y % 2 ? 0 : 0.5)) * (bw + j), (y + 0.5) * (bh + j), -0.06 + (r() - 0.5) * 0.003); im.setMatrixAt(n, m); c.setHex(o.color).offsetHSL((r() - 0.5) * 0.008, (r() - 0.5) * 0.05, (r() - 0.5) * 0.035); im.setColorAt(n, c); n++; } im.userData.txBevel = false; g.add(im);
        var bk = new THREE.Mesh(new THREE.BoxGeometry(o.w, rows * (bh + j), 0.1), K.mat("rw-joint", { color: new THREE.Color(o.color).multiplyScalar(0.62), roughness: 0.9 })); bk.position.set(0, rows * (bh + j) / 2, -0.066); g.add(bk);
        for (var s = 1; s <= o.steps; s++) { var l = rb(o.w, o.rule, 0.012, 0.004, K.mat("rw-rule", { color: N.PAINT, roughness: 0.5 }), 0, s * o.pitch, 0.004, g); l.name = "rule-" + s; }
        g.userData.kit = "lineup_wall"; g.userData.keepOrigin = true; g.userData.pitch = o.pitch; return shade(g);
      }
    });

    /* INDEX DRAWER: a steel card drawer pulled out, `count` upright 3 x 5 cards at one pitch behind a pressboard guide, along +z toward its front with a
     * chrome pull and an empty label frame. Life size, metres. Options: count, length (inner, m), pitch, color, card, groups ([{n, color}], front to back), jitter.
     * userData.cards is the count drawn. */
    K.define("index_drawer", {
      size: [0.155, 0.13, 0.4], options: ["count", "length", "pitch", "color", "card", "groups", "tab"], note: "Steel index card drawer with a counted block of cards.",
      make: function (o) {
        o = Object.assign({ count: 0, length: 0.36, pitch: 0.0031, color: N.ENAMEL, card: N.MANILA, groups: null }, o || {}); var g = new THREE.Group(), L = o.length, w = 0.142, h = 0.095, t = 0.0022, em = K.mat("rw-drawer", { color: o.color, roughness: 0.34, metalness: 0.15, clearcoat: 0.7 }, true), r = N.rng(5 + o.count);
        rb(w, t, L, 0.0008, em, 0, t / 2, 0, g); [1, -1].forEach(function (s) { rb(t, h * 0.82, L, 0.0008, em, s * w / 2, h * 0.41, 0, g); g.add(K.bar([s * w / 2, h * 0.82, -L / 2], [s * w / 2, h * 0.82, L / 2], 0.0028, em, 12)); }); rb(w, h * 0.82, t, 0.0008, em, 0, h * 0.41, -L / 2, g);
        rb(w + 0.016, h + 0.022, 0.012, 0.004, em, 0, (h + 0.022) / 2 - 0.004, L / 2 + 0.006, g); rb(0.074, 0.034, 0.003, 0.002, M.chrome, 0, 0.076, L / 2 + 0.0135, g); rb(0.064, 0.025, 0.002, 0.001, K.mat("rw-label", { color: 0xfdfaf0, roughness: 0.7 }), 0, 0.076, L / 2 + 0.0155, g); g.add(TXT.tube([[-0.028, 0.036, L / 2 + 0.012], [-0.022, 0.03, L / 2 + 0.03], [0, 0.028, L / 2 + 0.034], [0.022, 0.03, L / 2 + 0.03], [0.028, 0.036, L / 2 + 0.012]], 0.0036, M.chrome, { segments: 40, radial: 14 }));
        var bp = rb(0.13, 0.082, 0.0026, 0.001, K.mat("rw-pressboard", { color: 0x2f9a7a, roughness: 0.75 }), 0, 0.044, -L / 2 + 0.012, g); bp.rotation.x = -0.14;
        var groups = o.groups || (o.count ? [{ n: o.count, color: o.card }] : []), n = 0, z = L / 2 - 0.012; groups.forEach(function (q) { var cm = K.mat("rw-card-" + q.color, { color: q.color, roughness: 0.78 }); for (var i = 0; i < q.n; i++) { var c = rb(0.127, 0.0762, 0.0011, 0.0004, cm, (r() - 0.5) * 0.003, 0.0405 + r() * 0.0014, z, g); c.rotation.x = -0.09 - r() * 0.02; c.name = "card"; if (q.tab) { var tb = rb(0.03, 0.011, 0.0012, 0.0004, q.tab, -0.038 + (q.at || 0) * 0.038, 0.083, z - 0.004, g); tb.rotation.x = -0.09; tb.name = "card-tab"; } z -= o.pitch; n++; } });
        if (z < -L / 2 + 0.01) throw new Error("index_drawer: " + n + " cards do not fit in " + L + " m");
        g.userData.kit = "index_drawer"; g.userData.keepOrigin = true; g.userData.cards = n; return shade(g);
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
      ".lab.gold { color:#FFC145; }",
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
