/* deck/2026-12-30-earlysteam-bespoke.js, the SPINE for the December 30th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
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
  N.BUTTER = 0xffd36a; N.TURQUOISE = 0x1fa7a0; N.OXIDE = 0xc8452b; N.MARSH = 0x3f8f45; N.COBALT = 0x1f56c4; N.CREAM = 0xfbf0d2; N.BRASS = 0xd9a03a; N.CORAL = 0xff7a4d; N.VIOLET = 0x5a3fb0; N.ALUMINIUM = 0xc9d4e2; N.CONCRETE = 0xd9c9a8;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as a glowing material: ONLY for a warning raised before the alarm */
  N.accentMat = function () { if (!N._accent) { N._accent = new N.T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "es-accent"; } return N._accent; };
  /* a wood board: long wandering grain, pores and a few rings. CH.wood(THREE, color, [repeatX, repeatY], seed) returns { map, bump } */
  N.wood = function (THREE, color, rep, seed) {
    var c = new THREE.Color(color), r = N.rng(seed || 7), key = [];
    for (var i = 0; i < 260; i++) key.push([r(), r(), r(), r()]);
    function paint(g, w, h, bump) {
      g.fillStyle = bump ? "#9a9a9a" : "#" + c.getHexString(); g.fillRect(0, 0, w, h);
      key.forEach(function (k, i) {
        var y = k[0] * h, a = 6 + k[1] * 22, ph = k[2] * 6.28, lw = 0.8 + k[3] * (i % 9 === 0 ? 9 : 3), dk = k[3] > 0.32;
        g.strokeStyle = bump ? (dk ? "rgba(40,40,40,0.35)" : "rgba(230,230,230,0.25)") : (dk ? "rgba(62,18,34," + (0.1 + 0.2 * k[1]) + ")" : "rgba(255,214,150," + (0.08 + 0.16 * k[1]) + ")");
        g.lineWidth = lw; g.beginPath(); for (var x = 0; x <= w; x += 24) { var yy = y + Math.sin(x / w * 6.28 + ph) * a + Math.sin(x / w * 12.56 + ph * 2) * a * 0.3; if (x) g.lineTo(x, yy); else g.moveTo(x, yy); } g.stroke();
      });
    }
    var m = N.canvasTex(THREE, 2048, 1024, function (g, w, h) { paint(g, w, h, false); }, rep || [1, 1]), b = N.canvasTex(THREE, 2048, 1024, function (g, w, h) { paint(g, w, h, true); }, rep || [1, 1]); b.colorSpace = THREE.NoColorSpace;
    return { map: m, bump: b };
  };
  N.woodMat = function (THREE, color, rep, seed, o) { var t = N.wood(THREE, color, rep, seed); return new THREE.MeshPhysicalMaterial(Object.assign({ map: t.map, bumpMap: t.bump, bumpScale: 1.2, roughness: 0.42, clearcoat: 0.45, clearcoatRoughness: 0.28 }, o || {})); };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var PI = Math.PI;
    function shade(g) { g.traverse(function (m) { if (m.isMesh && m.castShadow !== null && !m.userData.noCast) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function V(x, y, z) { return new THREE.Vector3(x, y, z); }
    function phys(o) { return new THREE.MeshPhysicalMaterial(o); }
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
    function rb(w, h, d, r, m, x, y, z, p) { var b = TXT.roundedBox(w, h, d, Math.min(r, w / 2.05, h / 2.05, d / 2.05), m); b.position.set(x, y, z); if (p) p.add(b); return b; }
    function lathe(pts, m, seg, p) { var q = new THREE.Mesh(new THREE.LatheGeometry(pts.map(function (a) { return new THREE.Vector2(a[0], a[1]); }), seg || 72), m); if (p) p.add(q); return q; }
    function tube(pts, r, m, o, p) { var t = TXT.tube(pts, r, m, o || { segments: 80, radial: 16 }); if (p) p.add(t); return t; }
    N.rb = rb; N.lathe = lathe; N.tubeOf = tube;
    /* a helix along a polyline, for a coiled cord */
    N.coil = function (pts, R, turns, r, m) { var cv = new THREE.CatmullRomCurve3(pts.map(function (q) { return V(q[0], q[1], q[2]); })), n = turns * 14, out = []; for (var i = 0; i <= n; i++) { var t = i / n, c = cv.getPointAt(t), tan = cv.getTangentAt(t), up = Math.abs(tan.y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0), a = V(0, 0, 0).crossVectors(tan, up).normalize(), b = V(0, 0, 0).crossVectors(tan, a).normalize(), f = t * turns * PI * 2; out.push([c.x + (a.x * Math.cos(f) + b.x * Math.sin(f)) * R, c.y + (a.y * Math.cos(f) + b.y * Math.sin(f)) * R, c.z + (a.z * Math.cos(f) + b.z * Math.sin(f)) * R]); } return TXT.tube(out, r, m, { segments: n * 2, radial: 8 }); };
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
