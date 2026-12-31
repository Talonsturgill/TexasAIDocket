src=open('assets/js/deck/2026-12-29-readingroom-bespoke.js').read().split('\n')
L=lambda a,b:'\n'.join(src[a-1:b])
head='''/* deck/2026-12-30-earlysteam-bespoke.js, the SPINE for the December 30th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * TotalEnergies' Port Arthur refinery pilots an AI that warns coker operators before the alarm does (tx-2026-0458).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (win), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world), TXT.studio, TXT.interior or TXBENCH.relief), turns its own key
 * (CH.rig(..., { light })) and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE LIGHT: a clear morning key from the upper left at 38 degrees, so casts run to the lower right unless a frame turns it.
 *
 * THE ACCENT, N.ACCENT, signal pink, with its ONE meaning written in accent.json and copied word for word into every brief:
 * a warning raised before the alarm. Never a label, never the type, never anything else. CH.accentMat() is the material.
 *
 * THE MODELS. Metres, y up, front +z, origin on the ground, none to any maker's design, no logo, no letters:
 *   jacketed_pipe      a steam line in banded aluminium: pass points [[x,y,z],...], r, band (spacing), wrap [t0,t1] puts the accent sleeve on that arc share
 *   coke_drum          a tall jacketed vessel with cone, skirt and top flange; cut true opens the front half so you see the wall and the inside
 *   gate_valve         a flanged gate valve with bonnet, yoke, threaded stem and handwheel (wheel false leaves the wheel to you)
 *   flare_stack        a riser with ladder cage, platforms, guy wires and a windshield tip (the flame is the frame's to build at userData.tip)
 *   refinery_skyline   a far row of columns, tanks, stacks and pipe racks for a horizon, low detail on purpose
 *   score_lamps        a row of `of` round lamps in a brass bar with `right` of them lit warm white
 * Helpers: CH.rb rounded box, CH.lathe, CH.tubeOf, CH.wood, CH.canvasTex, CH.rng, CH.coil, CH.aim, CH.project, CH.ortho.
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("earlysteam.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "earlysteam", look: "v2", tone: "win", bespoke: true,
    light: { az: -48, el: 38 },
    sky: { preset: "v2win" },
    ground: "#f2c25e",
    material: "#fbf0d2",
    accent: "#FF2E88",
    grade: TXLOOK.grade("win")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261230; N.TONE = "win"; N.P = TXLOOK.palette("win"); N.INK = N.P.ink;
  N.ACCENT = 0xff2e88;        /* signal pink: a warning raised before the alarm, and nothing else */
  N.BUTTER = 0xffd36a; N.TURQUOISE = 0x1fa7a0; N.OXIDE = 0xc8452b; N.MARSH = 0x3f8f45; N.COBALT = 0x1f56c4; N.CREAM = 0xfbf0d2; N.BRASS = 0xd9a03a; N.CORAL = 0xff7a4d; N.VIOLET = 0x5a3fb0; N.ALUMINIUM = 0xc9d4e2; N.CONCRETE = 0xd9c9a8;'''
