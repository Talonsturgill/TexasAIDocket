/* deck/2026-12-29-readingroom-bespoke.js, the SPINE for the December 29th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * UT Austin's ClearDay grew out of the reading tools doctoral student Jaxsen Day built for himself (tx-2026-0455).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (people), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world), TXT.studio, TXT.interior or TXBENCH.relief), turns its own key
 * (CH.rig(..., { light })) and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT, signal aqua, with its ONE meaning written in accent.json and copied word for word into every brief:
 * a page built for a screen reader to read. Never a label, never the type, never anything else.
 *
 * THE MODELS. Metres, y up, front +z, origin on the ground, none to any maker's design, no logo, no likeness, no letters:
 *   research_page     one letter page, portrait, standing in the xy plane (face +z), curled, its text as abstract bars.
 *                     layout two | scramble | half | html | easy | keep; edge true gives the accent rim; glow lights it from within
 *   enlarged_sheet    one huge sheet of heavy bars lying on a top and pouring over its front edge to the floor
 *   oversized_desk    a school reading desk twice the usual size, putty laminate, bent steel tube
 *   brick_laptop      a thick old laptop, charcoal ABS, fat hinge, worn corners
 *   headphones        padded over ear headphones on a sprung steel band with a coiled cord
 *   rubber_stamp      a turned handle, a block and a wet die
 *   smartphone        a phone with a screen texture you pass in
 *   bankers_lamp      emerald cased glass on a brass stem with a pull chain
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("readingroom.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "readingroom", look: "v2", tone: "people", bespoke: true,
    light: { az: -52, el: 24 },
    sky: { preset: "v2people" },
    ground: "#e8925a",
    material: "#f1dfbc",
    accent: "#19E3C2",
    grade: TXLOOK.grade("people")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261229; N.TONE = "people"; N.P = TXLOOK.palette("people"); N.INK = N.P.ink;
  N.ACCENT = 0x19e3c2;        /* signal aqua: a page built for a screen reader to read, and nothing else */
  N.PAPER = 0xfbf1dc; N.INKBAR = 0x4a2a5e; N.PECAN = 0xa5602f; N.OAK = 0xd08c45; N.LIMESTONE = 0xf1dfbc; N.CHALK = 0x1f6b52; N.TERRACOTTA = 0xd9583a; N.PLUM = 0x5b2a86; N.BRASS = 0xd9a03a; N.TEAL = 0x16808c; N.CORAL = 0xff6b57; N.MUSTARD = 0xf0b429; N.EMERALD = 0x0b6e2c; N.CHARCOAL = 0x4b4660; N.PUTTY = 0xe9cfa4;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as a glowing material: ONLY for a page built for a screen reader */
  N.accentMat = function () { if (!N._accent) { N._accent = new N.T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "rr-accent"; } return N._accent; };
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
  /* THE BARS OF A PAGE, in page units 0..1 (x right, y down), as [x, y, w, h, kind]. kind text | head | fig | rule. The one source of every page's layout,
   * so a relief, a texture and a wire can share it. */
  N.pageBars = function (layout, seed) {
    var r = N.rng(seed || 3), B = [], i, y;
    function col(x, w, y0, y1, step, h, ragged) { for (var q = y0, n = 0; q < y1 - h; q += step, n++) B.push([x + (ragged ? r() * 0.05 : 0), q, w * (n % 7 === 6 ? 0.45 + r() * 0.3 : 0.93 + r() * 0.07) - (ragged ? 0.05 : 0), h, "text"]); }
    if (layout === "html") { B.push([0.12, 0.09, 0.6, 0.042, "head"]); col(0.12, 0.76, 0.17, 0.36, 0.034, 0.015); B.push([0.12, 0.4, 0.42, 0.03, "head"]); col(0.12, 0.76, 0.46, 0.62, 0.034, 0.015); B.push([0.12, 0.65, 0.76, 0.15, "fig"]); col(0.12, 0.76, 0.83, 0.93, 0.034, 0.015); return B; }
    if (layout === "easy") { B.push([0.13, 0.1, 0.74, 0.06, "head"]); for (i = 0, y = 0.23; i < 8; i++, y += 0.085) B.push([0.13, y, i % 4 === 3 ? 0.42 : 0.72 - r() * 0.05, 0.034, "text"]); return B; }
    /* two column pages: two, keep, scramble, half */
    B.push([0.1, 0.07, 0.8, 0.036, "head"]); B.push([0.28, 0.122, 0.44, 0.014, "text"]);
    var rag = layout === "scramble";
    col(0.09, 0.38, 0.17, 0.95, 0.0262, 0.0125, rag); col(0.53, 0.38, 0.17, layout === "scramble" ? 0.95 : 0.52, 0.0262, 0.0125, rag);
    if (!rag) { B.push([0.53, 0.54, 0.38, 0.19, "fig"]); col(0.53, 0.38, 0.76, 0.95, 0.0262, 0.0125, layout === "half"); }
    return B;
  };
  N.pageTex = function (THREE, o) {
    o = Object.assign({ layout: "two", seed: 3, paper: "#fbf1dc", ink: "#4a2a5e", head: "#2b1745", fig: ["#d9583a", "#16808c", "#f0b429"] }, o || {});
    var key = JSON.stringify(o); N._pt = N._pt || {}; if (N._pt[key]) return N._pt[key];
    return (N._pt[key] = N.canvasTex(THREE, 1024, 1325, function (g, w, h) {
      var r = N.rng(o.seed * 31 + 5); g.fillStyle = o.paper; g.fillRect(0, 0, w, h);
      for (var i = 0; i < 900; i++) { g.fillStyle = r() > 0.5 ? "rgba(255,255,255,0.35)" : "rgba(150,96,60,0.07)"; g.fillRect(r() * w, r() * h, 1 + r() * 26, 1.2); }
      N.pageBars(o.layout, o.seed).forEach(function (b, n) {
        var x = b[0] * w, y = b[1] * h, bw = b[2] * w, bh = b[3] * h; g.save();
        if (o.layout === "scramble") { g.translate(x + bw / 2, y); g.rotate((r() - 0.5) * 0.09); g.translate(-x - bw / 2, -y); g.translate((r() - 0.5) * 46, (r() - 0.5) * 10); }
        if (b[4] === "fig") { g.fillStyle = "#efe0c0"; g.beginPath(); g.roundRect(x, y, bw, bh, 12); g.fill(); for (var k = 0; k < 5; k++) { g.fillStyle = o.fig[k % 3]; var fh = bh * (0.25 + 0.6 * r()); g.fillRect(x + bw * (0.08 + k * 0.175), y + bh * 0.92 - fh, bw * 0.12, fh); } }
        else { g.fillStyle = b[4] === "head" ? o.head : o.ink; var p = x, e = x + bw; /* words, so a line reads as a line of text */ if (b[4] === "head" || o.layout === "easy") { g.beginPath(); g.roundRect(x, y, bw, bh, bh / 2); g.fill(); } else while (p < e - 6) { var q = Math.min(e - p, 18 + r() * 74); g.beginPath(); g.roundRect(p, y, q, bh, bh / 2.4); g.fill(); p += q + 11; } }
        g.restore();
      });
    }));
  };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var PI = Math.PI;
    function shade(g) { g.traverse(function (m) { if (m.isMesh && m.castShadow !== null && !m.userData.noCast) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function V(x, y, z) { return new THREE.Vector3(x, y, z); }
    function phys(o) { return new THREE.MeshPhysicalMaterial(o); }
    var M = N.M = {
      steel: K.mat("rr-steel", { color: 0xd6dbe6, metalness: 0.9, roughness: 0.24 }),
      brass: K.mat("rr-brass", { color: N.BRASS, metalness: 0.95, roughness: 0.24 }),
      brassOld: K.mat("rr-brass-old", { color: 0xb87a32, metalness: 0.9, roughness: 0.4 }),
      putty: K.mat("rr-putty", { color: N.PUTTY, roughness: 0.38, clearcoat: 0.5, clearcoatRoughness: 0.3 }, true),
      edge: K.mat("rr-edge", { color: 0x5a2f4e, roughness: 0.5 }),
      abs: K.mat("rr-abs", { color: N.CHARCOAL, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.5 }, true),
      absWorn: K.mat("rr-abs-worn", { color: 0x8d84a3, roughness: 0.35 }),
      keycap: K.mat("rr-key", { color: 0x37324c, roughness: 0.6 }),
      leather: K.mat("rr-leather", { color: 0x7c2f3a, roughness: 0.48, clearcoat: 0.35, clearcoatRoughness: 0.4 }, true),
      cord: K.mat("rr-cord", { color: 0xe9622f, roughness: 0.6 }),
      rubber: K.mat("rr-rubber", { color: 0x3a2c52, roughness: 0.8 }),
      glass: K.mat("rr-glass", { color: 0x201838, roughness: 0.06, clearcoat: 1, clearcoatRoughness: 0.03 }, true)
    };
    function rb(w, h, d, r, m, x, y, z, p) { var b = TXT.roundedBox(w, h, d, Math.min(r, w / 2.05, h / 2.05, d / 2.05), m); b.position.set(x, y, z); if (p) p.add(b); return b; }
    function lathe(pts, m, seg, p) { var q = new THREE.Mesh(new THREE.LatheGeometry(pts.map(function (a) { return new THREE.Vector2(a[0], a[1]); }), seg || 72), m); if (p) p.add(q); return q; }
    function tube(pts, r, m, o, p) { var t = TXT.tube(pts, r, m, o || { segments: 80, radial: 16 }); if (p) p.add(t); return t; }
    N.rb = rb; N.lathe = lathe; N.tubeOf = tube;
    /* a helix along a polyline, for a coiled cord */
    N.coil = function (pts, R, turns, r, m) { var cv = new THREE.CatmullRomCurve3(pts.map(function (q) { return V(q[0], q[1], q[2]); })), n = turns * 14, out = []; for (var i = 0; i <= n; i++) { var t = i / n, c = cv.getPointAt(t), tan = cv.getTangentAt(t), up = Math.abs(tan.y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0), a = V(0, 0, 0).crossVectors(tan, up).normalize(), b = V(0, 0, 0).crossVectors(tan, a).normalize(), f = t * turns * PI * 2; out.push([c.x + (a.x * Math.cos(f) + b.x * Math.sin(f)) * R, c.y + (a.y * Math.cos(f) + b.y * Math.sin(f)) * R, c.z + (a.z * Math.cos(f) + b.z * Math.sin(f)) * R]); } return TXT.tube(out, r, m, { segments: n * 2, radial: 8 }); };

    /* RESEARCH PAGE, 0.216 x 0.279 m times `scale`, standing in the xy plane with its foot at y 0 and its face to +z. Lay it down with rotation.x -PI/2.
     * layout, seed, curl (metres of bow toward +z at the bottom corners), glow (0..1 emissive from its own texture), edge (accent rim), thick. */
    K.define("research_page", {
      size: [0.216, 0.279, 0.004], options: ["layout", "seed", "scale", "curl", "glow", "edge", "paper", "ink", "tint", "sag"], note: "One research page with abstract text bars, flat or curled.",
      make: function (o) {
        o = Object.assign({ layout: "two", seed: 3, scale: 1, curl: 0, glow: 0, edge: false, paper: "#fbf1dc", ink: "#4a2a5e", sag: 0 }, o || {}); var g = new THREE.Group(), w = 0.216 * o.scale, h = 0.279 * o.scale, th = 0.0009 * Math.sqrt(o.scale), nx = 28, ny = 36;
        var tex = N.pageTex(THREE, { layout: o.layout, seed: o.seed, paper: o.paper, ink: o.ink }), rr = N.rng(o.seed * 7 + 1), sk = (rr() - 0.5) * 1.4;
        function bend(x, y) { var u = x / w, v = 1 - y / h; return o.curl * v * v * (0.55 + 0.9 * Math.abs(u + sk * 0.2) * (1 + sk * u)) - o.sag * Math.sin(v * PI) * 0.5; }
        N.pageBend = bend;
        var geo = new THREE.PlaneGeometry(w, h, nx, ny); geo.translate(0, h / 2, 0); var P = geo.attributes.position; for (var i = 0; i < P.count; i++) P.setZ(i, bend(P.getX(i), P.getY(i)) + th / 2); geo.computeVertexNormals();
        var fm = phys({ map: tex, roughness: 0.78, side: THREE.DoubleSide, color: o.tint || 0xffffff }); if (o.glow) { fm.emissive = new THREE.Color(o.edge ? N.ACCENT : 0xffffff); fm.emissiveMap = tex; fm.emissiveIntensity = o.glow; }
        var f = new THREE.Mesh(geo, fm); f.name = "page-face"; f.userData.txBevel = false; f.userData.txSurface = false; g.add(f);
        if (o.edge) { var pts = [], m = 0.0012 * o.scale, k; [[-1, 0, 0, 1], [0, 1, -1, 1], [1, 1, 1, -1], [0, 0, 1, -1]]; for (k = 0; k <= 20; k++) pts.push([-w / 2, h * k / 20]); for (k = 1; k <= 14; k++) pts.push([-w / 2 + w * k / 14, h]); for (k = 1; k <= 20; k++) pts.push([w / 2, h - h * k / 20]); for (k = 1; k <= 14; k++) pts.push([w / 2 - w * k / 14, 0]);
          var t = TXT.tube(pts.map(function (q) { return [q[0], q[1], bend(q[0], q[1]) + th / 2]; }), 0.0024 * o.scale, N.accentMat(), { segments: 300, radial: 10 }); t.name = "accent-edge"; t.userData.noCast = true; t.userData.txSurface = false; g.add(t); }
        g.userData.kit = "research_page"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* ENLARGED SHEET: `w` wide, lying on a top at height `y` from z = -back to z = front, then pouring over the front edge to the floor with a curl. Bars are huge. */
    K.define("enlarged_sheet", {
      size: [1.3, 0.8, 1.3], options: ["w", "y", "back", "front", "run"], note: "One enormous enlarged print sheet draped over a desk's front edge.",
      make: function (o) {
        o = Object.assign({ w: 1.22, y: 0.78, back: 0.36, front: 0.45, run: 0.42 }, o || {}); var g = new THREE.Group(), R = 0.05, drop = o.y - R - 0.1, L1 = o.back + o.front, L = L1 + PI / 2 * R + drop + 0.1 * PI / 2 + o.run, nu = 60, nv = 220, P = [], U = [], I = [];
        function at(s) { if (s < L1) return [o.y, -o.back + s, 0]; s -= L1; if (s < PI / 2 * R) { var a = s / R; return [o.y - R + Math.cos(a) * R, o.front + Math.sin(a) * R, a]; } s -= PI / 2 * R; if (s < drop) return [o.y - R - s, o.front + R + Math.sin(s / drop * PI) * 0.035, 1.57]; s -= drop; var q = 0.1 * PI / 2; if (s < q) { var b = s / 0.1; return [0.1 - Math.sin(b) * 0.1 + 0.004, o.front + R + 0.1 - Math.cos(b) * 0.1, 1.57]; } s -= q; var e = s / o.run; return [0.005 + Math.pow(Math.max(0, e - 0.35) / 0.65, 2.2) * 0.2, o.front + R + 0.1 + s * (1 - 0.2 * e * e), 0]; }
        for (var j = 0; j <= nv; j++) { var s = L * j / nv, a = at(s); for (var i = 0; i <= nu; i++) { var u = i / nu, x = (u - 0.5) * o.w, on = Math.max(0, Math.min(1, (s - L1) / 0.2)); P.push(x, a[0] + 0.004 * Math.sin(u * 9 + s * 5) * on, a[1] + (Math.sin(u * PI * 3.2 + 0.6) * 0.022 + (u - 0.5) * 0.04) * on); U.push(u, 1 - s / L); } }
        for (j = 0; j < nv; j++) for (i = 0; i < nu; i++) { var k = j * (nu + 1) + i; I.push(k, k + nu + 1, k + 1, k + 1, k + nu + 1, k + nu + 2); }
        var geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); geo.setAttribute("uv", new THREE.Float32BufferAttribute(U, 2)); geo.setIndex(I); geo.computeVertexNormals();
        var asp = L / o.w, tex = N.canvasTex(THREE, 1200, Math.round(1200 * asp), function (c, w, h) { var r = N.rng(41); c.fillStyle = "#fff6e2"; c.fillRect(0, 0, w, h); for (var n = 0; n < 1600; n++) { c.fillStyle = r() > 0.5 ? "rgba(255,255,255,0.4)" : "rgba(150,96,60,0.06)"; c.fillRect(r() * w, r() * h, 2 + r() * 40, 1.4); }
          var bh = 62; for (var y = 90; y < h - 90; y += 132) { var p = 80; while (p < w - 120) { var q = Math.min(w - 80 - p, 90 + r() * 260); c.fillStyle = "#3b1f5e"; c.beginPath(); c.roundRect(p, y, q, bh, 24); c.fill(); p += q + 46; } } });
        var m = new THREE.Mesh(geo, phys({ map: tex, roughness: 0.75, side: THREE.DoubleSide, sheen: 0.2 })); m.name = "sheet"; m.userData.txBevel = false; m.userData.txSurface = false; g.add(m);
        g.userData.kit = "enlarged_sheet"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* OVERSIZED DESK, 1.5 wide x `h` x 0.9 m, a school desk at twice its size: a putty laminate top with a dark worn edge and a pencil groove, bent steel tube legs, a wire book rack. */
    K.define("oversized_desk", {
      size: [1.5, 0.78, 0.9], options: ["w", "d", "h"], note: "A school reading desk about twice the usual size.",
      make: function (o) {
        o = Object.assign({ w: 1.5, d: 0.9, h: 0.775 }, o || {}); var g = new THREE.Group(), w = o.w, d = o.d, h = o.h;
        rb(w, 0.03, d, 0.013, M.edge, 0, h - 0.019, 0, g); rb(w - 0.016, 0.012, d - 0.016, 0.005, M.putty, 0, h - 0.005, 0, g);
        rb(w * 0.86, 0.006, 0.022, 0.003, M.edge, 0, h + 0.0005, -d / 2 + 0.05, g);
        [-1, 1].forEach(function (s) { var x = s * (w / 2 - 0.12); tube([[x, h - 0.04, -d / 2 + 0.1], [x, 0.3, -d / 2 + 0.05], [x, 0.05, -d / 2 + 0.03], [x, 0.022, -d / 2 + 0.08], [x, 0.02, 0], [x, 0.022, d / 2 - 0.08], [x, 0.05, d / 2 - 0.03], [x, 0.3, d / 2 - 0.05], [x, h - 0.04, d / 2 - 0.1]], 0.019, M.steel, { segments: 160, radial: 20 }, g); [-0.3, 0.3].forEach(function (z) { rb(0.05, 0.016, 0.07, 0.007, M.rubber, x, 0.008, z * d / 0.9, g); }); });
        [-0.2, 0, 0.2].forEach(function (z) { g.add(K.bar([-w / 2 + 0.12, h - 0.17, z], [w / 2 - 0.12, h - 0.17, z], 0.006, M.steel, 12)); }); g.add(K.bar([-w / 2 + 0.12, 0.2, -d / 2 + 0.05], [w / 2 - 0.12, 0.2, -d / 2 + 0.05], 0.014, M.steel, 16));
        g.userData.kit = "oversized_desk"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* BRICK LAPTOP, 0.34 x 0.05 x 0.28 m base, lid hinged at the back, `open` degrees. Screen glows with abstract bars. No logo. */
    K.define("brick_laptop", {
      size: [0.34, 0.3, 0.3], options: ["open", "screen"], note: "A thick old laptop: charcoal ABS, fat hinge, worn corners.",
      make: function (o) {
        o = Object.assign({ open: 108, screen: 0.9 }, o || {}); var g = new THREE.Group(), w = 0.34, d = 0.28, t = 0.046, i, j;
        rb(w, t * 0.62, d, 0.011, M.abs, 0, t * 0.31 + 0.004, 0, g); rb(w - 0.004, t * 0.36, d - 0.004, 0.009, M.absWorn, 0, t * 0.8, 0, g); rb(w - 0.012, 0.004, d - 0.012, 0.002, M.abs, 0, t + 0.001, 0, g);
        [[-1, 1], [1, 1]].forEach(function (q) { rb(0.03, t * 0.98, 0.03, 0.012, M.absWorn, q[0] * (w / 2 - 0.0145), t / 2 + 0.003, q[1] * (d / 2 - 0.0145), g); });
        for (j = 0; j < 5; j++) for (i = 0; i < 13; i++) rb(j === 4 && i > 3 && i < 9 ? 0.0225 : 0.0185, 0.007, 0.0165, 0.003, (i * 7 + j * 3) % 17 === 5 ? M.absWorn : M.keycap, -0.136 + i * 0.0226, t + 0.006, -0.1 + j * 0.0205, g);
        rb(0.075, 0.003, 0.05, 0.004, M.absWorn, 0, t + 0.003, 0.068, g); [-0.021, 0.021].forEach(function (x) { rb(0.034, 0.005, 0.012, 0.003, M.keycap, x, t + 0.004, 0.103, g); });
        for (i = 0; i < 9; i++) rb(0.003, 0.012, 0.018, 0.001, M.rubber, w / 2 + 0.0002, t * 0.42, -0.08 + i * 0.008, g); rb(0.003, 0.012, 0.05, 0.001, M.rubber, w / 2 + 0.0002, t * 0.42, 0.05, g); [-0.13, 0.13].forEach(function (x) { [-0.1, 0.1].forEach(function (z) { var f = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.011, 0.006, 24), M.rubber); f.position.set(x, 0.003, z); g.add(f); }); });
        var lid = new THREE.Group(), lh = 0.255; lid.position.set(0, t + 0.006, -d / 2 + 0.012); [-0.11, 0.11].forEach(function (x) { var b = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.011, 0.055, 32), M.abs); b.rotation.z = PI / 2; b.position.set(x, 0, 0); lid.add(b); });
        rb(w, lh, 0.02, 0.009, M.abs, 0, lh / 2 + 0.004, -0.008, lid); rb(w - 0.012, lh - 0.012, 0.004, 0.002, M.absWorn, 0, lh / 2 + 0.004, 0.003, lid); rb(w - 0.02, lh - 0.02, 0.004, 0.004, M.keycap, 0, lh / 2 + 0.004, 0.0042, lid);
        var st = N.pageTex(THREE, { layout: "easy", seed: 9, paper: "#ffd9a0", ink: "#a8432a", head: "#5b2a86" }), sc = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.066, lh - 0.066), phys({ color: 0x000000, emissive: 0xffffff, emissiveMap: st, emissiveIntensity: o.screen, roughness: 0.3, clearcoat: 0.6 })); sc.position.set(0, lh / 2 + 0.006, 0.0066); sc.name = "screen"; sc.userData.txSurface = false; lid.add(sc);
        lid.rotation.x = -(o.open - 90) * PI / 180; g.add(lid); g.userData.kit = "brick_laptop"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* HEADPHONES standing upright on their cups, 0.19 wide x 0.21 tall. Lay or lean them by rotating the group. cord: a list of points for the coiled cord, in the model's own space, or null. */
    K.define("headphones", {
      size: [0.2, 0.21, 0.09], options: ["cord", "color"], note: "Padded over ear headphones with a sprung band and a coiled cord.",
      make: function (o) {
        o = Object.assign({ cord: [[-0.085, 0.004, 0.03], [-0.1, 0.008, 0.1], [-0.02, 0.008, 0.17], [0.1, 0.008, 0.24]], color: null }, o || {}); var g = new THREE.Group(), L = o.color ? phys({ color: o.color, roughness: 0.48, clearcoat: 0.35 }) : M.leather, i;
        var arc = []; for (i = 0; i <= 24; i++) { var a = PI * (i / 24); arc.push([Math.cos(a) * 0.084, 0.115 + Math.sin(a) * 0.088, 0]); }
        [-0.008, 0.008].forEach(function (z) { tube(arc.map(function (q) { return [q[0], q[1], z]; }), 0.0018, M.steel, { segments: 90, radial: 10 }, g); });
        var pad = tube(arc.slice(5, 20).map(function (q) { return [q[0] * 0.965, 0.115 + (q[1] - 0.115) * 0.965, 0]; }), 0.0088, L, { segments: 80, radial: 20 }, g); pad.scale.z = 1.7;
        [-1, 1].forEach(function (s) {
          var c = new THREE.Group(); c.position.set(s * 0.079, 0.058, 0); c.rotation.z = -s * 0.1; c.rotation.y = s * PI / 2;
          var shell = lathe([[0.0001, 0.03], [0.018, 0.0295], [0.032, 0.026], [0.039, 0.018], [0.0405, 0.008], [0.0395, 0], [0.036, -0.002]], M.abs, 72, c); shell.rotation.x = PI / 2; shell.scale.set(0.92, 1, 1.16);
          var ring = lathe([[0.0235, 0.0302], [0.025, 0.0318], [0.0275, 0.0305], [0.029, 0.028]], M.brass, 72, c); ring.rotation.x = PI / 2; ring.scale.set(0.92, 1, 1.16);
          var cu = new THREE.Mesh(new THREE.TorusGeometry(0.029, 0.0125, 28, 72), L); cu.scale.set(0.92, 1.16, 1.05); cu.position.z = -0.009; c.add(cu); var gr = new THREE.Mesh(new THREE.CircleGeometry(0.026, 48), M.rubber); gr.scale.set(0.9, 1.14, 1); gr.rotation.y = PI; gr.position.z = -0.008; c.add(gr);
          tube([[-0.04, 0.0, 0.012], [-0.041, 0.03, 0.013], [0, 0.056, 0.012], [0.041, 0.03, 0.013], [0.04, 0.0, 0.012]], 0.0028, M.steel, { segments: 60, radial: 12 }, c); g.add(c);
          var sl = rb(0.007, 0.05, 0.024, 0.003, M.abs, s * 0.0855, 0.124, 0, g); sl.rotation.z = -s * 0.05;
        });
        if (o.cord) { var cd = N.coil(o.cord, 0.0042, Math.max(10, Math.round(o.cord.length * 14)), 0.0014, M.cord); cd.name = "cord"; g.add(cd); }
        g.userData.kit = "headphones"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* RUBBER STAMP, 0.09 x 0.06 block, 0.15 tall, die at y 0 with the picture mark (a blank frame, a sun and a hill) in `ink`. userData.markTex is the mark for a stamped window. */
    N.stampMark = function (g, x, y, w, h, ink) { var r = Math.min(w, h) * 0.12, lw = Math.min(w, h) * 0.085; g.save(); g.strokeStyle = g.fillStyle = ink; g.lineWidth = lw; g.lineJoin = "round"; g.beginPath(); g.roundRect(x + lw, y + lw, w - 2 * lw, h - 2 * lw, r); g.stroke(); g.beginPath(); g.arc(x + w * 0.7, y + h * 0.34, h * 0.085, 0, 6.3); g.fill(); g.beginPath(); g.moveTo(x + w * 0.16, y + h * 0.8); g.lineTo(x + w * 0.4, y + h * 0.4); g.lineTo(x + w * 0.58, y + h * 0.66); g.lineTo(x + w * 0.67, y + h * 0.55); g.lineTo(x + w * 0.84, y + h * 0.8); g.closePath(); g.fill(); g.restore(); };
    K.define("rubber_stamp", {
      size: [0.09, 0.15, 0.06], options: ["w", "d", "ink"], note: "A turned handle rubber stamp with a wet die that prints a blank picture mark.",
      make: function (o) {
        o = Object.assign({ w: 0.09, d: 0.062, ink: N.PLUM }, o || {}); var g = new THREE.Group(), wd = N.woodMat(THREE, N.PECAN, [0.5, 0.5], 12, { clearcoat: 0.8 });
        rb(o.w, 0.005, o.d, 0.001, phys({ color: o.ink, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.05 }), 0, 0.0025, 0, g); rb(o.w + 0.004, 0.006, o.d + 0.004, 0.002, M.leather, 0, 0.008, 0, g); rb(o.w + 0.008, 0.026, o.d + 0.008, 0.005, wd, 0, 0.024, 0, g);
        lathe([[0.0001, 0.036], [0.021, 0.036], [0.022, 0.041], [0.0165, 0.046], [0.0125, 0.056], [0.0115, 0.07], [0.0135, 0.085], [0.0205, 0.1], [0.0265, 0.116], [0.0275, 0.13], [0.0235, 0.144], [0.013, 0.152], [0.0001, 0.154]], wd, 80, g); lathe([[0.0165, 0.0462], [0.0185, 0.049], [0.0165, 0.053], [0.013, 0.054]], M.brass, 64, g);
        g.userData.kit = "rubber_stamp"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* SMARTPHONE, 0.075 x 0.155 x 0.0085, standing in the xy plane, foot at y 0, screen to +z. screen is a THREE texture. */
    K.define("smartphone", {
      size: [0.075, 0.155, 0.0085], options: ["screen", "glow", "color"], note: "A phone with a screen texture you pass in.",
      make: function (o) {
        o = Object.assign({ screen: null, glow: 0.85, color: 0xd9583a }, o || {}); var g = new THREE.Group(); rb(0.075, 0.155, 0.0085, 0.0041, phys({ color: o.color, metalness: 0.5, roughness: 0.3, clearcoat: 0.6 }), 0, 0.0775, 0, g); rb(0.0715, 0.1515, 0.0012, 0.0006, M.glass, 0, 0.0775, 0.0042, g);
        var s = new THREE.Mesh(new THREE.PlaneGeometry(0.067, 0.145), phys({ color: 0x000000, emissive: 0xffffff, emissiveMap: o.screen || null, emissiveIntensity: o.glow, roughness: 0.15, clearcoat: 0.8 })); s.position.set(0, 0.0775, 0.0051); s.name = "screen"; s.userData.txSurface = false; g.add(s);
        [[-0.02, 0.138], [-0.02, 0.118]].forEach(function (q) { var l = lathe([[0.0001, 0.003], [0.0075, 0.003], [0.0085, 0.002], [0.0088, 0]], M.glass, 40, g); l.rotation.x = -PI / 2; l.position.set(q[0], q[1], -0.0042); }); g.userData.kit = "smartphone"; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* BANKERS LAMP, 0.27 wide x 0.36 tall: a stepped brass base, a stem, a cased glass shade along x, a pull chain. lit 0..1. lod "low" for the far ones. It adds no light: put a CH.lampGlow or a spot under the near ones. */
    K.define("bankers_lamp", {
      size: [0.27, 0.36, 0.18], options: ["lit", "lod", "glass"], note: "Emerald cased glass reading lamp on a brass stem.",
      make: function (o) {
        o = Object.assign({ lit: 1, lod: "full", glass: N.EMERALD }, o || {}); var g = new THREE.Group(), hi = o.lod !== "low", seg = hi ? 72 : 24;
        lathe([[0.0001, 0], [0.082, 0], [0.084, 0.006], [0.08, 0.013], [0.066, 0.017], [0.062, 0.025], [0.03, 0.032], [0.014, 0.045], [0.0085, 0.06], [0.0085, 0.13], [0.012, 0.136], [0.0085, 0.143], [0.0075, 0.3], [0.013, 0.306], [0.0001, 0.312]], M.brass, seg, g);
        var n = hi ? 40 : 14, sh = new THREE.Shape(), R = 0.082, k, a; /* the shade's section in z,y: a barrel arch, thick */
        for (k = 0; k <= n; k++) { a = PI * 0.06 + PI * 0.98 * k / n; var X = Math.cos(a - 0.03) * R, Y = Math.sin(a - 0.03) * R * 0.86; if (k) sh.lineTo(X, Y); else sh.moveTo(X, Y); } for (k = n; k >= 0; k--) { a = PI * 0.06 + PI * 0.98 * k / n; sh.lineTo(Math.cos(a - 0.03) * (R - 0.006), Math.sin(a - 0.03) * (R * 0.86 - 0.006)); }
        var ge = new THREE.ExtrudeGeometry(sh, { depth: 0.24, bevelEnabled: hi, bevelSize: 0.002, bevelThickness: 0.006, bevelSegments: 3, steps: 1 }); ge.translate(0, 0, -0.12); ge.rotateY(PI / 2);
        var gm = phys({ color: o.glass, roughness: 0.08, clearcoat: 1, clearcoatRoughness: 0.03, emissive: new THREE.Color(o.glass).multiplyScalar(0.9), emissiveIntensity: 0.35 * o.lit, side: THREE.DoubleSide }), s = new THREE.Mesh(ge, gm); s.position.y = 0.27; s.name = "shade"; g.add(s);
        [-1, 1].forEach(function (q) { var e = new THREE.Mesh(new THREE.TorusGeometry(R - 0.002, 0.0032, 10, seg, PI), M.brass); e.scale.y = 0.86; e.rotation.y = PI / 2; e.position.set(q * 0.123, 0.27, 0); g.add(e); });
        var bulb = new THREE.Mesh(new THREE.CapsuleGeometry(0.014, 0.12, 8, 20), new THREE.MeshBasicMaterial({ color: o.lit ? 0xffe2a8 : 0x8a7a5a })); bulb.rotation.z = PI / 2; bulb.position.set(0, 0.3, 0); bulb.userData.noCast = true; bulb.userData.txSurface = false; g.add(bulb);
        if (hi) { for (k = 0; k < 11; k++) { var b = new THREE.Mesh(new THREE.SphereGeometry(0.0026, 12, 10), M.brass); b.position.set(0.05, 0.262 - k * 0.0062, 0.03); g.add(b); } var pl = new THREE.Mesh(new THREE.SphereGeometry(0.006, 20, 16), M.brass); pl.scale.y = 1.4; pl.position.set(0.05, 0.189, 0.03); g.add(pl); }
        g.userData.kit = "bankers_lamp"; g.userData.keepOrigin = true; g.traverse(function (m) { if (m.isMesh && m.userData.noCast) m.castShadow = null; }); return shade(g);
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
