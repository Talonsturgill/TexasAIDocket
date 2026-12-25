/* deck/2026-12-22-rolemodel-bespoke.js, the SPINE for the extra edition in the December 22nd, 2026 slot (BESPOKE run,
 * knowledge/carousel/BESPOKE.md): Texas A&M's DreAMS, a research tool that searches patient records for clinical role models,
 * patients like a high risk patient whose predicted risk is lower, so a doctor can set goals someone like him has reached
 * (tx-2026-0436). Proof of concept, not in clinical use.
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (people), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world) or TXT.studio / TXT.interior / TXBENCH.relief), turns its own key
 * (TXT.deckRig(..., { light })) and places its own type, seated with CH.seat. It mounts the type faces and the furniture
 * (CH.start) and hands a frame the helpers below. There is no drawFrame.
 * The declared key is upper left and a little behind the camera, so every cast runs to the lower right.
 *
 * THE ACCENT, N.ACCENT, bluebonnet, with its ONE meaning written in out/2026-12-22/accent.json and copied word for word into
 * every brief: a clinical role model, a patient like this one whose predicted risk is lower. Worn only as a role model's
 * shirt, or as the thread of a role model's trail. Never the patient, never a counted patient, never furniture, never type.
 *
 * THE CAST. N.PATIENT is the same man on every frame he appears in, in N.RUST. N.roleModel(i) is one of three men of his
 * height, build and trousers in the accent, bare headed like him (the kit's person takes build auto, male or female). N.hundred() is the one seeded list of a hundred high risk patients frames 5 and 6
 * both stand on a forecourt, split by counts the frame reads from window.FIG.
 *
 * THE MODELS. Two the kit lacks are built below (clinic_portal, exam_table), metres, y up, origin on the ground, front on +z,
 * shaped to lift into assets/js/kit/ unchanged. Everything else is a kit model in ARSENAL.md (person, workstation_cart,
 * conference_table, laptop and the rest). No legible text, no logo, no likeness of a real person, no university mark.
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("rolemodel.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "rolemodel", look: "v2", tone: "people", bespoke: true,
    light: { az: -55, el: 30 },
    sky: { preset: "v2people" },
    ground: "#ead2bd",
    material: "#f4ece2",
    accent: "#4E5FA8",
    grade: TXLOOK.grade("people")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261222; N.TONE = "people"; N.P = TXLOOK.palette("people"); N.INK = N.P.ink;
  N.ACCENT = 0x4e5fa8;        /* bluebonnet: a clinical role model, and nothing else */
  N.RUST = 0xb4664f;          /* the patient's shirt, on every frame he appears in */
  N.TROUSER = 0x3a3550; N.WALL = 0xf2d9c4; N.BRASS = 0xc9a24b; N.ALU = 0xe9e6ee; N.SAGE = 0x9db79a; N.VINYL = 0x6f4a86; N.LAMINATE = 0xf1e6d8;
  N.WARM_SHIRTS = [0xd98a5f, 0xe7a977, 0xc9755a, 0xf0c08a, 0xd9a06a, 0xbf6f4c, 0xe8b48f, 0xcf8a70];   /* counted patients: warm, never the accent, never N.RUST */
  N.PATIENT = { seed: 22, role: "resident", height: 1.78, build: "male", hat: "none", shirt: N.RUST, trousers: N.TROUSER, detail: "full" };
  N.ROLE_SEEDS = [31, 47, 58]; N.ROLE_HEIGHTS = [1.77, 1.79, 1.78];
  N.roleModel = function (i) { i = (i || 0) % 3; return { seed: N.ROLE_SEEDS[i], role: "resident", height: N.ROLE_HEIGHTS[i], build: "male", hat: "none", shirt: N.ACCENT, trousers: N.TROUSER, detail: "full" }; };
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  N.hex = function (c) { return "#" + ("000000" + c.toString(16)).slice(-6); };

  /* THE HUNDRED. One seeded list of `past + before` high risk patients for the forecourt of frames 5 and 6: `past` stand loose
   * on the far (sunlit) side of the doorway at z < -gap, `before` stand on the near (shaded) side at z > gap, never a grid, at
   * least `min` metres apart. The doorway is at the origin facing +z. Each entry is { x, z, yaw, side, opts } where opts is the
   * kit person's options (warm shirt, mixed height and build, no hats). The caller passes both counts from window.FIG and this throws
   * when it can't place them, so a frame never draws a different number. */
  N.hundred = function (past, before, o) {
    o = o || {}; var rnd = N.rng(o.seed || N.SEED), min = o.min || 0.9, w = o.w || 13, dFar = o.dFar || 8.5, dNear = o.dNear || 6.5, gap = o.gap || 1.2, out = [];
    var builds = ["male", "female"], poses = ["stand", "hands_on_hips", "stand", "look_up", "stand"];
    function place(n, side) {
      var made = 0, tries = 0;
      while (made < n && tries < 60000) {
        tries++;
        var x = (rnd() - 0.5) * w, z = side === "past" ? -(gap + rnd() * dFar) : (gap + rnd() * dNear), ok = true;
        for (var j = 0; j < out.length; j++) if (Math.hypot(out[j].x - x, out[j].z - z) < min) { ok = false; break; }
        if (!ok) continue;
        var k = out.length;
        out.push({ x: x, z: z, side: side, yaw: side === "past" ? rnd() * Math.PI * 2 : Math.PI + (rnd() - 0.5) * 0.5,
          opts: { seed: 100 + k, role: "resident", height: 1.6 + rnd() * 0.3, build: builds[Math.floor(rnd() * 2)], hat: "none", shirt: N.WARM_SHIRTS[Math.floor(rnd() * N.WARM_SHIRTS.length)], trousers: [N.TROUSER, 0x4a4660, 0x5a4a44, 0x39435a][Math.floor(rnd() * 4)], pose: side === "past" ? poses[Math.floor(rnd() * poses.length)] : "stand", detail: o.detail || "low" } });
        made++;
      }
      if (made !== n) throw new Error("hundred placed " + made + " of " + n + " on the " + side + " side");
    }
    place(past, "past"); place(before, "before");
    return out;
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

    /* CLINIC PORTAL, a commercial door frame: 1.1 m clear width, 2.1 m clear height, 0.14 m deep, powder coated aluminium
     * jambs and head with rounded edges, a brass threshold bar across the floor, three hinges on the left jamb, and an optional
     * leaf (0.045 m solid door with a lever handle on a rose and a 0.2 x 0.6 m glazed vision panel). `leaf` is "none", "open"
     * (swung `swing` degrees inward, toward -z) or "closed". `wall` adds that many metres of plastered stud wall each side,
     * `wallH` high. `glow` lights the vision panel warm from behind (0 is off). Origin on the floor under the middle of the
     * opening, the door faces +z. userData.clear = [w, h], userData.sill is the brass bar, userData.panel the vision glass. */
    K.define("clinic_portal", {
      size: [1.3, 2.2, 0.14],
      options: { leaf: "none", swing: 82, wall: 0, wallH: 2.7, wallColor: N.WALL, frame: N.ALU, door: 0xd9c3a5, glow: 0 },
      note: "A clinic door frame at true size with a brass sill, hinges and an optional leaf with a lever handle and vision panel.",
      make: function (o) {
        var g = new THREE.Group(), cw = 1.1, ch = 2.1, jw = 0.1, dp = 0.14;
        var alu = K.mat("rm-portal-alu-" + (+o.frame).toString(16), { color: o.frame, metalness: 0.55, roughness: 0.38, clearcoat: 0.4 }, true);
        var brass = K.mat("rm-portal-brass", { color: N.BRASS, metalness: 0.95, roughness: 0.26 }, true);
        var steel = K.mat("rm-portal-steel", { color: 0xc9ccd6, metalness: 0.9, roughness: 0.3 }, true);
        K.box(jw, ch + jw, dp, alu, -(cw + jw) / 2, 0, 0, 0.02, g); K.box(jw, ch + jw, dp, alu, (cw + jw) / 2, 0, 0, 0.02, g);
        K.box(cw + 2 * jw, jw, dp, alu, 0, ch, 0, 0.02, g);
        /* the stop: a thinner inner lip all round, so the frame has a rebate and catches a shadow line */
        K.box(0.018, ch, 0.05, alu, -cw / 2 + 0.009, 0, -0.02, 0.006, g); K.box(0.018, ch, 0.05, alu, cw / 2 - 0.009, 0, -0.02, 0.006, g); K.box(cw, 0.018, 0.05, alu, 0, ch - 0.018, -0.02, 0.006, g);
        var sill = K.box(cw + 2 * jw, 0.012, dp + 0.02, brass, 0, 0, 0, 0.004, g); sill.name = "rm-sill"; g.userData.sill = sill;
        [0.25, 1.05, 1.85].forEach(function (y) { K.cyl(0.011, 0.011, 0.1, steel, -cw / 2 + 0.004, y - 0.05, 0.03, 12, g); });
        if (o.wall > 0) {
          var plaster = K.mat("rm-portal-wall-" + (+o.wallColor).toString(16), { color: o.wallColor, roughness: 0.92 });
          var base = K.mat("rm-portal-base", { color: 0xf7efe6, roughness: 0.6 });
          [-1, 1].forEach(function (s) {
            var x = s * (cw / 2 + jw + o.wall / 2);
            K.box(o.wall, o.wallH, 0.11, plaster, x, 0, 0, 0, g); K.box(o.wall, 0.1, 0.13, base, x, 0, 0, 0.008, g);
          });
          if (o.wallH > ch + jw) K.box(cw + 2 * jw, o.wallH - ch - jw, 0.11, plaster, 0, ch + jw, 0, 0, g);
        }
        if (o.leaf !== "none") {
          var leaf = new THREE.Group(), lw = cw - 0.012, lh = ch - 0.012, lt = 0.045;
          var wood = K.mat("rm-leaf-" + (+o.door).toString(16), { color: o.door, roughness: 0.55, clearcoat: 0.25 }, true);
          /* the leaf is built hinged on its left edge: four rails and stiles round a glazed panel, then the solid lower part */
          var px = lw - 0.33, py = 1.25, pw = 0.2, ph = 0.6;      /* vision panel, from the hinge edge */
          K.box(px, lh, lt, wood, px / 2, 0, 0, 0.006, leaf);
          K.box(lw - px - pw, lh, lt, wood, px + pw + (lw - px - pw) / 2, 0, 0, 0.006, leaf);
          K.box(pw, py, lt, wood, px + pw / 2, 0, 0, 0, leaf); K.box(pw, lh - py - ph, lt, wood, px + pw / 2, py + ph, 0, 0, leaf);
          var glassMat = o.glow > 0
            ? new THREE.MeshStandardMaterial({ color: 0xffe2b8, emissive: 0xffc98a, emissiveIntensity: o.glow, roughness: 0.2 })
            : K.finish.glass(0xd9e4ff);
          var pane = new THREE.Mesh(new THREE.BoxGeometry(pw, ph, 0.008), glassMat); pane.position.set(px + pw / 2, py + ph / 2, 0); pane.name = "rm-panel"; leaf.add(pane); g.userData.panel = pane;
          [[px - 0.012, py - 0.012, pw + 0.024, 0.012], [px - 0.012, py + ph, pw + 0.024, 0.012]].forEach(function (b) { [-1, 1].forEach(function (s) { K.box(b[2], b[3], 0.006, steel, b[0] + b[2] / 2, b[1], s * (lt / 2 + 0.003), 0, leaf); }); });
          [[px - 0.012, py, 0.012, ph], [px + pw, py, 0.012, ph]].forEach(function (b) { [-1, 1].forEach(function (s) { K.box(b[2], b[3], 0.006, steel, b[0] + b[2] / 2, b[1], s * (lt / 2 + 0.003), 0, leaf); }); });
          K.box(lw - 0.02, 0.22, 0.004, steel, lw / 2, 0.01, lt / 2 + 0.002, 0, leaf);                       /* kick plate, front */
          [-1, 1].forEach(function (s) {                                                                    /* lever on a rose, both faces */
            var z = s * (lt / 2);
            var rose = new THREE.Mesh(new THREE.CylinderGeometry(0.027, 0.027, 0.01, 24), steel); rose.rotation.x = Math.PI / 2; rose.position.set(lw - 0.07, 1.02, z + s * 0.005); leaf.add(rose);
            var neck = new THREE.Mesh(new THREE.CylinderGeometry(0.009, 0.009, 0.05, 16), steel); neck.rotation.x = Math.PI / 2; neck.position.set(lw - 0.07, 1.02, z + s * 0.03); leaf.add(neck);
            var bar = new THREE.Mesh(new THREE.CapsuleGeometry(0.0095, 0.11, 6, 14), steel); bar.rotation.z = Math.PI / 2; bar.position.set(lw - 0.07 - 0.055, 1.02, z + s * 0.055); leaf.add(bar);
          });
          leaf.position.set(-cw / 2 + 0.006, 0.006, 0.02);
          if (o.leaf === "open") leaf.rotation.y = o.swing * Math.PI / 180;      /* swings inward, toward -z */
          leaf.name = "rm-leaf"; g.add(leaf); g.userData.leaf = leaf;
        }
        g.userData.clear = [cw, ch];
        return shade(g);
      }
    });

    /* EXAM TABLE, 1.83 x 0.66 m, top at 0.81 m: a laminate base cabinet on a recessed toe kick with two drawer fronts and
     * pulls on the +z face, an 80 mm vinyl upholstered top with rounded edges whose head section (the -x third) is raised
     * `head` degrees, a pull out step 0.2 m high at the +x foot end, and a paper roll drawn down the top from a holder at the
     * head. Long axis on x. Origin on the floor at the middle. userData.seat = [x, y, z] is the point of the top's front edge
     * a seated person's hips go, userData.step the step mesh. */
    K.define("exam_table", {
      size: [2.25, 1.05, 0.66],
      options: { vinyl: N.VINYL, laminate: N.LAMINATE, head: 30, step: true, paper: true },
      note: "A clinic exam table at true size with a raised head section, drawer fronts, a pull out step and a paper roll.",
      make: function (o) {
        var g = new THREE.Group(), L = 1.83, D = 0.66, baseH = 0.73, padT = 0.08;
        var lam = K.mat("rm-exam-lam-" + (+o.laminate).toString(16), { color: o.laminate, roughness: 0.5, clearcoat: 0.3 }, true);
        var kick = K.mat("rm-exam-kick", { color: 0x54466a, roughness: 0.7 });
        var vinyl = K.mat("rm-exam-vinyl-" + (+o.vinyl).toString(16), { color: o.vinyl, roughness: 0.42, sheen: 0.6, clearcoat: 0.15 }, true);
        var steel = K.mat("rm-exam-steel", { color: 0xc9ccd6, metalness: 0.9, roughness: 0.3 }, true);
        var paper = K.mat("rm-exam-paper", { color: 0xfbf7ef, roughness: 0.85 });
        K.box(L - 0.12, 0.1, D - 0.1, kick, 0, 0, 0, 0, g);
        K.box(L - 0.02, baseH - 0.1, D - 0.02, lam, 0, 0.1, 0, 0.012, g);
        [-0.42, 0.42].forEach(function (x) {                                 /* two drawer fronts with a reveal and a bar pull */
          K.box(0.74, 0.24, 0.018, lam, x, 0.4, D / 2 - 0.004, 0.008, g);
          var pull = new THREE.Mesh(new THREE.CapsuleGeometry(0.007, 0.2, 6, 12), steel); pull.rotation.z = Math.PI / 2; pull.position.set(x, 0.56, D / 2 + 0.03); g.add(pull);
          [-0.09, 0.09].forEach(function (dx) { K.box(0.01, 0.01, 0.03, steel, x + dx, 0.555, D / 2 + 0.015, 0, g); });
          K.box(0.74, 0.2, 0.018, lam, x, 0.15, D / 2 - 0.004, 0.008, g);
        });
        var flatL = L * 0.66, headL = L - flatL;
        K.box(flatL, padT, D, vinyl, (L - flatL) / 2, baseH, 0, 0.03, g);
        var head = new THREE.Group(); K.box(headL, padT, D, vinyl, -headL / 2, 0, 0, 0.03, head);
        head.position.set(-L / 2 + headL, baseH, 0); head.rotation.z = -o.head * Math.PI / 180; g.add(head);
        var strut = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, Math.max(0.05, headL * Math.sin(o.head * Math.PI / 180) * 0.8), 12), steel);
        strut.position.set(-L / 2 + headL * 0.35, baseH + strut.geometry.parameters.height / 2, 0); g.add(strut);
        if (o.paper) {
          K.box(flatL - 0.04, 0.002, 0.5, paper, (L - flatL) / 2, baseH + padT, 0, 0, g);
          var hp = new THREE.Group(); K.box(headL - 0.04, 0.002, 0.5, paper, -headL / 2, padT, 0, 0, hp); hp.position.copy(head.position); hp.rotation.copy(head.rotation); g.add(hp);
          var roll = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.5, 24), paper); roll.rotation.x = Math.PI / 2; roll.position.set(-L / 2 - 0.07, baseH - 0.02, 0); g.add(roll);
          [-0.27, 0.27].forEach(function (z) { K.box(0.09, 0.012, 0.012, steel, -L / 2 - 0.04, baseH - 0.026, z, 0, g); });
        }
        if (o.step) {
          var st = K.box(0.42, 0.2, 0.5, lam, L / 2 + 0.2, 0, 0, 0.015, g); st.name = "rm-step"; g.userData.step = st;
          K.box(0.38, 0.006, 0.46, kick, L / 2 + 0.2, 0.2, 0, 0, g);
        }
        g.userData.seat = [0.25, baseH + padT, D / 2 - 0.12];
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
