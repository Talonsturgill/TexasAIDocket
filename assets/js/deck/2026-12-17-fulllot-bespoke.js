/* deck/2026-12-17-fulllot-bespoke.js, the SPINE for the December 17th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * TxDMV's Automated Vehicle Authorization Program report, data as of December 14th, lists 4,678 authorized automated vehicles
 * from 18 companies (tx-2026-0188).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (wonder), bespoke:true, the tone's grade and the accent. Each
 * frame picks its own world (TXT.sky(R, world) or TXT.studio / TXBENCH.relief), turns its own key (TXT.deckRig(..., { light }))
 * and places its own type, seated with CH.seat. It mounts the type faces and the furniture (CH.start), and hands a frame the
 * helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, dusk gold, with its ONE meaning written in out/2026-12-17/accent.json and copied word for word into
 * every brief: the net rise between the December 1st and December 14th reports. Drawn only as stall stripes, plate bands
 * or a relief fill that stand for those vehicles. Never a label, never the type, never anything else.
 *
 * THE SCALE. One vehicle is one 2.7 x 5.5 m stall in the lot (K.make('fleet_lot')) and one 1 mm blank plate in a stack
 * (K.make('plate_stack')). The coding paints are N.TESLA (cobalt), N.WAYMO (limestone pearl) and N.OTHERS (mesquite). They are a
 * coding, never a company's livery. THE WOMAN on frames 4 and 9: K.make('person', CH.WOMAN).
 *
 * THE MODELS. Two the kit lacks are built below (fleet_lot, plate_stack), shaped to lift into assets/js/kit/ unchanged. Everything
 * else is a kit model in ARSENAL.md (crossover, checkpoint_gate, pavement_bar, person). No legible text, no logo, no plate
 * number, no likeness of a real person. Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("fulllot.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "fulllot", look: "v2", tone: "wonder", bespoke: true,
    light: { az: -60, el: 24 },
    sky: { preset: "v2wonder" },
    ground: "#4a4660",
    material: "#ede6d6",
    accent: "#E0956A",
    grade: TXLOOK.grade("wonder")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261217; N.TONE = "wonder"; N.P = TXLOOK.palette("wonder"); N.INK = N.P.ink;
  N.ACCENT = 0xe0956a;        /* dusk gold: vehicles added between the December 1st and December 14th reports, and nothing else */
  N.TESLA = 0x2f5da8; N.WAYMO = 0xede6d6; N.OTHERS = 0x5e7a4a; N.ASPHALT = 0x4a4660; N.PAINT = 0xf4f1ea; N.BLUEBONNET = 0x4f6bd8;
  N.STALL = { w: 2.7, l: 5.5, aisle: 7.3 };
  N.WOMAN = { role: "resident", seed: 7, shirt: 0x4f6bd8, height: 1.68 };
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as an emissive lens material: ONLY for a plate_reader lens that is recording */
  N.accentMat = function () { if (!N._accent) { var T = N.T; N._accent = new T.MeshStandardMaterial({ color: N.ACCENT, roughness: 0.5 }); N._accent.name = "fl-accent"; } return N._accent; };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function inst(geo, mat, n) { var m = new THREE.InstancedMesh(geo, mat, Math.max(1, n)); m.count = n; m.castShadow = true; m.receiveShadow = true; return m; }

    /* FLEET LOT, a surface parking field at true scale: one 2.7 x 5.5 m stall per vehicle in double rows facing a 7.3 m aisle,
     * thermoplastic stall lines 0.1 m wide and 7 mm proud, a concrete wheel stop per stall, and one low detail crossover
     * (4.68 x 1.56 x 2.0 m: body, cabin glass, four wheels, instanced) in every filled stall. Stalls fill in index order across
     * `blocks` [{ n, color }]. `fresh` [from, to) stripes those stall indices in `freshColor` (the accent on this deck) and the
     * older striping is worn by `wear`. `tail` adds that many empty striped stalls after the last car. `cols` stalls per row.
     * Origin: stall 0's row starts at x = 0, z = 0, the lot runs +x along rows and +z across double rows. userData.stallAt(i)
     * returns the stall centre [x, 0, z]; userData.count is the number of cars placed, userData.stalls the stalls striped;
     * userData.extent [x0, z0, x1, z1]. Front of each car faces its aisle. Every car is present even where fog hides it. */
    K.define("fleet_lot", {
      size: [162, 1.56, 500],
      options: { blocks: [{ n: 120, color: 0x2f5da8 }], cols: 60, fresh: null, freshColor: 0xe0956a, wear: 0.45, tail: 0, stops: true, cars: true, carScale: 1 },
      note: "A parking field, one stall per vehicle, filled block by block with instanced low detail crossovers; publishes stallAt(i).",
      make: function (o, rnd) {
        var S = N.STALL, cols = o.cols, g = new THREE.Group(); g.userData.keepOrigin = true;
        var filled = 0; o.blocks.forEach(function (b) { filled += b.n; });
        var stalls = filled + (o.tail || 0);
        function stallAt(i) {
          var pair = Math.floor(i / (2 * cols)), side = Math.floor(i / cols) % 2, col = i % cols;
          var x = (col + 0.5) * S.w, z = pair * (2 * S.l + S.aisle) + (side ? S.l * 1.5 : S.l * 0.5);
          return [x, 0, z, side];
        }
        g.userData.stallAt = function (i) { var p = stallAt(i); return [p[0], 0, p[2]]; };
        /* stall lines: one per stall edge, along z, plus the head line at the back of each row */
        var lineGeo = TXT.roundedBox ? new THREE.BoxGeometry(0.1, 0.007, S.l) : new THREE.BoxGeometry(0.1, 0.007, S.l);
        var wornMat = K.mat("fl-stripe-worn", { color: new THREE.Color(N.PAINT).lerp(new THREE.Color(N.ASPHALT), o.wear), roughness: 0.8 });
        var newMat = K.mat("fl-stripe-new", { color: N.PAINT, roughness: 0.55 });
        var freshMat = K.mat("fl-stripe-fresh", { color: o.freshColor, roughness: 0.5 });
        var fr = o.fresh || [-1, -1];
        var kinds = { worn: [], fresh: [], tail: [] };
        for (var i = 0; i < stalls; i++) {
          var k = (i >= fr[0] && i < fr[1]) ? "fresh" : (i >= filled ? "tail" : "worn");
          kinds[k].push(i);
        }
        var m4 = new THREE.Matrix4();
        [["worn", wornMat], ["fresh", freshMat], ["tail", newMat]].forEach(function (pair) {
          var list = kinds[pair[0]]; if (!list.length) return;
          var lm = inst(lineGeo, pair[1], list.length * 2), j = 0;
          list.forEach(function (i) { var p = stallAt(i); [-S.w / 2, S.w / 2].forEach(function (dx) { m4.makeTranslation(p[0] + dx, 0.0035, p[2]); lm.setMatrixAt(j++, m4); }); });
          lm.count = j; lm.instanceMatrix.needsUpdate = true; lm.name = "fl-lines-" + pair[0]; g.add(lm);
        });
        if (o.stops) {
          var stopGeo = new THREE.BoxGeometry(1.8, 0.12, 0.15), stopMat = K.mat("fl-stop", { color: 0xd8d2c4, roughness: 0.9 });
          var sm = inst(stopGeo, stopMat, stalls);
          for (var s = 0; s < stalls; s++) { var q = stallAt(s), back = q[3] ? 1 : -1; m4.makeTranslation(q[0], 0.06, q[2] + back * (S.l / 2 - 0.6)); sm.setMatrixAt(s, m4); }
          sm.instanceMatrix.needsUpdate = true; sm.name = "fl-stops"; g.add(sm);
        }
        var placed = 0;
        if (o.cars) {
          var sc = o.carScale || 1;
          var bodyGeo = new THREE.BoxGeometry(1.86 * sc, 0.72 * sc, 4.6 * sc); bodyGeo.translate(0, 0.62 * sc, 0);
          var cabGeo = new THREE.BoxGeometry(1.6 * sc, 0.56 * sc, 2.6 * sc); cabGeo.translate(0, 1.26 * sc, -0.25 * sc);
          var wheelGeo = new THREE.CylinderGeometry(0.36 * sc, 0.36 * sc, 0.24 * sc, 14); wheelGeo.rotateZ(Math.PI / 2); wheelGeo.translate(0, 0.36 * sc, 0);
          var glass = K.mat("fl-glass", { color: 0x1d2433, metalness: 0.2, roughness: 0.08, clearcoat: 1 }, true);
          var tyre = K.mat("fl-tyre", { color: 0x26232b, roughness: 0.9 });
          var cabs = inst(cabGeo, glass, filled), wheels = inst(wheelGeo, tyre, filled * 4), ci = 0, wi = 0, at = 0;
          var rot = new THREE.Matrix4(), tmp = new THREE.Matrix4();
          o.blocks.forEach(function (b, bi) {
            var paint = K.mat("fl-paint-" + bi + "-" + b.color.toString(16), { color: b.color, metalness: 0.45, roughness: 0.35, clearcoat: 0.8, clearcoatRoughness: 0.2 }, true);
            var bodies = inst(bodyGeo, paint, b.n);
            for (var c = 0; c < b.n; c++, at++) {
              var p = stallAt(at), jit = (rnd() - 0.5) * 0.18, yaw = (rnd() - 0.5) * 0.03 + (p[3] ? Math.PI : 0);
              rot.makeRotationY(yaw); tmp.makeTranslation(p[0] + jit, 0, p[2] + (rnd() - 0.5) * 0.25); tmp.multiply(rot);
              bodies.setMatrixAt(c, tmp); cabs.setMatrixAt(ci++, tmp);
              [[-0.93, 1.45], [0.93, 1.45], [-0.93, -1.45], [0.93, -1.45]].forEach(function (w) { var wm = new THREE.Matrix4().makeTranslation(w[0] * sc, 0, w[1] * sc); wheels.setMatrixAt(wi++, tmp.clone().multiply(wm)); });
            }
            bodies.instanceMatrix.needsUpdate = true; bodies.name = "fl-cars-" + bi; g.add(bodies);
          });
          cabs.instanceMatrix.needsUpdate = true; wheels.instanceMatrix.needsUpdate = true; g.add(cabs); g.add(wheels);
          placed = at;
        }
        var last = stallAt(Math.max(0, stalls - 1)), rowsZ = (Math.floor((stalls - 1) / (2 * cols)) + 1) * (2 * S.l + S.aisle);
        g.userData.count = placed; g.userData.stalls = stalls; g.userData.filled = filled;
        g.userData.extent = [0, 0, Math.min(stalls, cols) * S.w, rowsZ];
        if (o.cars && placed !== filled) throw new Error("fleet_lot placed " + placed + " cars for " + filled + " vehicles");
        return g;
      }
    });

    /* PLATE STACK, blank license plates 0.305 x 0.152 m lying flat, stacked at `pitch` (1 mm) a plate, so a stack of n plates
     * stands n mm tall. A rounded rectangle (6 mm corners) extruded per band, with an edge striation map of one line per plate,
     * a white retroreflective face on top and brushed aluminium sides. `bands` [{ n, color }] stack bottom up; a band's color
     * tints its edge (the accent band on this deck). `fan` { index, out } pulls plate `index` out along +z by `out` metres as
     * a separate plate with a bare brushed aluminium back. No text, no emblem. Origin at the stack's foot, front +z.
     * userData.count is the plates placed, userData.height the stack's height in metres. */
    K.define("plate_stack", {
      size: [0.305, 2.3, 0.152],
      options: { bands: [{ n: 1000, color: 0xc9ccd2 }], pitch: 0.001, fan: null },
      note: "A stack of blank license plates at one millimetre a plate; height is the count.",
      make: function (o, rnd) {
        var g = new THREE.Group(), W = 0.305, D = 0.152, R = 0.006, y = 0, total = 0;
        var shape = new THREE.Shape();
        shape.moveTo(-W / 2 + R, -D / 2); shape.lineTo(W / 2 - R, -D / 2); shape.quadraticCurveTo(W / 2, -D / 2, W / 2, -D / 2 + R);
        shape.lineTo(W / 2, D / 2 - R); shape.quadraticCurveTo(W / 2, D / 2, W / 2 - R, D / 2); shape.lineTo(-W / 2 + R, D / 2);
        shape.quadraticCurveTo(-W / 2, D / 2, -W / 2, D / 2 - R); shape.lineTo(-W / 2, -D / 2 + R); shape.quadraticCurveTo(-W / 2, -D / 2, -W / 2 + R, -D / 2);
        function striation(tint) {
          var c = document.createElement("canvas"); c.width = 8; c.height = 64; var x = c.getContext("2d");
          var col = { r: ((tint >> 16) & 255) / 255, g: ((tint >> 8) & 255) / 255, b: (tint & 255) / 255 };   /* sRGB bytes, painted as sRGB */
          for (var r = 0; r < 64; r++) { var k = (r % 8 === 7) ? 0.55 : (0.85 + 0.15 * Math.sin(r * 1.7)); x.fillStyle = "rgb(" + Math.round(col.r * 255 * k) + "," + Math.round(col.g * 255 * k) + "," + Math.round(col.b * 255 * k) + ")"; x.fillRect(0, r, 8, 1); }
          var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t;
        }
        var face = K.mat("ps-face", { color: 0xf2f2ee, roughness: 0.35, metalness: 0 });
        o.bands.forEach(function (b, bi) {
          var h = b.n * o.pitch; if (h <= 0) return;
          var geo = new THREE.ExtrudeGeometry(shape, { depth: h, bevelEnabled: false, curveSegments: 4 });
          geo.rotateX(-Math.PI / 2); geo.translate(0, y, 0);
          var tex = striation(b.color); tex.repeat.set(1, 1 / (8 * o.pitch));   /* side v runs in metres: one dark line per plate */
          var side = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: tex, metalness: 0.85, roughness: 0.32, clearcoat: 0.2 });
          side.name = "ps-side-" + bi;
          var m = new THREE.Mesh(geo, [face, side]); m.castShadow = m.receiveShadow = true; m.name = "ps-band-" + bi; g.add(m);
          y += h; total += b.n;
        });
        if (o.fan) {
          var back = K.mat("ps-back", { color: 0xc9ccd2, metalness: 1, roughness: 0.28 }, true);
          var pg = new THREE.ExtrudeGeometry(shape, { depth: 0.0008, bevelEnabled: true, bevelThickness: 0.0004, bevelSize: 0.0012, bevelSegments: 2, curveSegments: 6 });
          pg.rotateX(-Math.PI / 2);
          var p = new THREE.Mesh(pg, [face, back]); p.position.set(0, (o.fan.index || 0) * o.pitch, o.fan.out || 0.12);
          p.rotation.x = o.fan.flip ? Math.PI : 0; p.castShadow = p.receiveShadow = true; p.name = "ps-fan"; g.add(p);
          g.userData.fan = p;
        }
        g.userData.count = total; g.userData.height = y;
        return g;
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
