/* deck/2026-12-15-emptyseat-bespoke.js, the SPINE for the December 15th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Kodiak AI says it runs driverless freight for IKEA every day between Dallas and Houston with no human inside the cab, first run
 * Saturday, December 5th, on a 219 mile leg along Interstate 45 that it hauled with safety drivers since 2019 (tx-2026-0198).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (explainer), bespoke:true, the tone's grade and the accent. Each
 * frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start), and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, dusk gold, with its ONE meaning written in out/2026-12-15/accent.json and copied word for word
 * into every brief: no human inside the cab. A slack unworn belt, the driver-out leg, the unsupervised miles, an empty seat. Never
 * the observer's miles, a label colour for anything else, or the type.
 *
 * THE TRUCK. One tractor on every frame that shows one: K.make('semi_truck', CH.TRUCK) and K.make('semi_cab_interior', CH.CAB),
 * bluebonnet hull, limestone van, no lettering, mirror sensor pods.
 *
 * THE MODELS. Four the kit lacks are built below (air_ride_seat, measure_column, levelling_staff, driver_logbook). Everything else is
 * a kit model in ARSENAL.md. No legible text, no logo, no IKEA or Kodiak marks, no likeness of a real person. Every count a frame
 * draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("emptyseat.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "emptyseat", look: "v2", tone: "explainer", bespoke: true,
    light: { az: -40, el: 34 },
    sky: { preset: "v2explainer" },
    ground: "#a5552f",
    material: "#d8b878",
    accent: "#E0956A",
    grade: TXLOOK.grade("explainer")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261215; N.TONE = "explainer"; N.P = TXLOOK.palette("explainer"); N.INK = N.P.ink;
  N.ACCENT = 0xe0956a;        /* dusk gold: no human inside the cab, and nothing else */
  N.BLUEBONNET = 0x4e5fa8; N.LIMESTONE = 0xede6d6; N.STRAW = 0xd8b878; N.POSTOAK = 0xa5552f; N.CONCRETE = 0xd9cdb6; N.INDIGO = 0x2a1e78;
  N.TRUCK = { seed: 15, color: 0x4e5fa8, trailer: true, trailerColor: 0xede6d6, lettering: false, sensors: "pods" };
  N.CAB = { seed: 15, paint: 0x4e5fa8, mirrors: true, hood: true, curtain: true, lit: false };
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  N.accentMat = function (K) { if (!N._accent) { var T = N.T; N._accent = new T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "es-accent"; } return N._accent; };
  /* a tube through world points, in the accent (a slack belt, a lane line). pts [[x,y,z],...], r tube radius in metres */
  N.path = function (THREE, R, pts, r, o) {
    o = o || {}; var curve = new THREE.CatmullRomCurve3(pts.map(function (p) { return new THREE.Vector3(p[0], p[1], p[2]); }));
    var m = new THREE.Mesh(new THREE.TubeGeometry(curve, o.seg || 120, r || 0.12, 10, false), N.accentMat(N.K)); m.castShadow = false;
    R.scene.add(m); return m;
  };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    var M = {
      vinyl: K.mat("es-vinyl", { color: 0x2b2d34, metalness: 0, roughness: 0.62, clearcoat: 0.25, clearcoatRoughness: 0.5 }, true),
      vinylSide: K.mat("es-vinyl-side", { color: 0x3a3c45, metalness: 0, roughness: 0.7 }, true),
      rubber: K.mat("es-rubber", { color: 0x18181b, metalness: 0, roughness: 0.88 }, true),
      steel: K.mat("es-steel", { color: 0xb9bfc8, metalness: 1, roughness: 0.32 }, true),
      dark: K.mat("es-dark", { color: 0x23262c, metalness: 0.5, roughness: 0.5 }, true),
      alu: K.mat("es-alu", { color: 0xd7dce3, metalness: 1, roughness: 0.22 }, true),
      anod: K.mat("es-anodise", { color: 0x2a3f9a, metalness: 0.8, roughness: 0.3, clearcoat: 0.5 }, true),
      acrylic: K.mat("es-acrylic", { color: 0xe8f2ff, metalness: 0, roughness: 0.04, transmission: 0.85, thickness: 0.04, transparent: true, opacity: 0.45, clearcoat: 1 }, true),
      staffWhite: K.mat("es-staff", { color: 0xf3efe6, metalness: 0, roughness: 0.55 }, true),
      staffRed: K.mat("es-staff-red", { color: 0xc23a2b, metalness: 0, roughness: 0.55 }, true),
      cover: function (hex, n) { return K.mat("es-cover-" + n, { color: hex, metalness: 0, roughness: 0.78 }, true); },
      paper: K.mat("es-paper", { color: 0xf1ead8, metalness: 0, roughness: 0.92 }, true)
    };
    N.M = M;

    /* AIR RIDE SEAT, a Class 8 driver's air suspension seat, illustrative, drawn to no maker's design. Metres, y up, front +z,
     * origin on the floor. 0.62 wide, 1.25 tall, 0.72 deep. Options: belt (hex of the three point belt webbing; pass CH.ACCENT
     * ONLY when no human is inside the cab), worn (true draws the belt across an occupant's line, false hangs it slack), seed. */
    K.define("air_ride_seat", {
      size: [0.62, 1.25, 0.72],
      options: ["belt", "worn", "seed", "beltMat"],
      note: "Truck driver's air ride seat with bellows, scissor base and three point belt, illustrative.",
      make: function (o) {
        o = Object.assign({ belt: 0x2f3036, worn: false, seed: 1 }, o || {});
        var g = new THREE.Group(), r = N.rng(o.seed * 977 + 3);
        var base = TXT.roundedBox(0.5, 0.04, 0.52, 0.012, M.dark); base.position.y = 0.02; g.add(base);
        /* scissor arms */
        [-1, 1].forEach(function (s) {
          [0.6, -0.6].forEach(function (a) { var arm = TXT.roundedBox(0.025, 0.02, 0.46, 0.006, M.steel); arm.position.set(s * 0.2, 0.15, 0); arm.rotation.x = a * 0.5; g.add(arm); });
        });
        /* the air bellows, a stack of rubber tori */
        for (var i = 0; i < 4; i++) { var t = new THREE.Mesh(new THREE.TorusGeometry(0.075, 0.03, 12, 28), M.rubber); t.rotation.x = Math.PI / 2; t.position.set(0, 0.07 + i * 0.05, -0.05); g.add(t); }
        var top = TXT.roundedBox(0.5, 0.03, 0.5, 0.01, M.dark); top.position.y = 0.29; g.add(top);
        /* cushion with side bolsters */
        var cush = TXT.roundedBox(0.5, 0.11, 0.5, 0.045, M.vinyl); cush.position.set(0, 0.36, 0.02); g.add(cush);
        [-1, 1].forEach(function (s) { var b = TXT.roundedBox(0.07, 0.13, 0.48, 0.03, M.vinylSide); b.position.set(s * 0.27, 0.38, 0.02); g.add(b); });
        /* backrest with bolsters and integrated headrest, raked back */
        var back = new THREE.Group(); back.position.set(0, 0.42, -0.22); back.rotation.x = -0.18; g.add(back);
        var bk = TXT.roundedBox(0.5, 0.66, 0.11, 0.045, M.vinyl); bk.position.y = 0.34; back.add(bk);
        [-1, 1].forEach(function (s) { var b = TXT.roundedBox(0.07, 0.6, 0.14, 0.03, M.vinylSide); b.position.set(s * 0.27, 0.32, 0.02); back.add(b); });
        var head = TXT.roundedBox(0.34, 0.2, 0.12, 0.05, M.vinyl); head.position.y = 0.8; back.add(head);
        /* stitched seams, thin darker strips */
        [0.18, 0.42].forEach(function (y) { var sm = TXT.roundedBox(0.46, 0.008, 0.005, 0.002, M.rubber); sm.position.set(0, y, 0.058); back.add(sm); });
        /* flip armrests */
        [-1, 1].forEach(function (s) { var a = TXT.roundedBox(0.06, 0.05, 0.34, 0.02, M.vinylSide); a.position.set(s * 0.31, 0.58, 0.0); a.rotation.x = 0.05 * (r() - 0.5); g.add(a); });
        /* the belt: a retractor at the outboard shoulder, webbing either slack or across the occupant line */
        var bm = o.beltMat || K.mat("es-belt-" + (o.belt >>> 0).toString(16), { color: o.belt, metalness: 0, roughness: 0.6 }, true);
        var ret = TXT.roundedBox(0.07, 0.1, 0.06, 0.02, M.dark); ret.position.set(-0.3, 1.0, -0.3); g.add(ret);
        var pts = o.worn ? [[-0.3, 0.98, -0.27], [-0.12, 0.8, 0.02], [0.12, 0.5, 0.12], [0.26, 0.42, 0.05]]
                         : [[-0.3, 0.98, -0.27], [-0.33, 0.72, -0.2], [-0.31, 0.5, -0.12], [-0.27, 0.44, 0.0]];
        var curve = new THREE.CatmullRomCurve3(pts.map(function (p) { return new THREE.Vector3(p[0], p[1], p[2]); }));
        var web = new THREE.Mesh(new THREE.TubeGeometry(curve, 40, 0.014, 6, false), bm); web.scale.set(1, 1, 1); g.add(web);
        var buckle = TXT.roundedBox(0.05, 0.03, 0.08, 0.01, M.steel); buckle.position.set(0.26, 0.43, 0.04); g.add(buckle);
        g.userData.kit = "air_ride_seat"; g.userData.beltCurve = curve;
        return shade(g);
      }
    });

    /* MEASURE COLUMN, a turned aluminium column on an anodised foot, height = pct / 100 x full metres. Options: pct (0 to 100,
     * read from FIG in the frame), full (m for 100), radius, empty (true draws a clear acrylic target column). Origin on the floor. */
    K.define("measure_column", {
      size: [0.24, 1.0, 0.24],
      options: ["pct", "full", "radius", "empty"],
      note: "Machined measure column with chamfered cap on an anodised foot, or an empty acrylic target column.",
      make: function (o) {
        o = Object.assign({ pct: 50, full: 1.0, radius: 0.09, empty: false }, o || {});
        var g = new THREE.Group(), h = Math.max(0.01, o.full * o.pct / 100), rr = o.radius;
        var foot = new THREE.Mesh(new THREE.CylinderGeometry(rr * 1.45, rr * 1.55, 0.035, 48), M.anod); foot.position.y = 0.0175; g.add(foot);
        var body = new THREE.Mesh(new THREE.CylinderGeometry(rr, rr, h - 0.02, 64), o.empty ? M.acrylic : M.alu); body.position.y = 0.035 + (h - 0.02) / 2; g.add(body);
        var cap = new THREE.Mesh(new THREE.CylinderGeometry(rr * 0.86, rr, 0.02, 64), o.empty ? M.acrylic : M.alu); cap.position.y = 0.035 + h - 0.01; g.add(cap);
        if (!o.empty) for (var k = 1; k < 10; k++) { if (k / 10 * o.full > h) break; var ring = new THREE.Mesh(new THREE.TorusGeometry(rr * 1.002, 0.0016, 6, 64), M.dark); ring.rotation.x = Math.PI / 2; ring.position.y = 0.035 + k / 10 * o.full; g.add(ring); }
        g.userData.kit = "measure_column"; g.userData.topY = 0.035 + h;
        return shade(g);
      }
    });

    /* LEVELLING STAFF, a surveyor's E pattern staff, length metres, with a red and white E graduation every 0.05 x length.
     * Options: length. Origin at its foot. No printed numerals; the frame sets its 0 and 100 as DOM pills. */
    K.define("levelling_staff", {
      size: [0.06, 1.0, 0.03],
      options: ["length"],
      note: "Surveyor's E pattern levelling staff, no printed numerals.",
      make: function (o) {
        o = Object.assign({ length: 1.0 }, o || {});
        var g = new THREE.Group(), L = o.length;
        var bar = TXT.roundedBox(0.06, L, 0.025, 0.004, M.staffWhite); bar.position.y = L / 2; g.add(bar);
        for (var i = 0; i < 20; i++) { if (i % 2) continue; var e = TXT.roundedBox(0.035, L * 0.05, 0.004, 0.001, M.staffRed); e.position.set(-0.012, L * (i * 0.05 + 0.025), 0.0135); g.add(e); }
        g.userData.kit = "levelling_staff";
        return shade(g);
      }
    });

    /* DRIVER LOGBOOK, a bound paper log, 0.15 x 0.03 x 0.22 m, illustrative and unprinted. Options: cover (hex), wear (0..1). */
    K.define("driver_logbook", {
      size: [0.15, 0.03, 0.22],
      options: ["cover", "wear", "seed"],
      note: "Bound paper driver's log, unprinted, illustrative.",
      make: function (o) {
        o = Object.assign({ cover: 0x3b4a7a, wear: 0.3, seed: 1 }, o || {});
        var g = new THREE.Group(), r = N.rng(o.seed * 131 + 7);
        var cv = M.cover(o.cover, (o.cover >>> 0).toString(16));
        var bot = TXT.roundedBox(0.15, 0.004, 0.22, 0.002, cv); bot.position.y = 0.002; g.add(bot);
        var pages = TXT.roundedBox(0.143, 0.022, 0.212, 0.003, M.paper); pages.position.set(0.002, 0.015, 0); g.add(pages);
        var topc = TXT.roundedBox(0.15, 0.004, 0.22, 0.002, cv); topc.position.y = 0.028; topc.rotation.z = 0.01 * o.wear * (r() - 0.5); g.add(topc);
        var spine = TXT.roundedBox(0.012, 0.03, 0.22, 0.004, cv); spine.position.set(-0.075, 0.015, 0); g.add(spine);
        g.userData.kit = "driver_logbook";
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
