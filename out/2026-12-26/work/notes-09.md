# Slide 09 notes (artist, 2026-12-26)

## Concept (concept 1 of runs/carousel/2026-12-26/briefs/slide-09.concepts.md)
One yellow capped precast pile hangs from a barge crane's hook over glass calm water at last light, its foot a hand
(0.25 m) above its reflection, ripple rings and drips under it. A red lattice boom crosses the upper left from a cobalt
barge (rails, tyre fenders, boot top, winch, deckhouse) behind the pile. The empty form tower stands small on the far shore.
Picked because a pile lifted and not yet driven is the one picture of "due, not yet made".

## Camera, light, type
- Camera on the water at [0, 1.5, -60], fov 40, bearing az 65 (along the coast toward the far shore). The pile is placed
  25 m out, 2.6 m left, and CH.aim puts its middle at screen (330, 500). The horizon falls near y 700.
- Sky: deck world v2wonder with horizon 0xffa98e, haze 0xff9d7c, clouds 0.26 (pink and peach last light).
- Key: deckRig with light az -50, el 9, warm 0xffbf80. This is the deck's sun bearing, lower. The sun is behind the camera
  and to the right, so the pile's right face is lit and its front face is in shade.
- Type: lower right on the calm water. Hook at left 478, width 520, fit 60 to 78, 3 lines, bottom anchored so the stack
  ends at H minus 150. Dek follows at 26. The code throws if the hook starts above the horizon plus 50 px. CH.seat
  a 0.4 fade 200.

## Build
- CH.sea calm 1, opacity 0.74, ripple 0.26, with a deep water plane at y -40 under it. CH.beach warm 0xf6c088.
  K.make form_tower is placed by a raycast through screen x 700 at z 104.
- precast_pile (h 8, w 0.76, below 0). Its concrete map is swapped for my own steel-formed texture (bug holes, faint
  wrapped mottle, repeat 1/3 per metre), because the kit map read as camouflage. Lifting eyes, shackles and a two-leg
  wire rope bridle run to a hook with a latch and swivel, then a red hook block and two falls to the boom tip (off frame).
- Boom: K.bar lattice, 4 chords plus zig-zag lacing, red steel paint, pendants back to the crane off frame left.
- Reflections: CH.mirror of the pile assembly (a 0.42) and of the barge (a 0.6), each faded with depth by an
  onBeforeCompile alpha ramp (5.5 m and 3 m).
- FIG: keys must be exactly payment_second, a positive amount. One pile is drawn per payment named, and the code throws if
  the count differs.
- Motion: pile sway and twist (fn) plus its mirrored sway, 4 ripple rings (fn), 5 drips (fn), and a red barge lamp
  (blink). Probe: ok, changed_share 0.0143, no weak or unrigged parts.

## Renders
1. First pass. The headline overflowed the right edge in the sky, the tower sat behind the dek, the water was pale and the
   rings were invisible.
2. Moved the type to the water at lower right, warmed the sky, added barge detail (rails, winch, deckhouse, boot top) and
   drips. The pile texture read as camouflage.
3. Swapped the pile map for a flat material (too plain) and moved the tower with a raycast.
4. Added the steel-formed texture and turned the pile so two faces show. The texture tiled in squares.
5. Wrapped the texture's mottle. Ripple 0.26.
6. Faded the reflections with depth and made the rings stronger.

## Gates (render 6)
qa WARN, fails 0, warns 1 (the "SKY IN FRAME" console verdict). value_register ok: grey mid 0.005, vivid 0.811, near black 0.

## Still weak
- The pile is clean but reads close to a plain beam at 432 px. The board marks and tide foot are subtle.
- The far dune is in shadow (lavender grey band). The tower reads more than "tiny", at about 140 px.
- The lower left water is mostly empty apart from the faded reflections. The ripple rings are small at grazing view.

## REWORK r1 (second artist, 2026-12-26)
Findings fixed: r1-slide-09.json (foot on the waterline, boxy barge, plain beam, kicker over boom), flow.json (pile least
modelled, 40 percent empty sky), gates.md (layout_check detail 0.13 under 0.25 in the full-frame primary rect; seat 09 bottom right).
Backup of the first artist's slide: out/2026-12-26/work/tmp/slide-09.r1.html.

### What changed (same concept 1, reframed)
- Camera raised to 4.5 m (a workboat deck), pile 20 m out, 0.91 m square, CH.aim puts its middle at (392, 640). Horizon now
  near y 658, so the pile owns about 55 percent of frame height and the type sits on water bottom right (hook left 500, width
  500, fit 56 to 66, bottom anchored at H minus 150). Code throws if the pile's right edge runs into the type column.
- FOOT = PILE_L / 10 (0.8 m, a throw checks it): a clear band of air between foot and reflection, 9 drips falling through it
  (fn), 5 ripple rings (fn, max 1.9 m), a warm low SpotLight kicker behind the foot.
- Pile is my own roundedBox shaft (chamfer 0.045, K.uvBox) with a painted 1 m x 8 m canvas map plus bump: 0.15 m board
  formed boards with fins and grain, bug holes, wet darker foot with blurred sheeting tongues, green brown tide band,
  barnacles. Cap: roundedBox in CH.capPaint (the accent). Two cast in strand lift loops, shackles, two leg bridle, ferrules,
  hook with latch and swivel, red block with cheeks, bosses and bolts, falls to the boom tip.
- Boom now crosses the upper RIGHT sky from a barge off the right edge, so it clears the kicker and counter. Lattice denser
  (pitch 1.15 m, chords 0.1, lacing 0.026). Floating pendants removed.
