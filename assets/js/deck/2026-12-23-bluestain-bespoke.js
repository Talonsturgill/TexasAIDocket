/* deck/2026-12-23-bluestain-bespoke.js, the SPINE for the December 23rd, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Texas A&M veterinary researchers trained an AI on smartphone photos of dog lymph node cytology taken through a microscope,
 * and on its independent test set it called every aspirate correctly as lymphoma or not (tx-2026-0429).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (explainer), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world) or TXT.studio / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start) and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT, dusk gold, with its ONE meaning written in out/2026-12-23/accent.json and copied word for word into
 * every brief: an intermediate-to-large lymphocyte, the cell whose share the AI measures. Drawn only on such a cell, its
 * detection box or its pill. Never a label, never the type, never anything else.
 *
 * THE STAIN. Wherever cells are drawn they wear the Romanowsky stain: N.NUCLEUS violet nuclei, N.CYTO rose cytoplasm,
 * N.RBC pale eosin red cells, on N.GLASS. N.cellField paints one field the same way on every frame that shows a screen.
 *
 * THE MODELS. Four the kit lacks are built below (glass_slide, smartphone, microscope, slide_box), metres, y up, origin on
 * the ground, front on +z, shaped to lift into assets/js/kit/ unchanged. Everything else is a kit model in ARSENAL.md
 * (person, ream_pile and the rest). No legible text, no logo, no likeness of a real person, no university mark. Every count
 * a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("bluestain.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "bluestain", look: "v2", tone: "explainer", bespoke: true,
    light: { az: -55, el: 38 },
    sky: { preset: "v2explainer" },
    ground: "#d9d4e6",
    material: "#f1eef6",
    accent: "#E0956A",
    grade: TXLOOK.grade("explainer")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261223; N.TONE = "explainer"; N.P = TXLOOK.palette("explainer"); N.INK = N.P.ink;
  N.ACCENT = 0xe0956a;        /* dusk gold: an intermediate-to-large lymphocyte, and nothing else */
  N.NUCLEUS = 0x5b2a8c; N.NUCLEUS_HI = 0x7b4bb0; N.CYTO = 0xd98fb0; N.RBC = 0xf1b7b0; N.GLASS = 0xeef3f6; N.FROST = 0xf4f2ee;
  N.STEEL = 0xc8ccd4; N.ENAMEL = 0xeceae6; N.PHONE = 0x2b3550;
  N.PERSON = { role: "scientist", seed: 11, shirt: 0xf3f1ec, height: 1.66 };
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  N.hex = function (c) { return "#" + ("000000" + c.toString(16)).slice(-6); };

  /* ONE FIELD OF CELLS, painted in 2D: `n` lymphocytes on pale glass with red cells between, `large` of them intermediate-to-large
   * (nucleus about twice the red cell) and ringed with a gold detection box when `boxes` is true; small ones get a thin violet box.
   * Deterministic by `seed`. Returns the list of cells placed [{x, y, r, large}] in canvas px so a frame can pin labels to them. */
  N.cellField = function (g, w, h, o) {
    o = o || {}; var rnd = N.rng(o.seed || N.SEED), n = o.n || 38, large = o.large == null ? Math.round(n * 0.4) : o.large, cells = [];
    var bg = g.createRadialGradient(w * 0.5, h * 0.45, 0, w * 0.5, h * 0.5, Math.max(w, h) * 0.75);
    bg.addColorStop(0, "#f7eef4"); bg.addColorStop(1, "#e6d3e3"); g.fillStyle = bg; g.fillRect(0, 0, w, h);
    var unit = Math.sqrt(w * h / (n * 5.2));
    for (var k = 0; k < n * 1.6; k++) { var rx = rnd() * w, ry = rnd() * h, rr = unit * 0.34; g.fillStyle = "rgba(236,160,160,0.55)"; g.beginPath(); g.arc(rx, ry, rr, 0, 7); g.fill(); g.fillStyle = "rgba(250,215,210,0.7)"; g.beginPath(); g.arc(rx, ry, rr * 0.45, 0, 7); g.fill(); }
    var tries = 0;
    while (cells.length < n && tries < 20000) {
      tries++; var big = cells.length < large, r = unit * (big ? 0.62 : 0.4) * (0.9 + rnd() * 0.2), x = r + rnd() * (w - 2 * r), y = r + rnd() * (h - 2 * r), ok = true;
      for (var j = 0; j < cells.length; j++) { var c = cells[j]; if (Math.hypot(c.x - x, c.y - y) < (c.r + r) * 1.18) { ok = false; break; } }
      if (!ok) continue; cells.push({ x: x, y: y, r: r, large: big });
    }
    if (cells.length !== n) throw new Error("cellField placed " + cells.length + " of " + n + " cells");
    cells.forEach(function (c) {
      if (c.large) { g.fillStyle = N.hex(N.CYTO); g.beginPath(); g.arc(c.x, c.y, c.r * 1.12, 0, 7); g.fill(); }
      var ng = g.createRadialGradient(c.x - c.r * 0.3, c.y - c.r * 0.3, c.r * 0.1, c.x, c.y, c.r);
      ng.addColorStop(0, N.hex(N.NUCLEUS_HI)); ng.addColorStop(1, N.hex(N.NUCLEUS)); g.fillStyle = ng; g.beginPath(); g.arc(c.x, c.y, c.r * (c.large ? 0.9 : 0.82), 0, 7); g.fill();
      if (o.boxes !== false) { var b = c.r * 1.35; g.lineWidth = Math.max(2, c.r * (c.large ? 0.14 : 0.08)); g.strokeStyle = c.large ? N.hex(N.ACCENT) : "rgba(91,42,140,0.55)"; g.strokeRect(c.x - b, c.y - b, b * 2, b * 2); }
    });
    return cells;
  };

  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function rrShape(w, d, r) {
      var s = new THREE.Shape(), x = -w / 2, y = -d / 2;
      s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + d - r); s.quadraticCurveTo(x + w, y + d, x + w - r, y + d);
      s.lineTo(x + r, y + d); s.quadraticCurveTo(x, y + d, x, y + d - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s;
    }
    function slab(w, h, d, r, bevel) {   /* a rounded-corner slab lying flat, origin at its base centre */
      var geo = new THREE.ExtrudeGeometry(rrShape(w, d, r), { depth: h, bevelEnabled: !!bevel, bevelThickness: bevel || 0, bevelSize: bevel || 0, bevelSegments: 3, curveSegments: 8 });
      geo.rotateX(-Math.PI / 2); geo.translate(0, bevel || 0, 0); return geo;
    }

    /* GLASS SLIDE, 75 x 25 x 1 mm soda lime glass: a clear body with polished edges, a 20 mm frosted label end (blank), and a
     * feathered smear painted on the top face (`smear` true) in the stain's violet and rose. `stain` scales the smear's density.
     * Origin under its centre; long axis on x, frosted end at -x. */
    K.define("glass_slide", {
      size: [0.075, 0.001, 0.025],
      options: { smear: true, stain: 1, frost: true, seed: 1 },
      note: "A 75 x 25 mm microscope slide with a frosted end and a feathered stained smear.",
      make: function (o) {
        var g = new THREE.Group();
        var glass = K.mat("bs-slide-glass", { color: 0xf2f8fa, metalness: 0, roughness: 0.04, transmission: 0.92, thickness: 0.001, ior: 1.52, clearcoat: 1, transparent: true, opacity: 0.96 }, true);
        var body = new THREE.Mesh(slab(0.075, 0.001, 0.025, 0.0006), glass); body.name = "bs-slide"; g.add(body);
        if (o.frost) {
          var fr = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.00012, 0.0248), K.mat("bs-frost", { color: N.FROST, roughness: 0.85 }));
          fr.position.set(-0.0275, 0.00106, 0); g.add(fr);
        }
        if (o.smear) {
          var tex = N.canvasTex(THREE, 512, 192, function (c, w, h) {
            var rnd = N.rng(o.seed * 97 + 3); c.clearRect(0, 0, w, h);
            for (var i = 0; i < 2600 * o.stain; i++) {
              var t = rnd(), x = w * (0.05 + 0.9 * t), spread = h * (0.18 + 0.28 * Math.sin(Math.PI * Math.min(1, t * 1.25))), y = h / 2 + (rnd() - 0.5) * 2 * spread;
              var a = 0.18 + 0.5 * (1 - t) * rnd(); c.fillStyle = rnd() < 0.62 ? "rgba(110,52,160," + a + ")" : "rgba(214,120,170," + a + ")";
              c.beginPath(); c.arc(x, y, 1 + rnd() * 2.6, 0, 7); c.fill();
            }
          });
          var sm = new THREE.Mesh(new THREE.PlaneGeometry(0.05, 0.02), new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.5, depthWrite: false }));
          sm.rotation.x = -Math.PI / 2; sm.position.set(0.009, 0.00104, 0); sm.name = "bs-smear"; g.add(sm);
        }
        return shade(g);
      }
    });

    /* SMARTPHONE, 72 x 7.8 x 150 mm lying screen up: a rounded aluminium frame, a glass front whose screen is an emissive canvas
     * painted by `paint(g, w, h)` (default: N.cellField), a camera island on the back. `glow` sets the screen's emissive strength.
     * userData.screen is the screen mesh. Long axis on z, top of the phone at -z. */
    K.define("smartphone", {
      size: [0.072, 0.0078, 0.15],
      options: { color: N.PHONE, glow: 1.4, paint: null, seed: 3, n: 38, large: 15 },
      note: "A smartphone at true size, screen up, its screen an emissive canvas (default a stained cell field).",
      make: function (o) {
        var g = new THREE.Group();
        var frame = K.mat("bs-phone-frame-" + o.color.toString(16), { color: o.color, metalness: 0.85, roughness: 0.28, clearcoat: 0.6 }, true);
        var body = new THREE.Mesh(slab(0.072, 0.0074, 0.15, 0.009, 0.0004), frame); g.add(body);
        var tex = N.canvasTex(THREE, 540, 1140, function (c, w, h) {
          c.fillStyle = "#0b0d14"; c.fillRect(0, 0, w, h);
          c.save(); c.beginPath(); c.arc(w / 2, h / 2, w * 0.48, 0, 7); c.clip();
          c.translate(0, h / 2 - w / 2);
          if (o.paint) o.paint(c, w, w); else N.cellField(c, w, w, { n: o.n, large: o.large, seed: o.seed });
          c.restore();
        });
        var scr = new THREE.Mesh(new THREE.PlaneGeometry(0.066, 0.143), new THREE.MeshStandardMaterial({ map: tex, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: o.glow, roughness: 0.15, metalness: 0 }));
        scr.rotation.x = -Math.PI / 2; scr.position.y = 0.0083; scr.name = "bs-screen"; g.add(scr); g.userData.screen = scr;
        var isl = new THREE.Mesh(slab(0.03, 0.0012, 0.03, 0.006), K.mat("bs-phone-island", { color: 0x1c2030, metalness: 0.6, roughness: 0.3 }));
        isl.rotation.x = Math.PI; isl.position.set(-0.016, 0, -0.054); g.add(isl);
        return shade(g);
      }
    });

    /* MICROSCOPE, a compound teaching microscope about 0.22 x 0.40 x 0.30 m: enamel base and arm, a mechanical stage with slide
     * clips, a nosepiece with three objectives, a binocular head with two eyepieces tilted 30 degrees toward +z, coaxial focus
     * knobs. `phone` true clamps a smartphone (screen facing the viewer, +z) square to the right eyepiece on a black adapter.
     * `slide` true lays a glass_slide on the stage. userData.eyepiece [x,y,z] is the right eyepiece top; userData.stage the
     * stage top centre; userData.phone the phone group when present. Front (the user's side) on +z. */
    K.define("microscope", {
      size: [0.22, 0.42, 0.3],
      options: { enamel: N.ENAMEL, phone: false, slide: true, seed: 5, phoneOpts: null },
      note: "A compound microscope with a binocular head; can carry a smartphone on an eyepiece adapter.",
      make: function (o) {
        var g = new THREE.Group();
        var en = K.mat("bs-enamel-" + o.enamel.toString(16), { color: o.enamel, roughness: 0.32, metalness: 0.05, clearcoat: 0.7, clearcoatRoughness: 0.2 }, true);
        var chrome = K.mat("bs-chrome", { color: N.STEEL, metalness: 1, roughness: 0.18 }, true);
        var black = K.mat("bs-black", { color: 0x22242c, roughness: 0.45, metalness: 0.2 });
        var base = new THREE.Mesh(slab(0.2, 0.035, 0.26, 0.03, 0.004), en); base.position.z = 0.01; g.add(base);
        var lamp = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.02, 0.012, 24), K.mat("bs-lamp", { color: 0xfff6e0, emissive: 0xfff2d0, emissiveIntensity: 1.2 }));
        lamp.position.set(0, 0.045, 0.03); g.add(lamp);
        var armShape = new THREE.Shape(); armShape.moveTo(0, 0); armShape.lineTo(0.06, 0); armShape.quadraticCurveTo(0.075, 0.18, 0.05, 0.31); armShape.lineTo(0.0, 0.33); armShape.quadraticCurveTo(0.03, 0.17, 0, 0);
        var arm = new THREE.Mesh(new THREE.ExtrudeGeometry(armShape, { depth: 0.05, bevelEnabled: true, bevelThickness: 0.006, bevelSize: 0.006, bevelSegments: 3, curveSegments: 12 }), en);
        arm.rotation.y = Math.PI / 2; arm.position.set(-0.025, 0.035, -0.09); g.add(arm);
        var stage = new THREE.Mesh(slab(0.15, 0.01, 0.14, 0.01, 0.002), black); stage.position.set(0, 0.13, 0.03); g.add(stage);
        [-0.03, 0.03].forEach(function (x) { var cl = new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.002, 0.045), chrome); cl.position.set(x, 0.143, 0.045); g.add(cl); });
        var nose = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.036, 0.022, 32), chrome); nose.position.set(0, 0.245, 0.02); g.add(nose);
        [[0, 0.04, 0.009], [-0.018, 0.032, 0.008], [0.018, 0.028, 0.0075]].forEach(function (ob, i) {
          var c = new THREE.Mesh(new THREE.CylinderGeometry(ob[2], ob[2] * 0.75, ob[1], 20), chrome);
          c.position.set(ob[0], 0.245 - 0.011 - ob[1] / 2, 0.03 + (i ? -0.012 : 0.004)); g.add(c);
          var band = new THREE.Mesh(new THREE.CylinderGeometry(ob[2] * 1.02, ob[2] * 1.02, 0.003, 20), K.mat("bs-band-" + i, { color: [0xd9a441, 0x3f8f5a, 0x3a64b8][i], roughness: 0.4 }));
          band.position.copy(c.position); band.position.y -= ob[1] * 0.2; g.add(band);
        });
        var head = new THREE.Mesh(slab(0.075, 0.04, 0.135, 0.012, 0.004), en); head.position.set(0, 0.262, -0.03); g.add(head);
        var brk = new THREE.Mesh(slab(0.06, 0.03, 0.07, 0.006, 0.002), en); brk.position.set(0, 0.105, -0.075); g.add(brk);
        var cond = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.016, 0.03, 24), black); cond.position.set(0, 0.11, 0.03); g.add(cond);
        var tubes = new THREE.Group(); tubes.position.set(0, 0.296, -0.04); tubes.rotation.x = Math.PI / 6; g.add(tubes);
        var eyeTop = null;
        [-0.024, 0.024].forEach(function (x) {
          var t = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.013, 0.07, 24), black); t.position.set(x, 0.035, 0); tubes.add(t);
          var cup = new THREE.Mesh(new THREE.CylinderGeometry(0.0145, 0.0135, 0.016, 24), K.mat("bs-rubber", { color: 0x15161b, roughness: 0.8 })); cup.position.set(x, 0.077, 0); tubes.add(cup);
        });
        g.updateMatrixWorld(true);
        eyeTop = new THREE.Vector3(0.024, 0.086, 0).applyMatrix4(tubes.matrix);
        [-1, 1].forEach(function (s) { var k = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.012, 28), black); k.rotation.z = Math.PI / 2; k.position.set(s * 0.045, 0.1, -0.06); g.add(k);
          var f = new THREE.Mesh(new THREE.CylinderGeometry(0.013, 0.013, 0.008, 24), chrome); f.rotation.z = Math.PI / 2; f.position.set(s * 0.055, 0.1, -0.06); g.add(f); });
        if (o.slide) { var sl = K.make("glass_slide", { seed: o.seed }); sl.position.set(0, 0.1428, 0.035); g.add(sl); }
        g.userData.eyepiece = [eyeTop.x, eyeTop.y, eyeTop.z]; g.userData.stage = [0, 0.1428, 0.03];
        if (o.phone) {
          var ad = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.02, 24), black); ad.position.copy(eyeTop); ad.position.y += 0.006; ad.rotation.x = Math.PI / 6; g.add(ad);
          var ph = K.make("smartphone", Object.assign({ seed: o.seed }, o.phoneOpts || {}));
          var holder = new THREE.Group(); holder.position.copy(eyeTop); holder.rotation.x = Math.PI / 6;
          ph.rotation.x = 0; ph.position.set(0.014, 0.018, -0.03); holder.add(ph); g.add(holder); g.userData.phone = ph;
        }
        g.userData.keepOrigin = false;
        return shade(g);
      }
    });

    /* SLIDE BOX, a 25-slot (default) polypropylene slide storage box, 0.09 x 0.032 x `slots` x 5 mm deep pitch, lid hinged open
     * behind. `filled` slots hold glass slides standing on edge, frosted ends up; the rest are bare ribbed slots. userData.count
     * is the slides placed. Front on +z, slots run along x. */
    K.define("slide_box", {
      size: [0.135, 0.032, 0.09],
      options: { slots: 25, filled: 25, color: 0x3b4fa0, lid: true, seed: 7, smear: true },
      note: "A slide storage box at true size; filled slots hold standing slides, the rest show empty ribs.",
      make: function (o) {
        var g = new THREE.Group(), pitch = 0.005, L = o.slots * pitch + 0.012, D = 0.09, H = 0.032;
        var plast = K.mat("bs-box-" + o.color.toString(16), { color: o.color, roughness: 0.38, clearcoat: 0.4 }, true);
        var shell = new THREE.Mesh(slab(L, 0.003, D, 0.004), plast); g.add(shell);
        [[-1, 0], [1, 0]].forEach(function (s) { var wl = new THREE.Mesh(new THREE.BoxGeometry(0.003, H, D), plast); wl.position.set(s[0] * (L / 2 - 0.0015), H / 2, 0); g.add(wl); });
        [-1, 1].forEach(function (s) { var wl = new THREE.Mesh(new THREE.BoxGeometry(L, H, 0.003), plast); wl.position.set(0, H / 2, s * (D / 2 - 0.0015)); g.add(wl); });
        var rib = new THREE.BoxGeometry(0.0012, 0.012, D - 0.008), ribs = new THREE.InstancedMesh(rib, plast, o.slots + 1), m4 = new THREE.Matrix4();
        for (var i = 0; i <= o.slots; i++) { m4.makeTranslation(-L / 2 + 0.006 + i * pitch, 0.009, 0); ribs.setMatrixAt(i, m4); }
        ribs.instanceMatrix.needsUpdate = true; g.add(ribs);
        var n = Math.min(o.filled, o.slots);
        for (var k = 0; k < n; k++) {
          var sl = K.make("glass_slide", { seed: o.seed + k, smear: o.smear, stain: 0.6 });
          sl.rotation.set(0, Math.PI / 2, Math.PI / 2); sl.position.set(-L / 2 + 0.006 + (k + 0.5) * pitch, 0.003 + 0.0375, 0); g.add(sl);
        }
        if (o.lid) { var lid = new THREE.Mesh(slab(L, 0.003, D, 0.004), plast); lid.rotation.x = -Math.PI * 0.62; lid.position.set(0, H, -D / 2); lid.geometry.translate(0, 0, -D / 2); g.add(lid); }
        g.userData.count = n; g.userData.slots = o.slots; g.userData.pitch = pitch;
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
