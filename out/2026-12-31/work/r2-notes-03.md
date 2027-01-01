# r2-notes-03, slide 3 rework, round 2 (the same slide, fixed where it stood)

Findings fixed: r1-slide-03.json (jelly blanket; wristband too small and standing; not enough road). flow.json names no
must-fix for 3. Gate: the accent covered 0.0006 of the 216x270 thumb.

## What changed (one pass, then tuning)
- BLANKET: an opaque deep mint wool (0x2fb391, roughness 1, sheen 0.3 matt nap) on a 2/2 twill map and bump (8 px rib
  on a 1024 tile = 0.3 m, weft ticks, curled fibre nap, worn mottle). The waffle/gingham cells are gone.
  Broad diagonal folds (BROAD list: ridge plus a trough on the shadow side, x1.9 amplitude) run off each knee toward the
  opposite foot and down the thighs. Bridge between knees lowered 0.8 to 0.62 for a valley. Hanging drape pressed out
  against the cot side rail over the rail's z span (contact crease). Cuff thicker (CT 0.036); the satin band that read
  as a stripe is gone, replaced by a fine running stitch (pale mint thread, r 0.0013) near the rolled hem.
- LIGHT: warm key spot moved to rake from screen left (0.66, 1.87, -0.05) to (-0.08, 0.9, 0.42) so folds get a lit and
  an indigo wall; hemisphere ground deeper indigo 0x3a2fb8 at 0.26.
- WRISTBAND: rebuilt as an opened flat vinyl band, 0.36 m long, 52 mm strap, 68 mm label paddle, 3 mm thick, lying on
  the turned cuff across both thighs on a gentle S (bridges the leg valley with a running mean of the wool under both
  edges, ends curl up). Four snap holes on the tail, a steel snap stud, a paper label patch with grey bars and a barcode
  of bars only (no letters or digits). The ember line (CH.accentMat, unlit, toneMapped false, polygonOffset) runs along
  the strap at +-0.42 of its width. A check throws unless the accent is on exactly one mesh.
- ROAD: windows taller (WIN 0.84 to 1.72) so more road and its lane lines show; door grab bar and latch lowered to
  clear them; far car moved from z 46 to z 118 so it reads small and distant.

## Renders (render-03b)
- r0 baseline = the r1 picture. r1: fabric reads, but band edge on and stripe thin, coverage 0.0004; twill read as
  contour lines. r2: band moved onto the cuff, widened, twill finer: coverage 0.0037. r3: band bridges, sheen down.
  r4: removed a central negative fold that made a spike between the knees.
- Final: qa pass (0 fail, 1 warn: SKY IN FRAME verdict), value_register ok (vivid 0.557, grey 0.009, near black 0.009),
  accent coverage 0.0036 at the thumb (floor 0.002), stripe pixels render (248..255, 72..95, 16..23), on #FF5A1F.
- Motion probe: ok, changed share 0.0054 (highway drive, car falling behind, strap swing, panel lamp blink).

## Still weak
- The knee crests are smooth and pale on top, with a little satin look; a small point stays where two folds meet in
  the valley between the knees. Next: break the crests with a broader third fold each, and lower the sun's backlight on them.
- The foot wash leaves the nearest wool hazy at the bottom edge.
Self score 7.9.