- Barge moved to 62 m out at the right edge, corner showing: chamfered rubbing strakes, half round fender bars, boot top,
  plated deck texture (seams, rust bloom), manila rope fenders on lanyards, two double bitts with a mooring line, pipe rails,
  blinking red nav lamp.
- Sky: haze 0xffc2a4, clouds 1.0, plus my own altocumulus deck (textured plane at 1400 m, vertex alpha fade 6 to 30 km,
  camera far 40000). Five brown pelicans (scaled 0.56) gliding left over the left sky, wings flap (fn) and glide (fn).
- Water ripple 1.1 for texture. Tower now tiny on the far shore at screen x 205, left of the pile.

### Renders (rework)
1. Reframe. Detail 0.257 (my measure with layout_check.detail_fraction, text boxes excluded). Boom pattern starry, pendants floating.
2. Denser boom, softer foot texture, no pendants. Detail 0.241 (sky still flat).
3. Pelicans and lighter cloud haze. 0.252.  4. Pelicans moved left and closer. 0.254.
5. Altocumulus deck, faint. 0.255.  6. Clouds stronger: detail 0.329 (bands 0.34 0.35 0.33 0.41 0.28).

### Gates (render 6)
qa WARN fails 0 warns 1 (TXT: SKY IN FRAME console verdict). value_register ok: grey mid 0.044, vivid 0.382, near black 0.
Motion probe ok, changed_share 0.0204, no unrigged or weak parts.

### Still weak
- The boom lattice is a bright uniform red and its lacing still reads a little like a toy truss up close.
- The barge is small at the right edge; its rope fenders read as brown capsules.
- The wet band at the pile's foot has a slightly smudgy top edge.

## REBUILD r3 (third artist, 2026-12-26)
Findings read: critiques/rebuild.md (09: near barge corner, plated deck, bitts, rope, tyres, rust, crane house with the boom
foot pinned, chamfered pile with warm rim light in clear air, cap >= 0.2 percent, seat bottom right, kicker and counter
contrast over 4.5) and r2-slide-09.json (barge was a striped slab, boom ended on nothing, pile a plain bar).
Concept 2 (empty lead, pile lashed on deck) was passed over for meaning (reads as storage), so the rebuild uses the
rebuild.md staging of concept 1. Round 2 slide backed up at out/2026-12-26/work/tmp/slide-09.r2.html (also slides_r2/).

### Staging
- Camera on the water at [0, 3.4, -60], bearing az 65, fov 40. Pile 21 m out, 2.6 m right, its middle aimed at (504, 560).
- Barge (own build, no kit barge): beam 11 m along local -x, length 34 m along local -z (away). Its near right corner is
  placed by raycast to the water at screen (384, 1150), turned FACE - PHI with PHI 0. Cobalt hull 0x2a4292 with rust streak
  map, chamfered rubbing strakes, fender bar, red boot top, deck curb, plated deck texture, two double bitts with manila
  turns and a mooring line over the side to the water, rope coil, bolted hatch, timber dunnage, tyre fenders on chains
  (4 on the end, 8 down the side), red nav lamp (blink).
- Crane house on the deck at local (-2.3, -28.5), turned so its +x points at the boom tip: turntable with bolt ring,
  slew ring, house with louvres, door, roof rail, stack, cab with glazing and mullions, red counterweight with plate seams,
  A-frame gantry with sheave, hoist drum, foot lugs with a pin. The boom's chords converge to the pin (foot taper), with
  pendants from the A-frame apex to the tip and a hoist line.
- Pile: own chamfered extrude (chamfer 0.07, flat shaded, K.uvBox), the r2 board formed canvas map and bump. Cap and a
  paint edge lip in my own 'pile-cap-paint' (0xffcc00, emissive 0xffb000 at 0.42) plus four paint drips. Turned FACE + 0.62.
- Light: deckRig key az -50 el 11 warm; a rim DirectionalLight 0xffa060 at 9.0 from the right (wp(D+14, R+40, 7)) gives
  the right face its warm glow; the r2 foot kicker spot kept.
- Type: hook left 592 width 410, fit 52 to 62 max 4 lines, bottom anchored at H - 148; dek width 400. Throws if the pile
  runs into the type column or the barge's far end runs behind the pile foot. Extra TXLOOK.typeSeat on .kick (0.16) and
  .count (0.18) clears the contrast warns.
- Kept: drips, ripple rings, mirror reflections (barge fade 2.6 m), mackerel cloud deck, pelicans moved upper right,
  form tower tiny at screen x 842 (scale 0.5).

### Renders (rebuild)
1. Barge too near (corner d 6), house off frame, gear-like tyre lugs, white pipe strakes, tower too big, inserts read as eyes.
2. Barge further, house visible but in front of the pile; boom vertical over the pile.
3. Barge turned end on (length running away), house far back: boom now comes from behind left to the tip.
4. Corner moved left off the pile; hull darker; rim light from the right.
5. Rim at 9.0 and pile turned FACE + 0.62: the right face glows warm.
6. House back to z -28.5 (steeper boom), more rust, brighter cap.

### Gates (render 6)
qa WARN fails 0 warns 1 (SKY IN FRAME console verdict). value_register ok: grey mid 0.031, vivid 0.430, near black 0.008.
Motion probe ok, changed_share 0.0151, no unrigged or weak parts.

### Still weak
- The hull is a saturated even cobalt and the tyre fenders are plain tori; the near barge can still read a little toy.
- The boom lattice passes just behind the end of the kicker ("PAGE"); contrast passes but it is busy there.
- Self score 7.8. Better than round 2 (7.3) on its main charge: the lift now has a machine behind it.