kit_pre='''  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var PI = Math.PI;
'''+L(99,101)+'''
    /* a stucco embossed aluminium sheet with a little dent and dust, for every jacket */
    function jacketTex(seed) { var r = N.rng(seed); var t = N.canvasTex(THREE, 512, 512, function (g, w, h) { g.fillStyle = "#909090"; g.fillRect(0, 0, w, h); for (var i = 0; i < 5200; i++) { var x = r() * w, y = r() * h, q = 1 + r() * 2.2; g.fillStyle = "rgba(" + (r() > 0.5 ? "225,225,225," : "50,50,50,") + (0.1 + r() * 0.22) + ")"; g.fillRect(x, y, q, q * 0.7); } for (i = 0; i < 9; i++) { var gx = r() * w, gy = r() * h, R = 24 + r() * 60, gr = g.createRadialGradient(gx, gy, 0, gx, gy, R); gr.addColorStop(0, "rgba(40,40,40,0.22)"); gr.addColorStop(1, "rgba(40,40,40,0)"); g.fillStyle = gr; g.fillRect(gx - R, gy - R, R * 2, R * 2); } }, [3, 3]); t.colorSpace = THREE.NoColorSpace; return t; }
    var jt = jacketTex(11);
    var M = N.M = {
      jacket: phys({ color: N.ALUMINIUM, metalness: 0.72, roughness: 0.36, bumpMap: jt, bumpScale: 0.6 }),
      strap: K.mat("es-strap", { color: 0xe9f0f8, metalness: 0.95, roughness: 0.18 }),
      steel: K.mat("es-steel", { color: 0xd6dbe6, metalness: 0.9, roughness: 0.24 }),
      cutEdge: K.mat("es-cut", { color: 0xffb15e, metalness: 0.4, roughness: 0.35 }),
      inner: phys({ color: 0xc66a44, metalness: 0.35, roughness: 0.6, side: THREE.DoubleSide, bumpMap: jt, bumpScale: 1.2 }),
      oxide: phys({ color: N.OXIDE, roughness: 0.42, clearcoat: 0.4, clearcoatRoughness: 0.35, bumpMap: jt, bumpScale: 0.5 }),
      iron: phys({ color: 0x5d6f86, metalness: 0.55, roughness: 0.55, bumpMap: jt, bumpScale: 1.4 }),
      brass: K.mat("es-brass", { color: N.BRASS, metalness: 0.95, roughness: 0.24 }),
      yellow: K.mat("es-yellow", { color: 0xffc21f, roughness: 0.4, clearcoat: 0.4 }, true),
      concrete: K.mat("es-concrete", { color: N.CONCRETE, roughness: 0.85 }),
      turquoise: K.mat("es-turquoise", { color: N.TURQUOISE, roughness: 0.3, clearcoat: 0.7, clearcoatRoughness: 0.15 }, true),
      cream: K.mat("es-cream", { color: N.CREAM, roughness: 0.6 }),
      lampOn: new THREE.MeshStandardMaterial({ color: 0xfff0c8, emissive: 0xffdf9a, emissiveIntensity: 2.2, roughness: 0.2 }),
      lampOff: phys({ color: 0x4a5a78, roughness: 0.15, clearcoat: 1 })
    };
'''+L(116,121)+'''
    function ring(R, r, m, p, y) { var t = new THREE.Mesh(new THREE.TorusGeometry(R, r, 14, 72), m); t.rotation.x = PI / 2; t.position.y = y || 0; if (p) p.add(t); return t; }
    /* a flat band wrapped round a curve at arc share t */
    function bandAt(cv, t, R, w, m, p) { var b = new THREE.Mesh(new THREE.CylinderGeometry(R, R, w, 48, 1), m), c = cv.getPointAt(t), d = cv.getTangentAt(t); b.position.copy(c); b.quaternion.setFromUnitVectors(V(0, 1, 0), d); if (p) p.add(b); return b; }
    N.bandAt = bandAt;
    /* a rounded polyline as a curve: straight runs with swept elbows of radius bend */
    N.pipeCurve = function (pts, bend) {
      var P = pts.map(function (q) { return V(q[0], q[1], q[2]); }), c = new THREE.CurvePath(), a = P[0];
      for (var i = 1; i < P.length; i++) {
        if (i === P.length - 1) { c.add(new THREE.LineCurve3(a, P[i])); break; }
        var u = P[i - 1].clone().sub(P[i]), w = P[i + 1].clone().sub(P[i]), k = Math.min(bend, u.length() * 0.48, w.length() * 0.48), s = P[i].clone().add(u.normalize().multiplyScalar(k)), e = P[i].clone().add(w.normalize().multiplyScalar(k));
        c.add(new THREE.LineCurve3(a, s)); c.add(new THREE.QuadraticBezierCurve3(s, P[i].clone(), e)); a = e;
      }
      c.getTangentAt = c.getTangentAt || THREE.Curve.prototype.getTangentAt; return c;
    };
    K.define("jacketed_pipe", {
      size: [6, 0.6, 0.6], options: "points, r, bend, band, wrap, seed", note: "An insulated steam line in a banded aluminium jacket. points [[x,y,z],...] along its centre, r outer radius m, bend elbow radius, band strap spacing m, wrap [t0,t1] an accent sleeve over that share of its length.",
      make: function (o) {
        o = Object.assign({ points: [[-3, 0.6, 0], [3, 0.6, 0]], r: 0.3, bend: 0.9, band: 0.9, wrap: null, segments: 0 }, o || {}); var g = new THREE.Group(), cv = N.pipeCurve(o.points, o.bend), len = cv.getLength(), seg = o.segments || Math.max(60, Math.round(len / o.r * 6));
        g.add(new THREE.Mesh(new THREE.TubeGeometry(cv, Math.min(seg, 1600), o.r, 40, false), M.jacket)); var n = Math.floor(len / o.band);
        for (var i = 0; i <= n; i++) { var t = Math.min(1, i * o.band / len); bandAt(cv, t, o.r * 1.022, o.r * 0.09, M.strap, g); if (i % 2 === 0) bandAt(cv, Math.min(1, t + 0.12 * o.band / len), o.r * 1.012, o.r * 0.24, M.jacket, g); }
        if (o.wrap) { var A = [], q = 160; for (i = 0; i <= q; i++) A.push(cv.getPointAt(o.wrap[0] + (o.wrap[1] - o.wrap[0]) * i / q)); var sm = new THREE.MeshPhysicalMaterial({ color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: 0.35, roughness: 0.55 }), sl = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(A), 600, o.r * 1.16, 40, false), sm); sl.name = "accent-sleeve"; g.add(sl); [o.wrap[0], o.wrap[1]].forEach(function (t) { bandAt(cv, t, o.r * 1.17, o.r * 0.12, sm, g); }); }
        g.userData.curve = cv; g.userData.length = len; g.userData.keepOrigin = true; g.userData.kit = "jacketed_pipe"; return shade(g);
      }
    });
    K.define("coke_drum", {
      size: [9.2, 34, 9.2], options: "h, d, cut, band", note: "A delayed coking drum, generic: skirt, bottom cone and flange, cylindrical shell, domed head with a top flange, banded jacket. cut true removes the front so the wall edge and the inside show. userData.inside = {r, y0, y1} for the fill.",
      make: function (o) {
        o = Object.assign({ h: 34, d: 8.8, cut: false, band: 1.2 }, o || {}); var g = new THREE.Group(), R = o.d / 2, y0 = o.h * 0.2, y1 = o.h * 0.86, w = R * 0.075, a0 = o.cut ? PI * 0.36 : 0, al = o.cut ? PI * 2 - PI * 0.72 : PI * 2;
        function sh(r, side, m) { var pts = [[R * 0.2, y0 * 0.42], [R * 0.24, y0 * 0.5], [R * 0.985, y0 * 1.02], [R, y0 * 1.1], [R, y1]], i; for (i = 1; i <= 14; i++) { var t = i / 14 * PI / 2; pts.push([Math.max(R * 0.2, R * Math.cos(t)), y1 + R * 0.55 * Math.sin(t)]); } var q = pts.map(function (p) { return new THREE.Vector2(Math.max(0.05, p[0] - side), p[1]); }); var s = new THREE.Mesh(new THREE.LatheGeometry(q, 128, a0, al), m); g.add(s); return q; }
        var oq = sh(R, 0, M.jacket), iq = sh(R, w, M.inner); M.jacket.side = THREE.DoubleSide;
        if (o.cut) [a0, a0 + al].forEach(function (a) { var s = new THREE.Shape(); oq.forEach(function (p, i) { if (i) s.lineTo(p.x, p.y); else s.moveTo(p.x, p.y); }); iq.slice().reverse().forEach(function (p) { s.lineTo(p.x, p.y); }); var f = new THREE.Mesh(new THREE.ShapeGeometry(s), M.cutEdge); f.material.side = THREE.DoubleSide; f.rotation.y = a - PI / 2; g.add(f); });
        for (var y = y0 * 1.15; y < y1; y += o.band) { var b = new THREE.Mesh(new THREE.TorusGeometry(R * 1.004, R * 0.012, 8, 128, al), M.strap); b.rotation.order = "YXZ"; b.rotation.x = PI / 2; b.position.y = y; b.rotation.y = 0; b.rotation.z = 0; var hold = new THREE.Group(); b.rotation.set(-PI / 2, 0, 0); hold.add(b); hold.rotation.y = -PI / 2 + a0; g.add(hold); }
        var top = y1 + R * 0.55; lathe([[R * 0.2, top - 0.2], [R * 0.2, top + R * 0.2], [R * 0.32, top + R * 0.2], [R * 0.32, top + R * 0.3], [0.001, top + R * 0.3]], M.steel, 64, g); lathe([[0.001, y0 * 0.3], [R * 0.34, y0 * 0.3], [R * 0.34, y0 * 0.42], [R * 0.2, y0 * 0.42]], M.steel, 64, g);
        for (var i = 0; i < 8; i++) { var a = PI / 8 + i * PI / 4, lg = rb(R * 0.13, y0 * 1.05, R * 0.13, 0.05, M.oxide, Math.cos(a) * R * 0.94, y0 * 0.52, Math.sin(a) * R * 0.94, g); lg.rotation.y = -a; }
        ring(R * 0.97, R * 0.05, M.oxide, g, y0 * 1.02);
        g.userData.inside = { r: R - w, y0: y0, y1: y1, cone: y0 * 0.5, cutHalf: o.cut ? PI * 0.36 : 0 }; g.userData.keepOrigin = true; g.userData.kit = "coke_drum"; return shade(g);
      }
    });
    K.define("gate_valve", {
      size: [0.9, 1.35, 0.6], options: "wheel, wheelColor, open", note: "A flanged gate valve on a stub of line along x, centre of line at y 0.3: body, bolted bonnet, yoke arms, a threaded brass stem and a spoked handwheel facing +y. wheel false leaves it off. userData.wheel, userData.stemTop.",
      make: function (o) {
        o = Object.assign({ wheel: true, wheelColor: N.OXIDE, open: 0.6 }, o || {}); var g = new THREE.Group(), y = 0.3, i, a;
        var ln = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.9, 64), M.iron); ln.rotation.z = PI / 2; ln.position.y = y; g.add(ln);
        [-0.27, -0.33, 0.27, 0.33].forEach(function (x) { var f = new THREE.Mesh(new THREE.CylinderGeometry(0.235, 0.235, 0.05, 72), M.iron); f.rotation.z = PI / 2; f.position.set(x, y, 0); g.add(f); });
        [-0.3, 0.3].forEach(function (x) { for (i = 0; i < 12; i++) { a = i / 12 * PI * 2; var b = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.19, 6), M.steel); b.rotation.z = PI / 2; b.position.set(x, y + Math.cos(a) * 0.192, Math.sin(a) * 0.192); g.add(b); } });
        var bd = lathe([[0.001, 0.06], [0.12, 0.07], [0.19, 0.14], [0.215, 0.3], [0.195, 0.44], [0.15, 0.52], [0.15, 0.56], [0.23, 0.565], [0.23, 0.61], [0.15, 0.615], [0.12, 0.68], [0.075, 0.73], [0.001, 0.73]], M.iron, 72, g); bd.scale.z = 0.86;
        for (i = 0; i < 10; i++) { a = i / 10 * PI * 2; var n = new THREE.Mesh(new THREE.CylinderGeometry(0.017, 0.017, 0.1, 6), M.steel); n.position.set(Math.cos(a) * 0.195, 0.588, Math.sin(a) * 0.168); g.add(n); }
        [-1, 1].forEach(function (s) { tube([[s * 0.08, 0.68, 0], [s * 0.13, 0.78, 0], [s * 0.12, 0.92, 0], [s * 0.05, 1.0, 0]], 0.022, M.iron, null, g); }); lathe([[0.02, 0.97], [0.07, 0.97], [0.075, 1.03], [0.02, 1.03]], M.iron, 48, g);
        var top = 1.12 + 0.14 * o.open, st = new THREE.Mesh(new THREE.CylinderGeometry(0.019, 0.019, top - 0.7, 24), M.brass); st.position.y = (top + 0.7) / 2; g.add(st); for (y = 0.74; y < top; y += 0.011) ring(0.0195, 0.0036, M.brass, g, y);
        if (o.wheel) { var wm = phys({ color: o.wheelColor, roughness: 0.32, clearcoat: 0.6, clearcoatRoughness: 0.2, bumpMap: jt, bumpScale: 0.6 }), W = new THREE.Group(); W.position.y = 1.055; ring(0.3, 0.021, wm, W); lathe([[0.02, -0.03], [0.055, -0.03], [0.055, 0.03], [0.02, 0.03]], wm, 48, W); for (i = 0; i < 5; i++) { a = i / 5 * PI * 2; tube([[Math.cos(a) * 0.045, 0, Math.sin(a) * 0.045], [Math.cos(a) * 0.17, 0.02, Math.sin(a) * 0.17], [Math.cos(a) * 0.295, 0, Math.sin(a) * 0.295]], 0.014, wm, null, W); } g.add(W); g.userData.wheel = W; }
        g.userData.stemTop = top; g.userData.keepOrigin = true; g.userData.kit = "gate_valve"; return shade(g);
      }
    });
    K.define("flare_stack", {
      size: [5, 60, 5], options: "h, guys", note: "An elevated flare: tapered base, riser, caged ladder, two platforms with rails, guy wires, a steam ring and windshield tip. userData.tip = [x,y,z] where the frame builds its flame.",
      make: function (o) {
        o = Object.assign({ h: 60, r: 0.6, guys: true }, o || {}); var g = new THREE.Group(), h = o.h, r = o.r, i, k, y; lathe([[r * 2, 0], [r * 1.9, 0.5], [r, h * 0.12], [r, h * 0.94], [r * 1.35, h * 0.95], [r * 1.35, h * 0.99], [r * 1.15, h]], M.cream, 48, g);
        for (y = h * 0.16; y < h * 0.9; y += h * 0.09) lathe([[r, y], [r * 1.14, y], [r * 1.14, y + 0.18], [r, y + 0.18]], M.strap, 48, g);
        for (i = 0; i < 5; i++) if (i % 2 === 0) lathe([[r * 1.01, h * (0.64 + i * 0.05)], [r * 1.01, h * (0.69 + i * 0.05)]], M.oxide, 48, g);
        [-0.22, 0.22].forEach(function (x) { rb(0.05, h * 0.9, 0.05, 0.01, M.yellow, x, h * 0.46, r + 0.25, g); }); var rg = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.02, 0.02, 0.44, 8), M.yellow, Math.floor(h * 0.9 / 0.32)), m4 = new THREE.Matrix4(); for (k = 0; k < rg.count; k++) { m4.makeRotationZ(PI / 2); m4.setPosition(0, 0.4 + k * 0.32, r + 0.25); rg.setMatrixAt(k, m4); } g.add(rg);
        for (y = 3; y < h * 0.9; y += 1.3) { var c = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.022, 6, 24, PI * 1.3), M.yellow); c.rotation.x = PI / 2; c.rotation.z = -PI * 0.15; c.position.set(0, y, r + 0.45); g.add(c); }
        [0.5, 0.91].forEach(function (s) { lathe([[r, h * s], [r * 3, h * s], [r * 3, h * s + 0.12], [r, h * s + 0.12]], M.steel, 48, g); ring(r * 3, 0.04, M.yellow, g, h * s + 1.1); ring(r * 3, 0.03, M.yellow, g, h * s + 0.6); for (var q = 0; q < 12; q++) rb(0.05, 1.1, 0.05, 0.01, M.yellow, Math.cos(q / 12 * PI * 2) * r * 3, h * s + 0.55, Math.sin(q / 12 * PI * 2) * r * 3, g); });
        ring(r * 1.6, 0.09, M.steel, g, h * 0.985); for (i = 0; i < 12; i++) { var a = i / 12 * PI * 2; tube([[Math.cos(a) * r * 1.6, h * 0.985, Math.sin(a) * r * 1.6], [Math.cos(a) * r * 1.3, h * 1.012, Math.sin(a) * r * 1.3]], 0.04, M.steel, null, g); }
        if (o.guys) for (i = 0; i < 3; i++) { var b = PI / 6 + i * PI * 2 / 3; [0.55, 0.88].forEach(function (s) { tube([[Math.cos(b) * r, h * s, Math.sin(b) * r], [Math.cos(b) * h * 0.42, 0, Math.sin(b) * h * 0.42]], 0.035, M.steel, { segments: 2, radial: 6 }, g); }); }
        g.userData.tip = [0, h, 0]; g.userData.keepOrigin = true; g.userData.kit = "flare_stack"; return shade(g);
      }
    });
    K.define("refinery_skyline", {
      size: [420, 62, 60], options: "w, seed", note: "A far horizon of columns, drums, tanks, stacks and racks, low detail on purpose. Keep it beyond 250 m and let the haze take it.",
      make: function (o) {
        o = Object.assign({ w: 420, seed: 5 }, o || {}); var g = new THREE.Group(), r = N.rng(o.seed * 97 + 3), x = -o.w / 2, C = [M.cream, M.jacket, M.turquoise, M.concrete];
        while (x < o.w / 2) { var k = r(), z = (r() - 0.5) * 50, m = C[Math.floor(r() * 4)], h; if (k < 0.45) { h = 16 + r() * 44; var R = 1.4 + r() * 2.6; lathe([[R, 0], [R, h * 0.94], [R * 0.7, h * 0.98], [0.01, h]], m, 24).position.set(x, 0, z); var c = lathe([[R, 0], [R, h * 0.94], [R * 0.7, h * 0.98], [0.01, h]], m, 24, g); c.position.set(x, 0, z); for (var y = 6; y < h; y += 7) lathe([[R, y], [R * 1.5, y], [R * 1.5, y + 0.3], [R, y + 0.3]], M.steel, 20, g).position.set(x, 0, z); x += R * 2 + 3 + r() * 9; } else if (k < 0.7) { var T = 9 + r() * 9; h = 9 + r() * 6; lathe([[T, 0], [T, h], [0.01, h * 1.1]], M.cream, 48, g).position.set(x + T, 0, z); x += T * 2 + 4; } else if (k < 0.85) { rb(16, 1, 6, 0.2, M.oxide, x + 8, 9, z, g); rb(16, 1, 6, 0.2, M.oxide, x + 8, 15, z, g); for (var q = 0; q < 4; q++) rb(0.6, 16, 0.6, 0.1, M.oxide, x + 0.5 + q * 5, 8, z, g); x += 22; } else { h = 40 + r() * 22; lathe([[1.6, 0], [1, h]], M.concrete, 20, g).position.set(x, 0, z); x += 10; } }
        g.userData.keepOrigin = true; g.userData.kit = "refinery_skyline"; return shade(g);
      }
    });
    K.define("score_lamps", {
      size: [1, 0.3, 0.16], options: "right, of, w", note: "A row of `of` round glass lamps in a brass bar, `right` of them lit warm white from the left. The bar is w metres wide, centred, its foot at y 0.",
      make: function (o) {
        o = Object.assign({ right: 0, of: 1, w: 1 }, o || {}); var g = new THREE.Group(), s = o.w / o.of, h = s * 1.15; rb(o.w, h, s * 0.34, s * 0.2, M.brass, 0, h / 2, 0, g); rb(o.w - s * 0.16, h - s * 0.16, s * 0.1, s * 0.14, M.turquoise, 0, h / 2, s * 0.15, g);
        for (var i = 0; i < o.of; i++) { var x = -o.w / 2 + s * (i + 0.5), on = i < o.right, t = new THREE.Mesh(new THREE.TorusGeometry(s * 0.36, s * 0.05, 16, 64), M.brass); t.position.set(x, h / 2, s * 0.2); g.add(t); var b = new THREE.Mesh(new THREE.SphereGeometry(s * 0.34, 48, 32), on ? M.lampOn : M.lampOff); b.scale.z = 0.55; b.position.set(x, h / 2, s * 0.18); b.name = on ? "lamp-lit" : "lamp-dark"; b.userData.noCast = true; g.add(b); }
        g.userData.keepOrigin = true; g.userData.kit = "score_lamps"; return shade(g);
      }
    });
  };'''
out='\n'.join([head,L(42,48),"  /* the accent as a glowing material: ONLY for a warning raised before the alarm */",L(50,66).replace('rr-accent','es-accent'),kit_pre,L(247,472)])
open('assets/js/deck/2026-12-30-earlysteam-bespoke.js','w').write(out+('' if out.endswith('\n') else '\n'))
