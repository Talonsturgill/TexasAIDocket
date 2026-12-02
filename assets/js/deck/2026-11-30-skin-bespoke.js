/* deck/2026-11-30-skin-bespoke.js, the SPINE for the November 30th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Rice University and Sungkyunkwan University build a stretchable skin sensor that separates stretching, bending and
 * temperature in its own silicon before a deep learning model reads it (tx-2026-0266).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (wonder), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT. Dusk ember #B4664F means ONE thing: heat, the temperature the sensor reads apart from strain (the hot
 * plate's top, the temperature tuned elements, the heated metal plate). Never on a miss, a lead, a rack, a dimple or a person.
 * THE MATERIAL CODE. Clear peach elastomer (CH.elastomerMat) is the skin. Iridescent violet silicon (CH.siliconMat) is a
 * sensing element. Gold (CH.goldMat) is a contact or a lead. Machined steel and aluminium are the lab's own instruments.
 *
 * THE MODELS the kit lacks, in the kit's conventions (metres, y up, origin on the ground, front on +z) so Phase 17 can
 * queue the lift: skin_patch, fingertip, radio_board, metal_plate, sponge, eraser, pen, earbud, nail_clipper, shim.
 * They are BASIC and true size; a frame refines them in its own code and never edits this file. Everything drawn is drawn
 * to illustrate: no legible text, no logo, no likeness of a real person. Every count a frame draws is read from
 * window.FIG in that frame's own code. The chassis types no figure.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("skin.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "skin", look: "v2", tone: "wonder", bespoke: true,
    light: { az: -40, el: 34 },
    sky: { preset: "v2wonder" },
    ground: "#f2c9a8",
    material: "#f2c9a8",
    accent: "#B4664F",
    grade: TXLOOK.grade("wonder")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261130; N.TONE = "wonder"; N.P = TXLOOK.palette("wonder"); N.INK = N.P.ink;
  N.ACCENT = 0xb4664f;        /* dusk ember: heat, the temperature the sensor reads apart from strain, and nothing else */
  N.ELASTOMER = 0xf2c9a8; N.SILICON = 0x5b4bb0; N.GOLD = 0xd4a24c; N.COBALT = 0x2b4fa8; N.STEEL = 0x9fb3c8;
  N.ALU = 0xb8c6d6; N.SKIN = 0xd9a184; N.NAIL = 0xe9c3b4; N.GREENPCB = 0x1f6b4a; N.FELT = 0x7f9a86;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as a warm heated enamel: albedo first, a little emissive so heat reads at feed size */
  N.emberMat = function (K) { return K.mat("sk-ember", { color: 0xb4664f, metalness: 0.2, roughness: 0.35, emissive: 0xc8603a, emissiveIntensity: 0.45, clearcoat: 0.5 }, true); };
  /* the skin: water clear elastomer with a peach cast */
  N.elastomerMat = function (K) { return K.mat("sk-elast", { color: 0xffe2cc, metalness: 0, roughness: 0.12, transmission: 0.85, thickness: 0.002, ior: 1.41, attenuationColor: 0xf2b48a, attenuationDistance: 0.01, clearcoat: 1, clearcoatRoughness: 0.08, transparent: true, opacity: 0.92 }, true); };
  /* a sensing element: thin silicon with an oxide film, so its colour turns with view and direction */
  N.siliconMat = function (K) { return K.mat("sk-si", { color: N.SILICON, metalness: 0.6, roughness: 0.18, iridescence: 0.8, iridescenceIOR: 1.46, iridescenceThicknessRange: [180, 520] }, true); };
  N.goldMat = function (K) { return K.mat("sk-gold", { color: N.GOLD, metalness: 1, roughness: 0.28 }, true); };
  N.steelMat = function (K) { return K.mat("sk-steel", { color: N.STEEL, metalness: 1, roughness: 0.3 }, true); };
  N.aluMat = function (K) { return K.mat("sk-alu", { color: N.ALU, metalness: 1, roughness: 0.38 }, true); };
  N.skinMat = function (K) { return K.mat("sk-skin", { color: N.SKIN, metalness: 0, roughness: 0.55, sheen: 0.6, sheenColor: 0xffc9b0, sheenRoughness: 0.5, transmission: 0.08, thickness: 0.01, attenuationColor: 0xd04a30, attenuationDistance: 0.02 }, true); };

  /* THE MODELS THE KIT LACKS. A frame calls nothing: CH.boot installs them. All in metres. */
  N.installKit = function (K, THREE, TXT) {
    if (K.registry && K.registry.skin_patch) return;
    N.T = THREE;
    var shadowAll = function (g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; };
    var mat = function (n, o) { return K.mat(n, o, true); };
    /* a serpentine ribbon in the x-z plane as a tube along a meander, `len` long, `amp` wide, `turns` periods */
    var serp = function (len, amp, turns, r, m) {
      var pts = [], n = Math.max(24, turns * 24);
      for (var i = 0; i <= n; i++) { var t = i / n; pts.push(new THREE.Vector3(-len / 2 + t * len, 0, Math.sin(t * turns * Math.PI * 2) * amp)); }
      return new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), n * 2, r, 6, false), m);
    };
    N.serp = serp;

    /* SKIN PATCH. A 30 x 20 mm elastomer slab 1.2 mm thick with two planes of silicon serpentines and gold pads on one
     * edge. Options: explode (metres between layers, 0 assembled), layers (planes, default 2), leads (gold leads out). */
    K.define("skin_patch", {
      size: [0.03, 0.0012, 0.02],
      options: { explode: 0, layers: 2, leads: 3, w: 0.03, d: 0.02 },
      note: "A stretchable skin sensor: clear elastomer with planes of iridescent silicon serpentines along different axes and gold contact pads. Illustrative, not measured.",
      make: function (o) {
        o = Object.assign({ explode: 0, layers: 2, leads: 3, w: 0.03, d: 0.02 }, o || {});
        var g = new THREE.Group(), el = N.elastomerMat(K), si = N.siliconMat(K), au = N.goldMat(K), t = 0.0004, y = 0;
        for (var L = 0; L <= o.layers; L++) {
          var slab = TXT.roundedBox(o.w, t, o.d, 0.0001, el); slab.position.y = y + t / 2; g.add(slab); y += t + o.explode;
          if (L === o.layers) break;
          var plane = new THREE.Group(), rows = 4;
          for (var r = 0; r < rows; r++) {
            var s = serp(o.w * 0.7, 0.0008, 6, 0.00012, si);
            if (L % 2) { s.rotation.y = Math.PI / 2; s.position.x = -o.w * 0.25 + r * o.w * 0.16; } else { s.position.z = -o.d * 0.3 + r * o.d * 0.2; }
            plane.add(s);
          }
          plane.position.y = y + 0.00012; g.add(plane); y += 0.0003 + o.explode;
        }
        for (var p = 0; p < o.leads; p++) {
          var pad = TXT.roundedBox(0.0025, 0.0002, 0.0018, 0.00005, au); pad.position.set(-o.w * 0.3 + p * o.w * 0.3, y, o.d / 2 - 0.0016); g.add(pad);
        }
        return shadowAll(g);
      }
    });

    /* FINGERTIP. The distal segment of an index finger, 18 mm across the pad, 30 mm long, pad down (-y), tip toward +z,
     * a nail plate on top. Built as a lathe with a flattened pad; a frame adds ridge detail with its own normal map. */
    K.define("fingertip", {
      size: [0.018, 0.016, 0.05],
      options: { length: 0.05, press: 0 },
      note: "An index fingertip with nail plate, pad down. Refine with ridges and sheen in the frame. Never a whole hand.",
      make: function (o) {
        o = Object.assign({ length: 0.05, press: 0 }, o || {});
        var g = new THREE.Group(), pts = [];
        for (var i = 0; i <= 24; i++) { var t = i / 24, r = 0.009 * Math.sqrt(Math.sin(Math.min(1, t * 1.6) * Math.PI / 2)) * (1 - 0.06 * t); pts.push(new THREE.Vector2(Math.max(0.0005, r), t * o.length)); }
        var geo = new THREE.LatheGeometry(pts, 48); geo.rotateX(-Math.PI / 2); geo.translate(0, 0, o.length);
        var pos = geo.attributes.position; for (var k = 0; k < pos.count; k++) { var yy = pos.getY(k); if (yy < 0) pos.setY(k, yy * (0.72 - o.press * 0.2)); }
        geo.computeVertexNormals();
        var f = new THREE.Mesh(geo, N.skinMat(K)); f.position.y = 0.0075; g.add(f);
        var nail = TXT.roundedBox(0.0115, 0.0008, 0.013, 0.0004, mat("sk-nail", { color: N.NAIL, roughness: 0.22, clearcoat: 1, clearcoatRoughness: 0.1 }));
        nail.position.set(0, 0.0075 + 0.0077, 0.0105); nail.rotation.x = -0.12; g.add(nail);
        return shadowAll(g);
      }
    });

    K.define("radio_board", {
      size: [0.025, 0.003, 0.015], options: {},
      note: "A small unbranded wireless board: green laminate, gold traces, one chip, an antenna meander. Illustrative.",
      make: function () {
        var g = new THREE.Group();
        var b = TXT.roundedBox(0.025, 0.0016, 0.015, 0.0003, mat("sk-pcb", { color: N.GREENPCB, roughness: 0.45, clearcoat: 0.6 })); b.position.y = 0.0008; g.add(b);
        var chip = TXT.roundedBox(0.006, 0.0012, 0.006, 0.0002, mat("sk-chip", { color: 0x1b1d2a, roughness: 0.4 })); chip.position.set(-0.004, 0.0022, 0); g.add(chip);
        var ant = serp(0.008, 0.0012, 4, 0.0002, N.goldMat(K)); ant.position.set(0.007, 0.0017, 0); g.add(ant);
        return shadowAll(g);
      }
    });
    K.define("metal_plate", {
      size: [0.05, 0.003, 0.05], options: { heated: false, size: 0.05 },
      note: "A small square aluminium test plate; heated:true carries the ember accent on its top face.",
      make: function (o) {
        o = Object.assign({ heated: false, size: 0.05 }, o || {});
        var g = new THREE.Group(), p = TXT.roundedBox(o.size, 0.003, o.size, 0.0006, o.heated ? N.emberMat(K) : N.aluMat(K)); p.position.y = 0.0015; g.add(p);
        return shadowAll(g);
      }
    });
    K.define("sponge", { size: [0.09, 0.025, 0.06], options: {}, note: "A cellulose kitchen sponge, yellow, pores in a frame-made bump map.",
      make: function () { var g = new THREE.Group(), s = TXT.roundedBox(0.09, 0.025, 0.06, 0.004, mat("sk-sponge", { color: 0xf2c94c, roughness: 0.95 })); s.position.y = 0.0125; g.add(s); return shadowAll(g); } });
    K.define("eraser", { size: [0.05, 0.012, 0.02], options: {}, note: "A pink rubber eraser with bevelled ends.",
      make: function () { var g = new THREE.Group(), s = TXT.roundedBox(0.05, 0.012, 0.02, 0.002, mat("sk-eraser", { color: 0xf09aa8, roughness: 0.8 })); s.position.y = 0.006; g.add(s); return shadowAll(g); } });
    K.define("pen", { size: [0.14, 0.01, 0.01], options: {}, note: "A plain ballpoint pen lying along x, unbranded.",
      make: function () {
        var g = new THREE.Group(), body = new THREE.Mesh(new THREE.CylinderGeometry(0.0048, 0.0048, 0.12, 24), mat("sk-pen", { color: 0x2b4fa8, roughness: 0.3, clearcoat: 0.8 }));
        body.rotation.z = Math.PI / 2; body.position.y = 0.005; g.add(body);
        var tip = new THREE.Mesh(new THREE.ConeGeometry(0.0048, 0.02, 24), N.steelMat(K)); tip.rotation.z = -Math.PI / 2; tip.position.set(0.07, 0.005, 0); g.add(tip);
        return shadowAll(g); } });
    K.define("earbud", { size: [0.02, 0.02, 0.035], options: {}, note: "An unbranded white earbud, bud and stem.",
      make: function () {
        var g = new THREE.Group(), m = mat("sk-bud", { color: 0xf4f4f6, roughness: 0.25, clearcoat: 1 });
        var bud = new THREE.Mesh(new THREE.SphereGeometry(0.009, 32, 24), m); bud.position.set(0, 0.009, 0); g.add(bud);
        var stem = new THREE.Mesh(new THREE.CapsuleGeometry(0.0035, 0.025, 8, 16), m); stem.rotation.x = Math.PI / 2; stem.position.set(0, 0.004, 0.018); g.add(stem);
        return shadowAll(g); } });
    K.define("nail_clipper", { size: [0.058, 0.014, 0.014], options: {}, note: "A steel nail clipper, two jaws and a lever on a pin.",
      make: function () {
        var g = new THREE.Group(), s = N.steelMat(K);
        var a = TXT.roundedBox(0.058, 0.0025, 0.013, 0.0008, s); a.position.y = 0.0013; g.add(a);
        var b = TXT.roundedBox(0.056, 0.0025, 0.012, 0.0008, s); b.position.set(0.001, 0.0062, 0); b.rotation.z = 0.06; g.add(b);
        var lev = TXT.roundedBox(0.05, 0.0018, 0.011, 0.0006, s); lev.position.set(-0.004, 0.0105, 0); lev.rotation.z = -0.12; g.add(lev);
        var pin = new THREE.Mesh(new THREE.CylinderGeometry(0.0012, 0.0012, 0.012, 12), s); pin.position.set(0.016, 0.006, 0); g.add(pin);
        return shadowAll(g); } });
    K.define("shim", { size: [0.06, 0.001, 0.04], options: { t: 0.001 }, note: "A thin machined steel shim, 1 mm.",
      make: function (o) { o = Object.assign({ t: 0.001 }, o || {}); var g = new THREE.Group(), s = TXT.roundedBox(0.06, o.t, 0.04, Math.min(0.0003, o.t / 3), N.steelMat(K)); s.position.y = o.t / 2; g.add(s); return shadowAll(g); } });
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
      ".lab.cyan { color:#8FE0F0; }",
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
    var cx = document.getElementById("art").getContext("2d"); cx.scale(2, 2); cx.drawImage(glCanvas, 0, 0, N.W, N.H); return cx;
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
