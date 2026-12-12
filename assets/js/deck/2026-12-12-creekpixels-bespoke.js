/* deck/2026-12-12-creekpixels-bespoke.js, the SPINE for the December 12th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * UT Austin Computer Science reported on December 11th that diffusion model algorithms from Sanjay Shakkottai, Constantine
 * Caramanis and their graduate student Litu Rout run in Google products, Pixel phones among them (tx-2026-0423). The account
 * names no single feature. The deck follows one Hill Country creek photograph, built as glazed tiles, from noise to a finished
 * picture with a missing block predicted back in.
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (win), bespoke:true, the tone's grade and the accent. Each
 * frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, predicted ember #FF7A45, with its ONE meaning written in out/2026-12-12/accent.json and copied word
 * for word into every brief: the pixels the model predicted rather than saw.
 *
 * THE PICTURE. N.picture(u, v) returns the creek photograph's colour at (u, v) in [0,1]^2, painted in code (sky, live oak canopy,
 * limestone ledges, comal water), so every frame that draws the tiles draws the SAME picture. N.noise(i, j) is its seeded noise.
 *
 * THE MODELS. Six the kit lacks are built below under txkit.js conventions (metres, y up, origin on the ground at the
 * footprint's centre, front on +z) so Phase 17 can lift them into assets/js/kit/ unchanged:
 *   pixel_tile_field  the photograph as rounded glazed tiles in limestone grout, at refinement t (0 noise, 1 picture), with an
 *                     optional rectangular hole (pit) and an optional set of predicted tiles rimmed in the accent
 *   glass_slab        an upright glass slab on a limestone foot holding a pixel_tile_field face
 *   sand_timer        a blown glass hourglass with turned live oak caps and three spindles; sand volume from `seconds`
 *   wye_fitting       a machined stainless wye, `inlets` pipes into one outlet, cut away on the near side with a merged stream
 *   phone_slab        an unbranded phone, no camera bar, no logo, screen dark glass that mirrors the sky
 *   whiteboard        a wall whiteboard with an aluminium tray, marker sketch of squares going from scribble to an oak
 * Everything else is a kit model in ARSENAL.md. No legible text, no logo, no likeness of a real person, no maker's design.
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("creekpixels.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "creekpixels", look: "v2", tone: "win", bespoke: true,
    light: { az: -50, el: 40 },
    sky: { preset: "v2win" },
    ground: "#e9dfc6",
    material: "#ede6d6",
    accent: "#F6913E",
    grade: TXLOOK.grade("win")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261212; N.TONE = "win"; N.P = TXLOOK.palette("win"); N.INK = N.P.ink;
  N.ACCENT = 0xff7a45;        /* predicted ember: the pixels the model predicted rather than saw, and nothing else */
  N.LIMESTONE = 0xede6d6; N.GROUT = 0xd9ccb2; N.COMAL = 0x2a7a9e; N.OAK = 0x3e5b2e; N.BARK = 0x5a4632; N.STEEL = 0xc9ced4; N.WOOD = 0xa9784a;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  N.accentMat = function (K) { var m = K.mat("cp-accent", { color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: 0.85, metalness: 0, roughness: 0.4, clearcoat: 0.3 }, true); m.toneMapped = false; return m; };   /* lit to hold its hue under the win key (queue accent-hex-drifts-under-the-light) */

  /* ---- THE PICTURE: one Hill Country creek photograph, painted in code, sampled by every tile frame ---------------------- */
  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function hex3(h) { return [(h >> 16 & 255) / 255, (h >> 8 & 255) / 255, (h & 255) / 255]; }
  var SKY_T = hex3(0x3aa0e8), SKY_L = hex3(0xc8f0ff), LEAF = hex3(0x3e5b2e), LEAF_L = hex3(0x7fa34a), STONE = hex3(0xede6d6), STONE_D = hex3(0xb9a888), WATER = hex3(0x2a7a9e), WATER_L = hex3(0x8fe0f0), TRUNK = hex3(0x5a4632);
  function h2(x, y) { var s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); }
  /* u left to right, v top to bottom, both in [0,1]. Returns [r,g,b] in [0,1]. */
  N.picture = function (u, v) {
    var wob = 0.03 * Math.sin(u * 9.0) + 0.02 * Math.sin(u * 23.0 + 1.3);
    var bank = 0.58 + wob, water = 0.74 + 0.02 * Math.sin(u * 7 + 0.5);
    var canopy = 0.42 - 0.28 * Math.pow(Math.abs(u - 0.38) / 0.5, 2) + 0.04 * Math.sin(u * 31);
    var trunk = Math.abs(u - 0.36 - 0.05 * (v - 0.3)) < 0.022 && v > 0.25 && v < bank;
    var n = h2(Math.floor(u * 90), Math.floor(v * 90));
    if (trunk) return mix(TRUNK, STONE_D, 0.15 * n);
    if (v < canopy && v > 0.02 && Math.abs(u - 0.38) < 0.55) return mix(LEAF, LEAF_L, 0.25 + 0.5 * n * (1 - v / canopy));
    if (v < bank) return mix(SKY_T, SKY_L, Math.min(1, v / bank * 1.1));
    if (v < water) { var ledge = Math.floor((v - bank) / 0.04) % 2; return mix(STONE, STONE_D, 0.25 + 0.35 * ledge + 0.2 * n); }
    return mix(WATER, WATER_L, 0.2 + 0.5 * Math.max(0, Math.sin(u * 40 + v * 12)) * 0.6 + 0.2 * n);
  };
  N.noise = function (i, j, seed) { var r = h2(i * 1.37 + (seed || 0), j * 0.91); var g = h2(i * 0.53, j * 1.71 + (seed || 0)); var b = h2(i * 2.11 + 7, j * 0.29); return [r, g, b]; };
  /* the tile colour at refinement t: noise at 0, the picture at 1, through a smooth blend */
  N.tileColour = function (i, j, cols, rows, t, seed) {
    var p = N.picture((i + 0.5) / cols, (j + 0.5) / rows), q = N.noise(i, j, seed), e = t * t * (3 - 2 * t);
    return mix(q, p, e);
  };
  /* THE MODELS the kit lacks, built here once under txkit.js conventions. */
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var M = {
      grout: K.mat("cp-grout", { color: N.GROUT, metalness: 0, roughness: 0.88 }, true),
      limestone: K.mat("cp-limestone", { color: N.LIMESTONE, metalness: 0, roughness: 0.8 }, true),
      glass: K.mat("cp-glass", { color: 0xe8f6ff, metalness: 0, roughness: 0.03, transmission: 0.92, thickness: 0.02, ior: 1.5, transparent: true, opacity: 0.32, clearcoat: 1 }, true),
      oak: K.mat("cp-oak", { color: N.WOOD, metalness: 0, roughness: 0.5, clearcoat: 0.45 }, true),
      steel: K.mat("cp-steel", { color: N.STEEL, metalness: 1, roughness: 0.24, clearcoat: 0.3 }, true),
      steelCut: K.mat("cp-steelcut", { color: 0xe4e7ea, metalness: 1, roughness: 0.12 }, true),
      sand: K.mat("cp-sand", { color: 0xd8c08f, metalness: 0, roughness: 0.95 }, true),
      phone: K.mat("cp-phone", { color: 0x9aa3ad, metalness: 1, roughness: 0.28 }, true),
      screen: K.mat("cp-screen", { color: 0x0c1824, metalness: 0.3, roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.02 }, true),
      board: K.mat("cp-board", { color: 0xf4f6f8, metalness: 0, roughness: 0.22, clearcoat: 0.6 }, true),
      alu: K.mat("cp-alu", { color: 0xb9c0c8, metalness: 1, roughness: 0.32 }, true),
      stream: K.mat("cp-stream", { color: 0x2fa58a, metalness: 0.1, roughness: 0.18, clearcoat: 1 }, true)
    };
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }

    K.define("pixel_tile_field", {
      size: [1.0, 0.06, 0.8],
      options: { cols: 40, rows: 32, pitch: 0.025, t: 1, seed: 7, hole: null, predicted: null, rise: 0, heightMin: 0.002, heightMax: 0.008, glaze: 0.6 },
      note: "The deck's creek photograph as rounded glazed tiles in limestone grout, drawn to illustrate. t 0 is seeded noise, 1 the picture. hole [i0,j0,i1,j1] cuts those tiles to the grout (a pit). predicted (same box) draws those tiles rimmed in the accent, raised by `rise` metres. userData.tileAt(i,j) gives a tile centre; userData.cols, rows, pitch.",
      make: function (o) {
        var g = new THREE.Group(), cols = o.cols, rows = o.rows, p = o.pitch, s = p * 0.9, w = cols * p, d = rows * p;
        var base = TXT.roundedBox(w + p, 0.006, d + p, 0.002, M.grout); base.position.y = 0.003; g.add(base);
        var geo = new THREE.BoxGeometry(s, 1, s); geo.translate(0, 0.5, 0);
        var mat = K.mat("cp-tile-" + o.glaze, { color: 0xffffff, metalness: 0, roughness: 0.28, clearcoat: o.glaze, clearcoatRoughness: 0.15 }, true);
        var inHole = function (i, j, b) { return b && i >= b[0] && i <= b[2] && j >= b[1] && j <= b[3]; };
        var count = 0, list = [];
        for (var j = 0; j < rows; j++) for (var i = 0; i < cols; i++) { if (inHole(i, j, o.hole) && !inHole(i, j, o.predicted)) continue; list.push([i, j]); }
        var mesh = new THREE.InstancedMesh(geo, mat, list.length), mtx = new THREE.Matrix4(), col = new THREE.Color(), rnd = N.rng(o.seed * 7919);
        var rims = [];
        list.forEach(function (ij, k) {
          var i = ij[0], j = ij[1], c = N.tileColour(i, j, cols, rows, o.t, o.seed), hn = o.t < 1 ? (1 - o.t) * rnd() : 0;
          var lum = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2];
          var h = o.heightMin + (o.heightMax - o.heightMin) * (o.t * lum + hn);
          var y = 0.006 + (inHole(i, j, o.predicted) ? o.rise * (0.4 + 0.6 * rnd()) : 0);
          mtx.makeScale(1, h, 1); mtx.setPosition(-w / 2 + (i + 0.5) * p, y, -d / 2 + (j + 0.5) * p); mesh.setMatrixAt(k, mtx);
          col.setRGB(c[0], c[1], c[2], THREE.SRGBColorSpace); mesh.setColorAt(k, col);
          if (inHole(i, j, o.predicted)) rims.push([-w / 2 + (i + 0.5) * p, y + h, -d / 2 + (j + 0.5) * p]);
        });
        mesh.instanceMatrix.needsUpdate = true; if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true; g.add(mesh);
        if (rims.length) {
          var rg = new THREE.BoxGeometry(s * 1.06, 0.0012, s * 1.06), rm = new THREE.InstancedMesh(rg, N.accentMat(K), rims.length), m2 = new THREE.Matrix4();
          rims.forEach(function (r, k) { m2.makeTranslation(r[0], r[1] - 0.0004, r[2]); rm.setMatrixAt(k, m2); }); rm.instanceMatrix.needsUpdate = true; g.add(rm);
        }
        g.userData.tileAt = function (i, j) { return [-w / 2 + (i + 0.5) * p, 0.006, -d / 2 + (j + 0.5) * p]; };
        g.userData.cols = cols; g.userData.rows = rows; g.userData.pitch = p; g.userData.keepOrigin = true;
        return shade(g);
      }
    });

    K.define("glass_slab", {
      size: [0.9, 1.2, 0.12],
      options: { w: 0.9, h: 1.1, t: 1, seed: 7, cols: 36, rows: 44 },
      note: "An upright glass slab 40 mm thick on a limestone foot, holding the creek picture as tiles at refinement t, drawn to illustrate.",
      make: function (o) {
        var g = new THREE.Group();
        var foot = TXT.roundedBox(o.w + 0.08, 0.08, 0.16, 0.01, M.limestone); foot.position.y = 0.04; g.add(foot);
        var pane = TXT.roundedBox(o.w, o.h, 0.04, 0.006, M.glass); pane.position.y = 0.08 + o.h / 2; g.add(pane);
        var f = K.make("pixel_tile_field", { cols: o.cols, rows: o.rows, pitch: o.w * 0.94 / o.cols, t: o.t, seed: o.seed, heightMin: 0.001, heightMax: 0.004 });
        f.rotation.x = Math.PI / 2; f.position.set(0, 0.08 + o.h / 2, -0.012); f.scale.set(1, 1, (o.h * 0.94) / (o.rows * o.w * 0.94 / o.cols)); g.add(f);
        return shade(g);
      }
    });

    K.define("sand_timer", {
      size: [0.08, 0.17, 0.08],
      options: { seconds: 30, flow: 0.0000011, run: 0.4, r: 0.034, h: 0.14 },
      note: "A blown glass hourglass with turned live oak caps and three spindles. The sand volume is seconds x flow (m^3 per second), split between the bulbs by `run` (0 all above, 1 all below), with a falling stream while 0 < run < 1.",
      make: function (o) {
        var g = new THREE.Group(), r = o.r, h = o.h, cap = 0.012;
        [0, h + cap].forEach(function (y) { var c = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.006, r + 0.006, cap, 48), M.oak); c.position.y = y + cap / 2; g.add(c); });
        for (var k = 0; k < 3; k++) { var a = k * 2 * Math.PI / 3, sp = new THREE.Mesh(new THREE.CylinderGeometry(0.003, 0.003, h, 12), M.oak); sp.position.set(Math.cos(a) * (r + 0.002), cap + h / 2, Math.sin(a) * (r + 0.002)); g.add(sp); }
        var pts = []; for (var i = 0; i <= 40; i++) { var t = i / 40, y = t * h, rr = 0.003 + (r - 0.006) * Math.pow(Math.abs(Math.sin(Math.PI * t)), 0.7); pts.push(new THREE.Vector2(rr, y)); }
        var bulb = new THREE.Mesh(new THREE.LatheGeometry(pts, 64), M.glass); bulb.position.y = cap; g.add(bulb);
        var vol = o.seconds * o.flow; if (!(vol > 0)) throw new Error("sand_timer needs a positive sand volume");
        var below = vol * o.run, above = vol - below, br = r * 0.82;
        var hb = Math.cbrt(3 * below / Math.PI) , ha = Math.cbrt(3 * above / Math.PI);
        if (below > 0) { var cone = new THREE.Mesh(new THREE.ConeGeometry(Math.min(br, hb * 1.2), hb, 48), M.sand); cone.position.y = cap + hb / 2 + 0.002; g.add(cone); }
        if (above > 0) { var top = new THREE.Mesh(new THREE.CylinderGeometry(Math.min(br, ha * 1.1), 0.004, ha, 48), M.sand); top.position.y = cap + h / 2 + 0.004 + ha / 2; g.add(top); }
        if (o.run > 0 && o.run < 1) { var st = new THREE.Mesh(new THREE.CylinderGeometry(0.0008, 0.0008, h / 2 - hb, 8), M.sand); st.position.y = cap + hb + (h / 2 - hb) / 2; g.add(st); }
        g.userData.volume = vol;
        return shade(g);
      }
    });

    K.define("wye_fitting", {
      size: [0.6, 0.12, 0.3],
      options: { inlets: 2, bore: 0.05, wall: 0.006, len: 0.24, spread: 0.5, cut: true, flow: true },
      note: "A machined stainless wye: `inlets` pipes joining one outlet on +x, cut away on the near (+z) side to show the bore, with a glossy stream merging inside. Throws unless inlets is a positive integer.",
      make: function (o) {
        if (!(o.inlets >= 1 && o.inlets === Math.floor(o.inlets))) throw new Error("wye_fitting needs a positive integer inlet count");
        var g = new THREE.Group(), R0 = o.bore / 2 + o.wall, arc = o.cut ? Math.PI * 1.25 : Math.PI * 2, th0 = o.cut ? Math.PI * 0.875 : 0;
        function pipe(len, ang, x0) {
          var p = new THREE.Group();
          var outer = new THREE.Mesh(new THREE.CylinderGeometry(R0, R0, len, 48, 1, true, th0, arc), M.steel); outer.material.side = THREE.DoubleSide;
          var inner = new THREE.Mesh(new THREE.CylinderGeometry(o.bore / 2, o.bore / 2, len, 48, 1, true, th0, arc), M.steelCut); inner.material.side = THREE.DoubleSide;
          p.add(outer); p.add(inner);
          if (o.flow) { var f = new THREE.Mesh(new THREE.CylinderGeometry(o.bore * 0.32, o.bore * 0.32, len, 24), M.stream); p.add(f); }
          var flange = new THREE.Mesh(new THREE.TorusGeometry(R0, 0.004, 12, 48), M.steel); flange.rotation.x = Math.PI / 2; flange.position.y = len / 2; p.add(flange);
          p.rotation.z = -Math.PI / 2 + ang; p.position.x = x0; p.position.y = R0 + 0.02 + Math.sin(-ang) * len * 0.0; return p;
        }
        g.add(pipe(o.len, 0, o.len / 2));
        for (var k = 0; k < o.inlets; k++) {
          var a = o.inlets === 1 ? 0 : (-o.spread / 2 + o.spread * k / (o.inlets - 1));
          var p = pipe(o.len, 0, 0); p.rotation.z = Math.PI / 2 + Math.PI + a; p.position.set(-Math.cos(a) * o.len / 2, R0 + 0.02, 0); p.rotation.set(0, 0, 0);
          p.rotation.z = Math.PI / 2; p.rotation.y = a; p.position.set(-Math.cos(a) * o.len / 2, R0 + 0.02, Math.sin(a) * o.len / 2); g.add(p);
        }
        var hub = new THREE.Mesh(new THREE.SphereGeometry(R0 * 1.05, 40, 24), M.steel); hub.position.y = R0 + 0.02; g.add(hub);
        var plinth = TXT.roundedBox(o.len * 2.4, 0.02, o.len * 1.4, 0.004, K.mat("cp-granite", { color: 0x9a3b2a, metalness: 0, roughness: 0.55, clearcoat: 0.3 }, true)); plinth.position.y = 0.01; g.add(plinth);
        g.userData.inlets = o.inlets;
        return shade(g);
      }
    });

    K.define("phone_slab", {
      size: [0.072, 0.152, 0.0085],
      options: { w: 0.072, h: 0.152, t: 0.0085 },
      note: "An unbranded phone: rounded satin aluminium frame, a dark glass screen that mirrors the sky. No camera bar, no logo, no lit interface. Stands upright with its screen on +z.",
      make: function (o) {
        var g = new THREE.Group();
        var body = TXT.roundedBox(o.w, o.h, o.t, 0.008, M.phone); body.position.y = o.h / 2; g.add(body);
        var scr = TXT.roundedBox(o.w * 0.94, o.h * 0.96, 0.0006, 0.006, M.screen); scr.position.set(0, o.h / 2, o.t / 2 + 0.0002); g.add(scr);
        return shade(g);
      }
    });

    K.define("whiteboard", {
      size: [2.4, 1.25, 0.06],
      options: { w: 2.4, h: 1.2, squares: 6 },
      note: "A wall whiteboard with an aluminium frame and marker tray. In navy marker a row of `squares` squares goes from scribble to a small live oak, no words and no equations. Origin at the bottom of the tray, front +z.",
      make: function (o) {
        var g = new THREE.Group();
        var frame = TXT.roundedBox(o.w + 0.04, o.h + 0.04, 0.03, 0.006, M.alu); frame.position.y = 0.06 + o.h / 2; g.add(frame);
        var tex = N.canvasTex(THREE, 1024, 512, function (c, W, H) {
          c.fillStyle = "#f4f6f8"; c.fillRect(0, 0, W, H); c.strokeStyle = "#1e2a6a"; c.lineWidth = 5; c.lineCap = "round";
          var n = o.squares, sw = W / (n + 1), sz = sw * 0.7, y0 = H * 0.32, rr = N.rng(31);
          for (var k = 0; k < n; k++) {
            var x0 = sw * (k + 0.65); c.strokeRect(x0, y0, sz, sz); var mess = 1 - k / (n - 1);
            c.beginPath(); for (var q = 0; q < 30 * mess + 4; q++) { c.moveTo(x0 + rr() * sz, y0 + rr() * sz); c.lineTo(x0 + rr() * sz, y0 + rr() * sz); }
            if (k >= n - 2) { c.moveTo(x0 + sz * 0.5, y0 + sz * 0.95); c.lineTo(x0 + sz * 0.5, y0 + sz * 0.55); c.arc(x0 + sz * 0.5, y0 + sz * 0.42, sz * 0.22, 0, Math.PI * 2); }
            c.stroke(); if (k < n - 1) { c.beginPath(); c.moveTo(x0 + sz + 8, y0 + sz / 2); c.lineTo(x0 + sw - 8, y0 + sz / 2); c.stroke(); }
          }
        });
        var face = new THREE.Mesh(new THREE.PlaneGeometry(o.w, o.h), K.mat("cp-boardface", { color: 0xffffff, map: tex, metalness: 0, roughness: 0.25, clearcoat: 0.6 }, true));
        face.position.set(0, 0.06 + o.h / 2, 0.016); g.add(face);
        var tray = TXT.roundedBox(o.w * 0.6, 0.02, 0.07, 0.004, M.alu); tray.position.set(0, 0.05, 0.04); g.add(tray);
        return shade(g);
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
