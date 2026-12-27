/* deck/2026-12-26-pourline-bespoke.js, the SPINE for the December 26th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * what SpaceX presented to Starbase beside what the approved agreements require (tx-2026-0246).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (wonder), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world, camera and medium and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT, pile cap yellow, with its ONE meaning written in accent.json and copied word for word into every
 * brief: an amount the approved agreements require of SpaceX. Never a label colour for anything else.
 *
 * MATERIALS (each returns a MeshStandardMaterial or MeshPhysicalMaterial):
 *   CH.castConcrete({ tint, boards, seed })  warm board formed concrete, bug holes, lift lines. UVs in metres via K.uvBox.
 *   CH.plywood({ tint, seed })  oiled form plywood with grain, knots and tie holes.   CH.rebar()  rusty steel.   CH.capPaint()  the accent, glossy paint.
 * KIT MODELS installed by CH.boot (K.make(name, opts), metres, origin on the ground, front +z):
 *   form_tower   { h:24, w:6, pour:0.2, bays, seed, panels:0.55 }  rebar cage + plywood formwork, solid concrete to pour*h, yellow cast top face
 *   precast_pile { h:3, w:0.6, below:1.5, cap:true, tide:true, seed } square chamfered pile, y=0 is the WATERLINE, `below` runs under it
 *   test_cylinder { filled:true, d:0.15, h:0.3, seed } concrete in a stripped mould with a yellow top, or an empty translucent mould
 * THE SHORE, one coordinate system: the Gulf is toward -z, land toward +z, the waterline is near z = 0, y = 0 is still water.
 *   CH.sea(THREE, R, { calm:0..1, tint, deep, foam, size, opacity, breakers, seed })  modelled swell, breaking lines near z=0, foam lace, depth colour
 *   CH.beach(THREE, R, { slope:0.035, dune:3, duneZ:40, color, ripples })  sand with a dark mirroring wet band and a dune behind
 *   CH.seaY(x, z) and CH.sandY(x, z) give the surface height so things can be seated.
 *   CH.mirror(THREE, R, obj, { a:0.5 })  a faded upside down copy at y = 0, for calm water or wet sand with the sea or sand opacity under 1
 *
 * No legible text, logo or brand mark in the art. Every count, height or length a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("pourline.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "pourline", look: "v2", tone: "wonder", bespoke: true,
    light: { az: -50, el: 20 },
    sky: { preset: "v2wonder" },
    ground: "#EBCB98",
    material: "#D9C3A0",
    accent: "#FFCC00",
    grade: TXLOOK.grade("wonder")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261226; N.TONE = "wonder"; N.P = TXLOOK.palette("wonder"); N.INK = N.P.ink;
  N.ACCENT = 0xffcc00;
  N.SURF = 0x1fb5b0; N.DEEP = 0x1c5fae; N.SAND = 0xebcb98; N.CONCRETE = 0xd9c3a0; N.REBAR = 0x8a4a2c; N.PLY = 0xd79a52; N.COBALT = 0x1f3fa8;
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  N.hex = function (c) { return "#" + ("000000" + c.toString(16)).slice(-6); };

  /* ---- MATERIALS ---- */
  N.dataTex = function (THREE, w, h, paint, rep) { var t = N.canvasTex(THREE, w, h, paint, rep); t.colorSpace = THREE.NoColorSpace; return t; };
  N._m = {};
  /* board formed concrete: 0.15 m boards, a lift line, bug holes and warm staining. One tile is 1.2 m, so box UVs in metres scale by 1/1.2 */
  N.castConcrete = function (o) {
    o = o || {}; var THREE = N.T, key = "c" + [o.tint, o.boards, o.seed].join(); if (N._m[key]) return N._m[key];
    var boards = o.boards !== false, seed = o.seed || 5;
    function paint(bump) { return function (g, w, h) {
      var r = N.rng(seed); g.fillStyle = bump ? "#8a8a8a" : "#ffffff"; g.fillRect(0, 0, w, h);
      for (var i = 0; i < 46; i++) { var x = r() * w, y = r() * h, q = 90 + r() * 260, up = r() < 0.5, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, bump ? (up ? "rgba(255,255,255,.07)" : "rgba(0,0,0,.07)") : (up ? "rgba(255,244,222,.4)" : "rgba(206,156,108,.1)")); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; [-w, 0, w].forEach(function (dx) { g.setTransform(1, 0, 0, 1, dx, 0); g.fillRect(x - q, y - q, 2 * q, 2 * q); }); g.setTransform(1, 0, 0, 1, 0, 0); }
      if (boards) for (var b = 0; b < 8; b++) { var y0 = b * h / 8, k = r();
        g.fillStyle = bump ? "rgba(" + (k < 0.5 ? "0,0,0" : "255,255,255") + "," + (0.05 + 0.1 * r()) + ")" : "rgba(" + (k < 0.5 ? "150,104,66" : "255,248,232") + "," + (0.06 + 0.14 * r()) + ")"; g.fillRect(0, y0, w, h / 8);
        for (var l = 0; l < 26; l++) { var yy = y0 + r() * h / 8; g.strokeStyle = bump ? "rgba(0,0,0," + (0.05 + 0.12 * r()) + ")" : "rgba(130,92,60," + (0.04 + 0.08 * r()) + ")"; g.lineWidth = 0.6 + r() * 1.6; g.beginPath(); g.moveTo(0, yy); g.bezierCurveTo(w * .3, yy + (r() - .5) * 9, w * .7, yy + (r() - .5) * 9, w, yy); g.stroke(); }
        g.fillStyle = bump ? "rgba(255,255,255,.75)" : "rgba(255,246,226,.55)"; g.fillRect(0, y0 - 1.5, w, 3); g.fillStyle = bump ? "rgba(0,0,0,.4)" : "rgba(110,74,48,.35)"; g.fillRect(0, y0 + 1.5, w, 2); }
      for (var p = 0; p < 260; p++) { var s = 0.8 + Math.pow(r(), 4) * 6; g.fillStyle = bump ? "rgba(0,0,0,.8)" : "rgba(104,70,48,.6)"; g.beginPath(); g.ellipse(r() * w, r() * h, s, s * (.6 + r() * .5), r() * 3, 0, 7); g.fill(); }
      for (var n = 0; n < 16000; n++) { g.fillStyle = r() < .5 ? (bump ? "rgba(0,0,0,.2)" : "rgba(130,96,66,.2)") : "rgba(255,255,255,.22)"; g.fillRect(r() * w, r() * h, 1.4, 1.4); }
    }; }
    return (N._m[key] = new THREE.MeshStandardMaterial({ name: "cast-concrete-" + key, color: o.tint || 0xecd3a8, map: N.canvasTex(THREE, 1024, 1024, paint(false), [1 / 1.2, 1 / 1.2]), bumpMap: N.dataTex(THREE, 1024, 1024, paint(true), [1 / 1.2, 1 / 1.2]), bumpScale: 2.2, roughness: 0.86 }));
  };
  N.plywood = function (o) {
    o = o || {}; var THREE = N.T, key = "p" + [o.tint, o.seed].join(); if (N._m[key]) return N._m[key]; var seed = o.seed || 9;
    function paint(bump) { return function (g, w, h) { var r = N.rng(seed); g.fillStyle = bump ? "#909090" : "#ffffff"; g.fillRect(0, 0, w, h);
      for (var i = 0; i < 150; i++) { var x = r() * w, a = 14 + r() * 46; g.strokeStyle = bump ? "rgba(0,0,0," + (.08 + r() * .2) + ")" : "rgba(122,62,20," + (.07 + r() * .2) + ")"; g.lineWidth = .7 + r() * 3; g.beginPath(); g.moveTo(x, 0); g.bezierCurveTo(x + a * (r() - .5), h * .33, x + a * (r() - .5), h * .66, x, h); g.stroke(); }
      for (var k = 0; k < 7; k++) { var kx = r() * w, ky = r() * h; for (var q = 5; q > 0; q--) { g.strokeStyle = bump ? "rgba(0,0,0,.35)" : "rgba(104,46,14,.4)"; g.lineWidth = 2; g.beginPath(); g.ellipse(kx, ky, q * 3.2, q * 7, 0, 0, 7); g.stroke(); } }
      for (var d = 0; d < 26; d++) { var gx = r() * w, gy = r() * h, gq = 40 + r() * 120, gr = g.createRadialGradient(gx, gy, 0, gx, gy, gq); gr.addColorStop(0, bump ? "rgba(0,0,0,.05)" : "rgba(112,60,26,.22)"); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(gx - gq, gy - gq, 2 * gq, 2 * gq); }
      [[.2, .15], [.8, .15], [.2, .5], [.8, .5], [.2, .85], [.8, .85]].forEach(function (p) { g.fillStyle = bump ? "#000" : "#4a2412"; g.beginPath(); g.arc(p[0] * w, p[1] * h, w * .014, 0, 7); g.fill(); });
      g.strokeStyle = bump ? "rgba(0,0,0,.9)" : "rgba(80,40,16,.8)"; g.lineWidth = 6; g.strokeRect(0, 0, w, h);
    }; }
    return (N._m[key] = new THREE.MeshStandardMaterial({ name: "form-plywood-" + key, color: o.tint || 0xf0b061, map: N.canvasTex(THREE, 512, 1024, paint(false)), bumpMap: N.dataTex(THREE, 512, 1024, paint(true)), bumpScale: 1.4, roughness: 0.55, side: THREE.DoubleSide }));
  };
  N.rebar = function () { return N._m.rb || (N._m.rb = new N.T.MeshStandardMaterial({ name: "rusty-rebar", color: 0xa4532a, roughness: 0.62, metalness: 0.45 })); };
  N.capPaint = function () { return N._m.cp || (N._m.cp = new N.T.MeshPhysicalMaterial({ name: "pile-cap-paint", color: N.ACCENT, roughness: 0.34, clearcoat: 0.6, clearcoatRoughness: 0.25, emissive: N.ACCENT, emissiveIntensity: 0.12 })); };

  /* ---- THE SHORE ---- */
  N.noise2 = function (seed) {
    var r = N.rng(seed), n = 256, a = new Float32Array(n * n); for (var i = 0; i < a.length; i++) a[i] = r();
    var v = function (x, y) { var xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi; fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); var q = function (i, j) { return a[((j % n + n) % n) * n + ((i % n + n) % n)]; }; return (q(xi, yi) * (1 - fx) + q(xi + 1, yi) * fx) * (1 - fy) + (q(xi, yi + 1) * (1 - fx) + q(xi + 1, yi + 1) * fx) * fy; };
    return function (x, y, oct) { var s = 0, k = 1, t = 0; for (var o = 0; o < (oct || 3); o++) { s += v(x, y) * k; t += k; x = x * 2.03 + 17; y = y * 2.03 + 31; k *= .5; } return s / t; };
  };
  N.seaO = { calm: 0.35, breakers: [-5, -15, -29], seed: 26 }; N._nz = N.noise2(2601);
  N.edgeZ = function (x) { return (N._nz(x * .06 + 40, 3.3, 3) - .5) * 5; };      /* the swash edge wanders */
  N.surf = function (x, z) {  /* { y, foam } of the water surface at a world point */
    var o = N.seaO, k = 1 - o.calm, e = N.edgeZ(x), d = -(z - e), wob = (N._nz(x * .035, z * .05, 2) - .5) * 7;
    var y = k * (.16 * Math.sin((z + wob) * .42 + x * .05) + .09 * Math.sin((z * .8 + x * .55 + wob) * .7) + .05 * Math.sin((z * .5 - x * .9) * 1.6)) * Math.min(1, Math.max(0, d) / 10) + (N._nz(x * .8, z * 1.2, 3) - .5) * .09 * (.35 + k);
    var foam = 0;
    o.breakers.forEach(function (bz, i) {
      var c = bz + (N._nz(x * .045 + i * 9, i * 5, 3) - .5) * 9, s = z - c, amp = (.34 + .3 * i) * k * (.35 + 1.1 * N._nz(x * .03 + i * 31, 7 + i, 2));
      y += amp * (s > 0 ? Math.exp(-s * s / .9) : Math.exp(-s * s / 9));        /* steep toward the beach, a long back */
      foam += s > -0.4 ? Math.exp(-Math.pow(s - .5, 2) / (1.3 + i * .5)) * Math.min(1.2, amp * 2.6) + (s > 0 ? Math.exp(-s / 5) * .5 * Math.min(1, amp * 2) : 0) : 0;
    });
    foam += Math.exp(-Math.pow(d - .25, 2) / .22) * 1.1 + (d > 0 ? Math.exp(-d / 2.2) * .5 : 0);
    if (d < 1.2) y = y * Math.max(0, d / 1.2) + .012;
    return { y: y, foam: foam, d: d };
  };
  N.seaY = function (x, z) { return N.surf(x, z).y; };
  N.sea = function (THREE, R, o) {
    o = o || {}; Object.assign(N.seaO, { calm: o.calm == null ? .35 : o.calm, breakers: o.breakers || [-5, -15, -29] });
    var X = o.width || 260, near = o.near == null ? 4 : o.near, nx = o.nx || 520, nz = o.nz || 620, P = [], C = [], F = [], I = [];
    var shallow = new THREE.Color(o.tint || 0x3fd0c4), mid = new THREE.Color(o.mid || N.SURF), deep = new THREE.Color(o.deep || 0x1a6fc0), c = new THREE.Color();
    for (var j = 0; j <= nz; j++) { var t = j / nz, z = near - (.0 + 120 * t * (.18 + .82 * t)); if (t > .92) z = near - 120 * (.92 * (.18 + .82 * .92)) - Math.pow((t - .92) / .08, 3) * 3500;
      var span = X * (t > .92 ? 1 + 24 * Math.pow((t - .92) / .08, 2) : 1);
      for (var i = 0; i <= nx; i++) { var x = (i / nx - .5) * span + (o.x || 0), s = N.surf(x, z), far = Math.min(1, Math.max(0, (-z - 90) / 60)); P.push(x, s.y * (1 - far), z);
        c.copy(shallow).lerp(mid, Math.min(1, Math.max(0, s.d) / 14)).lerp(deep, Math.min(1, Math.max(0, (s.d - 18) / 90))); C.push(c.r, c.g, c.b); F.push((s.d < -.35 ? -9 : s.foam * (o.foam == null ? 1 : o.foam)) * (1 - far)); } }
    for (j = 0; j < nz; j++) for (i = 0; i < nx; i++) { var a = j * (nx + 1) + i, b2 = a + 1, d = a + nx + 1, e = d + 1; I.push(a, b2, d, b2, e, d); }
    var g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); g.setAttribute("aFoam", new THREE.Float32BufferAttribute(F, 1)); g.setIndex(I); g.computeVertexNormals();
    var nzf = N.noise2(77), wn = N.dataTex(THREE, 512, 512, function (q, w, h) { var im = q.createImageData(w, h), H = new Float32Array(w * h), per = function (u, v, f) { var a0 = nzf(u * f, v * f, 3), a1 = nzf((u - 1) * f, v * f, 3), b0 = nzf(u * f, (v - 1) * f, 3), b1 = nzf((u - 1) * f, (v - 1) * f, 3); return (a0 * (1 - u) + a1 * u) * (1 - v) + (b0 * (1 - u) + b1 * u) * v; };
      for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) H[y * w + x] = per(x / w, y / h, 9) + .5 * per(x / w, y / h, 23);
      for (y = 0; y < h; y++) for (x = 0; x < w; x++) { var dx = (H[y * w + (x + 1) % w] - H[y * w + (x + w - 1) % w]) * 5, dy = (H[((y + 1) % h) * w + x] - H[((y + h - 1) % h) * w + x]) * 5, l = Math.hypot(dx, dy, 1), k = (y * w + x) * 4; im.data[k] = (-dx / l * .5 + .5) * 255; im.data[k + 1] = (dy / l * .5 + .5) * 255; im.data[k + 2] = (1 / l * .5 + .5) * 255; im.data[k + 3] = 255; } q.putImageData(im, 0, 0); });
    wn.wrapS = wn.wrapT = THREE.RepeatWrapping;
    var m = new THREE.MeshPhysicalMaterial({ name: "gulf-water", vertexColors: true, roughness: o.rough == null ? .1 : o.rough, ior: 1.333, clearcoat: .5, clearcoatRoughness: .06, envMapIntensity: o.env == null ? 1.15 : o.env, transparent: (o.opacity || 1) < 1, opacity: o.opacity || 1 });
    m.onBeforeCompile = function (sh) {
      sh.uniforms.uWN = { value: wn }; sh.uniforms.uRip = { value: o.ripple == null ? .5 : o.ripple };
      sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nattribute float aFoam; varying float vFoam; varying vec3 vWP;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvFoam = aFoam; vWP = (modelMatrix * vec4(position,1.0)).xyz;");
      sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nuniform sampler2D uWN; uniform float uRip; varying float vFoam; varying vec3 vWP; float gFoam;\nfloat h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\nfloat cell(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y));vec2 o=vec2(h21(i+g),h21(i+g+7.7));float d=length(g+o-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}")
        .replace("#include <color_fragment>", "#include <color_fragment>\nif (vFoam < -4.0) discard;\nvec2 q = vWP.xz; vec2 wv = (texture2D(uWN, q*.09).xy-.5)*1.4;\nfloat lace = 1.0 - smoothstep(0.0, .30, cell(q*1.5+wv)); float fine = 1.0 - smoothstep(0.0,.34, cell(q*4.6+wv*2.0));\nfloat near = 1.0 - smoothstep(30.0, 90.0, length(cameraPosition - vWP));\nfloat ft = texture2D(uWN, q*.33).x*.55 + texture2D(uWN, q*1.3+.2).y*.45;\ngFoam = clamp(smoothstep(.8, 1.35, vFoam + (ft-.5)*2.6) + smoothstep(.12, .8, vFoam) * mix(.45, max(lace, fine*.6), near), 0.0, 1.0);\ndiffuseColor.rgb = mix(diffuseColor.rgb, vec3(1.0, .985, .95) * (.8 + .4*smoothstep(.36,.6,ft)), gFoam); diffuseColor.a = mix(diffuseColor.a, 1.0, gFoam);")
        .replace("#include <roughnessmap_fragment>", "#include <roughnessmap_fragment>\nroughnessFactor = mix(roughnessFactor, .8, gFoam);")
        .replace("#include <normal_fragment_maps>", "#include <normal_fragment_maps>\n{ vec3 n1 = texture2D(uWN, vWP.xz*.16).xyz*2.-1.; vec3 n2 = texture2D(uWN, vWP.zx*.047+.3).xyz*2.-1.; float fd = 1.0 - .75*smoothstep(20.0, 160.0, length(cameraPosition - vWP)); vec3 up = vec3(n1.x+n2.x, 0.0, -(n1.y+n2.y)) * uRip * fd * (1.0+.5*gFoam); normal = normalize(normal + (viewMatrix*vec4(up,0.0)).xyz); }");
    };
    m.customProgramCacheKey = function () { return "gulf" + (o.ripple || 0); };
    var mesh = new THREE.Mesh(g, m); mesh.receiveShadow = true; mesh.name = "gulf-water"; mesh.userData.txSurface = false; R.scene.add(mesh); return mesh;
  };
  N.beachO = { slope: .035, dune: 3, duneZ: 40 };
  N.sandY = function (x, z) {
    var o = N.beachO, e = N.edgeZ(x), d = z - e, y = d * o.slope; if (d < 0) y = d * .06;
    var dz = z - o.duneZ - (N._nz(x * .02 + 5, 1.5, 2) - .5) * 16; if (dz > -14) { var t = Math.min(1, (dz + 14) / 16); y += o.dune * t * t * (3 - 2 * t) * (.45 + 1.1 * N._nz(x * .035 + 11, z * .03, 3)); }
    return y + (d > 3 ? (N._nz(x * .22, z * .22, 3) - .5) * .16 * Math.min(1, (d - 3) / 6) : 0);
  };
  N.beach = function (THREE, R, o) {
    o = o || {}; Object.assign(N.beachO, { slope: o.slope == null ? .035 : o.slope, dune: o.dune == null ? 3 : o.dune, duneZ: o.duneZ == null ? 40 : o.duneZ });
    var X = o.width || 240, z0 = -14, z1 = o.back || 130, nx = 420, nz = 520, g = new THREE.PlaneGeometry(1, 1, nx, nz), p = g.attributes.position;
    for (var j = 0, k = 0; j <= nz; j++) for (var i = 0; i <= nx; i++, k++) { var x = (i / nx - .5) * X + (o.x || 0), z = z0 + (z1 - z0) * Math.pow(j / nz, 1.35); p.setXYZ(k, x, N.sandY(x, z), z); }
    g.computeVertexNormals();
    var E = new Float32Array(p.count); for (k = 0; k < p.count; k++) E[k] = p.getZ(k) - N.edgeZ(p.getX(k)); g.setAttribute("aD", new THREE.BufferAttribute(E, 1));
    var m = new THREE.MeshPhysicalMaterial({ name: "shore-sand", color: o.color || 0xf0cd96, roughness: .94, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: .9, transparent: (o.opacity || 1) < 1, opacity: o.opacity || 1 });
    m.onBeforeCompile = function (sh) {
      sh.uniforms.uWet = { value: o.wet == null ? 5.5 : o.wet }; sh.uniforms.uRp = { value: o.ripples == null ? 1 : o.ripples };
      sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nattribute float aD; varying float vD; varying vec3 vWP;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvD = aD; vWP = (modelMatrix * vec4(position,1.0)).xyz;");
      sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nuniform float uWet,uRp; varying float vD; varying vec3 vWP; float gW;\nfloat h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\nfloat n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}\nfloat hs(vec2 p){float w=n2(p*.7)*2.6; return (.5+.5*sin((p.y*1.0+p.x*.25)*17.+w*3.4))*.6*uRp*smoothstep(.25,.6,n2(p*.33+3.)) + .35*n2(p*7.)+.07*n2(p*31.);}")
        .replace("#include <color_fragment>", "#include <color_fragment>\ngW = 1.0 - smoothstep(uWet*.45, uWet, vD + (n2(vWP.xz*.5)-.5)*2.4);\nfloat sp = n2(vWP.xz*160.); float fr=1.0-smoothstep(4.,26.,length(cameraPosition-vWP));\ndiffuseColor.rgb *= 1.0 + (.24*(sp-.5))*fr + .16*(n2(vWP.xz*.35)-.5);\ndiffuseColor.rgb *= mix(vec3(1.0), vec3(.60,.50,.46), gW);\nfloat shell = step(.992, h2(floor(vWP.xz*31.)))*fr*(1.0-gW); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(1.,.95,.88), shell*.7);")
        .replace("#include <roughnessmap_fragment>", "#include <roughnessmap_fragment>\nroughnessFactor = mix(roughnessFactor, .16, gW);")
        .replace("#include <normal_fragment_maps>", "#include <normal_fragment_maps>\n{ float fd=1.0-smoothstep(5.,45.,length(cameraPosition-vWP)); vec2 e=vec2(.012,0.); float a=hs(vWP.xz); vec2 gr=vec2(hs(vWP.xz+e)-a, hs(vWP.xz+e.yx)-a)/e.x*.0055*fd*(1.0-gW*.96); normal=normalize(normal-(viewMatrix*vec4(gr.x,0.,gr.y,0.)).xyz*3.0); }")
        .replace("#include <clearcoat_normal_fragment_begin>", "#include <clearcoat_normal_fragment_begin>")
        .replace("material.clearcoat = clearcoat;", "material.clearcoat = clearcoat * gW;");
      sh.fragmentShader = sh.fragmentShader.replace("#include <lights_physical_fragment>", "#include <lights_physical_fragment>\nmaterial.clearcoat *= gW;");
    };
    m.customProgramCacheKey = function () { return "shoresand"; };
    var mesh = new THREE.Mesh(g, m); mesh.receiveShadow = true; mesh.name = "shore-sand"; mesh.userData.txSurface = false; R.scene.add(mesh); return mesh;
  };
  N.mirror = function (THREE, R, obj, o) {
    o = o || {}; var c = obj.clone(true); c.scale.y *= -1; c.position.y *= -1;
    c.traverse(function (m) { if (!m.isMesh) return; m.castShadow = m.receiveShadow = false; m.material = m.material.clone(); m.material.transparent = true; m.material.opacity = o.a == null ? .5 : o.a; m.material.side = THREE.BackSide; });
    R.scene.add(c); return c;
  };

  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function cbox(w, h, d, r, mat) { var m = TXT.roundedBox(w, h, d, r, mat); K.uvBox(m.geometry, 1); return m; }
    N.cbox = cbox;
    K.define("form_tower", {
      size: [6.8, 24, 6.8], options: { h: 24, w: 6, pour: 0.2, panels: 0.55, seed: 3 },
      note: "A square rebar cage inside open plywood formwork, concrete cast to pour x h with a painted top face.",
      make: function (o) {
        var g = new THREE.Group(), h = o.h, w = o.w, r = N.rng(o.seed), rb = N.rebar(), ply = [N.plywood({ seed: 9 }), N.plywood({ seed: 21, tint: 0xe39a4e }), N.plywood({ seed: 33, tint: 0xf6c07a })], con = N.castConcrete({}), ph = h * o.pour;
        var steel = K.mat("form-waler", { color: 0x2f62b4, roughness: .45, metalness: .5 });
        var c = cbox(w, ph, w, .06, con); c.position.y = ph / 2; g.add(c);
        var top = TXT.roundedBox(w - .04, .16, w - .04, .05, N.capPaint()); top.position.y = ph + .06; g.add(top);
        var n = Math.round(w / .6), half = w / 2 - .22, list = [], hv = h - ph + .1, vg = new THREE.CylinderGeometry(.045, .045, hv, 8);
        for (var i = 0; i <= n; i++) { var t = -half + 2 * half * i / n; [[t, -half], [t, half], [-half, t], [half, t]].forEach(function (p) { list.push([p[0] + (r() - .5) * .03, ph + hv / 2, p[1] + (r() - .5) * .03]); }); }
        var im = new THREE.InstancedMesh(vg, rb, list.length), M = new THREE.Matrix4(); list.forEach(function (p, i) { M.makeTranslation(p[0], p[1], p[2]); im.setMatrixAt(i, M); }); g.add(im);
        var ties = Math.floor((h - ph) / .5), tg = new THREE.CylinderGeometry(.03, .03, 2 * half + .1, 6), it = new THREE.InstancedMesh(tg, rb, ties * 4), q = new THREE.Quaternion(), s1 = new THREE.Vector3(1, 1, 1), e = new THREE.Euler();
        for (var k = 0; k < ties; k++) { var y = ph + .4 + k * .5 + (r() - .5) * .05; [[0, -half, 0], [0, half, 0], [-half, 0, 1], [half, 0, 1]].forEach(function (p, j) { if (p[2]) e.set(Math.PI / 2, 0, 0); else e.set(0, 0, Math.PI / 2); q.setFromEuler(e); M.compose(new THREE.Vector3(p[0], y, p[1]), q, s1); it.setMatrixAt(k * 4 + j, M); }); } g.add(it);
        /* the forms: 2.4 m lifts of 1.2 m sheets on each face, fewer the higher they go, stripped off the poured part on +z and -x */
        var pw = 1.2, pp = 2.4, lifts = Math.floor(h * o.panels / pp), off = w / 2 + .12;
        for (var l = 0; l < lifts; l++) for (var f = 0; f < 4; f++) { var y0 = l * pp; if (y0 + pp < ph + pp * .9 && (f === 0 || f === 3)) continue; if ((f === 0 || f === 3) && l >= Math.ceil(ph / pp) + 2) continue; if (l > lifts - 2 && r() < .4) continue;
          var face = new THREE.Group(), cols = Math.floor(w / pw); for (var cI = 0; cI < cols; cI++) { if (r() < .06) continue; var sh = TXT.roundedBox(pw - .02, pp - .03, .05, .008, ply[Math.floor(r() * 3)]); sh.position.set(-w / 2 + pw * (cI + .5), y0 + pp / 2, 0); face.add(sh); }
          [.45, 1.2, 1.95].forEach(function (dy) { var wa = TXT.roundedBox(w + .5, .14, .1, .02, steel); wa.position.set(0, y0 + dy, .08); face.add(wa); });
          for (var b = 0; b < 3; b++) { var st = TXT.roundedBox(.1, pp, .12, .02, steel); st.position.set((b - 1) * w * .36, y0 + pp / 2, .18); face.add(st); }
          face.position.set([0, -off, 0, off][f] * 0 + (f === 1 ? off : f === 3 ? -off : 0), 0, f === 0 ? off : f === 2 ? -off : 0); face.rotation.y = [0, Math.PI / 2, Math.PI, -Math.PI / 2][f]; g.add(face); }
        return shade(g);
      }
    });
    K.define("precast_pile", {
      size: [.6, 3, .6], options: { h: 3, w: .6, below: 1.5, cap: true, tide: true, seed: 1 },
      note: "A square chamfered precast pile, y = 0 at the waterline, painted cap, tide stain and barnacle collar.",
      make: function (o) {
        var g = new THREE.Group(), r = N.rng(o.seed * 77 + 5), H = o.h + o.below, w = o.w, b = w * .14, S = new THREE.Shape(), a = w / 2;
        [[-a + b, -a], [a - b, -a], [a, -a + b], [a, a - b], [a - b, a], [-a + b, a], [-a, a - b], [-a, -a + b]].forEach(function (p, i) { i ? S.lineTo(p[0], p[1]) : S.moveTo(p[0], p[1]); }); S.closePath();
        var capH = o.cap ? Math.min(o.h * .3, w * .55) : 0, geo = new THREE.ExtrudeGeometry(S, { depth: H - capH, bevelEnabled: false, steps: 24 }); geo.rotateX(-Math.PI / 2); geo.translate(0, -o.below, 0); K.uvBox(geo, 1);
        var m = N.castConcrete({ boards: false, seed: 5 + o.seed % 3 }).clone();
        if (o.tide) { var P = geo.attributes.position, C = [], cc = new THREE.Color(), dry = new THREE.Color(1, 1, 1), wet = new THREE.Color(.42, .5, .4); for (var i = 0; i < P.count; i++) { var y = P.getY(i); cc.copy(wet).lerp(dry, Math.min(1, Math.max(0, (y - .12 * w) / (w * .9)))); C.push(cc.r, cc.g, cc.b); } geo.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); m.vertexColors = true; }
        g.add(new THREE.Mesh(geo, m));
        if (o.cap) { var cg = new THREE.ExtrudeGeometry(S, { depth: capH, bevelEnabled: true, bevelThickness: w * .04, bevelSize: w * .035, bevelSegments: 3 }); cg.rotateX(-Math.PI / 2); cg.translate(0, o.h - capH, 0); g.add(new THREE.Mesh(cg, N.capPaint())); }
        if (o.tide) { var n = 90, bg = new THREE.ConeGeometry(w * .035, w * .04, 6), bm = new THREE.InstancedMesh(bg, K.mat("barnacle", { color: 0xe9dcc6, roughness: .95 }), n), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); for (var k = 0; k < n; k++) { var f = Math.floor(r() * 4), u = (r() - .5) * w * .72, yy = (Math.pow(r(), 1.6) * .5 - .08) * w, th = f * Math.PI / 2; e.set(Math.PI / 2, 0, 0); q.setFromEuler(new THREE.Euler(Math.PI / 2, th, 0, "YXZ")); var sc = .5 + r(); M.compose(new THREE.Vector3(Math.sin(th) * a + Math.cos(th) * u, yy, Math.cos(th) * a - Math.sin(th) * u), q, new THREE.Vector3(sc, sc, sc)); bm.setMatrixAt(k, M); } g.add(bm); }
        return shade(g);
      }
    });
    K.define("test_cylinder", {
      size: [.16, .31, .16], options: { filled: true, d: .15, h: .3, seed: 1 },
      note: "A concrete test cylinder: cast concrete with a painted top, or its empty ribbed plastic mould.",
      make: function (o) {
        var g = new THREE.Group(), R0 = o.d / 2, h = o.h;
        if (o.filled) { var pts = [[0, 0], [R0 - .004, 0], [R0, .004], [R0, h - .003], [R0 - .003, h], [0, h]].map(function (p) { return new THREE.Vector2(p[0], p[1]); }); var m = N.castConcrete({ boards: false, seed: 5 + o.seed % 3 }).clone(); m.map = m.map.clone(); m.map.repeat.set(1.2, .75); m.bumpMap = m.bumpMap.clone(); m.bumpMap.repeat.set(1.2, .75); m.map.needsUpdate = m.bumpMap.needsUpdate = true; m.map.offset.x = m.bumpMap.offset.x = o.seed * .37; var lg = new THREE.LatheGeometry(pts, 96), uv = lg.attributes.uv, lp = lg.attributes.position; for (var ui = 0; ui < uv.count; ui++) uv.setY(ui, lp.getY(ui) / h); g.add(new THREE.Mesh(lg, m)); var t = new THREE.Mesh(new THREE.CylinderGeometry(R0 - .003, R0 - .001, .012, 64), N.capPaint()); t.position.y = h + .003; g.add(t); }
        else { var T = .003, pp = [[0, .003], [R0 - T, .003], [R0 - T, h - .004], [R0 + .001, h - .002], [R0 + .006, h - .004], [R0 + .006, h - .014], [R0, h - .016], [R0, h * .5], [R0 + .002, h * .49], [R0 + .002, h * .47], [R0, h * .46], [R0, 0], [0, 0]].map(function (p) { return new THREE.Vector2(p[0], p[1]); }); g.add(new THREE.Mesh(new THREE.LatheGeometry(pp, 64), new THREE.MeshPhysicalMaterial({ name: "mould-plastic", color: 0xd8f0ff, roughness: .28, transmission: .55, thickness: .004, ior: 1.46, clearcoat: .5, side: THREE.DoubleSide, transparent: true, opacity: .8 }))); }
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
      ".lab.req { color:#FFCC00; }",
      ".hook, .dek, .lab, .kick, .count, .src { font-feature-settings:\"calt\" 0; }",
      ".hook, .dek, .kick, .count, .lab { text-shadow:0 0 2px " + halo + ", 0 1px 14px " + halo2 + "; }",
      ".tx-site, .src { text-shadow:0 0 2px " + halo + ", 0 1px 4px " + halo2 + "; }"
    ].join("\n") + "\n" + TXLOOK.css(N.TONE);
  };
  /* the bespoke type seat: a soft tint in the tone's deep hue around wherever this frame put its type */
  N.seat = function (cx, o) {
    o = Object.assign({ tone: N.TONE }, o || {});
    /* the furniture stands on ONE even wash at the head and ONE at the foot, with only a faint local seat, so no frame shows a smudge behind its small mono */
    if ([".kick", ".count", ".tx-site", ".src"].indexOf(o.sel) >= 0) {
      if (o.sel === ".tx-site") TXLOOK.footWash(cx, { tone: N.TONE, w: N.W, h: N.H, height: 250, a: 0.62 });
      if (o.sel === ".kick") { var g = cx.createLinearGradient(0, 0, 0, 230); for (var k = 0; k <= 6; k++) { var t = k / 6, e = 1 - t * t * (3 - 2 * t); g.addColorStop(t, "rgba(" + N.lowRGB() + "," + (0.5 * e).toFixed(4) + ")"); } cx.fillStyle = g; cx.fillRect(0, 0, N.W, 230); }
      o.a = Math.min(0.2, (o.a || 0.5) * 0.4); o.fade = 150;
    }
    return TXLOOK.typeSeat(cx, o);
  };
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
