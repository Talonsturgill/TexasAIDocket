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

## ROUND 2 REWORK (fresh artist, same concept, same camera)
Findings worked: r1-slide-05.json (roof a flat title band, shade half formless, pills misplaced), flow.json (periwinkle bloom,
pill on the footer), gates-r1.md (layout_check GRID pieces, bloom).

What changed in slide-05.html
- ROOF. Texture is now one 2048 px sheet with no repeat: rose toward the sun on the left, violet toward the right, lighter at the
  high edge, rain streaks down the slope. Standing seams are 55 by 90 mm in a lighter paint (rm5-seam-steel-paint) so each has a
  lit flank and a cast. Eave rebuilt: 0.6 m cream fascia board, drip moulding, box gutter hung proud with an open trough and
  straps every 1.2 m. The cedar elm moved to (-11.3, -(D + 3.6)), 10.6 m tall, so its shadow lies across the roof's upper left.
  Its leaves carry a green emissive lift (it was a near black mass). Type seat on the roof down to a 0.2.
- SHADE EDGE. Key el 26 to 30, HN 5.2 to 5.05: the eave's shade now ends on the paving about 45 px above the bottom edge, a
  sunlit strip. The ray check still proves every one of the forty heads shaded; HN can't go lower (deepest head, z 7.7 m).
- SHADE FORM. Hemisphere 0.62 to 0.46. A shadowless violet directional fill from the near left (0xa99cff, 0.5). A warm point
  light at the door wedge (0xffc48a, 5, range 10, no shadow map). Each of the forty gets a soft cast fanning straight away from
  the door (a 0.84 by 2.5 m gradient plane, opacity falling with distance) and a deeper contact disc (rm5-contact-shade).
  These fans are drawn, not shadow mapped: a point light shadow over a hundred figures would cost the plate six more passes a frame.
- BLOOM. Kit bloom 'white' rendered periwinkle on the tree's shaded side under the violet fill. The panicle material now
  carries a warm white emissive through its own map (throws if the material is not found). No blue object in frame.
- LABELS. "Predicted risk under 20%" at x 80 on the lawn's edge over the sun crowd (HORIZON_Y 150 to 116 to clear the heads,
  boxwood mounds moved right). "Still above the line" at x 80 on the shaded wall over the forty, between eave and dado. Inner
  posts moved to x -1.7 and 1.7 so none crosses it. Code throws if the shade label comes within 40 px of the footer.
- SKY SEAT. Kicker and counter sit on one soft full width band (a deeper zenith) in place of two dark patches.

Renders this round (render dir attempts 8 to 12)
8. Baseline look, nothing changed.
9. First pass. Pills placed, bloom white, door glow. Roof still a dark plum band, fans invisible, elm black, pill on two heads.
10. Roof lighter with gradient and elm shadow, fans visible. qa FAIL: the elm shadow's edge ran through dek line 1 (rule strike).
11. Elm moved up and left, sky band. qa pass. Band dulled the lawn's top edge.
12. FINAL. Band lifted. qa pass, fails 0, warns 1 (the SKY IN FRAME verdict). value_register pass: median L* 44.2,
    near black 0.060, grey mid 0.027, vivid 0.785. PNG sha256 ba77ffde128874c0e44d1ad1c3ace37a9f4e91d42f9767389e606d5841b83bb1.

NOT MET: layout_check GRID pieces
- Measured with layout_check.silhouette on the final PNG, rect [0,0,1080,1242]: still 1 piece of 2 percent or more (largest
  component 0.985 of the subject). The gate wants 4.
- Why: the rect is the full bleed, so the gate's ground is the frame's median colour, which is the shaded paving. Sky, lawn,
  sunlit apron, roof and wall all differ from it and all touch, so they are one component whatever the figures do. Getting four
  would take painting roof and wall the shaded paving's colour (within Lab 12) and breaking the forty into separate clumps,
  which undoes the critic's roof and shade fixes. Probe script: out/2026-12-22/tmp/r05/sil.py.
- The declaration is the storyboard's (layout GRID on a full bleed scene). That is the showrunner's to change (for example to
  FULL_BLEED), not this artist's file. By eye at 432 px the two crowds do read as two groups either side of the roof.

Still weak
- The roof is still the largest single surface and seen straight on. It now reads as painted seamed steel with a tree's shadow
  and a built eave, but a critic can still call the middle a band.
- The fans under the forty are drawn gradients. They sit under the feet correctly but do not take the figure's outline.
- The sunlit strip at the bottom is thin (about 45 px) and sits under the footer's seat.
- Kit people at low detail, a few stiff arms in the sun crowd (unchanged).

Motion plate, round 2: NOT FINISHED
- One strict run, as told: `timeout 720 python3 scripts/carousel/motion_plates.py out/2026-12-22/slides/slide-05.html --out-dir
  out/2026-12-22/work/render-05/plate --strict`. It had not finished at 12 minutes and was stopped (exit 124), with no output
  in out/2026-12-22/work/render-05/plate-r2.log. Not retried. The rig is the first artist's, unchanged in kind (sun-drops fn on
  the key, 20 sun figures and 8 shade figures swing on y, elm and myrtle sway), and its 2 second probe passed in round 1. The
  door casts under the forty are static planes, so they do not follow the sun-drops move.
- The stopped run left 76 of 285 frames encoded (2.5 s). Renamed to plate/slide-05-plate.PARTIAL-76-of-285.mp4 so nobody
  takes it for the Reel's plate. plate/slide-05-plate.png there is from round 1 and predates this rework.
