/* deck/2026-12-27-poolguard-bespoke.js, the SPINE for the December 27th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * Parkland Health, Dallas County's public hospital system, watches its AI after it is switched on (tx-2026-0445).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (watch), bespoke:true, the tone's grade and the accent. Each
 * frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT below, signal green, with its ONE meaning written in accent.json and copied word for word into every brief:
 * an AI tool that Parkland's monitoring caught. Drawn on frames 3, 5 and 6 only. Never a label, never the type, never pool water.
 *
 * THE MODELS. Three the kit lacks are built below and shared: lifeguard_chair (frames 1 and 4), pool_ring (frame 1) and child
 * (the kit person, rescaled to a child's height, frame 7). Everything else is a kit model in ARSENAL.md. No legible text,
 * no logo, no likeness of a real person. Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("poolguard.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "poolguard", look: "v2", tone: "watch", bespoke: true,
    light: { az: -62, el: 16 },
    sky: { preset: "v2watch" },
    ground: "#5b4a6e",
    material: "#ede6d6",
    accent: "#4FC79A",
    grade: TXLOOK.grade("watch")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261227; N.TONE = "watch"; N.P = TXLOOK.palette("watch"); N.INK = N.P.ink;
  N.ACCENT = 0x4fc79a;        /* signal green: an AI tool that Parkland's monitoring caught, and nothing else */
  N.WATER = 0x1593b8; N.DEEP = 0x1b3f9c; N.DECK = 0xe7c9a6; N.TILE = 0xf4efe4; N.CORAL = 0xff6f59; N.SUN = 0xffc145; N.PLUM = 0x5b2f83; N.PAINT = 0xf6f2ea; N.GUARD_RED = 0xd9263b; N.WOOD = 0xc98a4b;
  N.RINGS = [0xff6f59, 0xffc145, 0xff9ecb, 0xf6f2ea, 0xff8a2a, 0x8d6bff];   /* pool ring colours, never the accent green */
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  /* the accent as a glowing material: ONLY for an AI tool that monitoring caught */
  N.accentMat = function () { if (!N._accent) { var T = N.T; N._accent = new T.MeshBasicMaterial({ color: N.ACCENT, toneMapped: false }); N._accent.name = "pg-accent"; } return N._accent; };
  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    var M = {
      white: K.mat("pg-white", { color: 0xf6f2ea, roughness: 0.42, clearcoat: 0.35 }, true),
      wood: K.mat("pg-wood", { color: 0xc98a4b, roughness: 0.6 }, true),
      steel: K.mat("pg-steel", { color: 0xcfd6de, metalness: 1, roughness: 0.28 }, true)
    };
    N.M = M;
    function bar(g, a, b, r, m) { var A = new THREE.Vector3(a[0], a[1], a[2]), B = new THREE.Vector3(b[0], b[1], b[2]), L = A.distanceTo(B);
      var c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, L, 18), m); c.position.copy(A).add(B).multiplyScalar(0.5); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()); g.add(c); return c; }

    /* LIFEGUARD CHAIR, the tall white pool stand every city pool has. Metres, y up, front +z, origin on the deck between the feet.
     * Seat top at `seat` (1.9). Slatted wood seat and back, painted steel tube frame, ladder rungs in front, a foot board, wheels at
     * the back, an optional umbrella. Options: seat, umbrella (hex or null), umbrellaOpen, tube (a rescue tube hung on the arm). */
    K.define("lifeguard_chair", {
      size: [1.3, 3.6, 1.5],
      options: ["seat", "umbrella", "tube"],
      note: "Municipal pool guard stand, white steel tube, slatted seat, ladder, optional umbrella and rescue tube.",
      make: function (o) {
        o = Object.assign({ seat: 1.9, umbrella: 0xd9263b, tube: true }, o || {});
        var g = new THREE.Group(), s = o.seat, w = 0.36, wf = 0.6, r = 0.026;
        [-1, 1].forEach(function (k) {
          bar(g, [k * wf, 0, 0.72], [k * w, s, 0.26], r, M.white); bar(g, [k * wf, 0, -0.62], [k * w, s + 0.86, -0.3], r, M.white);
          bar(g, [k * (wf - 0.06), 0.45, 0.6], [k * (wf - 0.06), 0.45, -0.52], r * 0.8, M.white); bar(g, [k * (w + 0.05), s * 0.72, 0.38], [k * (w + 0.05), s * 0.72, -0.4], r * 0.8, M.white);
          bar(g, [k * w, s + 0.3, 0.26], [k * w, s + 0.3, -0.3], r, M.white); bar(g, [k * w, s, 0.26], [k * w, s + 0.3, 0.26], r, M.white);
          var arm = TXT.roundedBox(0.09, 0.03, 0.56, 0.012, M.wood); arm.position.set(k * w, s + 0.335, -0.02); g.add(arm);
          var wh = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.03, 12, 28), K.mat("pg-tyre", { color: 0x3a3350, roughness: 0.8 }, true)); wh.rotation.y = Math.PI / 2; wh.position.set(k * (wf + 0.05), 0.12, -0.62); g.add(wh);
        });
        for (var i = 1; i <= 5; i++) { var t = i / 6, hw = wf + (w - wf) * t; bar(g, [-hw, s * t, 0.72 + (0.26 - 0.72) * t], [hw, s * t, 0.72 + (0.26 - 0.72) * t], r * 0.85, M.steel); }
        for (i = 0; i < 6; i++) { var sl = TXT.roundedBox(2 * w - 0.02, 0.028, 0.078, 0.01, M.wood); sl.position.set(0, s + 0.015, 0.22 - i * 0.094); g.add(sl); }
        for (i = 0; i < 5; i++) { var bk = TXT.roundedBox(2 * w - 0.02, 0.085, 0.026, 0.01, M.wood); bk.position.set(0, s + 0.2 + i * 0.14, -0.27 - i * 0.004); g.add(bk); }
        var fb = TXT.roundedBox(2 * w + 0.12, 0.03, 0.26, 0.012, M.wood); fb.position.set(0, s - 0.44, 0.5); g.add(fb);
        if (o.umbrella != null) {
          bar(g, [0, s - 0.1, -0.34], [0, s + 1.66, -0.34], 0.02, M.steel);
          var um = new THREE.MeshPhysicalMaterial({ color: o.umbrella, roughness: 0.62, side: THREE.DoubleSide, sheen: 0.5 }), uw = new THREE.MeshPhysicalMaterial({ color: 0xf6f2ea, roughness: 0.62, side: THREE.DoubleSide });
          for (i = 0; i < 8; i++) { var gg = new THREE.ConeGeometry(1.05, 0.42, 6, 4, true, i * Math.PI / 4, Math.PI / 4), pn = new THREE.Mesh(gg, i % 2 ? uw : um); pn.position.set(0, s + 1.5, -0.34); g.add(pn); }
          var fin = new THREE.Mesh(new THREE.SphereGeometry(0.035, 16, 12), M.white); fin.position.set(0, s + 1.72, -0.34); g.add(fin);
        }
        if (o.tube) { var tb = new THREE.Mesh(new THREE.CapsuleGeometry(0.075, 0.82, 10, 22), K.mat("pg-tube", { color: 0xd9263b, roughness: 0.38, clearcoat: 0.4 }, true)); tb.position.set(w + 0.12, s - 0.28, 0.02); tb.rotation.x = 0.12; g.add(tb); }
        g.userData.kit = "lifeguard_chair"; g.userData.keepOrigin = true; g.userData.seat = [0, s + 0.03, 0];
        return shade(g);
      }
    });

    /* POOL RING, an inflated swim ring, glossy vinyl with a welded seam, a valve and six soft puckers. Centre at the origin, lying flat,
     * the water line at y 0. Options: color, stripe (hex or null), radius (outer, 0.46). */
    K.define("pool_ring", {
      size: [0.92, 0.24, 0.92],
      options: ["color", "stripe", "radius"],
      note: "Inflated vinyl swim ring with seam, valve and puckers.",
      make: function (o) {
        o = Object.assign({ color: 0xff6f59, stripe: 0xf6f2ea, radius: 0.46 }, o || {});
        var g = new THREE.Group(), tr = o.radius * 0.29, R0 = o.radius - tr, geo = new THREE.TorusGeometry(R0, tr, 36, 120), p = geo.attributes.position, col = [], c1 = new THREE.Color(o.color), c2 = new THREE.Color(o.stripe == null ? o.color : o.stripe);
        for (var i = 0; i < p.count; i++) { var x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(y, x), k = 1 + 0.012 * Math.cos(a * 24) * (Math.hypot(x, y) < R0 ? 1 : 0.2); p.setXYZ(i, R0 * Math.cos(a) + (x - R0 * Math.cos(a)) * k, R0 * Math.sin(a) + (y - R0 * Math.sin(a)) * k, z * k);
          var c = (Math.floor((a + Math.PI) / (Math.PI / 4)) % 2) ? c2 : c1; col.push(c.r, c.g, c.b); }
        geo.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); geo.computeVertexNormals();
        var m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.22, clearcoat: 0.8, clearcoatRoughness: 0.12 })); m.rotation.x = -Math.PI / 2; m.position.y = tr * 0.55; g.add(m);
        var seam = new THREE.Mesh(new THREE.TorusGeometry(R0 + tr, 0.005, 6, 120), M.white); seam.rotation.x = -Math.PI / 2; seam.position.y = tr * 0.55; g.add(seam);
        var v = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.016, 0.028, 16), M.white); v.position.set(R0 * 0.72, tr * 1.5, 0); g.add(v);
        g.userData.kit = "pool_ring"; g.userData.keepOrigin = true;
        return shade(g);
      }
    });

    /* CHILD, the kit person rescaled to `tall` metres (1.2). The proportions stay the adult's, so a frame reads it as a child with a
     * big backpack, short trousers or a cap, from behind or above, beside a full size adult. Every option of `person` passes through. */
    K.define("child", {
      size: [0.4, 1.2, 0.3],
      options: ["tall", "and every option of person"],
      note: "A generic child, no real person, the kit person at a child's height.",
      make: function (o) {
        o = Object.assign({ tall: 1.2, seed: 5 }, o || {});
        var p = K.make("person", Object.assign({}, o, { tall: undefined })), g = new THREE.Group();
        p.updateMatrixWorld(true); var bb = new THREE.Box3().setFromObject(p), k = o.tall / Math.max(0.5, bb.max.y - Math.min(0, bb.min.y)); p.scale.multiplyScalar(k); g.add(p);
        g.userData.kit = "child"; g.userData.keepOrigin = true;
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
