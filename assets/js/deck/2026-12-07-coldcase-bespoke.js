/* deck/2026-12-07-coldcase-bespoke.js, the SPINE for the December 7th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Galveston police are testing Veritone Investigate, an AI evidence search platform, on cold case homicides. The vendor
 * announced the selection on November 19th, 2026. A Houston station reported roughly 100 unsolved homicides and four uploaded
 * so far, and that every lead the platform flags is still checked by an investigator (tx-2026-0414).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (people), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT. Bluebonnet, N.ACCENT below, with its ONE meaning written in out/2026-12-07/accent.json and copied word for word
 * into every brief: a cold case homicide uploaded to the platform.
 *
 * THE MODELS. Four the kit lacks are built below (records_box, records_shelf, records_cart, seawall). Everything else is a kit
 * model in ARSENAL.md. No legible text, no logo, no likeness of a real person, no face of a victim or suspect. Every count a
 * frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("coldcase.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "coldcase", look: "v2", tone: "people", bespoke: true,
    light: { az: -55, el: 38 },
    sky: { preset: "v2people" },
    ground: "#c8a77c",
    material: "#2f5f86",
    accent: "#5446C0",
    grade: TXLOOK.grade("people")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261207; N.TONE = "people"; N.P = TXLOOK.palette("people"); N.INK = N.P.ink;
  N.ACCENT = 0x4e5fa8;        /* bluebonnet (the base material; lit and graded it reads #5446C0, the declared accent): a cold case homicide uploaded to the platform, and nothing else */
  N.KRAFT = 0xc49a6c; N.STEEL = 0x2f5f86; N.GALV = 0xb8c2ca; N.CONCRETE = 0xcfc6b8; N.CARD = 0xf3ead8; N.WALNUT = 0x6b4a33; N.GULF = 0x4f7f6e; N.INKLINE = 0x2a1e3e; N.PAPER = 0xf4ead8;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent, emissive so the grade can't mute it. Use it only for what accent.json says it means. */
  N.accentMat = function (K) { return K.mat("cc-accent", { color: 0x2c3a96, emissive: 0x1c2470, emissiveIntensity: 0.12, metalness: 0.0, roughness: 0.62 }, true); };
  N.kraftMat = function (K) { return K.mat("cc-kraft", { color: N.KRAFT, metalness: 0, roughness: 0.88, sheen: 0.3, sheenColor: 0xe8c9a0 }, true); };
  N.steelMat = function (K) { return K.mat("cc-steel", { color: N.STEEL, metalness: 0.45, roughness: 0.42, clearcoat: 0.3 }, true); };
  N.galvMat = function (K) { return K.mat("cc-galv", { color: N.GALV, metalness: 1, roughness: 0.42 }, true); };
  N.concreteMat = function (K) { return K.mat("cc-concrete", { color: N.CONCRETE, metalness: 0, roughness: 0.95 }, true); };
  N.cardMat = function (K) { return K.mat("cc-card", { color: N.CARD, metalness: 0, roughness: 0.9 }, true); };
  N.walnutMat = function (K) { return K.mat("cc-walnut", { color: N.WALNUT, metalness: 0, roughness: 0.5, clearcoat: 0.5 }, true); };
  N.inkMat = function (K) { return K.mat("cc-ink", { color: N.INKLINE, metalness: 0, roughness: 0.6 }, true); };

  /* THE MODELS the kit lacks, built here once under txkit.js conventions (metres, y up, origin on the ground at the
   * footprint's centre, front on +z, K.box with bevels, K.mat materials) so Phase 17 can lift them into assets/js/kit/
   * unchanged. Every one is drawn to illustrate, to no maker's exact design, with no legible text.
   *   records_box    a letter size records storage carton, kraft corrugated, lift-off lid, hand holes, blank label panel
   *   records_shelf  a boltless steel records shelving unit, punched uprights, particleboard decks, `boxes` per deck
   *   records_cart   a two shelf steel utility cart on four casters with a tube push handle
   *   seawall        a concave wave-return concrete seawall section with a stepped toe and a crest walk */
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    if (K.registry.records_box) return;
    K.define("records_box", {
      size: [0.39, 0.31, 0.26],
      options: { band: null, lid: "on", seed: 1 },
      note: "Letter size records storage carton, drawn to illustrate: kraft corrugated body with a flute edge, a lift-off lid with an overhang, hand holes on both ends, a blank label panel. band hex paints a 40 mm stripe round the lid. lid on | ajar | off.",
      make: function (o, r) {
        var g = new THREE.Group(), W = 0.39, H = 0.27, D = 0.26, k = N.kraftMat(K);
        var kraftDark = K.mat("cc-kraft-edge", { color: 0x8a6440, roughness: 0.9 });
        var hole = K.mat("cc-hole", { color: 0x3a2a1c, roughness: 0.95 });
        K.box(W, H, D, k, 0, 0, 0, 0.004, g);
        /* corrugation flute lines along the top edge, the cut board's edge */
        K.box(W + 0.001, 0.003, D + 0.001, kraftDark, 0, H - 0.003, 0, 0, g);
        [-1, 1].forEach(function (s) { K.box(0.002, 0.03, 0.09, hole, s * (W / 2 + 0.0005), H - 0.075, 0, 0.006, g); });
        /* label panel, blank */
        K.box(0.15, 0.06, 0.002, K.mat("cc-label", { color: 0xf2ecdf, roughness: 0.92 }), -0.06, 0.12, D / 2 + 0.001, 0.002, g);
        var lid = new THREE.Group();
        K.box(W + 0.012, 0.05, D + 0.012, k, 0, 0, 0, 0.004, lid);
        K.box(W + 0.014, 0.004, D + 0.014, kraftDark, 0, 0.0, 0, 0, lid);
        if (o.band != null) K.box(W + 0.015, 0.04, D + 0.015, K.mat("cc-band-" + o.band, { color: 0x2c3a96, emissive: 0x1c2470, emissiveIntensity: 0.12, roughness: 0.62 }, true), 0, 0.006, 0, 0.003, lid);
        if (o.lid === "ajar") { lid.position.set(0.02, H - 0.012, 0.03); lid.rotation.set(-0.12, (r() - 0.5) * 0.2, 0.08); g.add(lid); }
        else if (o.lid !== "off") { lid.position.set((r() - 0.5) * 0.006, H - 0.03, (r() - 0.5) * 0.006); lid.rotation.y = (r() - 0.5) * 0.03; g.add(lid); }
        g.userData.lid = lid;
        return g;
      }
    });
    K.define("records_shelf", {
      size: [1.22, 2.13, 0.46],
      options: { decks: 5, boxes: 3, fill: null, bands: [], color: null, seed: 1 },
      note: "Boltless steel records shelving unit, drawn to illustrate: four angle uprights with punched keyhole slots, beam rails, particleboard decks, `decks` levels of `boxes` records_box each. fill is how many boxes stand on it (default all), counted front left to back right per deck; bands is a list of slot indices whose box carries the accent band; empty slot indices go in `empty`.",
      make: function (o, r) {
        var g = new THREE.Group(), W = 1.22, D = 0.46, H = 2.13, n = Math.max(1, o.decks || 5), per = Math.max(1, o.boxes || 3);
        var steel = o.color != null ? K.mat("cc-shelf-" + o.color, { color: o.color, metalness: 0.45, roughness: 0.42 }, true) : N.steelMat(K);
        var board = K.mat("cc-board", { color: 0xd8b98c, roughness: 0.85 });
        var slot = K.mat("cc-slot", { color: 0x1a1426, roughness: 0.8 });
        [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (c) {
          var x = c[0] * (W / 2 - 0.02), z = c[1] * (D / 2 - 0.02);
          K.box(0.04, H, 0.04, steel, x, 0, z, 0.004, g);
          for (var y = 0.12; y < H - 0.05; y += 0.05) K.box(0.012, 0.022, 0.002, slot, x, y, z + c[1] * 0.0205, 0, g);
        });
        var empty = o.empty || [], bands = o.bands || [], idx = 0, fill = o.fill == null ? n * per : o.fill;
        for (var k = 0; k < n; k++) {
          var y0 = 0.1 + k * ((H - 0.25) / (n - 1 || 1));
          [-1, 1].forEach(function (s) { K.box(W, 0.035, 0.03, steel, 0, y0 - 0.035, s * (D / 2 - 0.02), 0.003, g); });
          K.box(W - 0.06, 0.018, D - 0.04, board, 0, y0 - 0.018, 0, 0.002, g);
          if (k === n - 1) continue;
          for (var j = 0; j < per; j++, idx++) {
            if (idx >= fill || empty.indexOf(idx) >= 0) continue;
            var b = K.make("records_box", { band: bands.indexOf(idx) >= 0 ? N.ACCENT : null, seed: idx * 7 + 3 });
            b.rotation.y = Math.PI / 2 + (r() - 0.5) * 0.04;
            b.position.set(-W / 2 + 0.03 + (j + 0.5) * ((W - 0.06) / per), y0, (r() - 0.5) * 0.02);
            g.add(b);
          }
        }
        g.userData.slots = idx;
        return g;
      }
    });
    K.define("records_cart", {
      size: [0.95, 0.98, 0.5],
      options: { color: null, seed: 1 },
      note: "Two shelf steel utility cart, drawn to illustrate: lipped steel trays, four corner posts, a tube push handle, four 100 mm swivel casters. userData.top is the top tray's height for loading.",
      make: function (o, r) {
        var g = new THREE.Group(), W = 0.95, D = 0.5, steel = o.color != null ? K.mat("cc-cart-" + o.color, { color: o.color, metalness: 0.4, roughness: 0.45 }, true) : K.finish.steelPaint(0x3c4a5c);
        var rub = K.finish.rubber(), chrome = K.finish.chrome();
        [0.3, 0.82].forEach(function (y) { K.box(W, 0.02, D, steel, 0, y, 0, 0.004, g); [-1, 1].forEach(function (s) { K.box(W, 0.04, 0.012, steel, 0, y + 0.02, s * (D / 2 - 0.006), 0.003, g); K.box(0.012, 0.04, D, steel, s * (W / 2 - 0.006), y + 0.02, 0, 0.003, g); }); });
        [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (c) {
          K.box(0.025, 0.74, 0.025, steel, c[0] * (W / 2 - 0.02), 0.12, c[1] * (D / 2 - 0.02), 0.004, g);
          var w = K.cyl(0.05, 0.05, 0.035, rub, 0, 0, 0, 20); w.rotation.z = Math.PI / 2; w.position.set(c[0] * (W / 2 - 0.05), 0.05, c[1] * (D / 2 - 0.05)); g.add(w);
          K.box(0.05, 0.03, 0.05, chrome, c[0] * (W / 2 - 0.05), 0.09, c[1] * (D / 2 - 0.05), 0.004, g);
        });
        K.bar([-W / 2 - 0.02, 0.85, -D / 2 + 0.03], [-W / 2 - 0.02, 1.0, -D / 2 + 0.03], 0.012, chrome, 10, g);
        K.bar([-W / 2 - 0.02, 0.85, D / 2 - 0.03], [-W / 2 - 0.02, 1.0, D / 2 - 0.03], 0.012, chrome, 10, g);
        K.bar([-W / 2 - 0.02, 1.0, -D / 2 + 0.03], [-W / 2 - 0.02, 1.0, D / 2 - 0.03], 0.014, rub, 10, g);
        g.userData.top = 0.86;
        return g;
      }
    });
    K.define("seawall", {
      size: [60, 5.2, 9],
      options: { length: 60, height: 5.2, walk: 4.9, stain: 1.2, seed: 1 },
      note: "A concave wave-return concrete seawall section, drawn to illustrate the upper Texas coast's: a curved face rising from a stepped toe on the beach side (+z) to a crest walk `walk` m wide, a low curb at the walk's landward edge, board form lines on the face, and a darker tide stain band `stain` m up the face. length runs along x.",
      make: function (o, r) {
        var g = new THREE.Group(), L = o.length || 60, H = o.height || 5.2, Wk = o.walk || 4.9, st = o.stain == null ? 1.2 : o.stain;
        var conc = K.mat("cc-seawall", { color: 0xd8cfbf, roughness: 0.9, map: K.tex("concrete") });
        var stain = K.mat("cc-seawall-stain", { color: 0x8f8574, roughness: 0.95, map: K.tex("concrete") });
        /* the concave face as a profile in (z, y), extruded along x */
        var sh = new THREE.Shape(), pts = [];
        for (var i = 0; i <= 24; i++) { var t = i / 24, y = t * H, z = 3.2 * Math.pow(1 - t, 1.6) - 0.6 * Math.sin(t * Math.PI) * 0.4 - (t > 0.9 ? (t - 0.9) * 4 : 0); pts.push([z, y]); }
        sh.moveTo(-Wk, 0); sh.lineTo(pts[0][0], 0);
        pts.forEach(function (p) { sh.lineTo(p[0], p[1]); });
        sh.lineTo(-Wk, H); sh.lineTo(-Wk, 0);
        var geo = new THREE.ExtrudeGeometry(sh, { depth: L, bevelEnabled: false, steps: 1 });
        geo.rotateY(Math.PI / 2); geo.translate(-L / 2, 0, 0); K.uvBox(geo, 3);
        var face = new THREE.Mesh(geo, conc); g.add(face);
        /* the tide stain, a thin skin following the lower face */
        var sh2 = new THREE.Shape(); sh2.moveTo(pts[0][0] + 0.02, 0);
        pts.filter(function (p) { return p[1] <= st; }).forEach(function (p) { sh2.lineTo(p[0] + 0.02, p[1]); });
        sh2.lineTo(pts[0][0] - 0.3, st); sh2.lineTo(pts[0][0] - 0.3, 0);
        var g2 = new THREE.ExtrudeGeometry(sh2, { depth: L, bevelEnabled: false }); g2.rotateY(Math.PI / 2); g2.translate(-L / 2, 0, 0); K.uvBox(g2, 3);
        g.add(new THREE.Mesh(g2, stain));
        /* stepped toe, form lines, the curb */
        K.box(L, 0.35, 0.9, conc, 0, 0, pts[0][0] + 0.45, 0.04, g);
        K.box(L, 0.2, 0.6, conc, 0, 0, pts[0][0] + 1.1, 0.04, g);
        for (var x = -L / 2 + 3; x < L / 2; x += 6) K.box(0.03, H * 0.8, 0.04, stain, x, 0.3, pts[6][0] + 0.02, 0, g);
        K.box(L, 0.18, 0.25, conc, 0, H, -Wk + 0.15, 0.04, g);
        g.userData.keepOrigin = true; g.userData.crestY = H; g.userData.toeZ = pts[0][0];
        return g;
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
