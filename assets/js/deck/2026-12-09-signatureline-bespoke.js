/* deck/2026-12-09-signatureline-bespoke.js, the SPINE for the December 9th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * On December 4th, 2026 the Supreme Court of Texas gave final approval to a rewritten Rule 13 and amended appellate Rules 9 and 52.
 * From January 1st, 2027 a signature on a filing represents the signer verified its accuracy, including that its legal citations,
 * quotations and holdings are not fabricated, or ensured another attorney did. The court's comment says it was adopted
 * principally because of the improper use of artificial intelligence in filings (tx-2026-0419).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (watch), bespoke:true, the tone's grade and the accent. Each
 * frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, wet ink cyan, with its ONE meaning written in out/2026-12-09/accent.json and copied word for word
 * into every brief: the signer's ink, the mark a person lays on a filing after checking it.
 *
 * THE MODELS. Seven the kit lacks are built below (fountain_pen, desk_lamp, filing_leaf, reporter_volume, bookshelf, day_calendar,
 * steel_rule). Everything else is a kit model in ARSENAL.md. No legible text, no logo, no seal or emblem of a real court, no
 * likeness of a real person. Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("signatureline.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "signatureline", look: "v2", tone: "watch", bespoke: true,
    light: { az: -50, el: 32 },
    sky: { preset: "v2watch" },
    ground: "#5b3a29",
    material: "#f3e7d6",
    accent: "#1EB6F0",
    grade: TXLOOK.grade("watch")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261209; N.TONE = "watch"; N.P = TXLOOK.palette("watch"); N.INK = N.P.ink;
  N.ACCENT = 0x1eb6f0;        /* wet ink cyan: the signer's ink, the mark a person lays on a filing after checking it, and nothing else */
  N.PAPER = 0xf3e7d6; N.WALNUT = 0x5b3a29; N.BUCKRAM = 0x7a2e2a; N.BRASS = 0xc9a25a; N.FELT = 0x3b2e5a; N.PLUM = 0x4a2340; N.GRAPHITE = 0x3a3a44; N.MANILA = 0xe6cf98; N.KRAFT = 0xb88a55; N.STEEL = 0xc4c8cf;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent, a touch emissive so the grade can't mute it. Use it only for the signer's ink. */
  N.accentMat = function (K) { return K.mat("sl-accent", { color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: 0.3, metalness: 0.0, roughness: 0.18, clearcoat: 1 }, true); };
  N.brassMat = function (K) { return K.mat("sl-brass", { color: N.BRASS, metalness: 1, roughness: 0.32 }, true); };
  N.walnutMat = function (K) { return K.mat("sl-walnut", { color: N.WALNUT, metalness: 0, roughness: 0.5, clearcoat: 0.5 }, true); };
  N.paperMat = function (K) { return K.mat("sl-paper", { color: N.PAPER, metalness: 0, roughness: 0.92 }, true); };
  N.feltMat = function (K) { return K.mat("sl-felt", { color: N.FELT, metalness: 0, roughness: 1 }, true); };
  N.steelMat = function (K) { return K.mat("sl-steel", { color: N.STEEL, metalness: 1, roughness: 0.28 }, true); };

  /* a greeked page texture: rows of grey word blocks, nothing legible. rows, margin (px of 1024), seed */
  N.pageTex = function (THREE, o) {
    o = o || {};
    return N.canvasTex(THREE, 1024, 1322, function (g, w, h) {
      var r = N.rng(o.seed || 7);
      g.fillStyle = "#f3e7d6"; g.fillRect(0, 0, w, h);
      for (var k = 0; k < 9000; k++) { g.fillStyle = "rgba(120,96,70," + (r() * 0.05).toFixed(3) + ")"; g.fillRect(r() * w, r() * h, 2, 2); }   /* the bond's tooth */
      var top = o.top || 140, rows = o.rows || 22, lh = o.lh || 44, x0 = 130, x1 = w - 130;
      for (var i = 0; i < rows; i++) {
        var y = top + i * lh, x = x0 + (i % 7 === 0 ? 40 : 0), end = x1 - (i % 5 === 4 ? r() * 300 : r() * 40);
        while (x < end) { var ww = 18 + r() * 70; g.fillStyle = "rgba(58,58,68," + (0.55 + r() * 0.2).toFixed(2) + ")"; g.fillRect(x, y, Math.min(ww, end - x), 12); x += ww + 12; }
      }
      if (o.redline) { g.strokeStyle = "rgba(58,58,68,0.85)"; g.lineWidth = 4; for (var j = 0; j < 4; j++) { var yy = top + (3 + j * 4) * lh + 6; g.beginPath(); g.moveTo(x0 + 60, yy); g.lineTo(x0 + 420, yy); g.stroke(); } }
    });
  };

  /* THE MODELS the kit lacks, built here once under txkit.js conventions (metres, y up, origin on the ground at the footprint's
   * centre, front on +z, K.box with bevels, K.mat materials) so Phase 17 can lift them into assets/js/kit/ unchanged. Every one is
   * drawn to illustrate, to no maker's exact design, with no legible text, logo or emblem. */
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    var M = {
      paper: N.paperMat(K), brass: N.brassMat(K), walnut: N.walnutMat(K), felt: N.feltMat(K), steel: N.steelMat(K),
      plum: K.mat("sl-plum", { color: N.PLUM, metalness: 0.1, roughness: 0.22, clearcoat: 1, clearcoatRoughness: 0.1 }, true),
      nib: K.mat("sl-nib", { color: 0xd9dde3, metalness: 1, roughness: 0.18 }, true),
      nibGold: K.mat("sl-nibgold", { color: 0xd8b26a, metalness: 1, roughness: 0.22 }, true),
      graphite: K.mat("sl-graphite", { color: N.GRAPHITE, metalness: 0.2, roughness: 0.55 }, true),
      buckram: K.mat("sl-buckram", { color: N.BUCKRAM, metalness: 0, roughness: 0.82 }, true),
      label: K.mat("sl-label", { color: 0x15131c, metalness: 0, roughness: 0.6 }, true),
      gilt: K.mat("sl-gilt", { color: 0xcfa856, metalness: 1, roughness: 0.35 }, true),
      glass: K.mat("sl-glass", { color: 0xe8f0ff, metalness: 0, roughness: 0.02, transmission: 0.92, thickness: 0.02, transparent: true, opacity: 0.32, clearcoat: 1 }, true),
      bulb: K.mat("sl-bulb", { color: 0xffe2b8, emissive: 0xffd29a, emissiveIntensity: 2.2 }, true),
      shadeIn: K.mat("sl-shadein", { color: 0xfff1dc, emissive: 0xffc890, emissiveIntensity: 0.5, roughness: 0.6 }, true)
    };
    N.M = M;

    /* FOUNTAIN PEN: lathed resin barrel and cap, a clip, a steel two tone nib with a slit and breather hole. Lies along +x.
     * o.capped false shows the nib; o.wet adds a bead of the signer's ink at the tip. */
    K.define("fountain_pen", {
      size: [0.142, 0.013, 0.013],
      options: { capped: false, posted: true, wet: false },
      note: "A fountain pen, 0.142 m, lying along +x with the nib at +x. userData.tip is the nib point.",
      make: function (o) {
        var g = new THREE.Group(), r = 0.0065;
        var barrel = TXT.lathe([[0, 0], [r * 0.7, 0.002], [r, 0.01], [r, 0.07], [r * 0.92, 0.082], [r * 0.6, 0.09], [0, 0.092]], M.plum, { segments: 48 });
        barrel.rotation.z = Math.PI / 2; barrel.position.x = 0.03; g.add(barrel);
        var ring = new THREE.Mesh(new THREE.TorusGeometry(r * 1.01, 0.0006, 8, 40), M.brass); ring.rotation.y = Math.PI / 2; ring.position.x = -0.04 + 0.03; g.add(ring);
        var section = TXT.lathe([[0, 0], [r * 0.82, 0], [r * 0.7, 0.012], [r * 0.6, 0.018], [0, 0.018]], M.graphite, { segments: 40 });
        section.rotation.z = -Math.PI / 2; section.position.x = 0.03 + 0.0; g.add(section);
        /* the nib: a curved shield tapering to a point, with a slit and breather hole */
        var shape = new THREE.Shape(); shape.moveTo(-0.0045, 0); shape.quadraticCurveTo(-0.0048, 0.012, 0, 0.022); shape.quadraticCurveTo(0.0048, 0.012, 0.0045, 0); shape.lineTo(-0.0045, 0);
        var nibGeo = new THREE.ExtrudeGeometry(shape, { depth: 0.0004, bevelEnabled: false });
        var nib = new THREE.Mesh(nibGeo, M.nib); nib.rotation.z = -Math.PI / 2; nib.rotation.x = Math.PI / 2; nib.position.set(0.046, 0.0, 0); g.add(nib);
        var inlay = new THREE.Mesh(new THREE.CircleGeometry(0.0022, 24), M.nibGold); inlay.rotation.x = -Math.PI / 2; inlay.position.set(0.053, 0.0006, 0); g.add(inlay);
        var hole = new THREE.Mesh(new THREE.CircleGeometry(0.0006, 12), M.label); hole.rotation.x = -Math.PI / 2; hole.position.set(0.058, 0.0008, 0); g.add(hole);
        var slit = new THREE.Mesh(new THREE.BoxGeometry(0.009, 0.0003, 0.0002), M.label); slit.position.set(0.0635, 0.0006, 0); g.add(slit);
        if (o.posted) { var cap = TXT.lathe([[0, 0], [r * 1.12, 0.001], [r * 1.12, 0.05], [r * 0.8, 0.056], [0, 0.057]], M.plum, { segments: 48 });
          cap.rotation.z = Math.PI / 2; cap.position.x = -0.02; g.add(cap);
          var clip = K.box(0.038, 0.0012, 0.0024, M.brass, -0.045, r * 1.12, 0, 0.0006, g); }
        var tip = new THREE.Object3D(); tip.position.set(0.068, 0.0, 0); g.add(tip); g.userData.tip = tip;
        if (o.wet) { var bead = new THREE.Mesh(new THREE.SphereGeometry(0.0016, 20, 14), N.accentMat(K)); bead.scale.y = 0.45; bead.position.set(0.0685, -0.0006, 0); g.add(bead); }
        g.position.y = r; var outer = new THREE.Group(); outer.add(g); outer.userData.tip = tip; outer.userData.keepOrigin = true;
        return shade(outer);
      }
    });

    /* DESK LAMP: a brushed brass articulated lamp, weighted base, two arms, a cone shade, an emissive bulb. o.light adds a
     * warm spot that IS the frame's key (castShadow), aimed down the shade's axis. userData.bulb, userData.spot */
    K.define("desk_lamp", {
      size: [0.18, 0.42, 0.3],
      options: { reach: 0.28, lift: 0.3, light: 6, color: 0xffd2a0, angle: 0.7, shadeColor: 0x2c4a3a },
      note: "A brass articulated desk lamp, 0.42 m, base on the ground, shade reaching toward +z. userData.bulb is the bulb's world anchor.",
      make: function (o) {
        var g = new THREE.Group();
        K.cyl(0.075, 0.08, 0.018, M.brass, 0, 0, 0, 48, g);
        K.cyl(0.012, 0.014, 0.012, M.brass, 0, 0.018, 0, 20, g);
        var a1 = K.bar([0, 0.03, 0], [0, o.lift, o.reach * 0.35], 0.0055, M.brass, 16, g);
        var knuckle = new THREE.Mesh(new THREE.SphereGeometry(0.011, 20, 14), M.brass); knuckle.position.set(0, o.lift, o.reach * 0.35); g.add(knuckle);
        var tipP = [0, o.lift - 0.03, o.reach];
        K.bar([0, o.lift, o.reach * 0.35], tipP, 0.0048, M.brass, 16, g);
        var shadeM = K.mat("sl-shade-" + o.shadeColor.toString(16), { color: o.shadeColor, metalness: 0.4, roughness: 0.35, clearcoat: 0.8 }, true);
        var shade_ = TXT.lathe([[0.012, 0], [0.03, 0.01], [0.07, 0.075], [0.072, 0.08]], shadeM, { segments: 48 });
        shade_.material.side = THREE.DoubleSide; shade_.rotation.x = Math.PI * 0.82; shade_.position.set(tipP[0], tipP[1], tipP[2]); g.add(shade_);
        var bulb = new THREE.Mesh(new THREE.SphereGeometry(0.022, 20, 14), M.bulb); bulb.position.set(tipP[0], tipP[1] - 0.03, tipP[2] + 0.012); g.add(bulb);
        g.userData.bulb = bulb;
        if (o.light) {
          var sp = new THREE.SpotLight(o.color, o.light, 3, o.angle, 0.7, 2); sp.position.copy(bulb.position); sp.castShadow = true; sp.shadow.mapSize.set(2048, 2048); sp.shadow.bias = -0.0004; sp.shadow.normalBias = 0.01; sp.shadow.radius = 4;
          var t = new THREE.Object3D(); t.position.set(tipP[0], 0, tipP[2] + 0.18); g.add(t); sp.target = t; g.add(sp); g.userData.spot = sp;
        }
        g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* FILING LEAF: one letter sheet 0.216 x 0.279 m lying flat on the ground, front edge toward +z, with a seeded curl, greeked
     * rows, optional cyan margin ticks (marginTicks, the signer's ink), signature lines (sigLines, graphite rules), a signature
     * (signed, a dry cyan stroke on the first line) and redline marks. userData.ticks counts the tick meshes, userData.lines
     * the signature line meshes. */
    K.define("filing_leaf", {
      size: [0.216, 0.002, 0.279],
      options: { rows: 22, marginTicks: 0, tickRows: null, sigLines: 0, sigNames: true, signed: false, redline: false, curl: 0.004, seed: 3, ink: true, top: 140 },
      note: "A letter sheet lying flat, front edge +z. Ticks sit in the left margin beside greeked rows; signature lines in the lower third.",
      make: function (o) {
        var g = new THREE.Group(), W = 0.216, D = 0.279;
        var geo = new THREE.PlaneGeometry(W, D, 24, 30); geo.rotateX(-Math.PI / 2);
        var pos = geo.attributes.position, r = N.rng(o.seed);
        for (var i = 0; i < pos.count; i++) { var x = pos.getX(i), z = pos.getZ(i); var u = (x / W + 0.5), v = (z / D + 0.5);
          pos.setY(i, 0.0004 + o.curl * (Math.pow(u, 3) * 0.6 + Math.pow(1 - v, 4) * 0.5) + 0.0003 * Math.sin(u * 9 + o.seed)); }
        geo.computeVertexNormals();
        var mat = K.mat("sl-leaf-" + o.seed + "-" + o.rows + (o.redline ? "r" : "") + "-" + o.top, { map: N.pageTex(THREE, { rows: o.rows, seed: o.seed, redline: o.redline, top: o.top }), metalness: 0, roughness: 0.9, side: THREE.DoubleSide }, true);
        var leaf = new THREE.Mesh(geo, mat); g.add(leaf);
        var lh = 0.279 * 44 / 1322, top = -D / 2 + 0.279 * (o.top + 6) / 1322;
        var ticks = [], rowsFor = o.tickRows || [];
        for (var t = 0; t < o.marginTicks; t++) {
          var row = rowsFor[t] != null ? rowsFor[t] : 2 + t * 4, zz = top + row * lh;
          var tick = new THREE.Group();
          var a = new THREE.Mesh(new THREE.BoxGeometry(0.0055, 0.0004, 0.0011), N.accentMat(K)); a.rotation.y = -0.7; a.position.set(-0.0022, 0, 0.0012); tick.add(a);
          var b = new THREE.Mesh(new THREE.BoxGeometry(0.0105, 0.0004, 0.0011), N.accentMat(K)); b.rotation.y = 0.85; b.position.set(0.0028, 0, -0.0006); tick.add(b);
          tick.position.set(-W / 2 + 0.017, 0.0012, zz); g.add(tick); ticks.push(tick);
        }
        var lines = [];
        for (var s = 0; s < o.sigLines; s++) {
          var col = o.sigLines > 1 ? (s % 2) : 0, rowS = o.sigLines > 1 ? Math.floor(s / 2) : 0;
          var x0 = o.sigLines > 1 ? (col ? 0.045 : -0.06) : 0.04, z0 = o.sigLines > 1 ? -0.04 + rowS * 0.032 : 0.085;
          var ln = new THREE.Mesh(new THREE.BoxGeometry(o.sigLines > 1 ? 0.085 : 0.11, 0.0003, 0.0007), M.graphite); ln.position.set(x0, 0.0011, z0); g.add(ln); lines.push(ln);
          if (o.sigNames) { var nm = new THREE.Mesh(new THREE.BoxGeometry((o.sigLines > 1 ? 0.05 : 0.07) * (0.7 + r() * 0.3), 0.0002, 0.0016), K.mat("sl-greek", { color: 0x8a8378, roughness: 0.9 }, true)); nm.position.set(x0 - (o.sigLines > 1 ? 0.012 : 0.018), 0.001, z0 + 0.0055); g.add(nm); }
        }
        if (o.signed) {
          var pts = [], n = 40; for (var q = 0; q <= n; q++) { var tt = q / n; pts.push(new THREE.Vector3(-0.012 + tt * 0.1, 0.0016, 0.081 - 0.006 * Math.sin(tt * 14) * (1 - tt * 0.5) - 0.004 * Math.sin(tt * 5))); }
          var sig = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 120, 0.00055, 6, false), K.mat("sl-dryink", { color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: 0.2, roughness: 0.6 }, true)); g.add(sig);
          g.userData.signature = sig;
          if (!o.sigLines) { var ln1 = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.0003, 0.0007), M.graphite); ln1.position.set(0.04, 0.0011, 0.085); g.add(ln1); lines.push(ln1); }
        }
        g.userData.ticks = ticks; g.userData.lines = lines; g.userData.keepOrigin = true;
        return shade(g);
      }
    });

    /* REPORTER VOLUME: a law reporter, 0.26 h x 0.17 deep x 0.06 thick, standing on its tail edge, spine facing +z: oxblood
     * buckram, two black spine labels with blind gilt rules, a rounded spine. o.ghost makes a clear glass shell with nothing inside. */
    K.define("reporter_volume", {
      size: [0.06, 0.26, 0.17],
      options: { ghost: false, thick: 0.06, color: null, seed: 1 },
      note: "A case reporter standing upright, spine toward +z. ghost is a clear glass volume with nothing inside.",
      make: function (o) {
        var g = new THREE.Group(), T = o.thick, r = N.rng(o.seed);
        var body = o.ghost ? M.glass : (o.color ? K.mat("sl-buck-" + o.color.toString(16), { color: o.color, roughness: 0.82 }, true) : M.buckram);
        var cover = TXT.roundedBox(T, 0.26, 0.17, 0.004, body); cover.position.y = 0.13; g.add(cover);
        if (!o.ghost) {
          var block = K.box(T - 0.006, 0.25, 0.006, M.paper, 0, 0.005, -0.084, 0, g);
          var spine = new THREE.Mesh(new THREE.CylinderGeometry(T / 2, T / 2, 0.26, 24, 1, false, -Math.PI / 2, Math.PI), body); spine.position.set(0, 0.13, 0.085); spine.scale.z = 0.25; g.add(spine);
          [0.19, 0.145].forEach(function (y, k) { var lb = TXT.roundedBox(T * 0.78, k ? 0.03 : 0.04, 0.004, 0.0015, M.label); lb.position.set(0, y, 0.089); g.add(lb);
            [-1, 1].forEach(function (s) { var rule = new THREE.Mesh(new THREE.BoxGeometry(T * 0.7, 0.0012, 0.001), M.gilt); rule.position.set(0, y + s * (k ? 0.017 : 0.022), 0.0905); g.add(rule); }); });
          [0.03, 0.235].forEach(function (y) { var band = new THREE.Mesh(new THREE.BoxGeometry(T * 0.86, 0.002, 0.001), M.gilt); band.position.set(0, y, 0.0905); g.add(band); });
        } else { var rim = new THREE.Mesh(new THREE.BoxGeometry(T * 0.98, 0.258, 0.168), M.glass); rim.position.y = 0.13; g.add(rim); }
        g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* BOOKSHELF: a walnut library bay, 1.0 w x 2.2 h x 0.32 d, five shelves filled with reporter_volume, faces +z. o.ghostAt
     * [shelf, slot] puts one ghost volume; o.gapAt leaves one empty slot. userData.ghost is the ghost volume. */
    K.define("bookshelf", {
      size: [1.0, 2.2, 0.32],
      options: { w: 1.0, h: 2.2, shelves: 5, ghostAt: null, gapAt: null, seed: 4 },
      note: "A walnut bay of law reporters. ghostAt [shelf, slot] sets one clear glass volume.",
      make: function (o) {
        var g = new THREE.Group(), r = N.rng(o.seed), t = 0.025;
        [-1, 1].forEach(function (s) { K.box(t, o.h, 0.32, M.walnut, s * (o.w / 2 - t / 2), 0, 0, 0.004, g); });
        K.box(o.w, t, 0.32, M.walnut, 0, o.h - t, 0, 0.004, g); K.box(o.w, 0.08, 0.32, M.walnut, 0, 0, 0, 0.004, g);
        K.box(o.w - 2 * t, o.h - 0.1, 0.01, M.walnut, 0, 0.08, -0.155, 0, g);
        var pitch = (o.h - 0.1) / o.shelves, inner = o.w - 2 * t;
        for (var s = 0; s < o.shelves; s++) {
          var y = 0.08 + s * pitch; if (s) K.box(inner, 0.022, 0.3, M.walnut, 0, y - 0.022, 0.0, 0.003, g);
          var x = -inner / 2 + 0.004, slot = 0;
          while (x < inner / 2 - 0.07) {
            var th = 0.05 + r() * 0.02, ghost = o.ghostAt && o.ghostAt[0] === s && o.ghostAt[1] === slot, gap = o.gapAt && o.gapAt[0] === s && o.gapAt[1] === slot;
            if (!gap) { var v = K.make("reporter_volume", { ghost: ghost, thick: th, seed: s * 31 + slot, color: [N.BUCKRAM, 0x6e2826, 0x823430][slot % 3] }); v.position.set(x + th / 2, y, 0.06); g.add(v); if (ghost) g.userData.ghost = v; }
            x += th + 0.0015; slot++;
          }
        }
        g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* DAY CALENDAR: a tear-off day pad 0.11 x 0.14 m on a brass easel, EXACTLY `sheets` leaves at 0.1 mm a leaf, with one torn
     * stub on top. userData.sheets is the count built. */
    K.define("day_calendar", {
      size: [0.13, 0.17, 0.08],
      options: { sheets: 10, pitch: 0.0001 },
      note: "A tear-off day calendar of exactly `sheets` leaves on a brass easel, leaning back, front +z.",
      make: function (o) {
        if (!(o.sheets > 0)) throw new Error("day_calendar needs a sheet count");
        var g = new THREE.Group(), lean = new THREE.Group(); lean.rotation.x = -0.28; lean.position.set(0, 0.012, 0.0); g.add(lean);
        K.box(0.13, 0.006, 0.06, M.brass, 0, 0, -0.01, 0.002, g);
        K.box(0.12, 0.15, 0.004, M.brass, 0, 0, -0.006, 0.003, lean);
        var thick = o.sheets * o.pitch, edgeMat = K.mat("sl-calendar-edge", { color: 0xefe3cf, roughness: 0.95 }, true);
        for (var i = 0; i < o.sheets; i++) {   /* every leaf is its own slab, so the count is in the geometry */
          var leaf = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.135, o.pitch * 0.92), i === o.sheets - 1 ? N.paperMat(K) : edgeMat);
          leaf.position.set(0, 0.075, i * o.pitch + o.pitch / 2); lean.add(leaf);
        }
        K.box(0.112, 0.012, thick + 0.003, M.brass, 0, 0.142, thick / 2, 0.002, lean);
        var stub = K.box(0.11, 0.006, 0.0003, N.paperMat(K), 0, 0.136, thick + 0.0004, 0, lean); stub.rotation.x = 0.2;
        var face = new THREE.Mesh(new THREE.PlaneGeometry(0.1, 0.11), K.mat("sl-calface", { map: N.canvasTex(THREE, 256, 282, function (c, w, h) { c.fillStyle = "#f3e7d6"; c.fillRect(0, 0, w, h); c.fillStyle = "#7a2e2a"; c.fillRect(0, 0, w, 54); c.fillStyle = "rgba(58,58,68,0.8)"; c.fillRect(70, 110, 116, 90); }), roughness: 0.9 }, true));
        face.position.set(0, 0.07, thick + 0.0003); lean.add(face);
        g.userData.sheets = o.sheets; g.userData.keepOrigin = true; return shade(g);
      }
    });

    /* STEEL RULE: a machinist's rule, `length` m long, 0.03 wide, 1.2 mm thick, satin steel, engraved graduations every
     * `every` units of `units` total, and brass stop blocks clamped at the unit positions in `stops`. Lies along +x from x=0.
     * userData.stops are the block meshes, userData.pitch the metres per unit. */
    K.define("steel_rule", {
      size: [1.0, 0.012, 0.03],
      options: { length: 1.0, units: 100, every: 7, stops: [], notch: null, width: 0.03 },
      note: "A machinist's steel rule along +x from its origin, graduated in `units`, with brass stop blocks at `stops` and an optional notch.",
      make: function (o) {
        var g = new THREE.Group(), pitch = o.length / o.units, w = o.width;
        K.box(o.length, 0.0012, w, M.steel, o.length / 2, 0, 0, 0.0004, g);
        var gm = K.mat("sl-grad", { color: 0x2a2d36, metalness: 0.6, roughness: 0.5 }, true);
        for (var u = 0; u <= o.units; u += o.every) { var big = (u % (o.every * 4) === 0), tk = new THREE.Mesh(new THREE.BoxGeometry(0.0006, 0.0002, big ? w * 0.55 : w * 0.3), gm); tk.position.set(u * pitch, 0.0012, w / 2 - (big ? w * 0.275 : w * 0.15)); g.add(tk); }
        var stops = [];
        o.stops.forEach(function (s) {
          var blk = new THREE.Group(); K.box(0.012, 0.011, w + 0.008, M.brass, 0, 0, 0, 0.0012, blk);
          var screw = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.006, 24), M.brass); screw.position.set(0, 0.014, 0); blk.add(screw);
          for (var k = 0; k < 12; k++) { var kn = new THREE.Mesh(new THREE.BoxGeometry(0.0006, 0.006, 0.0012), M.graphite); var a = k / 12 * Math.PI * 2; kn.position.set(Math.cos(a) * 0.0041, 0.014, Math.sin(a) * 0.0041); kn.rotation.y = -a; blk.add(kn); }
          blk.position.set(s * pitch, 0, 0); g.add(blk); stops.push(blk);
        });
        if (o.notch != null) { var nt = new THREE.Mesh(new THREE.BoxGeometry(0.0016, 0.0004, w * 0.8), K.mat("sl-notch", { color: 0xf3e7d6, roughness: 0.4, metalness: 0.2 }, true)); nt.position.set(o.notch * pitch, 0.0013, 0); g.add(nt); g.userData.notch = nt; }
        g.userData.stops = stops; g.userData.pitch = pitch; g.userData.keepOrigin = true; return shade(g);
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
