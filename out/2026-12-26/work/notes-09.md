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
