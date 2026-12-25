# Notes, slide 05, 2026-12-22 (THE RESULT)

## Concept (1 of 3 in runs/carousel/2026-12-22/briefs/slide-05.concepts.md)
A clinic forecourt from a parallel camera. A mono pitch canopy roof runs across the middle with ONE clinic_portal in the wall
under it. CH.hundred(FIG floor, FIG ceiling): the floor count stands loose in low sun beyond the canopy, the ceiling count in
its shade on the near side, backs to camera, facing the door. A wedge of sun comes through the doorway. Type sits on the roof.

## Why the geometry is what it is (do not undo without reading)
- The camera MUST be on the shade side: a caster tall enough to shade forty people hides whoever stands behind it.
- A wall's shadow slopes, so heads far from the wall poke into the sun. The low roof edge (HN 4.8 m at z = +C) is sized so a
  1.9 m head at the list's deepest z (7.7 m) is still shaded at el 26, sun 28 degrees left of straight behind.
- The roof hides the paving behind its high edge from this camera, so the far group is the list's own layout moved straight
  back by SHIFT (computed from D, HF and the pitch). Nobody can see that strip, so the picture reads as one doorway between.
- print_ban: a frame that calls TXT.sky must SHOW sky. A parallel camera only does with the Dec 17 horizon trick (camera sits
  on the scene, far plane ends the paving at HORIZON_Y, dome sized between rMin and rMax). That needs pitch <= about 36.
- Checks that throw: the two counts against FIG, each figure's side of the canopy, a ray from every head to the sun (exactly
  FIG floor heads lit, every "before" head shaded), every figure in frame and at least 46 px tall, the copy carries the figures.

## Renders
1. (failed, no picture) canopy post had no clear place; widened the search.
2. First picture. Works: crowd in sun, roof, lit door, wedge, forty in shade. qa FAIL: counter struck by the hedge top edge.
   Weakest: the roof read as a flat saturated violet type band. Also all pink, shade too pale, paving joints a graph grid.
   Fix pass: pitch 34, span 19, horizon 150 so the hedge clears the furniture; roof to painted mulberry steel with standing
   seams; a cedar elm behind the canopy on the left casting across the roof, the crape myrtle behind it on the right; warmer
   paving, larger slabs, less sky fill so the shade is deeper; labels to 24 px; type inside the 80 px margin.
3. qa pass, value_register pass. Roof now reads as a seamed metal roof with the elm's shadow on it. Weakest: a hedge shadow
   dulled the far rows, a sunlit sliver at the bottom edge, the whole frame pink. Fix pass: hedge replaced by a kerb, lawn to
   the horizon and three boxwood mounds; canopy lowered edge to 5.2 m and 3.0 m overhang so its shade reaches the bottom edge;
   warmer paving, softer joints (wear.joint 0.1), env 0.6.
4. qa pass (3 warns, kicker and counter worst point contrast 4.3 and 4.4), value_register pass. Sun side now golden. Weakest:
   the shade went brick red (warm ground bounce), the elm a near black mass, footer seats dark smudges. Fix pass: violet
   hemisphere both ways, elm leaves lifted and moved left, a dado and a wall foot shadow, top seats 0.52, bottom seats 0.3.
5. qa pass (1 warn, the sky verdict), value_register pass. Shade still rose red. Fix: paler paving, bluer hemisphere.
6. qa pass, value_register pass. Shade plum, but the sunlit paving went pink. Fix: paving 0xfcc48c, hemisphere 0x6258ff over
   0x7a68ff at 0.62, env 0.5, quieter dado.
7. FINAL STILL (sixth picture; attempt 1 failed before drawing). qa pass, fails 0, warns 1 (the engine's "TXT: SKY IN FRAME"
   verdict, which qa lists as a console warn). value_register pass: median L* 46.8, near black 0.059, grey mid 0.004, vivid 0.861.
   Apricot sun, violet casts, plum rose shade, lit door and its wedge.

## Camera, light, world
- OrthographicCamera, span 19.0 m, pitch 34 degrees down, straight on to the wall (az 0), BASE_Y 966 (the foot of the door),
  HORIZON_Y 150. Horizon trick copied from runs/carousel/2026-12-17/slides/slide-02.html.
- TXT.sky(R, W) with the deck's v2people world. Key az -152, el 26 through TXT.deckRig light override. Shadow map 4096 over 48 m.
- HemisphereLight 0x6258ff over 0x7a68ff at 0.62, scene.environmentIntensity 0.5.
- Paving: TXT.ground concrete, color 0xfcc48c, tile 8, wear joint 0.1.

## Kit and chassis used
CH.boot, CH.stage, CH.rigSpec, CH.rigOpts, CH.unacne, CH.hundred (default options, so frame 6 gets the same list), CH.project,
CH.canvasTex, CH.rng, CH.seat, CH.follow. Kit: clinic_portal (leaf none, wall 21.5, wallH to the roof), person (the list's own
opts, detail low), bench x2, shrub mound x3, cedar_elm, crape_myrtle (white). Built here: the roof (painted steel deck, 40 mm
standing seams as K.instances, gravel stop, drip edge, fascia, box gutter, rafters), four posts, a dado, lawn, kerb, soft
contact discs under every figure (TXT.contact caps its marks, so a hundred figures get their own).

## Type
Hook and dek centred on the roof band, placed in code from the roof's projected edges (throws if the block outgrows the
band). Labels are plain pills at 24 px: "Predicted risk under 20%" top centre in the sky, "Still above the line" bottom centre.

## Motion rig
sun-drops (fn on the key light: every cast and the door's wedge move), 20 sunlit figures swing on y (turn to each other),
8 shaded figures shift on y, elm and myrtle sway. No face or hand is rigged.

## Still weak
- The frame is three horizontal bands seen straight on. A critic may ask for a three quarter turn; the roof band then slopes
  and the type can't sit on it, and the sky strip needs pitch under about 36.
- The roof is the largest single surface and carries the type. Seams, gutter, gravel stop, the elm's shadow and the figures
  cut off behind its high edge say roof, but at 432 px it can still read as a plum band.
- The elm is a dark sliver at the left edge. The far group's shirts read coral and red more than apricot under the grade.
- Low detail kit people are fine at this size but two or three in the sun have stiff arms.

## Motion plate: MEASURED ON 2 SECONDS ONLY, the full 9.5 s plate was NOT rendered by this artist
- First strict run (the command as written, 285 frames) was stopped by me after 19 minutes with almost no frames encoded:
  a hundred figures at 2160 by 2700 on the software GPU, with nine artists' plates sharing 4 cores (load 11).
- Change made for it, after the final still: inside the `sun-drops` act, any frame with t > 0 sets the renderer to pixel
  ratio 1 (1080 by 1350, the plate's own size). t = 0 and the still are untouched by construction; the still PNG in
  work/render-05 was rendered just before this edit and was not rendered again. The probe below loaded the edited slide.
- Probe: `motion_plates.py out/2026-12-22/slides/slide-05.html --out-dir out/2026-12-22/work/render-05/plate-probe --seconds 2 --strict`
  -> ok true, 60 frames, acting_share 1.0, acting_shot_share 1.0, errors none, 861 s (14.4 s a frame under that load).
  Log: out/2026-12-22/work/render-05/plate-probe.log. That clip is a 2 second probe, not the Reel's plate.
- Still to do by whoever builds the Reel: the strict command without --seconds, about 70 minutes at that load, far less alone.
