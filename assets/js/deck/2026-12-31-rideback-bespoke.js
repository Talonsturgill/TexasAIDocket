/* deck/2026-12-31-rideback-bespoke.js, the SPINE for the December 31st, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Texas proposes that ambulance services file a policy for telling patients about AI (tx-2026-0464).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (explainer), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world), TXT.studio, TXT.interior or TXBENCH.relief), turns its own key
 * (CH.rig(..., { light })) and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE LIGHT: a clear morning key from the upper left at 34 degrees, so casts run to the lower right unless a frame turns it.
 *
 * THE ACCENT, N.ACCENT, ember orange, with its ONE meaning written in accent.json and copied word for word into every brief:
 * the line that says a patient must be told. Never a label, never the type, never anything else. CH.accentMat() is the material.
 *
 * THE MODELS. Metres, y up, front +z, origin on the ground, none to any maker's design, no emblem, no letters:
 *   ambulance       a box ambulance on a pickup chassis, rear at -z. doors 0 to 1, lights. userData.bay is the inside of the box
 *   ambulance_cot   the stretcher, head at -z. back (degrees), h, blanket, strapped, pillow. userData.deck is the mattress top
 *   field_monitor   a carry handled heart monitor, screen +z. trace, rows, color, leads. userData.screen is the screen
 * CH.beat(t) is an illustrative heartbeat shape, one beat per unit of t. CH.M holds the materials (white, stripe, steel, plate, cushion, sheet, blanket, strap).
 * Helpers: CH.rb rounded box, CH.lathe, CH.tubeOf, CH.cyl, CH.wood, CH.canvasTex, CH.rng, CH.aim, CH.project, CH.ortho.
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("rideback.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "rideback", look: "v2", tone: "explainer", bespoke: true,
    light: { az: -48, el: 34 },
    sky: { preset: "v2explainer" },
    ground: "#ffc68a",
    material: "#f1ede4",
    accent: "#FF5A1F",
    grade: TXLOOK.grade("explainer")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261231; N.TONE = "explainer"; N.P = TXLOOK.palette("explainer"); N.INK = N.P.ink;
  N.ACCENT = 0xff5a1f;        /* ember orange: the line that says a patient must be told, and nothing else */
  N.CERULEAN = 0x2f8fe0; N.COBALT = 0x1f56c4; N.PEACH = 0xffc68a; N.CREAM = 0xf1ede4; N.MINT = 0x7fd6c2; N.BUTTER = 0xffd36a; N.BRASS = 0xd9a03a; N.VIOLET = 0x5a3fb0;
  N.STRIPE = 0x1f56c4; N.STRIPE2 = 0x2f8fe0; N.CUSHION = 0x244a9e; N.BLANKET = 0x4fb8a8; N.STRAP = 0x2a2f6a; N.FRAME = 0xffc83d;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as a glowing material: ONLY for the line that says a patient must be told */
  N.accentMat = function () { if (!N._accent) { N._accent = new N.T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "rb-accent"; } return N._accent; };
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
  /* one heartbeat per unit of t, -0.25 to 1: an illustrative heart tracing shape, not a recording of anyone */
  N.beat = function (t, st) { var x = t - Math.floor(t), g = function (c, w, a) { return a * Math.exp(-Math.pow((x - c) / w, 2)); }; return g(0.2, 0.028, 0.13) + g(0.345, 0.008, -0.1) + g(0.37, 0.011, 1) + g(0.397, 0.01, -0.24) + g(0.6, 0.05, 0.25) + (st || 0) * g(0.48, 0.07, 1); };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var PI = Math.PI;
    function shade(g) { g.traverse(function (m) { if (m.isMesh && !m.userData.noCast) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function V(x, y, z) { return new THREE.Vector3(x, y, z); }
    function phys(o) { return new THREE.MeshPhysicalMaterial(o); }
    function speck(seed, n, lo, hi) { var r = N.rng(seed), t = N.canvasTex(THREE, 512, 512, function (g, w, h) { g.fillStyle = "#909090"; g.fillRect(0, 0, w, h); for (var i = 0; i < n; i++) { var q = lo + r() * hi; g.fillStyle = "rgba(" + (r() > 0.5 ? "225,225,225," : "50,50,50,") + (0.08 + r() * 0.2) + ")"; g.fillRect(r() * w, r() * h, q, q * 0.7); } }, [2, 2]); t.colorSpace = THREE.NoColorSpace; return t; }
    function weave(seed) { var r = N.rng(seed), t = N.canvasTex(THREE, 512, 512, function (g, w, h) { g.fillStyle = "#808080"; g.fillRect(0, 0, w, h); for (var y = 0; y < h; y += 4) for (var x = 0; x < w; x += 4) { var k = ((x + y) / 4) % 2, v = (k ? 150 : 96) + r() * 34; g.fillStyle = "rgb(" + v + "," + v + "," + v + ")"; g.fillRect(x, y, 4, 4); } }, [5, 5]); t.colorSpace = THREE.NoColorSpace; return t; }
    function tread() { var t = N.canvasTex(THREE, 256, 256, function (g, w, h) { g.fillStyle = "#6e6e6e"; g.fillRect(0, 0, w, h); g.fillStyle = "#f2f2f2"; for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) { g.save(); g.translate((i + 0.5) * 64, (j + 0.5) * 64); g.rotate(((i + j) % 2 ? 1 : -1) * PI / 4); g.beginPath(); g.ellipse(0, 0, 22, 6, 0, 0, 6.3); g.fill(); g.restore(); } }, [6, 2]); t.colorSpace = THREE.NoColorSpace; return t; }
    var fine = speck(5, 4200, 1, 2), cloth = weave(9), dia = tread();
    var M = N.M = {
      white: phys({ color: 0xf1ede4, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
      stripe: phys({ color: N.STRIPE, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
      stripe2: phys({ color: N.STRIPE2, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
      steel: phys({ color: 0xd6dbe6, metalness: 0.9, roughness: 0.25 }),
      plate: phys({ color: 0xc8ced8, metalness: 0.85, roughness: 0.34, bumpMap: dia, bumpScale: 2.2 }),
      black: phys({ color: 0x23262f, roughness: 0.5, bumpMap: fine, bumpScale: 0.4 }),
      rubber: phys({ color: 0x1c1e25, roughness: 0.8 }),
      cushion: phys({ color: N.CUSHION, roughness: 0.48, clearcoat: 0.25, clearcoatRoughness: 0.5, bumpMap: fine, bumpScale: 0.5 }),
      sheet: phys({ color: 0xf6efe2, roughness: 0.85, sheen: 0.5, sheenRoughness: 0.6, bumpMap: cloth, bumpScale: 0.5 }),
      blanket: phys({ color: N.BLANKET, roughness: 0.92, sheen: 1, sheenRoughness: 0.5, sheenColor: new THREE.Color(0xffe2c4), bumpMap: cloth, bumpScale: 2.2 }),
      strap: phys({ color: N.STRAP, roughness: 0.7, bumpMap: cloth, bumpScale: 1 }),
      frame: phys({ color: N.FRAME, roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.12, metalness: 0.1 }),
      cabinet: phys({ color: 0xe8e2d4, roughness: 0.4, clearcoat: 0.3 }),
      floor: phys({ color: 0x7f8dad, roughness: 0.45, clearcoat: 0.3, bumpMap: fine, bumpScale: 0.5 }),
      glass: phys({ color: 0x24364f, roughness: 0.08, clearcoat: 1, metalness: 0.2 }),
      led: new THREE.MeshStandardMaterial({ color: 0xfff6df, emissive: 0xfff0cf, emissiveIntensity: 2.4, roughness: 0.3 }),
      lampOff: phys({ color: 0xb8323a, roughness: 0.16, clearcoat: 1 }),
      lampOn: new THREE.MeshStandardMaterial({ color: 0xd01530, emissive: 0xd00a28, emissiveIntensity: 0.9, roughness: 0.2 }),
      white2: new THREE.MeshStandardMaterial({ color: 0xfdf6e6, emissive: 0xfff4dd, emissiveIntensity: 0.5, roughness: 0.2 }),
      amberOn: new THREE.MeshStandardMaterial({ color: 0xffb13a, emissive: 0xff9a1f, emissiveIntensity: 1.4, roughness: 0.25 }),
      casing: phys({ color: 0xffb52e, roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.35, bumpMap: fine, bumpScale: 0.5 })
    };
    function rb(w, h, d, r, m, x, y, z, p) { var b = TXT.roundedBox(w, h, d, Math.min(r, w / 2.05, h / 2.05, d / 2.05), m); b.position.set(x, y, z); if (p) p.add(b); return b; }
    function tube(pts, r, m, o, p) { var t = TXT.tube(pts, r, m, o || { segments: 80, radial: 14 }); if (p) p.add(t); return t; }
    function cyl(r, l, m, x, y, z, ax, p, seg) { var c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, seg || 40), m); if (ax === "x") c.rotation.z = PI / 2; if (ax === "z") c.rotation.x = PI / 2; c.position.set(x, y, z); if (p) p.add(c); return c; }
    function lathe(pts, m, seg, p) { var q = new THREE.Mesh(new THREE.LatheGeometry(pts.map(function (a) { return new THREE.Vector2(a[0], a[1]); }), seg || 64), m); if (p) p.add(q); return q; }
    N.rb = rb; N.tubeOf = tube; N.cyl = cyl; N.lathe = lathe;
    /* keep only the triangles of a model that pass `keep(x,y,z)` at their middle, in the model's own frame */
    function trim(g, keep) {
      g.updateMatrixWorld(true); var inv = g.matrixWorld.clone().invert(), a = V(0, 0, 0), b = V(0, 0, 0), c = V(0, 0, 0);
      g.traverse(function (m) { if (!m.isMesh || m.isInstancedMesh) return; var q = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(), P = q.attributes.position, mt = inv.clone().multiply(m.matrixWorld), ok = [], i, n;
        for (i = 0; i < P.count; i += 3) { a.fromBufferAttribute(P, i).applyMatrix4(mt); b.fromBufferAttribute(P, i + 1).applyMatrix4(mt); c.fromBufferAttribute(P, i + 2).applyMatrix4(mt); if (keep((a.x + b.x + c.x) / 3, (a.y + b.y + c.y) / 3, (a.z + b.z + c.z) / 3)) ok.push(i, i + 1, i + 2); }
        if (ok.length === P.count) return; if (!ok.length) { m.visible = false; return; }
        var out = new THREE.BufferGeometry(); for (n in q.attributes) { var A = q.attributes[n], s = A.itemSize, d = new Float32Array(ok.length * s); for (i = 0; i < ok.length; i++) for (var k = 0; k < s; k++) d[i * s + k] = A.array[ok[i] * s + k]; out.setAttribute(n, new THREE.BufferAttribute(d, s, A.normalized)); }
        m.geometry = out; });
      return g;
    }
    K.define("ambulance", {
      size: [2.5, 2.95, 6.9], options: "doors (0 shut to 1 wide open), lights (true lights the red lamps), stripe, interior", note: "A box ambulance on a pickup chassis, drawn to no maker's design and carrying no letters or emblem: white box body with a stripe, side compartments, a curb side entry door, roof and corner lamps, a tread plate step, twin rear doors with windows on hinges, and a lit patient compartment behind them with a bench, cabinets and grab rails. userData.bay = {y, z0, z1, w, h} is the inside.",
      make: function (o) {
        o = Object.assign({ doors: 0, lights: false, stripe: null, interior: true }, o || {}); var g = new THREE.Group(), cab = K.make("pickup", { seed: 3, color: 0xf1ede4, metallic: 0, trim: "chrome" }), i, s;
        trim(cab, function (x, y, z) { return z > -1.2 || y < 0.86 && !(z < -2.2); }); g.add(cab);
        var z0 = -1.3, z1 = -3.95, W = 2.3, y0 = 0.86, y1 = 2.78, L = z0 - z1, zc = (z0 + z1) / 2, H = y1 - y0, t = 0.07, st = o.stripe != null ? phys({ color: o.stripe, roughness: 0.3, clearcoat: 1 }) : M.stripe;
        [-1, 1].forEach(function (s) { rb(t, H, L, 0.03, M.white, s * (W / 2 - t / 2), (y0 + y1) / 2, zc, g); });
        rb(W, 0.09, L + 0.02, 0.04, M.white, 0, y1, zc, g); rb(W, 0.08, L, 0.03, M.floor, 0, y0, zc, g); rb(W - 0.02, H, t, 0.03, M.white, 0, (y0 + y1) / 2, z0, g);
        /* corner extrusions, roof rail, skirts */
        [-1, 1].forEach(function (s) { [z0, z1].forEach(function (z) { cyl(0.05, H + 0.02, M.white, s * (W / 2 - 0.045), (y0 + y1) / 2, z + (z === z1 ? 0.045 : -0.045), "y", g); }); tube([[s * (W / 2 - 0.02), y1 + 0.03, z0], [s * (W / 2 - 0.02), y1 + 0.03, z1]], 0.022, M.steel, { segments: 4, radial: 12 }, g);
          rb(0.06, 0.32, 0.5, 0.025, M.white, s * (W / 2 - 0.03), 0.66, z1 + 0.27, g); rb(0.05, 0.3, 0.22, 0.02, M.white, s * (W / 2 - 0.03), 0.67, z0 - 0.02, g); rb(0.07, 0.07, L, 0.02, M.plate, s * (W / 2 - 0.01), 0.84, zc, g);
          /* the stripe wraps box and cab */
          rb(0.014, 0.24, L - 0.1, 0.006, st, s * (W / 2 + 0.004), 1.42, zc, g); rb(0.012, 0.05, L - 0.1, 0.005, M.stripe2, s * (W / 2 + 0.004), 1.22, zc, g);
          /* compartment doors: seams, hinges and paddle handles */
          [[-1.66, 0.56, 1.72, 1.1], [-2.35, 0.66, 1.1, 0.4], [-3.45, 0.74, 1.72, 1.1]].forEach(function (d, k) { var cz = d[0], dw = d[1]; if (s < 0 && k === 1) return; rb(0.016, d[3] + 0.5, dw, 0.03, M.white, s * (W / 2 + 0.002), d[2] - 0.05, cz, g); tube([[s * (W / 2 + 0.009), d[2] - 0.05 - (d[3] + 0.5) / 2, cz - dw / 2], [s * (W / 2 + 0.009), d[2] - 0.05 + (d[3] + 0.5) / 2, cz - dw / 2]], 0.006, M.rubber, { segments: 2, radial: 6 }, g); tube([[s * (W / 2 + 0.009), d[2] - 0.05 - (d[3] + 0.5) / 2, cz + dw / 2], [s * (W / 2 + 0.009), d[2] - 0.05 + (d[3] + 0.5) / 2, cz + dw / 2]], 0.006, M.rubber, { segments: 2, radial: 6 }, g); rb(0.03, 0.11, 0.09, 0.015, M.steel, s * (W / 2 + 0.014), d[2] - 0.35, cz - dw / 2 + 0.1, g); });
          /* side windows and lamps */
          rb(0.02, 0.42, 0.56, 0.05, M.black, s * (W / 2 + 0.006), 2.2, -2.45, g); rb(0.022, 0.35, 0.49, 0.04, M.glass, s * (W / 2 + 0.009), 2.2, -2.45, g);
          [-1.5, -3.75].forEach(function (z) { rb(0.05, 0.11, 0.2, 0.03, M.steel, s * (W / 2 + 0.01), 2.6, z, g); rb(0.05, 0.08, 0.17, 0.025, o.lights ? M.lampOn : M.lampOff, s * (W / 2 + 0.025), 2.6, z, g); });
          rb(0.05, 0.12, 0.26, 0.03, M.white2, s * (W / 2 + 0.02), 2.58, -2.45, g); });
        /* lamp bar over the cab and on the box face */
        rb(1.5, 0.1, 0.24, 0.045, M.black, 0, 2.05, 0.25, g); for (i = 0; i < 6; i++) rb(0.22, 0.1, 0.22, 0.04, i === 2 || i === 3 ? M.white2 : o.lights ? M.lampOn : M.lampOff, -0.6 + i * 0.24, 2.11, 0.25, g);
        for (i = 0; i < 5; i++) rb(0.24, 0.12, 0.05, 0.03, i === 2 ? M.white2 : o.lights ? M.lampOn : M.lampOff, -0.84 + i * 0.42, 2.6, z0 + 0.05, g);
        /* rear: frame, lamps, step, doors on hinges */
        rb(W, 0.24, t, 0.03, M.white, 0, y1 - 0.11, z1, g); rb(W, 0.1, t, 0.03, M.white, 0, y0 + 0.02, z1, g); [-1, 1].forEach(function (s) { rb(0.16, H, t, 0.03, M.white, s * (W / 2 - 0.08), (y0 + y1) / 2, z1, g); rb(0.12, 0.16, 0.05, 0.03, o.lights ? M.lampOn : M.lampOff, s * (W / 2 - 0.08), y1 - 0.14, z1 - 0.04, g); rb(0.1, 0.24, 0.05, 0.03, M.lampOff, s * (W / 2 - 0.08), 1.12, z1 - 0.04, g); rb(0.1, 0.1, 0.05, 0.03, M.amberOn, s * (W / 2 - 0.08), 1.32, z1 - 0.04, g); });
        rb(0.5, 0.1, 0.05, 0.03, M.white2, 0, y1 - 0.1, z1 - 0.04, g); rb(W - 0.1, 0.1, 0.42, 0.03, M.plate, 0, 0.56, z1 - 0.2, g); rb(W - 0.1, 0.16, 0.1, 0.03, M.black, 0, 0.55, z1 - 0.38, g);
        var dw = (W - 0.34) / 2, dh = H - 0.32, a = o.doors * PI * 0.72;
        [-1, 1].forEach(function (s) { var d = new THREE.Group(); d.position.set(s * (W / 2 - 0.16), y0 + 0.08 + dh / 2, z1 - 0.02); d.rotation.y = s * a; var k = -s;
          rb(dw, dh, 0.06, 0.035, M.white, k * dw / 2, 0, -0.02, d); rb(dw - 0.05, 0.24, 0.012, 0.005, st, k * dw / 2, 1.42 - (y0 + 0.08 + dh / 2), -0.055, d); rb(dw * 0.7, 0.52, 0.03, 0.06, M.black, k * dw / 2, dh * 0.24, -0.045, d); rb(dw * 0.62, 0.45, 0.04, 0.05, M.glass, k * dw / 2, dh * 0.24, -0.048, d);
          rb(0.06, 0.2, 0.05, 0.02, M.steel, k * (dw - 0.1), -0.2, -0.07, d); rb(dw - 0.14, dh - 0.16, 0.02, 0.03, M.cabinet, k * dw / 2, 0, 0.018, d); tube([[k * 0.16, 0.0, 0.03], [k * 0.16, 0.0, 0.08], [k * (dw - 0.14), 0.0, 0.08], [k * (dw - 0.14), 0.0, 0.03]], 0.013, M.frame, { segments: 40, radial: 10 }, d); [-0.7, 0, 0.7].forEach(function (y) { cyl(0.022, 0.12, M.steel, 0, y, -0.03, "y", d, 16); }); g.add(d); });
        if (o.interior) { var iw = W - 2 * t, zi = zc; rb(iw, 0.03, L - 0.1, 0.01, M.cabinet, 0, y1 - 0.07, zi, g); [-0.35, 0.35].forEach(function (x) { rb(0.14, 0.03, L - 0.5, 0.012, M.led, x, y1 - 0.095, zi, g); }); tube([[0, y1 - 0.2, z0 - 0.3], [0, y1 - 0.2, z1 + 0.3]], 0.016, M.steel, { segments: 4, radial: 12 }, g);
          rb(0.5, 0.42, L - 0.5, 0.04, M.cabinet, -iw / 2 + 0.27, y0 + 0.25, zi, g); rb(0.5, 0.1, L - 0.5, 0.045, M.cushion, -iw / 2 + 0.27, y0 + 0.51, zi, g); rb(0.09, 0.4, L - 0.5, 0.04, M.cushion, -iw / 2 + 0.07, y0 + 0.82, zi, g);
          rb(0.42, 0.86, L - 0.4, 0.03, M.cabinet, iw / 2 - 0.22, y0 + 0.46, zi, g); rb(0.36, 0.62, L - 0.4, 0.03, M.cabinet, iw / 2 - 0.19, y1 - 0.42, zi, g); for (i = 0; i < 4; i++) { rb(0.02, 0.5, 0.5, 0.03, M.glass, iw / 2 - 0.375, y1 - 0.42, z0 - 0.5 - i * 0.56, g); rb(0.02, 0.3, 0.5, 0.02, M.sheet, iw / 2 - 0.435, y0 + 0.3, z0 - 0.5 - i * 0.56, g); cyl(0.014, 0.1, M.steel, iw / 2 - 0.45, y0 + 0.38, z0 - 0.5 - i * 0.56, "z", g, 12); }
          var il = new THREE.PointLight(0xfff0d0, o.doors > 0.05 ? 7 : 2.5, 6, 2); il.position.set(0, y1 - 0.35, zi - 0.4); g.add(il); g.userData.bayLight = il; }
        g.userData.bay = { y: y0 + 0.04, z0: z0, z1: z1, w: W - 2 * t, h: H - 0.12 }; g.userData.keepOrigin = true; g.userData.kit = "ambulance"; return shade(g);
      }
    });
    K.define("ambulance_cot", {
      size: [0.72, 1.25, 2.05], options: "back (degrees, 0 flat), h (deck height), blanket, strapped, pillow", note: "An ambulance stretcher, generic: a tubular frame on crossed legs and four swivel wheels, a split vinyl mattress with a raised back, a pillow, a folded or draped blanket, side rails and three straps. Head at -z. userData.deck is the mattress top in metres.",
      make: function (o) {
        o = Object.assign({ back: 38, h: 0.78, blanket: true, strapped: true, pillow: true }, o || {}); var g = new THREE.Group(), w = 0.56, L = 1.95, h = o.h, i, s, hz = -0.2, bl = 0.76, a = o.back * PI / 180;
        [-1, 1].forEach(function (s) { tube([[s * w / 2, h - 0.08, L / 2], [s * w / 2, h - 0.08, -L / 2]], 0.019, M.frame, { segments: 6, radial: 14 }, g); tube([[s * w / 2, 0.19, L / 2 - 0.18], [s * w / 2, 0.19, -L / 2 + 0.18]], 0.017, M.frame, { segments: 6, radial: 14 }, g);
          tube([[s * (w / 2 - 0.02), h - 0.09, L / 2 - 0.16], [s * (w / 2 - 0.02), 0.2, -L / 2 + 0.3]], 0.017, M.steel, { segments: 4, radial: 12 }, g); tube([[s * (w / 2 - 0.06), h - 0.09, -L / 2 + 0.3], [s * (w / 2 - 0.06), 0.2, L / 2 - 0.3]], 0.017, M.steel, { segments: 4, radial: 12 }, g);
          tube([[s * (w / 2 + 0.035), h - 0.06, 0.42], [s * (w / 2 + 0.04), h + 0.15, 0.36], [s * (w / 2 + 0.04), h + 0.15, -0.1], [s * (w / 2 + 0.035), h - 0.06, -0.16]], 0.011, M.steel, { segments: 60, radial: 12 }, g); [0.25, 0.02].forEach(function (z) { tube([[s * (w / 2 + 0.04), h - 0.06, z], [s * (w / 2 + 0.04), h + 0.145, z]], 0.008, M.steel, { segments: 3, radial: 8 }, g); });
          [L / 2 - 0.18, -L / 2 + 0.18].forEach(function (z) { cyl(0.014, 0.1, M.steel, s * w / 2, 0.17, z, "y", g, 16); [-1, 1].forEach(function (k) { rb(0.008, 0.13, 0.05, 0.004, M.steel, s * w / 2 + k * 0.028, 0.115, z - 0.01, g); }); cyl(0.082, 0.036, M.rubber, s * w / 2, 0.082, z - 0.02, "x", g, 48); cyl(0.05, 0.04, M.steel, s * w / 2, 0.082, z - 0.02, "x", g, 32); }); });
        [L / 2, -L / 2].forEach(function (z) { tube([[-w / 2, h - 0.08, z], [-w / 2 + 0.05, h - 0.08, z + Math.sign(z) * 0.07], [w / 2 - 0.05, h - 0.08, z + Math.sign(z) * 0.07], [w / 2, h - 0.08, z]], 0.018, M.frame, { segments: 50, radial: 12 }, g); cyl(0.017, w, M.frame, 0, 0.19, z - Math.sign(z) * 0.18, "x", g, 16); });
        /* mattress: foot half flat, back half hinged at hz */
        var mt = 0.085; rb(w - 0.03, mt, L / 2 - hz - 0.03, 0.038, M.cushion, 0, h, (L / 2 + hz) / 2, g); var b = new THREE.Group(); b.position.set(0, h - 0.02, hz); b.rotation.x = a; rb(w - 0.03, mt, bl, 0.038, M.cushion, 0, 0.02, -bl / 2, b); rb(w - 0.01, 0.02, bl, 0.008, M.black, 0, -0.032, -bl / 2, b);
        if (o.pillow) { var pl = new THREE.Mesh(new THREE.SphereGeometry(0.5, 64, 40), M.sheet); var P = pl.geometry.attributes.position; for (i = 0; i < P.count; i++) { var x = P.getX(i), y = P.getY(i), z = P.getZ(i), e = function (v) { return Math.sign(v) * Math.pow(Math.abs(v) * 2, 0.55) / 2; }; P.setXYZ(i, e(x) * 0.45, y * 0.13 * (1 - 0.5 * Math.pow(Math.abs(x * 2), 6)), e(z) * 0.3); } pl.geometry.computeVertexNormals(); pl.position.set(0, 0.11, -bl + 0.2); b.add(pl); } g.add(b);
        if (o.blanket) { var bw = w + 0.2, bz = 0.98, gx = 70, gz = 90, geo = new THREE.PlaneGeometry(1, 1, gx, gz), q = geo.attributes.position, r = N.rng(41), ph = [r() * 6, r() * 6, r() * 6]; for (i = 0; i < q.count; i++) { var u = q.getX(i) * 2, v = q.getY(i) + 0.5, ax = Math.abs(u) * (w / 2 + 0.2), top = w / 2, px, py; if (ax < top) { px = Math.sign(u) * ax * (top + 0.05) / top; py = h + 0.052; } else { px = Math.sign(u) * (top + 0.05 + 0.012 * Math.sin(v * 22 + ph[0])); py = h + 0.052 - (ax - top); } var mid = 1 - Math.min(1, ax / top); py += mid * (0.12 * Math.exp(-Math.pow((u - 0.34) * 3.4, 2)) + 0.12 * Math.exp(-Math.pow((u + 0.34) * 3.4, 2))) * (0.55 + 0.45 * Math.cos(v * 2.2)) + 0.008 * Math.sin(v * 31 + u * 5 + ph[1]) + 0.007 * Math.sin(u * 17 + v * 9 + ph[2]); q.setXYZ(i, px, py, L / 2 - 0.05 - v * bz); } geo.computeVertexNormals(); var bm = M.blanket.clone(); bm.side = THREE.DoubleSide; g.add(new THREE.Mesh(geo, bm)); cyl(0.032, w + 0.03, M.sheet, 0, h + 0.1, L / 2 - 0.05 - bz, "x", g, 24); }
        /* flat webbing that lies on the blanket: a strip 50 mm wide with a turned edge, buckled in the middle */
        if (o.strapped) [0.56, 0.02].forEach(function (z) { var hw = w / 2 + 0.056, Y = h + (o.blanket ? 0.058 : 0.046), bump = o.blanket ? 1 : 0, n = 90, pts = [], i, v = (L / 2 - 0.05 - z) / 0.98;
          for (i = 0; i <= n; i++) { var t = i / n * 2 - 1, at = Math.abs(t), x, y; if (at < 0.78) { x = t / 0.78 * (hw - 0.012); var u = x / (hw - 0.012) * (w / 2) / (w / 2 + 0.2), mid = 1 - Math.min(1, Math.abs(x) / hw); y = Y + bump * mid * (0.12 * Math.exp(-Math.pow((u - 0.34) * 3.4, 2)) + 0.12 * Math.exp(-Math.pow((u + 0.34) * 3.4, 2))) * (0.55 + 0.45 * Math.cos(v * 2.2)) + bump * 0.014; } else { x = Math.sign(t) * (hw + 0.012); y = Y - (at - 0.78) / 0.22 * 0.17; } pts.push([x, y]); }
          var S = new THREE.Shape(); pts.forEach(function (p, k) { if (k) S.lineTo(p[0], p[1] + 0.004); else S.moveTo(p[0], p[1] + 0.004); }); pts.slice().reverse().forEach(function (p) { S.lineTo(p[0], p[1]); });
          var sg = new THREE.ExtrudeGeometry(S, { depth: 0.05, bevelEnabled: false }), sm = new THREE.Mesh(sg, M.strap); sm.position.z = z - 0.025; g.add(sm); var my = pts[45][1]; rb(0.075, 0.022, 0.066, 0.009, M.steel, 0, my + 0.012, z, g); rb(0.03, 0.01, 0.03, 0.004, M.lampOff, 0.012, my + 0.025, z, g); });
        g.userData.deck = h + mt / 2; g.userData.keepOrigin = true; g.userData.kit = "ambulance_cot"; return shade(g);
      }
    });
    K.define("field_monitor", {
      size: [0.36, 0.34, 0.24], options: "trace (array of 0 to 1 heights or null), color, glow, leads", note: "A carry handled heart monitor, generic: rugged rounded case with rubber corners, a bright screen with one tracing and no letters, a dial, blank keys, a paper slot and coiled leads. Screen faces +z. Foot at y 0. userData.screen is the screen mesh.",
      make: function (o) {
        o = Object.assign({ trace: null, color: "#ffe27a", leads: true, rows: 3 }, o || {}); var g = new THREE.Group(), i; rb(0.34, 0.25, 0.19, 0.035, M.casing, 0, 0.135, 0, g);
        [-1, 1].forEach(function (x) { [-1, 1].forEach(function (y) { rb(0.06, 0.06, 0.21, 0.025, M.black, x * 0.15, 0.135 + y * 0.105, 0, g); }); });
        tube([[-0.12, 0.25, 0], [-0.115, 0.315, 0], [-0.06, 0.335, 0], [0.06, 0.335, 0], [0.115, 0.315, 0], [0.12, 0.25, 0]], 0.014, M.black, { segments: 90, radial: 18 }, g);
        rb(0.232, 0.176, 0.02, 0.014, M.black, -0.038, 0.145, 0.093, g); var tx = N.canvasTex(THREE, 1024, 768, function (c, w, h) { c.fillStyle = "#10205a"; c.fillRect(0, 0, w, h); c.strokeStyle = "rgba(140,170,255,0.2)"; c.lineWidth = 2; for (var q = 0; q < w; q += 48) { c.beginPath(); c.moveTo(q, 0); c.lineTo(q, h); c.stroke(); } for (q = 0; q < h; q += 48) { c.beginPath(); c.moveTo(0, q); c.lineTo(w, q); c.stroke(); } for (var R = 0; R < o.rows; R++) { var y0 = h * (R + 0.62) / o.rows, A = h / o.rows * 0.52; c.strokeStyle = o.color; c.lineWidth = o.rows > 1 ? 9 : 14; c.lineJoin = "round"; c.beginPath(); for (q = 0; q <= w; q += 2) { var y = o.trace ? o.trace[Math.min(o.trace.length - 1, Math.floor(q / w * o.trace.length))] : N.beat(q / w * 4 + R * 0.3); if (q) c.lineTo(q, y0 - y * A); else c.moveTo(q, y0 - y * A); } c.stroke(); } });
        var sc = new THREE.Mesh(new THREE.PlaneGeometry(0.212, 0.157), new THREE.MeshStandardMaterial({ map: tx, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: 1.1, roughness: 0.25 })); sc.position.set(-0.038, 0.145, 0.1045); sc.userData.noCast = true; g.add(sc);
        var dl = cyl(0.024, 0.026, M.black, 0.122, 0.185, 0.1, "z", g, 48); cyl(0.027, 0.008, M.steel, 0.122, 0.185, 0.094, "z", g, 48); for (i = 0; i < 3; i++) rb(0.04, 0.02, 0.014, 0.006, i ? M.sheet : M.amberOn, 0.122, 0.135 - i * 0.032, 0.097, g);
        if (o.leads) { [["#", 0xffffff], ["#", 0x1f56c4], ["#", 0x2f9a58], ["#", 0xe0483a]].forEach(function (c, k) { var m = phys({ color: c[1], roughness: 0.5 }); tube([[0.17, 0.2 - k * 0.035, 0.02], [0.22, 0.17 - k * 0.03, 0.03 + k * 0.01], [0.25 + k * 0.012, 0.03, 0.06], [0.2 + k * 0.02, 0.008, 0.14 + k * 0.015]], 0.0042, m, { segments: 60, radial: 10 }, g); }); }
        g.userData.screen = sc; g.userData.keepOrigin = true; g.userData.kit = "field_monitor"; return shade(g);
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
