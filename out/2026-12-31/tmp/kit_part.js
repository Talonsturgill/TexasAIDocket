  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    var PI = Math.PI;
    function shade(g) { g.traverse(function (m) { if (m.isMesh && !m.userData.noCast) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    function V(x, y, z) { return new THREE.Vector3(x, y, z); }
    function phys(o) { return new THREE.MeshPhysicalMaterial(o); }
    function speck(seed, n, lo, hi) { var r = N.rng(seed), t = N.canvasTex(THREE, 512, 512, function (g, w, h) { g.fillStyle = "#909090"; g.fillRect(0, 0, w, h); for (var i = 0; i < n; i++) { var q = lo + r() * hi; g.fillStyle = "rgba(" + (r() > 0.5 ? "225,225,225," : "50,50,50,") + (0.08 + r() * 0.2) + ")"; g.fillRect(r() * w, r() * h, q, q * 0.7); } }, [2, 2]); t.colorSpace = THREE.NoColorSpace; return t; }
    function weave(seed) { var r = N.rng(seed), t = N.canvasTex(THREE, 512, 512, function (g, w, h) { g.fillStyle = "#808080"; g.fillRect(0, 0, w, h); for (var y = 0; y < h; y += 4) for (var x = 0; x < w; x += 4) { var k = ((x + y) / 4) % 2, v = (k ? 150 : 96) + r() * 34; g.fillStyle = "rgb(" + v + "," + v + "," + v + ")"; g.fillRect(x, y, 4, 4); } }, [5, 5]); t.colorSpace = THREE.NoColorSpace; return t; }
    function tread() { var t = N.canvasTex(THREE, 256, 256, function (g, w, h) { g.fillStyle = "#6e6e6e"; g.fillRect(0, 0, w, h); g.fillStyle = "#f2f2f2"; for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) { g.save(); g.translate((i + 0.5) * 64, (j + 0.5) * 64); g.rotate(((i + j) % 2 ? 1 : -1) * PI / 4); g.beginPath(); g.ellipse(0, 0, 22, 6, 0, 0, 6.3); g.fill(); g.restore(); } }, [6, 2]); t.colorSpace = THREE.NoColorSpace; return t; }
    var fine = speck(5, 4200, 1, 2), cloth = weave(9), dia = tread();
    var M = N.M = {
      white: phys({ color: 0xf1ede4, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
      stripe: phys({ color: N.STRIPE, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
      stripe2: phys({ color: N.STRIPE2, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
      steel: phys({ color: 0xd6dbe6, metalness: 0.9, roughness: 0.25 }),
      plate: phys({ color: 0xc8ced8, metalness: 0.85, roughness: 0.34, bumpMap: dia, bumpScale: 2.2 }),
      black: phys({ color: 0x23262f, roughness: 0.5, bumpMap: fine, bumpScale: 0.4 }),
      rubber: phys({ color: 0x1c1e25, roughness: 0.8 }),
      cushion: phys({ color: N.CUSHION, roughness: 0.48, clearcoat: 0.25, clearcoatRoughness: 0.5, bumpMap: fine, bumpScale: 0.5 }),
      sheet: phys({ color: 0xf6efe2, roughness: 0.85, sheen: 0.5, sheenRoughness: 0.6, bumpMap: cloth, bumpScale: 0.5 }),
      blanket: phys({ color: N.BLANKET, roughness: 0.92, sheen: 1, sheenRoughness: 0.5, sheenColor: new THREE.Color(0xffe2c4), bumpMap: cloth, bumpScale: 2.2 }),
      strap: phys({ color: N.STRAP, roughness: 0.7, bumpMap: cloth, bumpScale: 1 }),
      frame: phys({ color: N.FRAME, roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.12, metalness: 0.1 }),
      cabinet: phys({ color: 0xe8e2d4, roughness: 0.4, clearcoat: 0.3 }),
      floor: phys({ color: 0x7f8dad, roughness: 0.45, clearcoat: 0.3, bumpMap: fine, bumpScale: 0.5 }),
      glass: phys({ color: 0x24364f, roughness: 0.08, clearcoat: 1, metalness: 0.2 }),
      led: new THREE.MeshStandardMaterial({ color: 0xfff6df, emissive: 0xfff0cf, emissiveIntensity: 2.4, roughness: 0.3 }),
      lampOff: phys({ color: 0xb8323a, roughness: 0.16, clearcoat: 1 }),
      lampOn: new THREE.MeshStandardMaterial({ color: 0xff5a4a, emissive: 0xff3b2a, emissiveIntensity: 2.6, roughness: 0.2 }),
      white2: new THREE.MeshStandardMaterial({ color: 0xfdf6e6, emissive: 0xfff4dd, emissiveIntensity: 0.5, roughness: 0.2 }),
      amberOn: new THREE.MeshStandardMaterial({ color: 0xffb13a, emissive: 0xff9a1f, emissiveIntensity: 1.4, roughness: 0.25 }),
      casing: phys({ color: 0xffb52e, roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.35, bumpMap: fine, bumpScale: 0.5 })
    };
    function rb(w, h, d, r, m, x, y, z, p) { var b = TXT.roundedBox(w, h, d, Math.min(r, w / 2.05, h / 2.05, d / 2.05), m); b.position.set(x, y, z); if (p) p.add(b); return b; }
    function tube(pts, r, m, o, p) { var t = TXT.tube(pts, r, m, o || { segments: 80, radial: 14 }); if (p) p.add(t); return t; }
    function cyl(r, l, m, x, y, z, ax, p, seg) { var c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, seg || 40), m); if (ax === "x") c.rotation.z = PI / 2; if (ax === "z") c.rotation.x = PI / 2; c.position.set(x, y, z); if (p) p.add(c); return c; }
    function lathe(pts, m, seg, p) { var q = new THREE.Mesh(new THREE.LatheGeometry(pts.map(function (a) { return new THREE.Vector2(a[0], a[1]); }), seg || 64), m); if (p) p.add(q); return q; }
    N.rb = rb; N.tubeOf = tube; N.cyl = cyl; N.lathe = lathe;
    /* keep only the triangles of a model that pass `keep(x,y,z)` at their middle, in the model's own frame */
    function trim(g, keep) {
      g.updateMatrixWorld(true); var inv = g.matrixWorld.clone().invert(), a = V(0, 0, 0), b = V(0, 0, 0), c = V(0, 0, 0);
      g.traverse(function (m) { if (!m.isMesh || m.isInstancedMesh) return; var q = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(), P = q.attributes.position, mt = inv.clone().multiply(m.matrixWorld), ok = [], i, n;
        for (i = 0; i < P.count; i += 3) { a.fromBufferAttribute(P, i).applyMatrix4(mt); b.fromBufferAttribute(P, i + 1).applyMatrix4(mt); c.fromBufferAttribute(P, i + 2).applyMatrix4(mt); if (keep((a.x + b.x + c.x) / 3, (a.y + b.y + c.y) / 3, (a.z + b.z + c.z) / 3)) ok.push(i, i + 1, i + 2); }
        if (ok.length === P.count) return; if (!ok.length) { m.visible = false; return; }
        var out = new THREE.BufferGeometry(); for (n in q.attributes) { var A = q.attributes[n], s = A.itemSize, d = new Float32Array(ok.length * s); for (i = 0; i < ok.length; i++) for (var k = 0; k < s; k++) d[i * s + k] = A.array[ok[i] * s + k]; out.setAttribute(n, new THREE.BufferAttribute(d, s, A.normalized)); }
        m.geometry = out; });
      return g;
    }
    K.define("ambulance", {
      size: [2.5, 2.95, 6.9], options: "doors (0 shut to 1 wide open), lights (true lights the red lamps), stripe, interior", note: "A box ambulance on a pickup chassis, drawn to no maker's design and carrying no letters or emblem: white box body with a stripe, side compartments, a curb side entry door, roof and corner lamps, a tread plate step, twin rear doors with windows on hinges, and a lit patient compartment behind them with a bench, cabinets and grab rails. userData.bay = {y, z0, z1, w, h} is the inside.",
      make: function (o) {
        o = Object.assign({ doors: 0, lights: false, stripe: null, interior: true }, o || {}); var g = new THREE.Group(), cab = K.make("pickup", { seed: 3, color: 0xf1ede4, metallic: 0, trim: "chrome" }), i, s;
        trim(cab, function (x, y, z) { return z > -1.2 || y < 0.86 && !(z < -2.2); }); g.add(cab);
        var z0 = -1.3, z1 = -3.95, W = 2.3, y0 = 0.86, y1 = 2.78, L = z0 - z1, zc = (z0 + z1) / 2, H = y1 - y0, t = 0.07, st = o.stripe != null ? phys({ color: o.stripe, roughness: 0.3, clearcoat: 1 }) : M.stripe;
        [-1, 1].forEach(function (s) { rb(t, H, L, 0.03, M.white, s * (W / 2 - t / 2), (y0 + y1) / 2, zc, g); });
        rb(W, 0.09, L + 0.02, 0.04, M.white, 0, y1, zc, g); rb(W, 0.08, L, 0.03, M.floor, 0, y0, zc, g); rb(W - 0.02, H, t, 0.03, M.white, 0, (y0 + y1) / 2, z0, g);
        /* corner extrusions, roof rail, skirts */
        [-1, 1].forEach(function (s) { [z0, z1].forEach(function (z) { cyl(0.05, H + 0.02, M.white, s * (W / 2 - 0.045), (y0 + y1) / 2, z + (z === z1 ? 0.045 : -0.045), "y", g); }); tube([[s * (W / 2 - 0.02), y1 + 0.03, z0], [s * (W / 2 - 0.02), y1 + 0.03, z1]], 0.022, M.steel, { segments: 4, radial: 12 }, g);
          rb(0.06, 0.32, 0.5, 0.025, M.white, s * (W / 2 - 0.03), 0.66, z1 + 0.27, g); rb(0.05, 0.3, 0.22, 0.02, M.white, s * (W / 2 - 0.03), 0.67, z0 - 0.02, g); rb(0.07, 0.07, L, 0.02, M.plate, s * (W / 2 - 0.01), 0.84, zc, g);
          /* the stripe wraps box and cab */
          rb(0.014, 0.24, L - 0.1, 0.006, st, s * (W / 2 + 0.004), 1.42, zc, g); rb(0.012, 0.05, L - 0.1, 0.005, M.stripe2, s * (W / 2 + 0.004), 1.22, zc, g);
          /* compartment doors: seams, hinges and paddle handles */
          [[-1.66, 0.56, 1.72, 1.1], [-2.35, 0.66, 1.1, 0.4], [-3.45, 0.74, 1.72, 1.1]].forEach(function (d, k) { var cz = d[0], dw = d[1]; if (s < 0 && k === 1) return; rb(0.016, d[3] + 0.5, dw, 0.03, M.white, s * (W / 2 + 0.002), d[2] - 0.05, cz, g); tube([[s * (W / 2 + 0.009), d[2] - 0.05 - (d[3] + 0.5) / 2, cz - dw / 2], [s * (W / 2 + 0.009), d[2] - 0.05 + (d[3] + 0.5) / 2, cz - dw / 2]], 0.006, M.rubber, { segments: 2, radial: 6 }, g); tube([[s * (W / 2 + 0.009), d[2] - 0.05 - (d[3] + 0.5) / 2, cz + dw / 2], [s * (W / 2 + 0.009), d[2] - 0.05 + (d[3] + 0.5) / 2, cz + dw / 2]], 0.006, M.rubber, { segments: 2, radial: 6 }, g); rb(0.03, 0.11, 0.09, 0.015, M.steel, s * (W / 2 + 0.014), d[2] - 0.35, cz - dw / 2 + 0.1, g); });
          /* side windows and lamps */
          rb(0.02, 0.42, 0.56, 0.05, M.black, s * (W / 2 + 0.006), 2.2, -2.45, g); rb(0.022, 0.35, 0.49, 0.04, M.glass, s * (W / 2 + 0.009), 2.2, -2.45, g);
          [-1.5, -3.75].forEach(function (z) { rb(0.05, 0.11, 0.2, 0.03, M.steel, s * (W / 2 + 0.01), 2.6, z, g); rb(0.05, 0.08, 0.17, 0.025, o.lights ? M.lampOn : M.lampOff, s * (W / 2 + 0.025), 2.6, z, g); });
          rb(0.05, 0.12, 0.26, 0.03, M.white2, s * (W / 2 + 0.02), 2.58, -2.45, g); });
        /* lamp bar over the cab and on the box face */
        rb(1.5, 0.1, 0.24, 0.045, M.black, 0, 2.05, 0.25, g); for (i = 0; i < 6; i++) rb(0.22, 0.1, 0.22, 0.04, i === 2 || i === 3 ? M.white2 : o.lights ? M.lampOn : M.lampOff, -0.6 + i * 0.24, 2.11, 0.25, g);
        for (i = 0; i < 5; i++) rb(0.24, 0.12, 0.05, 0.03, i === 2 ? M.white2 : o.lights ? M.lampOn : M.lampOff, -0.84 + i * 0.42, 2.6, z0 + 0.05, g);
        /* rear: frame, lamps, step, doors on hinges */
        rb(W, 0.24, t, 0.03, M.white, 0, y1 - 0.11, z1, g); rb(W, 0.1, t, 0.03, M.white, 0, y0 + 0.02, z1, g); [-1, 1].forEach(function (s) { rb(0.16, H, t, 0.03, M.white, s * (W / 2 - 0.08), (y0 + y1) / 2, z1, g); rb(0.12, 0.16, 0.05, 0.03, o.lights ? M.lampOn : M.lampOff, s * (W / 2 - 0.08), y1 - 0.14, z1 - 0.04, g); rb(0.1, 0.24, 0.05, 0.03, M.lampOff, s * (W / 2 - 0.08), 1.12, z1 - 0.04, g); rb(0.1, 0.1, 0.05, 0.03, M.amberOn, s * (W / 2 - 0.08), 1.32, z1 - 0.04, g); });
        rb(0.5, 0.1, 0.05, 0.03, M.white2, 0, y1 - 0.1, z1 - 0.04, g); rb(W - 0.1, 0.1, 0.42, 0.03, M.plate, 0, 0.56, z1 - 0.2, g); rb(W - 0.1, 0.16, 0.1, 0.03, M.black, 0, 0.55, z1 - 0.38, g);
        var dw = (W - 0.34) / 2, dh = H - 0.32, a = o.doors * PI * 0.72;
        [-1, 1].forEach(function (s) { var d = new THREE.Group(); d.position.set(s * (W / 2 - 0.16), y0 + 0.08 + dh / 2, z1 - 0.02); d.rotation.y = s * a; var k = -s;
          rb(dw, dh, 0.06, 0.035, M.white, k * dw / 2, 0, -0.02, d); rb(dw - 0.05, 0.24, 0.012, 0.005, st, k * dw / 2, 1.42 - (y0 + 0.08 + dh / 2), -0.055, d); rb(dw * 0.7, 0.52, 0.03, 0.06, M.black, k * dw / 2, dh * 0.24, -0.045, d); rb(dw * 0.62, 0.45, 0.04, 0.05, M.glass, k * dw / 2, dh * 0.24, -0.048, d);
          rb(0.06, 0.2, 0.05, 0.02, M.steel, k * (dw - 0.1), -0.2, -0.07, d); rb(dw - 0.14, dh - 0.16, 0.02, 0.03, M.cabinet, k * dw / 2, 0, 0.018, d); tube([[k * 0.16, 0.0, 0.03], [k * 0.16, 0.0, 0.08], [k * (dw - 0.14), 0.0, 0.08], [k * (dw - 0.14), 0.0, 0.03]], 0.013, M.amberOn, { segments: 40, radial: 10 }, d); [-0.7, 0, 0.7].forEach(function (y) { cyl(0.022, 0.12, M.steel, 0, y, -0.03, "y", d, 16); }); g.add(d); });
        if (o.interior) { var iw = W - 2 * t, zi = zc; rb(iw, 0.03, L - 0.1, 0.01, M.cabinet, 0, y1 - 0.07, zi, g); [-0.35, 0.35].forEach(function (x) { rb(0.14, 0.03, L - 0.5, 0.012, M.led, x, y1 - 0.095, zi, g); }); tube([[0, y1 - 0.2, z0 - 0.3], [0, y1 - 0.2, z1 + 0.3]], 0.016, M.steel, { segments: 4, radial: 12 }, g);
          rb(0.5, 0.42, L - 0.5, 0.04, M.cabinet, -iw / 2 + 0.27, y0 + 0.25, zi, g); rb(0.5, 0.1, L - 0.5, 0.045, M.cushion, -iw / 2 + 0.27, y0 + 0.51, zi, g); rb(0.09, 0.4, L - 0.5, 0.04, M.cushion, -iw / 2 + 0.07, y0 + 0.82, zi, g);
          rb(0.42, 0.86, L - 0.4, 0.03, M.cabinet, iw / 2 - 0.22, y0 + 0.46, zi, g); rb(0.36, 0.62, L - 0.4, 0.03, M.cabinet, iw / 2 - 0.19, y1 - 0.42, zi, g); for (i = 0; i < 4; i++) { rb(0.02, 0.5, 0.5, 0.03, M.glass, iw / 2 - 0.375, y1 - 0.42, z0 - 0.5 - i * 0.56, g); rb(0.02, 0.3, 0.5, 0.02, M.sheet, iw / 2 - 0.435, y0 + 0.3, z0 - 0.5 - i * 0.56, g); cyl(0.014, 0.1, M.steel, iw / 2 - 0.45, y0 + 0.38, z0 - 0.5 - i * 0.56, "z", g, 12); }
          var il = new THREE.PointLight(0xfff0d0, o.doors > 0.05 ? 7 : 2.5, 6, 2); il.position.set(0, y1 - 0.35, zi - 0.4); g.add(il); g.userData.bayLight = il; }
        g.userData.bay = { y: y0 + 0.04, z0: z0, z1: z1, w: W - 2 * t, h: H - 0.12 }; g.userData.keepOrigin = true; g.userData.kit = "ambulance"; return shade(g);
      }
    });
    K.define("ambulance_cot", {
      size: [0.72, 1.25, 2.05], options: "back (degrees, 0 flat), h (deck height), blanket, strapped, pillow", note: "An ambulance stretcher, generic: a tubular frame on crossed legs and four swivel wheels, a split vinyl mattress with a raised back, a pillow, a folded or draped blanket, side rails and three straps. Head at -z. userData.deck is the mattress top in metres.",
      make: function (o) {
        o = Object.assign({ back: 38, h: 0.78, blanket: true, strapped: true, pillow: true }, o || {}); var g = new THREE.Group(), w = 0.56, L = 1.95, h = o.h, i, s, hz = -0.2, bl = 0.76, a = o.back * PI / 180;
        [-1, 1].forEach(function (s) { tube([[s * w / 2, h - 0.08, L / 2], [s * w / 2, h - 0.08, -L / 2]], 0.019, M.frame, { segments: 6, radial: 14 }, g); tube([[s * w / 2, 0.19, L / 2 - 0.18], [s * w / 2, 0.19, -L / 2 + 0.18]], 0.017, M.frame, { segments: 6, radial: 14 }, g);
          tube([[s * (w / 2 - 0.02), h - 0.09, L / 2 - 0.16], [s * (w / 2 - 0.02), 0.2, -L / 2 + 0.3]], 0.017, M.steel, { segments: 4, radial: 12 }, g); tube([[s * (w / 2 - 0.06), h - 0.09, -L / 2 + 0.3], [s * (w / 2 - 0.06), 0.2, L / 2 - 0.3]], 0.017, M.steel, { segments: 4, radial: 12 }, g);
          tube([[s * (w / 2 + 0.035), h - 0.06, 0.42], [s * (w / 2 + 0.04), h + 0.15, 0.36], [s * (w / 2 + 0.04), h + 0.15, -0.1], [s * (w / 2 + 0.035), h - 0.06, -0.16]], 0.011, M.steel, { segments: 60, radial: 12 }, g); [0.25, 0.02].forEach(function (z) { tube([[s * (w / 2 + 0.04), h - 0.06, z], [s * (w / 2 + 0.04), h + 0.145, z]], 0.008, M.steel, { segments: 3, radial: 8 }, g); });
          [L / 2 - 0.18, -L / 2 + 0.18].forEach(function (z) { cyl(0.014, 0.1, M.steel, s * w / 2, 0.17, z, "y", g, 16); [-1, 1].forEach(function (k) { rb(0.008, 0.13, 0.05, 0.004, M.steel, s * w / 2 + k * 0.028, 0.115, z - 0.01, g); }); cyl(0.082, 0.036, M.rubber, s * w / 2, 0.082, z - 0.02, "x", g, 48); cyl(0.05, 0.04, M.steel, s * w / 2, 0.082, z - 0.02, "x", g, 32); }); });
        [L / 2, -L / 2].forEach(function (z) { tube([[-w / 2, h - 0.08, z], [-w / 2 + 0.05, h - 0.08, z + Math.sign(z) * 0.07], [w / 2 - 0.05, h - 0.08, z + Math.sign(z) * 0.07], [w / 2, h - 0.08, z]], 0.018, M.frame, { segments: 50, radial: 12 }, g); cyl(0.017, w, M.frame, 0, 0.19, z - Math.sign(z) * 0.18, "x", g, 16); });
        /* mattress: foot half flat, back half hinged at hz */
        var mt = 0.085; rb(w - 0.03, mt, L / 2 - hz - 0.03, 0.038, M.cushion, 0, h, (L / 2 + hz) / 2, g); var b = new THREE.Group(); b.position.set(0, h - 0.02, hz); b.rotation.x = a; rb(w - 0.03, mt, bl, 0.038, M.cushion, 0, 0.02, -bl / 2, b); rb(w - 0.01, 0.02, bl, 0.008, M.black, 0, -0.032, -bl / 2, b);
        if (o.pillow) { var pl = new THREE.Mesh(new THREE.SphereGeometry(0.5, 64, 40), M.sheet); var P = pl.geometry.attributes.position; for (i = 0; i < P.count; i++) { var x = P.getX(i), y = P.getY(i), z = P.getZ(i), e = function (v) { return Math.sign(v) * Math.pow(Math.abs(v) * 2, 0.55) / 2; }; P.setXYZ(i, e(x) * 0.45, y * 0.13 * (1 - 0.5 * Math.pow(Math.abs(x * 2), 6)), e(z) * 0.3); } pl.geometry.computeVertexNormals(); pl.position.set(0, 0.11, -bl + 0.2); b.add(pl); } g.add(b);
        if (o.blanket) { var bw = w + 0.2, bz = 0.98, gx = 70, gz = 90, geo = new THREE.PlaneGeometry(1, 1, gx, gz), q = geo.attributes.position, r = N.rng(41), ph = [r() * 6, r() * 6, r() * 6]; for (i = 0; i < q.count; i++) { var u = q.getX(i) * 2, v = q.getY(i) + 0.5, ax = Math.abs(u) * (w / 2 + 0.2), top = w / 2, px, py; if (ax < top) { px = Math.sign(u) * ax; py = h + 0.052; } else { px = Math.sign(u) * (top + 0.022 + 0.012 * Math.sin(v * 22 + ph[0])); py = h + 0.052 - (ax - top); } var mid = 1 - Math.min(1, ax / top); py += mid * (0.12 * Math.exp(-Math.pow((u - 0.34) * 3.4, 2)) + 0.12 * Math.exp(-Math.pow((u + 0.34) * 3.4, 2))) * (0.55 + 0.45 * Math.cos(v * 2.2)) + 0.008 * Math.sin(v * 31 + u * 5 + ph[1]) + 0.007 * Math.sin(u * 17 + v * 9 + ph[2]); q.setXYZ(i, px, py, L / 2 - 0.05 - v * bz); } geo.computeVertexNormals(); var bm = M.blanket.clone(); bm.side = THREE.DoubleSide; g.add(new THREE.Mesh(geo, bm)); cyl(0.032, w + 0.03, M.sheet, 0, h + 0.1, L / 2 - 0.05 - bz, "x", g, 24); }
        if (o.strapped) [0.5, 0.05].forEach(function (z) { var y = h + (o.blanket ? 0.2 : 0.055); tube([[-w / 2 - 0.04, h - 0.1, z], [-w / 2 - 0.03, y - 0.1, z], [-w / 4, y, z], [w / 4, y, z], [w / 2 + 0.03, y - 0.1, z], [w / 2 + 0.04, h - 0.1, z]], 0.02, M.strap, { segments: 60, radial: 8 }, g).scale.set(1, 1, 1); rb(0.07, 0.03, 0.06, 0.01, M.steel, 0, y + 0.012, z, g); });
        g.userData.deck = h + mt / 2; g.userData.keepOrigin = true; g.userData.kit = "ambulance_cot"; return shade(g);
      }
    });
    K.define("field_monitor", {
      size: [0.36, 0.34, 0.24], options: "trace (array of 0 to 1 heights or null), color, glow, leads", note: "A carry handled heart monitor, generic: rugged rounded case with rubber corners, a bright screen with one tracing and no letters, a dial, blank keys, a paper slot and coiled leads. Screen faces +z. Foot at y 0. userData.screen is the screen mesh.",
      make: function (o) {
        o = Object.assign({ trace: null, color: "#ffe27a", leads: true, rows: 3 }, o || {}); var g = new THREE.Group(), i; rb(0.34, 0.25, 0.19, 0.035, M.casing, 0, 0.135, 0, g);
        [-1, 1].forEach(function (x) { [-1, 1].forEach(function (y) { rb(0.06, 0.06, 0.21, 0.025, M.black, x * 0.15, 0.135 + y * 0.105, 0, g); }); });
        tube([[-0.12, 0.25, 0], [-0.115, 0.315, 0], [-0.06, 0.335, 0], [0.06, 0.335, 0], [0.115, 0.315, 0], [0.12, 0.25, 0]], 0.014, M.black, { segments: 90, radial: 18 }, g);
        rb(0.232, 0.176, 0.02, 0.014, M.black, -0.038, 0.145, 0.093, g); var tx = N.canvasTex(THREE, 1024, 768, function (c, w, h) { c.fillStyle = "#10205a"; c.fillRect(0, 0, w, h); c.strokeStyle = "rgba(140,170,255,0.2)"; c.lineWidth = 2; for (var q = 0; q < w; q += 48) { c.beginPath(); c.moveTo(q, 0); c.lineTo(q, h); c.stroke(); } for (q = 0; q < h; q += 48) { c.beginPath(); c.moveTo(0, q); c.lineTo(w, q); c.stroke(); } for (var R = 0; R < o.rows; R++) { var y0 = h * (R + 0.62) / o.rows, A = h / o.rows * 0.52; c.strokeStyle = o.color; c.lineWidth = o.rows > 1 ? 9 : 14; c.lineJoin = "round"; c.beginPath(); for (q = 0; q <= w; q += 2) { var y = o.trace ? o.trace[Math.min(o.trace.length - 1, Math.floor(q / w * o.trace.length))] : N.beat(q / w * 4 + R * 0.3); if (q) c.lineTo(q, y0 - y * A); else c.moveTo(q, y0 - y * A); } c.stroke(); } });
        var sc = new THREE.Mesh(new THREE.PlaneGeometry(0.212, 0.157), new THREE.MeshStandardMaterial({ map: tx, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: 1.1, roughness: 0.25 })); sc.position.set(-0.038, 0.145, 0.1045); sc.userData.noCast = true; g.add(sc);
        var dl = cyl(0.024, 0.026, M.black, 0.122, 0.185, 0.1, "z", g, 48); cyl(0.027, 0.008, M.steel, 0.122, 0.185, 0.094, "z", g, 48); for (i = 0; i < 3; i++) rb(0.04, 0.02, 0.014, 0.006, i ? M.sheet : M.amberOn, 0.122, 0.135 - i * 0.032, 0.097, g);
        if (o.leads) { [["#", 0xffffff], ["#", 0x1f56c4], ["#", 0x2f9a58], ["#", 0xe0483a]].forEach(function (c, k) { var m = phys({ color: c[1], roughness: 0.5 }); tube([[0.17, 0.2 - k * 0.035, 0.02], [0.22, 0.17 - k * 0.03, 0.03 + k * 0.01], [0.25 + k * 0.012, 0.03, 0.06], [0.2 + k * 0.02, 0.008, 0.14 + k * 0.015]], 0.0042, m, { segments: 60, radial: 10 }, g); }); }
        g.userData.screen = sc; g.userData.keepOrigin = true; g.userData.kit = "field_monitor"; return shade(g);
      }
    });
  };
