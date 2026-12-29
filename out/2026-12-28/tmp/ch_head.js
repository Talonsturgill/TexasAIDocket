/* deck/2026-12-28-rampwatch-bespoke.js, the SPINE for the December 28th, 2026 carousel (BESPOKE run, knowledge/carousel/BESPOKE.md):
 * TxDOT's San Antonio wrong-way driver sensors flagged street sweepers, and AI now sorts the alerts (tx-2026-0447).
 *
 * THE SPINE AND NOTHING ELSE. It declares look v2, the deck's TONE (explainer), bespoke:true, the tone's grade and the accent.
 * Each frame picks its own world (TXT.sky(R, world), TXT.studio, TXT.interior or TXBENCH.relief), turns its own key
 * (CH.rig(..., { light })) and places its own type, seated with CH.seat. There is no drawFrame.
 *
 * THE ACCENT, N.ACCENT, detector lime, with its ONE meaning written in accent.json and copied word for word into every brief:
 * a thing the ramp sensor flagged as a wrong-way driver. Never a label, never the type, never anything else.
 *
 * THE MODELS. Metres, y up, front +z, origin on the ground, none to any maker's design, no logo, no likeness:
 *   wrong_way_sign   the MUTCD R5-1a on two posts with a lit LED border (the legend is the federal standard sign's own two words)
 *   ramp_detector    a galvanized pole with a camera housing, a radar puck and a cabinet
 *   street_sweeper   a cab forward mechanical broom sweeper, gutter brooms, hopper, beacon
 *   patrol_car       the kit sedan with a light bar and a two tone body, no badge and no lettering
 *   bicycle          a steel town bike
 *   grackle          a great-tailed grackle, the bird of every Texas parking lot
 *   wall_clock       a plain dial, hands posed from { hour, minute }
 *   lineup_wall      a painted block wall ruled in equal steps
 *   index_drawer     a steel card drawer with a counted block of upright cards
 * Every count a frame draws is read from window.FIG in the frame's own code.
 */
(function (global) {
  "use strict";
  if (!global.TXDECK) throw new Error("rampwatch.js needs txdeck.js loaded first");

  TXDECK.declare({
    world: "rampwatch", look: "v2", tone: "explainer", bespoke: true,
    light: { az: -48, el: 34 },
    sky: { preset: "v2explainer" },
    ground: "#4a5f96",
    material: "#efe6d2",
    accent: "#C8F22B",
    grade: TXLOOK.grade("explainer")
  });

  var N = {};
  N.KEY_SCALE = 1;
  N.W = 1080; N.H = 1350; N.SEED = 20261228; N.TONE = "explainer"; N.P = TXLOOK.palette("explainer"); N.INK = N.P.ink;
  N.ACCENT = 0xc8f22b;        /* detector lime: a thing the ramp sensor flagged as a wrong-way driver, and nothing else */
  /* colour names for the ramp: asphalt is tinted navy so it never reads grey, the verge is mesquite green, the concrete is warm caliche */
  N.ASPHALT = 0x33467e; N.VERGE = 0x5fa04a; N.CALICHE = 0xefdcb4; N.PAINT = 0xf6f4ec; N.SIGN_RED = 0xd3202f; N.BLUEBONNET = 0x3f5fd0; N.SWEEPER = 0xf7f6f0; N.AMBER = 0xffa21f; N.TEAL = 0x1ba7a4; N.CORAL = 0xff6f59; N.MANILA = 0xf0c56e; N.ENAMEL = 0x2f6fb5;
