src = open("assets/js/deck/2026-12-23-bluestain-bespoke.js").read()
tail = src[src.index("  N.installMore = function () {};"):]
head = r'''/* deck/2026-12-25-clinicdoor-bespoke.js, the SPINE for the December 25th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * HHSC is offering $37.5 million in federal grants for rural AI and telehealth (tx-2026-0437).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (win), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world, camera and medium and places its own type, seated with CH.seat. It mounts the type faces
 * and the furniture (CH.start) and hands a frame the helpers below. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT, grant green, with its ONE meaning written in out/2026-12-25/accent.json and copied word for word
 * into every brief: what an Initiative 3 grant can pay for. Never a label colour for anything else.
 *
 * THE CARRIER. N.K kit model "ambient_recorder" (0.084 m satin puck, fabric grille, grant green status ring).
 *
 * No legible text, logo, university mark or likeness of a real person in the art. Every count or length a frame draws is
 * read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("clinicdoor.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "clinicdoor", look: "v2", tone: "win", bespoke: true,
    light: { az: -50, el: 36 },
    sky: { preset: "v2win" },
    ground: "#A8553A",
    material: "#E8DCC4",
    accent: "#4FC79A",
    grade: TXLOOK.grade("win")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261225; N.TONE = "win"; N.P = TXLOOK.palette("win"); N.INK = N.P.ink;
  N.ACCENT = 0x4fc79a;
  N.CLAY = 0xa8553a; N.CALICHE = 0xe4d8c3; N.GALV = 0xb9bdc0; N.MESQUITE = 0x6e7a5a; N.CREAM = 0xe8dcc4; N.BLUE = 0x3e6e8c;
  N.CLINICIAN = { role: "worker", seed: 4, vest: false, hat: false, shirt: 0x3e6e8c };
  N.PATIENT = { role: "resident", seed: 11, hat: false };
  N.canvasTex = function (THREE, w, h, paint, repeat) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); paint(g, w, h);
    var t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
    return t;
  };
  N.rng = function (seed) { var t = seed >>> 0; return function () { t = (t + 0x6D2B79F5) >>> 0; var r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; };
  N.hex = function (c) { return "#" + ("000000" + c.toString(16)).slice(-6); };

  N.installKit = function (K, THREE, TXT) {
    N.T = THREE;
    function shade(g) { g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
    /* AMBIENT RECORDER, the deck's carrier: a satin puck 84 mm across and 27 mm tall with a woven fabric top, a lit status
     * ring in the accent and a short cable off its back (-z). Origin under its centre. */
    K.define("ambient_recorder", {
      size: [0.084, 0.027, 0.084],
      options: { color: 0x2f3a46, glow: 1.6 },
      note: "A satin ambient documentation recorder puck with a grant green status ring.",
      make: function (o) {
        var g = new THREE.Group();
        var pts = [[0, 0], [0.038, 0], [0.042, 0.004], [0.042, 0.019], [0.039, 0.024], [0.033, 0.0262], [0, 0.0262]].map(function (p) { return new THREE.Vector2(p[0], p[1]); });
        g.add(new THREE.Mesh(new THREE.LatheGeometry(pts, 64), K.mat("cd-puck-" + o.color.toString(16), { color: o.color, roughness: 0.34, metalness: 0.35, clearcoat: 0.6 }, true)));
        var weave = N.canvasTex(THREE, 256, 256, function (c, w, h) {
          c.fillStyle = "#8d96a0"; c.fillRect(0, 0, w, h);
          for (var y = 0; y < h; y += 8) for (var x = 0; x < w; x += 8) { c.fillStyle = ((x + y) / 8) % 2 ? "#6c7683" : "#a9b1ba"; c.fillRect(x + 1, y + 1, 6, 6); }
        });
        var top = new THREE.Mesh(new THREE.CircleGeometry(0.0285, 64), new THREE.MeshStandardMaterial({ map: weave, roughness: 0.9 }));
        top.rotation.x = -Math.PI / 2; top.position.y = 0.0264; g.add(top);
        var ring = new THREE.Mesh(new THREE.TorusGeometry(0.0322, 0.0018, 12, 80), new THREE.MeshStandardMaterial({ color: N.ACCENT, emissive: N.ACCENT, emissiveIntensity: o.glow, roughness: 0.4 }));
        ring.rotation.x = Math.PI / 2; ring.position.y = 0.0263; g.add(ring);
        var cable = new THREE.CatmullRomCurve3([[0, 0.009, -0.041], [0.004, 0.003, -0.07], [-0.02, 0.0025, -0.11], [-0.01, 0.0025, -0.17]].map(function (p) { return new THREE.Vector3(p[0], p[1], p[2]); }));
        g.add(new THREE.Mesh(new THREE.TubeGeometry(cable, 48, 0.0022, 8), K.mat("cd-cable", { color: 0xd8d4cc, roughness: 0.6 })));
        return shade(g);
      }
    });
  };
'''
out = head + tail
out = out.replace('".lab.gold { color:#E0956A; }"', '".lab.grant { color:#4FC79A; }"')
open("assets/js/deck/2026-12-25-clinicdoor-bespoke.js", "w").write(out)
